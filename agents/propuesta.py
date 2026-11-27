"""Propuesta de corrección de un hallazgo (bajo demanda desde el frontend; NO forma parte de la auditoría).

Dado un hallazgo de out/audit_traces.json, propone cómo corregirlo para que cumpla la norma. El MODO lo decide este
módulo (no el modelo), según la familia del documento y el tipo de hallazgo:

  redaccion  documentos de diseño o norma interna (núcleo, especificaciones, políticas, procedimientos, interfaces):
             nueva redacción del punto citado, con el cambio mínimo.
  anadir     «Cobertura faltante» en esos documentos: texto que falta y dónde iría.
  accion     registros, verificación, evaluaciones de riesgo, auditorías y proveedores: NO se reescribe la evidencia
             (sería falsearla) ni la respuesta de un tercero; se propone la acción correctiva.
  comprobar  «No verificable»: qué hay que comprobar o aportar.

Salvaguardas: el texto original es SIEMPRE la cita literal del hallazgo (no lo escribe el modelo); se avisa de cifras
de la propuesta que no salen de la cita, el contexto, la justificación, la norma o el estándar, y de un fragmento de
norma que no aparece literal. No toca respuestas.csv ni audit_traces.json.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from .doc_auditor import _canon, load_prompt

ROOT = Path(__file__).resolve().parent.parent
TRACES = ROOT / "out" / "audit_traces.json"
DOCS = ROOT / "out" / "extraction" / "docs"
CLAUSES = ROOT / "data" / "easa_clauses.json"
POOL = "REASONING"

Modo = Literal["redaccion", "anadir", "accion", "comprobar"]
MODOS_LABEL: dict[str, str] = {"redaccion": "Nueva redacción", "anadir": "Texto a añadir", "accion": "Acción correctiva", "comprobar": "Qué comprobar"}

# Documentos que se pueden reescribir (diseño o norma interna). El resto son evidencias (registros, informes,
# evaluaciones, actas) o respuestas de terceros (proveedores): se corrige con una acción, no cambiando el texto.
REWRITE_FAMILIES = {"00_nucleo", "01_especificaciones", "02_politicas_y_estandares", "03_procedimientos", "07_interfaces"}

INSTRUCCIONES: dict[str, str] = {
    "redaccion": (
        "Propón la NUEVA REDACCIÓN del punto citado para que cumpla. \"sustituye\" es el texto actual que se "
        "reemplaza y \"propuesta\" el texto corregido, con la misma forma (si es una fila de tabla, la fila "
        "corregida entera). \"donde\" vacío."
    ),
    "anadir": (
        "Falta contenido: no hay frase que corregir. \"propuesta\" es el TEXTO QUE HAY QUE AÑADIR (un requisito, un "
        "párrafo o una fila de tabla, con el estilo del documento). \"donde\": en qué apartado o tabla iría."
    ),
    "accion": (
        "El documento es una EVIDENCIA (registro, informe, evaluación, acta) o la respuesta de un tercero: NO lo "
        "reescribas para que «cumpla», porque eso falsearía la evidencia. \"propuesta\" es la ACCIÓN CORRECTIVA que "
        "debe hacerse en la realidad (qué hacer, quién debe hacerlo si se deduce del contexto, y qué evidencia debe "
        "quedar registrada después), en 1–4 frases o viñetas que empiecen por «- ». \"donde\" vacío."
    ),
    "comprobar": (
        "El hallazgo no se puede verificar con lo que hay. NO propongas un texto nuevo. \"propuesta\" es QUÉ HAY QUE "
        "COMPROBAR O APORTAR (la evidencia concreta que falta y dónde debe constar), en 1–3 frases o viñetas que "
        "empiecen por «- ». \"donde\" vacío."
    ),
}


class PropuestaLLM(BaseModel):
    sustituye: str = ""
    propuesta: str
    donde: str = ""
    fragmento_norma: str = ""
    referencia: str = ""
    explicacion: str = ""
    supuestos: list[str] = Field(default_factory=list)


def modo_de(family: str | None, tipo: str) -> Modo:
    if tipo == "No verificable":
        return "comprobar"
    if family not in REWRITE_FAMILIES:
        return "accion"
    if tipo == "Cobertura faltante":
        return "anadir"
    return "redaccion"


# ------------------------------------------------------------------ datos de entrada
def load_traces() -> dict:
    return json.loads(TRACES.read_text(encoding="utf-8"))


def find_finding(traces: dict, finding_id: str) -> dict | None:
    return next((f for f in traces.get("findings", []) if f.get("finding_id") == finding_id), None)


@lru_cache(maxsize=256)
def _doc(code: str) -> dict | None:
    p = DOCS / f"{code}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


@lru_cache(maxsize=1)
def _clauses() -> list[dict]:
    return json.loads(CLAUSES.read_text(encoding="utf-8"))


def norm_text(clause: str, max_amc: int = 3, amc_chars: int = 900) -> str:
    """Texto IR de la cláusula y, como orientación, sus primeros AMC/GM recortados."""
    if not clause or clause == "—":
        return "(el hallazgo no cita una cláusula Part-IS: la referencia es el estándar interno o el propio documento)"
    rows = [c for c in _clauses() if c.get("clause_id") == clause]
    ir = [c["text"] for c in rows if c.get("rule_type") == "IR"]
    amc = [f"{c['point_id']} ({c['rule_type']}): {c['text'][:amc_chars]}" for c in rows if c.get("rule_type") != "IR"][:max_amc]
    return "\n\n".join(ir + amc) or f"(texto de {clause} no disponible)"


def std_text(f: dict) -> str:
    """El STD-SEC-001 citado (v2.0 o v3.0) cuando el hallazgo se apoya en él; si no, nada."""
    j = f"{f.get('justificacion', '')} {f.get('source_rule') or ''}"
    if "STD" not in j and "std" not in j:
        return "(no aplica)"
    code = "STD-SEC-001-V2" if re.search(r"STD-SEC-001\s*v?2(\.0)?\b", j) else "STD-SEC-001"
    d = _doc(code)
    return d["markdown"][:16000] if d else "(estándar no disponible)"


_ID = re.compile(r"\b[A-Z][A-Z0-9]*(?:-\s?[A-Z0-9]+)+\b")  # IAM-SEC-059, H-01-14, MSG-07 (también «IAM-SEC- 059»)
_TAG = re.compile(r"<[^>]+>")


def _cells(line: str) -> str:
    return _TAG.sub("", line).strip()


def _row_text(lines: list[str], start: int, end: int) -> str:
    """Una fila HTML (<tr>…</tr>, una celda por línea) como «celda | celda | …»."""
    cells = [c for c in (_cells(l) for l in lines[start:end + 1] if "<td" in l or "<th" in l)]
    return " | ".join(cells)


def _table_context(lines: list[str], hit: int) -> str:
    """Título de la tabla, cabecera de columnas y la fila de la cita (las tablas vienen en HTML, una celda por línea)."""
    r0 = next((i for i in range(hit, -1, -1) if "<tr" in lines[i]), hit)
    r1 = next((i for i in range(hit, len(lines)) if "</tr>" in lines[i]), hit)
    t0 = next((i for i in range(hit, -1, -1) if "<table" in lines[i]), None)
    out: list[str] = []
    if t0 is not None:
        caption = [l.strip() for l in lines[max(0, t0 - 4):t0] if l.strip() and "<" not in l]
        out += caption[-2:]
        h0 = next((i for i in range(t0, r0 + 1) if "<tr" in lines[i]), None)
        if h0 is not None and h0 != r0:
            h1 = next((i for i in range(h0, len(lines)) if "</tr>" in lines[i]), h0)
            out.append("Columnas: " + _row_text(lines, h0, h1))
    out.append("Fila: " + _row_text(lines, r0, r1))
    return "\n".join(out)


def context_for(doc: dict | None, quote: str, radius: int = 6, max_chars: int = 3500) -> str:
    """Texto del documento alrededor de la cita. Cada línea se puntúa por trozos de la cita (celdas, fragmentos con
    «…»), identificadores (H-01-14, IAM-SEC-059) y el comienzo de la frase (la prosa viene partida en líneas). Si la
    mejor línea es una celda de tabla, se devuelve el título, la cabecera y la fila; si no, las líneas de alrededor."""
    if not doc or not doc.get("markdown"):
        return "(texto del documento no disponible)"
    lines = doc["markdown"].splitlines()
    canon = [_canon(l) for l in lines]
    cq = _canon(quote)
    parts = [p.strip(' ".') for p in re.split(r"\.\.\.|…|\|", cq) if len(p.strip(' ".')) >= 8]
    ids = list(dict.fromkeys(_canon(x) for x in _ID.findall(quote)))
    prefix = cq[:30] if len(cq) >= 12 else ""
    scores = [3 * sum(p in c for p in parts) + 2 * sum(i in c for i in ids) + (1 if prefix and prefix in c else 0) for c in canon]
    best = max(range(len(lines)), key=lambda i: scores[i], default=None)
    if best is None or scores[best] == 0:
        return "(no se localizó la cita en el texto extraído; usa solo la cita)"
    if "<td" in lines[best] or "<th" in lines[best]:
        return _table_context(lines, best)[:max_chars]
    lo, hi = max(0, best - radius), min(len(lines), best + radius + 1)
    return "\n".join(lines[lo:hi])[:max_chars]


# ------------------------------------------------------------------ salvaguardas
_NUM = re.compile(r"\d+(?:[.,]\d+)?")
_HOLE = re.compile(r"\[[^\]]*\]")


def _ungrounded_numbers(text: str, grounding: str) -> list[str]:
    """Cifras de la propuesta (fuera de los huecos [A DEFINIR]) que no aparecen en ninguna fuente."""
    g = set(_NUM.findall(grounding))
    return sorted({n for n in _NUM.findall(_HOLE.sub(" ", text)) if n not in g})


def _literal(fragment: str, grounding: str) -> bool:
    """¿El fragmento está en las fuentes? Las tablas vienen en HTML (una celda por línea): una fila citada
    «a | b | c» vale si cada celda aparece; los trozos separados por «…» se comprueban por separado."""
    g = _canon(_TAG.sub(" ", grounding))
    parts = [p.strip(' ".') for p in re.split(r"\.\.\.|…|\|", _canon(fragment)) if len(p.strip(' ".')) >= 3]
    return bool(parts) and all(p in g for p in parts)


def check(p: PropuestaLLM, modo: Modo, quote: str, grounding: str) -> list[str]:
    avisos: list[str] = []
    if modo == "redaccion" and _canon(p.propuesta) == _canon(quote):
        avisos.append("La propuesta es igual al texto original.")
    if nums := _ungrounded_numbers(p.propuesta, grounding):
        avisos.append("Cifras que no salen de la norma, el estándar ni el documento: " + ", ".join(nums) + ". Compruébalas.")
    if p.fragmento_norma and not _literal(p.fragmento_norma, grounding):
        avisos.append("El fragmento de la norma no aparece literal en las fuentes: compruébalo antes de citarlo.")
    return avisos  # los huecos [… A DEFINIR] no son un aviso: la interfaz ya los resalta en el texto


# ------------------------------------------------------------------ generación
def build_prompt(f: dict, family: str | None, modo: Modo) -> tuple[str, str]:
    doc = _doc(f["documento"])
    quote = (f.get("evidence_quote") or "").strip()
    ctx, norm, std = context_for(doc, quote), norm_text(f.get("clausula", "")), std_text(f)
    values = {
        "modo": modo, "instrucciones_modo": INSTRUCCIONES[modo],
        "doc_code": f["documento"], "doc_title": (doc or {}).get("title") or "—", "family": family or "—",
        "tipo": f.get("tipo", ""), "clausula": f.get("clausula", ""), "ubicacion": f.get("ubicacion", ""),
        "justificacion": f.get("justificacion", ""), "cita": quote or "(sin cita)",
        "contexto": ctx, "norm_text": norm, "std_text": std,
    }
    prompt = load_prompt("propuesta")
    for k, v in values.items():
        prompt = prompt.replace("{" + k + "}", v)
    # Fuentes contra las que se comprueban cifras y citas: además de lo que ve el modelo, el documento completo.
    grounding = "\n".join([quote, ctx, f.get("justificacion", ""), f.get("ubicacion", ""), norm, std, (doc or {}).get("markdown", "")])
    return prompt, grounding


def generate(finding_id: str, traces: dict | None = None, use_cache: bool = True) -> dict:
    """Genera la propuesta de un hallazgo. Devuelve un dict serializable (lo que guarda y sirve el backend web, lib/server/propuestas.ts)."""
    from shared.llm_gateway import get_gateway

    traces = traces or load_traces()
    f = find_finding(traces, finding_id)
    if f is None:
        raise KeyError(f"Hallazgo {finding_id} no encontrado en la ejecución {traces.get('run_id')}")
    family = next((d.get("family") for d in traces.get("docs", []) if d.get("doc_code") == f["documento"]), None)
    modo = modo_de(family, f.get("tipo", ""))
    prompt, grounding = build_prompt(f, family, modo)
    res = get_gateway().chat(POOL, [{"role": "user", "content": prompt}], schema=PropuestaLLM,
                             max_tokens=3000, timeout=150, temperature=0.0, use_cache=use_cache)
    p: PropuestaLLM = res.parsed
    quote = (f.get("evidence_quote") or "").strip()
    # Texto que se sustituye: el que indica el modelo SOLO si está literal en la cita o en el documento (p. ej. la
    # fila completa de la tabla); si no, la cita. Así la comparación nunca muestra como borrado algo que no se toca.
    original = ""
    if modo == "redaccion":
        cand = p.sustituye.strip()
        original = cand if cand and _literal(cand, grounding) else quote
    return {
        "finding_id": finding_id, "run_id": traces.get("run_id"), "documento": f["documento"],
        "modo": modo, "original": original,
        "cita": quote, "propuesta": p.propuesta.strip(), "donde": p.donde.strip(),
        "fragmento_norma": p.fragmento_norma.strip(), "referencia": p.referencia.strip(),
        "explicacion": p.explicacion.strip(), "supuestos": [s.strip() for s in p.supuestos if s.strip()],
        "avisos": check(p, modo, quote, grounding),
        "modelo": res.model, "generada": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
