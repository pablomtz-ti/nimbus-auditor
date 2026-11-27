"""Salvaguarda de reglas «en masa»: una regla que salta en demasiadas filas de una tabla no publica sin verificar.

Los defectos reales son escasos (medido en dev + sintéticos: como mucho ~22 % de las filas de una tabla, lo normal
~2 %). Cuando una regla marca más del `RATE` de las filas (y al menos `MIN_FIRES`), lo más probable es que su
premisa no se cumpla en ese documento (p. ej. compara titulares con un registro de personal de otro centro).

Para cada (regla, tabla) anómala, en este orden:
  1. Cobertura determinista (reglas cruzadas): fracción de los IDs de la tabla, del mismo tipo que los de la
     referencia (`related_docs`), que existen en la referencia. ≥ `COV_APPLIES` ⇒ la referencia cubre la tabla:
     la regla aplica y sus hallazgos siguen como DEFECTO. Una cobertura baja NO basta para abstenerse: un registro
     con casi todas sus cuentas huérfanas también la tiene baja; eso lo decide el modelo.
  2. Verificación de la PREMISA con un modelo (pool VERIFY, otra familia que el auditor): UNA llamada por tabla
     anómala, no una por fila. «si» ⇒ DEFECTO · «no» / «dudoso» / sin respuesta ⇒ REVISAR.
Nada se descarta: lo que no se publica queda en REVISAR (con duda alta) para el revisor humano.
"""
from __future__ import annotations

import importlib
import logging
import re
from collections import defaultdict
from typing import Literal

from pydantic import BaseModel

from shared.puntuar import PAT
from shared.schemas import Finding, ParsedDocument, Status

log = logging.getLogger(__name__)

RATE = 0.5          # fracción de filas marcadas a partir de la cual la regla es sospechosa
MIN_FIRES = 5       # y al menos tantos hallazgos (una tabla de 4 filas con 3 defectos no es sospechosa)
COV_APPLIES = 0.8   # cobertura de IDs a partir de la cual la referencia cubre la tabla sin preguntar al modelo
SAMPLE_ROWS = 6
DEMOTED_CONF = 0.3  # confianza de lo que pasa a REVISAR (al final de la lista ordenada por duda)

TABLE_RE = re.compile(r"\b(Tabla \d+)\b")
_PATS = [re.compile(p) for p in PAT]


class PremiseVerdict(BaseModel):
    aplica: Literal["si", "no", "dudoso"]
    motivo: str = ""


def _id_types(text: str) -> dict[int, set[str]]:
    """IDs del texto agrupados por patrón de puntuar.PAT (tipo de ID)."""
    out: dict[int, set[str]] = defaultdict(set)
    for k, p in enumerate(_PATS):
        for m in p.findall(text):
            out[k].add(m)
    return out


def coverage(table, refs: list[str], ctx) -> tuple[float | None, str]:
    """(cobertura, explicación). None si la regla no cruza con otro documento o no hay IDs comparables."""
    if not refs:
        return None, "la regla no usa ningún documento de referencia"
    ref_ids: dict[int, set[str]] = defaultdict(set)
    for code in refs:
        for k, ids in _id_types(" ".join(sorted(ctx.known_ids(code)))).items():
            ref_ids[k] |= ids
    table_ids = _id_types(" ".join(" ".join(str(v) for v in row.values()) for row in table.rows))
    shared = [k for k in table_ids if k in ref_ids]
    if not shared:
        return None, "la tabla y la referencia no comparten ningún tipo de identificador"
    t = set().union(*(table_ids[k] for k in shared))
    r = set().union(*(ref_ids[k] for k in shared))
    cov = len(t & r) / len(t)
    ex_t, ex_r = sorted(t)[:3] + ["…"] + sorted(t)[-2:], sorted(r)[:3] + ["…"] + sorted(r)[-2:]
    return cov, (f"{len(t & r)} de {len(t)} identificadores de la tabla existen en la referencia ({cov:.0%}). "
                 f"Tabla: {', '.join(ex_t)} · referencia: {', '.join(ex_r)}")


def _sample(table, n: int = SAMPLE_ROWS) -> str:
    head = " | ".join(table.columns)
    rows = [" | ".join(str(r.get(c, "")) for c in table.columns) for r in table.rows[:n]]
    return "\n".join([head, *rows])


