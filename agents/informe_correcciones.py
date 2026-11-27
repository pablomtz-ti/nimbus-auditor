"""Informe de correcciones (PDF): las propuestas de corrección VALIDADAS (aceptadas, con el texto final, editado o no)
agrupadas por documento. Lo pide el frontend (POST /api/informe-correcciones → tools/web_bridge.py) para toda la auditoría
o para un documento. No modifica ningún documento: es lo que se entrega al responsable de cada uno para que saque una
versión corregida. Se genera con PyMuPDF (Story: HTML → PDF), sin dependencias nuevas.

    .venv/bin/python -m agents.informe_correcciones [DOC] > informe.pdf     # prueba desde la línea de órdenes
"""
from __future__ import annotations

import html
import io
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import pymupdf

from .propuesta import MODOS_LABEL, ROOT, _doc, load_traces

PROPUESTAS = ROOT / "out" / "propuestas"
MARK_LABEL = {"acuerdo": "Confirmado", "desacuerdo": "Falso positivo", "duda": "Requiere aclaración"}
ROLE_LABEL = {"calidad": "Auditor de calidad", "tecnico": "Auditor de análisis técnico", "admin": "Administrador general"}

# Sin fondos en bloques: MuPDF (Story) repinta vacíos los fondos de bloque al principio de la página siguiente; los
# bordes y los fondos de texto en línea (huecos) no tienen ese problema. La estructura se marca con bordes y tipografía.
CSS = """
body { font-family: sans-serif; font-size: 10pt; color: #1d2433; line-height: 1.45; }
h1 { font-size: 22pt; color: #00205b; margin: 0 0 2pt 0; }
.sub { font-size: 10.5pt; color: #556070; margin: 0 0 12pt 0; }
table { border-collapse: collapse; width: 100%; }
.ficha { margin: 0 0 12pt 0; padding: 5pt 0 4pt 0; border-top: 1.5px solid #00205b; border-bottom: 1px solid #c9d1dc; }
.ficha p { margin: 0 0 2.5pt 0; font-size: 9.5pt; }
.k { color: #556070; }
.aviso { border-left: 3px solid #00205b; padding: 1pt 0 1pt 9pt; margin: 0 0 6pt 0; font-size: 9pt; color: #2d3a4d; }
table.resumen { margin: 6pt 0 4pt 0; }
table.resumen th { text-align: left; font-size: 8.5pt; color: #556070; font-weight: bold; border-bottom: 1px solid #00205b; padding: 3pt 6pt 3pt 0; }
table.resumen td { font-size: 9.5pt; border-bottom: 1px solid #e2e7ee; padding: 3pt 6pt 3pt 0; }
h2 { font-size: 14pt; color: #00205b; margin: 22pt 0 0 0; }
.doc { font-size: 9.5pt; color: #556070; margin: 1pt 0 6pt 0; padding-bottom: 5pt; border-bottom: 1.5px solid #00205b; }
h3 { font-size: 11.5pt; color: #00205b; margin: 14pt 0 1pt 0; }
.donde { font-size: 9pt; color: #556070; margin: 0 0 6pt 0; }
.lbl { font-size: 9pt; color: #00205b; font-weight: bold; margin: 8pt 0 2pt 0; }
p { margin: 0 0 3pt 0; }
.actual { border-left: 3px solid #c9d1dc; padding-left: 9pt; color: #3d4757; }
.nuevo { border-left: 3px solid #3f6600; padding-left: 9pt; }
.evid { border-left: 3px solid #e2e7ee; padding-left: 9pt; font-size: 9pt; color: #556070; }
.hole { background-color: #fff3ec; color: #a33400; font-weight: bold; }
.norma { border-left: 3px solid #6399ae; padding-left: 9pt; font-size: 9pt; color: #3d4757; }
.ref { font-weight: bold; color: #00205b; }
ul.verif { margin: 0; padding-left: 14pt; font-size: 9.5pt; }
.nota { font-size: 9pt; color: #3d4757; margin-top: 6pt; }
.firma { font-size: 8.5pt; color: #3f6600; margin: 8pt 0 0 0; padding-top: 4pt; border-top: 1px solid #e2e7ee; }
.pend { font-size: 8.5pt; color: #a33400; margin: 8pt 0 0 0; padding-top: 4pt; border-top: 1px solid #e2e7ee; }
.fin { font-size: 8.5pt; color: #a33400; margin-top: 10pt; }
ol, ul { margin: 0; padding-left: 15pt; }
li { margin-bottom: 3pt; }
"""

