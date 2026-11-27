"""Validador determinista alineado con shared/puntuar.py (ARQUITECTURA.md §5).

validate(findings, ctx) → misma lista con status/notes/match_keys/finding_id actualizados,
ordenada para escritura (específicas primero). Solo status=DEFECTO llega al CSV.
"""
from __future__ import annotations

import re

from shared.config import load_config
from shared.puntuar import claves
from shared.schemas import NO_CLAUSE, Finding, Status, Tipo, make_finding_id

CLAUSE_RE = re.compile(r"^IS\.I\.OR\.2\d{2}$")
TABLE_RE = re.compile(r"Tabla \d+")
FIGURE_RE = re.compile(r"Figura \d+")
CAPTION_RE = re.compile(r"\b((?:Tabla|Figura) \d+)\s*[.:]")  # pie «Tabla 4. Riesgos por nivel.» en el texto


def _captions(doc) -> set[str]:
    """Tablas y figuras cuyo pie aparece en el texto aunque la extracción no las reconociera como tabla
    (DI a veces deja una tabla pequeña como párrafos sueltos)."""
    return set(CAPTION_RE.findall(doc.markdown or ""))


def _discard(f: Finding, reason: str) -> None:
    f.status = Status.DESCARTADO
    f.notes.append(reason)


def _check_one(f: Finding, ctx) -> None:
    doc = ctx.doc(f.documento)
    if doc is None:
        return _discard(f, f"documento desconocido: {f.documento}")

    esp, gen = claves(f.ubicacion)
    f.match_keys = sorted(esp) + sorted(gen)
    f.finding_id = make_finding_id(f.documento, f.match_keys)
    if not esp and not gen:
        return _discard(f, f"ubicación sin claves puntuables: {f.ubicacion!r}")

    # anti-alucinación / claves espurias: IDs específicos deben existir en el doc o en los cruzados
    allowed = ctx.known_ids(f.documento).union(*(ctx.known_ids(d) for d in f.related_docs))
    unknown = esp - allowed
    if unknown:
        return _discard(f, f"IDs inexistentes o espurios en ubicación: {sorted(unknown)}")

    captions = _captions(doc) if (doc.tables or doc.figures) else set()
    if doc.tables:
        refs = {t.table_ref for t in doc.tables} | captions
        missing = set(TABLE_RE.findall(f.ubicacion)) - refs
        if missing:
            return _discard(f, f"tabla inexistente: {sorted(missing)}")
    if doc.figures:
        refs = {fg.figure_ref for fg in doc.figures} | captions
        missing = set(FIGURE_RE.findall(f.ubicacion)) - refs
        if missing:
            return _discard(f, f"figura inexistente: {sorted(missing)}")

    if f.clausula == NO_CLAUSE:
        if f.tipo != Tipo.TRAZABILIDAD:
            return _discard(f, "cláusula «—» solo para Trazabilidad incorrecta")
    elif not CLAUSE_RE.match(f.clausula):
        return _discard(f, f"cláusula con formato inválido: {f.clausula}")
    elif ctx.norm and f.clausula not in ctx.norm:
        return _discard(f, f"cláusula no existe en Part-IS: {f.clausula}")


def _promote(f: Finding, tau: float) -> None:
    """LLM/visión: defecto solo si conf ≥ τ y el verificador no lo refutó (y lo verificó)."""
    if f.status == Status.DESCARTADO or f.source == "rule":
        return
    if f.verifier_verdict == "refutado":
        _discard(f, "refutado por verificador")
    elif f.verifier_verdict == "confirmado" and f.confidence >= tau:
        f.status = Status.DEFECTO
    elif f.verifier_verdict is None and f.confidence >= tau:
        # postura precavida: verificador sin respuesta ⇒ se reporta (antes quedaba en REVISAR y se perdía)
        f.status = Status.DEFECTO
        f.notes.append("sin veredicto del verificador: reportado por precaución")
    else:
        f.status = Status.REVISAR


def _collides(a: Finding, b: Finding) -> bool:
    if a.documento != b.documento:
        return False
    ea, ga = claves(a.ubicacion)
    eb, gb = claves(b.ubicacion)
    if ea and eb:
        return bool(ea & eb)
    if not ea and not eb:
        # sin ID oficial, «Tabla 3 (§4), L. Ortega» y «Tabla 3 (§4), T. Garrido» comparten claves genéricas pero son
        # filas distintas: la etiqueta de fila (tras la coma) las separa
        la, lb = _row_label(a.ubicacion), _row_label(b.ubicacion)
        if ga == gb:
            return not la or not lb or la == lb
        # misma fila escrita con y sin «» («Tabla 1 (§3), «Protocolo»» la regla, «…, Protocolo» el LLM): las «»
        # añaden una clave genérica y ga ≠ gb, pero es el mismo defecto. No se fusionan claves contenidas una en
        # otra en general: medido en dev + lotes 1-2, pierde un acierto (son defectos distintos en la clave).
        return bool(la) and la == lb and _tables(ga) == _tables(gb) != set()
    return False


def _tables(keys: set[str]) -> set[str]:
    return {k for k in keys if k.startswith(("Tabla", "Figura"))}


def _row_label(u: str) -> str:
    head, _, label = u.partition(",")
    return re.sub(r"\s+", " ", label.split("↔")[0]).strip(" «»\"").casefold() if label else ""


def _rank(f: Finding) -> tuple:
    return (f.source == "rule", f.confidence)


def validate(findings: list[Finding], ctx) -> list[Finding]:
    th = load_config().thresholds
    for f in findings:
        _check_one(f, ctx)
        _promote(f, th.tau)

    # dedup entre defectos: gana rule, luego mayor confianza
    kept: list[Finding] = []
    for f in sorted((x for x in findings if x.status == Status.DEFECTO), key=_rank, reverse=True):
        dup = next((k for k in kept if _collides(k, f)), None)
        if dup:
            _discard(f, f"duplicado de {dup.finding_id}")
        else:
            kept.append(f)

    # tope de hallazgos LLM por documento
    per_doc: dict[str, int] = {}
    for f in kept:
        if f.source == "rule":
            continue
        per_doc[f.documento] = per_doc.get(f.documento, 0) + 1
        if per_doc[f.documento] > th.max_llm_findings_per_doc:
            f.status = Status.REVISAR
            f.notes.append("tope de hallazgos LLM por documento")

    return sort_for_writing(findings)


def sort_for_writing(findings: list[Finding]) -> list[Finding]:
    """Específicas antes que genéricas: una fila genérica no debe «robar» un defecto (puntuar.py es voraz)."""
    def key(f: Finding):
        esp, _ = claves(f.ubicacion)
        return (0 if esp else 1, f.documento, -f.confidence)
    return sorted(findings, key=key)