def _rule_doc(rule_id: str) -> str:
    """Docstring del módulo de la regla (qué comprueba), sin depender de cada regla."""
    try:
        mod = importlib.import_module(f"agents.rules.{rule_id.split('.')[0]}")
        return (mod.__doc__ or "").strip()[:1500] or rule_id
    except Exception:  # noqa: BLE001
        return rule_id


def _reference_text(refs: list[str], ctx) -> str:
    parts = []
    for code in refs:
        d = ctx.doc(code)
        if d is None:
            parts.append(f"{code}: (no está en el corpus)")
            continue
        t = d.tables[0] if d.tables else None
        parts.append(f"{code} — {d.title} (familia {d.family})" + (f"\n{t.table_ref}: {t.caption}\n{_sample(t)}"
                                                                   if t else ""))
    return "\n\n".join(parts) or "(ninguno)"


def _ask_model(rule_id, doc: ParsedDocument, table, fs: list[Finding], refs, cov_text, ctx) -> PremiseVerdict | None:
    from shared.llm_gateway import get_gateway

    from .doc_auditor import load_prompt

    n_rows = len(table.rows)
    fields = {
        "rule_id": rule_id, "rule_doc": _rule_doc(rule_id), "doc_code": doc.doc_code, "doc_title": doc.title,
        "family": doc.family, "table_ref": table.table_ref, "table_caption": table.caption, "n_rows": str(n_rows),
        "n_fires": str(len(fs)), "rate": f"{len(fs) / n_rows:.0%}", "table_sample": _sample(table),
        "reference": _reference_text(refs, ctx), "coverage": cov_text,
        "examples": "\n".join(f"- {f.ubicacion}: {f.justificacion}" for f in fs[:5]),
    }
    prompt = load_prompt("rule_premise")
    for k, v in fields.items():
        prompt = prompt.replace("{" + k + "}", v)
    try:
        res = get_gateway().chat("VERIFY", [{"role": "user", "content": prompt}], schema=PremiseVerdict,
                                 max_tokens=600, timeout=120)
        return res.parsed
    except Exception as e:  # noqa: BLE001 — sin modelo, lo sospechoso queda en REVISAR
        log.warning("rule_guard %s %s: sin respuesta del modelo (%r)", doc.doc_code, rule_id, e)
        return None


def guard(findings: list[Finding], doc: ParsedDocument, ctx, use_llm: bool = True) -> list[Finding]:
    """Revisa las reglas que saltan en masa en una tabla. Modifica los hallazgos in situ y los devuelve."""
    tables = {t.table_ref: t for t in doc.tables}
    groups: dict[tuple[str, str], list[Finding]] = defaultdict(list)
    for f in findings:
        if f.source == "rule" and f.status == Status.DEFECTO and (m := TABLE_RE.search(f.ubicacion)):
            groups[(f.source_rule or "", m.group(1))].append(f)
    for (rule_id, tref), fs in groups.items():
        table = tables.get(tref)
        if table is None or not table.rows or len(fs) < MIN_FIRES or len(fs) / len(table.rows) <= RATE:
            continue
        refs = sorted({d for f in fs for d in f.related_docs if d and d != doc.doc_code})
        cov, cov_text = coverage(table, refs, ctx)
        if cov is not None and cov >= COV_APPLIES:
            note = f"regla en masa ({len(fs)}/{len(table.rows)} filas) pero la referencia cubre la tabla: {cov_text}"
            for f in fs:
                f.notes.append(note)
            continue
        verdict = _ask_model(rule_id, doc, table, fs, refs, cov_text, ctx) if use_llm else None
        if verdict is not None and verdict.aplica == "si":
            for f in fs:
                f.notes.append(f"regla en masa ({len(fs)}/{len(table.rows)} filas): premisa confirmada · "
                               f"{verdict.motivo[:200]}")
            continue
        why = (f"premisa {'rechazada' if verdict.aplica == 'no' else 'dudosa'} por el modelo: {verdict.motivo[:200]}"
               if verdict else "premisa sin verificar (sin modelo)")
        log.info("rule_guard %s · %s %s: %d/%d filas → REVISAR (%s)", doc.doc_code, rule_id, tref, len(fs),
                 len(table.rows), why[:120])
        for f in fs:
            f.status = Status.REVISAR
            f.confidence = min(f.confidence, DEMOTED_CONF)
            f.notes.append(f"regla en masa ({len(fs)}/{len(table.rows)} filas de {tref}) · {why} · {cov_text}")
    return findings