_HOLE = re.compile(r"(\[[^\]]*\])")
# Identificador legible de una ubicación (H-01-14, MDR-SEC-022, VUL-2026-008…): el último que aparezca.
_LOC_ID = re.compile(r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+\b")


def _txt(s: str) -> str:
    """Texto escapado, con los huecos [… A DEFINIR] resaltados y los saltos de línea conservados."""
    parts = _HOLE.split(s or "")
    out = "".join(f'<span class="hole">{html.escape(p)}</span>' if _HOLE.fullmatch(p) else html.escape(p) for p in parts)
    return out.replace("\n", "<br/>")


def _steps(s: str) -> str:
    items = [re.sub(r"^\s*[-•]\s*", "", l).strip() for l in (s or "").split("\n")]
    items = [i for i in items if i]
    if len(items) <= 1:
        return f"<p>{_txt(s)}</p>"
    return "<ol>" + "".join(f"<li>{_txt(i)}</li>" for i in items) + "</ol>"


def _plural(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"


def _short_id(ubicacion: str) -> str:
    """«Tabla 3 (§4), H-01-14» → «H-01-14». Si no hay identificador, la ubicación tal cual."""
    found = _LOC_ID.findall(ubicacion or "")
    return found[-1] if found else (ubicacion or "")


def _who(code: str) -> str:
    return ROLE_LABEL.get(code, code)


def pdf_filename(traces: dict, doc: str | None, finding_id: str | None) -> str:
    """Nombre legible del PDF: Propuesta_AUD-2026-01_H-01-14.pdf · Informe_correcciones_AUD-2026-01_2026-11-27.pdf."""
    safe = lambda x: re.sub(r"[^A-Za-z0-9._-]+", "_", x).strip("_")  # noqa: E731
    if finding_id:
        f = next((x for x in traces.get("findings", []) if x.get("finding_id") == finding_id), {})
        return safe(f"Propuesta_{f.get('documento') or doc or 'punto'}_{_short_id(f.get('ubicacion', '')) or finding_id}") + ".pdf"
    return safe(f"Informe_correcciones_{doc or 'auditoria'}_{datetime.now():%Y-%m-%d}") + ".pdf"


def load_propuestas(run_id: str) -> dict[str, dict]:
    d = PROPUESTAS / run_id
    out: dict[str, dict] = {}
    if d.is_dir():
        for f in sorted(d.glob("*.json")):
            try:
                p = json.loads(f.read_text(encoding="utf-8"))
                out[p["finding_id"]] = p
            except (OSError, ValueError, KeyError):
                continue
    return out


def _item(n: int | None, f: dict, p: dict, review: dict | None) -> str:
    rv = p.get("revision") or {}
    final, donde = rv.get("texto") or p["propuesta"], rv.get("donde") if rv.get("donde") is not None else p.get("donde", "")
    modo = p["modo"]
    ubic = f.get("ubicacion", "")
    sid = _short_id(ubic)
    # Cabecera del punto: número + identificador; debajo, dónde está y qué es
    h = [f"<h3>{f'{n}. ' if n else ''}{html.escape(sid)}</h3>"]
    meta = [ubic if sid != ubic else "", f.get("tipo", ""), f.get("clausula", "") if f.get("clausula") not in ("", "—") else ""]
    if review and review.get("mark") in MARK_LABEL:
        meta.append(f"Dictamen: {MARK_LABEL[review['mark']]}")
    h.append(f'<p class="donde">{html.escape(" · ".join(m for m in meta if m))}</p>')

    if modo == "redaccion":
        h += ['<p class="lbl">Texto actual</p>', f'<p class="actual">{_txt(p.get("original") or p.get("cita", ""))}</p>',
              '<p class="lbl">Texto corregido</p>', f'<p class="nuevo">{_txt(final)}</p>']
    elif modo == "anadir":
        h += ['<p class="lbl">Texto a añadir</p>']
        if donde:
            h.append(f'<p class="donde"><b>Dónde:</b> {_txt(donde)}</p>')
        h.append(f'<p class="nuevo">{_txt(final)}</p>')
    else:
        h += [f'<p class="lbl">{html.escape(MODOS_LABEL[modo])}</p>', f'<div class="nuevo">{_steps(final)}</div>']
        if p.get("cita"):
            h += ['<p class="lbl">Evidencia afectada (no se modifica)</p>', f'<p class="evid">«{_txt(p["cita"])}»</p>']
    if p.get("explicacion") and not rv.get("editada"):
        h += ['<p class="lbl">Por qué</p>', f"<p>{_txt(p['explicacion'])}</p>"]
    if p.get("referencia") or p.get("fragmento_norma"):
        ref = f'<span class="ref">{html.escape(p.get("referencia", ""))}</span>' if p.get("referencia") else ""
        frag = f"«{html.escape(p['fragmento_norma'])}»" if p.get("fragmento_norma") else ""
        h += ['<p class="lbl">Base normativa</p>', f'<p class="norma">{ref}{"<br/>" if ref and frag else ""}{frag}</p>']
    if p.get("supuestos"):
        h += ['<p class="lbl">Puntos a verificar antes de aplicarla</p>',
              '<ul class="verif">' + "".join(f"<li>{_txt(x)}</li>" for x in p["supuestos"]) + "</ul>"]
    if review and review.get("note"):
        h.append(f'<p class="nota"><b>Nota del auditor:</b> {html.escape(review["note"])}</p>')
    who = _who(rv.get("rol", ""))
    when = "/".join(reversed(rv.get("fecha", "")[:10].split("-"))) or "—"
    if rv.get("estado") == "aceptada":
        h.append(f'<p class="firma">Validada{" con cambios" if rv.get("editada") else ""} por {html.escape(who or "—")} el {when}.</p>')
    elif rv.get("estado") == "descartada":
        h.append(f'<p class="pend">Descartada por {html.escape(who or "—")} el {when}.</p>')
    else:
        h.append('<p class="pend">Propuesta sin validar: una persona debe revisarla antes de aplicarla.</p>')
    return "\n".join(h)


def _doc_head(code: str) -> str:
    d = _doc(code) or {}
    sub = " · ".join(x for x in [html.escape(d.get("title") or ""), f"versión {html.escape(str(d['version']))}" if d.get("version") else ""] if x)
    return f"<h2>{html.escape(code)}</h2>" + f'<p class="doc">{sub or "&nbsp;"}</p>'


def _ficha(rows: list[tuple[str, str]]) -> str:
    """Datos de cabecera en líneas «Etiqueta · valor» (las tablas de MuPDF no respetan anchos de columna)."""
    return '<div class="ficha">' + "".join(f'<p><span class="k">{k}:</span> {v}</p>' for k, v in rows) + "</div>"


_AVISO = ('<p class="aviso">Correcciones propuestas por el sistema y <b>validadas por la revisión humana</b>. No modifican '
          "los documentos originales: el responsable de cada documento las aplica en una nueva versión. En registros, "
          "informes, evaluaciones y respuestas de proveedores se indica la acción correctiva, porque esa evidencia no se "
          'reescribe. Los huecos <span class="hole">[… A DEFINIR]</span> deben completarse antes de aplicar la corrección.</p>')


def build_html(traces: dict, propuestas: dict[str, dict], reviews: dict[str, dict], doc: str | None, who: str) -> tuple[str, int]:
    findings = [f for f in traces.get("findings", []) if f.get("finding_id")]
    if doc:
        findings = [f for f in findings if f["documento"] == doc]
    accepted = [(f, propuestas[f["finding_id"]]) for f in findings
                if propuestas.get(f["finding_id"], {}).get("revision", {}).get("estado") == "aceptada"]
    pending: dict[str, int] = {}
    for f in findings:
        p = propuestas.get(f["finding_id"])
        if p and p.get("revision", {}).get("estado") not in ("aceptada", "descartada"):
            pending[f["documento"]] = pending.get(f["documento"], 0) + 1
    by_doc: dict[str, list[tuple[dict, dict]]] = {}
    for f, p in accepted:
        by_doc.setdefault(f["documento"], []).append((f, p))

    now = datetime.now().strftime("%d/%m/%Y %H:%M")
    ficha = [("Alcance", html.escape(doc) if doc else _plural(len(by_doc), "documento", "documentos")),
             ("Correcciones validadas", str(len(accepted))),
             ("Generado", now + (f" · {html.escape(_who(who))}" if who else "")),
             ("Ejecución de la auditoría", html.escape(str(traces.get("run_id", "—"))))]
    h = ["<h1>Informe de correcciones</h1>",
         f'<p class="sub">{"Documento " + html.escape(doc) if doc else "Toda la auditoría"}</p>',
         _ficha(ficha), _AVISO]
    if not doc and len(by_doc) > 1:
        h.append('<table class="resumen"><tr><th>Documento</th><th>Correcciones</th><th>Sin validar</th></tr>'
                 + "".join(f"<tr><td>{html.escape(c)}</td><td>{len(v)}</td><td>{pending.get(c, 0)}</td></tr>" for c, v in sorted(by_doc.items()))
                 + "</table>")
    for code in sorted(by_doc):
        h.append(_doc_head(code))
        for n, (f, p) in enumerate(by_doc[code], 1):
            h.append(_item(n, f, p, reviews.get(f["finding_id"])))
        if pending.get(code):
            k = pending[code]
            h.append(f'<p class="fin">{_plural(k, "propuesta", "propuestas")} de este documento sin validar: '
                     f'{"no se incluye" if k == 1 else "no se incluyen"} en el informe.</p>')
    return "\n".join(h), len(accepted)


def build_html_one(traces: dict, propuestas: dict[str, dict], reviews: dict[str, dict], finding_id: str, who: str) -> str | None:
    """Una sola propuesta (botón «Descargar propuesta»), en cualquier estado: si no está validada, el PDF lo dice."""
    f = next((x for x in traces.get("findings", []) if x.get("finding_id") == finding_id), None)
    p = propuestas.get(finding_id)
    if not f or not p:
        return None
    now = datetime.now().strftime("%d/%m/%Y %H:%M")
    ficha = [("Documento", html.escape(f["documento"])),
             ("Punto", html.escape(f.get("ubicacion", ""))),
             ("Generado", now + (f" · {html.escape(_who(who))}" if who else "")),
             ("Ejecución de la auditoría", html.escape(str(traces.get("run_id", "—"))))]
    return "\n".join([
        "<h1>Propuesta de corrección</h1>",
        f'<p class="sub">{html.escape(f["documento"])} · {html.escape(_short_id(f.get("ubicacion", "")))}</p>',
        _ficha(ficha),
        '<p class="aviso">No modifica el documento original: el responsable del documento aplica la corrección en una '
        'nueva versión. Los huecos <span class="hole">[… A DEFINIR]</span> deben completarse antes de aplicarla.</p>',
        _doc_head(f["documento"]),
        _item(None, f, p, reviews.get(finding_id)),
    ])


def build_pdf(traces: dict, propuestas: dict[str, dict], reviews: dict[str, dict] | None = None, doc: str | None = None, who: str = "",
              finding_id: str | None = None) -> bytes | None:
    """PDF del informe (todas las aceptadas, o las de un documento), o de una sola propuesta si se da `finding_id`.
    None si no hay nada que incluir."""
    if finding_id:
        body = build_html_one(traces, propuestas, reviews or {}, finding_id, who)
        if body is None:
            return None
        doc = doc or next((x["documento"] for x in traces.get("findings", []) if x.get("finding_id") == finding_id), None)
    else:
        body, n = build_html(traces, propuestas, reviews or {}, doc, who)
        if n == 0:
            return None
    story = pymupdf.Story(html=body, user_css=CSS)
    buf = io.BytesIO()
    writer = pymupdf.DocumentWriter(buf)
    page = pymupdf.paper_rect("a4")
    where = page + (54, 62, -54, -54)
    more = 1
    while more:
        dev = writer.begin_page(page)
        more, _ = story.place(where)
        story.draw(dev)
        writer.end_page()
    writer.close()
    # Cabecera y número de página en cada hoja
    pdf = pymupdf.open(stream=buf.getvalue(), filetype="pdf")
    label = f"NIMBUS · {'Propuesta de corrección' if finding_id else 'Informe de correcciones'}{' · ' + doc if doc else ''}"
    grey, navy = (0.42, 0.47, 0.54), (0.0, 0.125, 0.357)
    for i, pg in enumerate(pdf, 1):
        if i > 1:  # la primera página ya lleva el título grande
            pg.insert_text((54, 38), label, fontsize=7.5, color=grey)
            pg.draw_line((54, 44), (page.width - 54, 44), color=(0.85, 0.88, 0.92), width=0.6)
        pg.draw_line((54, page.height - 40), (page.width - 54, page.height - 40), color=(0.85, 0.88, 0.92), width=0.6)
        pg.insert_text((54, page.height - 28), "NIMBUS · documento de trabajo, no sustituye a la versión corregida", fontsize=7, color=grey)
        pg.insert_text((page.width - 54 - 52, page.height - 28), f"Página {i} de {pdf.page_count}", fontsize=7.5, color=navy)
    pdf.set_metadata({"title": "Propuesta de corrección" if finding_id else "Informe de correcciones", "author": "NIMBUS", "subject": f"Auditoría {traces.get('run_id', '')}"})
    return pdf.tobytes(garbage=3, deflate=True)


if __name__ == "__main__":
    t = load_traces()
    pdf = build_pdf(t, load_propuestas(t["run_id"]), doc=sys.argv[1] if len(sys.argv) > 1 else None)
    if pdf is None:
        sys.exit("No hay correcciones aceptadas.")
    sys.stdout.buffer.write(pdf)
