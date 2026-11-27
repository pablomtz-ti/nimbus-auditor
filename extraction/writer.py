"""Salida en disco de la extracción.

<out>/docs/<doc_code>.json   DocumentRecord completo (metadatos + elementos)
<out>/docs/<doc_code>.md     markdown legible: front matter YAML + contenido DI + figuras descritas
<out>/index.json             resumen por documento (para el frontend / revisión rápida)
<out>/inventario.csv         lo mismo en CSV
<out>/personas.json          directorio de personas del corpus (lo escribe extract_corpus)
<out>/figuras/<doc_code>/    recortes PNG de las figuras (rutas relativas: el resultado es portable)
"""
from __future__ import annotations

import csv
import json
import re
import shutil
from pathlib import Path

import yaml

from .models import DocumentRecord

PAGEBREAK = "<!-- PageBreak -->"
DI_COMMENT = re.compile(r"<!--\s*Page(?:Header|Footer|Number)=.*?-->\n?")


def _front_matter(rec: DocumentRecord) -> str:
    meta = {
        "doc_code": rec.doc_code,
        "title": rec.title,
        "subtitle": rec.subtitle,
        "version": rec.version,
        "tipo_documento": rec.tipo_documento,
        "family": rec.family,
        "rango_jerarquia": rec.rango_jerarquia,
        "es_referencia": rec.es_referencia,
        "vigente": rec.vigencia.vigente,
        "estado_lista_doc": rec.vigencia.estado,
        "subsistema": rec.subsistema,
        "marco_normativo": rec.marco_normativo,
        "clausulas_declaradas": rec.clausulas_declaradas,
        "doc_date": rec.doc_date.isoformat() if rec.doc_date else None,
        "cutoff_date": rec.cutoff_date.isoformat() if rec.cutoff_date else None,
        "n_pages": rec.n_pages,
        "is_scanned": rec.is_scanned,
        "file_name": rec.file_name,
        "sha256": rec.sha256,
        "url_visor": rec.url_visor,
        "engine": rec.extraction.engine if rec.extraction else None,
        "n_requisitos": len(rec.requirements),
        "tablas": [t.table_ref for t in rec.tables if t.kind == "contenido"],
        "figuras": [f.figure_ref for f in rec.figures],
        "docs_referenciados": rec.docs_referenciados,
        "texto_capa_pdf": rec.extraction.text_layer if rec.extraction else {},
        "lectores_escaneado": rec.extraction.scan_readers if rec.extraction else {},
        "consenso": rec.extraction.consensus if rec.extraction else {},
        "celdas_dudosas": sum(1 for c in rec.cell_reviews if c.status == "dudoso"),
        "coherencia": [f"{c.tipo}: {c.detalle}" + (" (posible OCR)" if c.posible_ocr else "") for c in rec.coherencia],
        "personas": rec.personas,
    }
    return "---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False) + "---\n"


def _body(rec: DocumentRecord) -> str:
    md = DI_COMMENT.sub("", rec.markdown)
    pages = md.split(PAGEBREAK)
    md = "".join(f"\n\n<!-- página {i} -->\n\n{p.strip()}" for i, p in enumerate(pages, start=1))
    return md.strip() + "\n"


def _figures_md(rec: DocumentRecord) -> str:
    if not rec.figures:
        return ""
    out = ["\n\n---\n\n## Figuras (descripción estructurada)\n"]
    for f in rec.figures:
        out.append(f"\n### {f.ubicacion}\n\n*{f.caption}*  · página {f.page}\n")
        if f.png_path:
            out.append(f"\n![{f.figure_ref}]({Path(f.png_path).as_posix()})\n")
        g = f.graph
        if g is None:
            if f.ocr_labels:
                out.append("\nEtiquetas OCR: " + " · ".join(f.ocr_labels) + "\n")
            continue
        out.append(f"\n{g.descripcion}\n")
        if g.aristas:
            out.append("\n| Origen | Destino | Etiqueta | Protocolo | Cifrado | Vía |\n|---|---|---|---|---|---|\n")
            names = {n.id: n.etiqueta for n in g.nodos}
            for a in g.aristas:
                out.append(f"| {names.get(a.origen, a.origen)} | {names.get(a.destino, a.destino)} | {a.etiqueta} | "
                           f"{a.protocolo or ''} | {a.cifrado or ''} | {' → '.join(a.via)} |\n")
        if g.pasos:
            out.append("\nPasos: " + " → ".join(g.pasos) + "\n")
    return "".join(out)


def _coherence_md(rec: DocumentRecord) -> str:
    if not rec.coherencia:
        return ""
    out = ["\n\n---\n\n## Coherencia interna (avisos)\n\n",
           "> Pueden ser defectos del documento o errores de lectura (columna «OCR»). No se ha corregido nada.\n\n",
           "| Tipo | Ubicación | Detalle | OCR |\n|---|---|---|---|\n"]
    for c in rec.coherencia:
        out.append(f"| {c.tipo} | {c.ubicacion} | {c.detalle.replace('|', '/')} | {'posible' if c.posible_ocr else ''} |\n")
    return "".join(out)


def _reviews_md(rec: DocumentRecord) -> str:
    """Celdas sin unanimidad entre lectores (escaneados), las dudosas primero: para revisión manual."""
    if not rec.cell_reviews:
        return ""
    order = {"dudoso": 0, "fila_faltante": 1, "mayoria": 2, "menor": 3, "sin_contraste": 4, "fila_solo_di": 5}
    readers = sorted({k for c in rec.cell_reviews for k in c.lecturas})
    esc = lambda s: "∅" if s is None else (s.replace("|", "\\|") or "«vacía»")  # noqa: E731
    out = ["\n\n---\n\n## Revisión de celdas (consenso de lectores)\n\n",
           "> Las tablas de arriba son el markdown de DI. El JSON contiene las celdas ya votadas.\n\n",
           "| Estado | Tabla | Pág. | Fila | Columna | " + " | ".join(readers) + " | Valor final | Elegido | Motivo |\n",
           "|---|---|---|---|---|" + "---|" * len(readers) + "---|---|---|\n"]
    for c in sorted(rec.cell_reviews, key=lambda c: (order.get(c.status, 9), c.table_ref, c.row or -1)):
        fila = c.row_id or ("cabecera" if c.row is None and c.column != "(fila)" else (c.row if c.row is not None else ""))
        out.append(f"| {c.status} | {c.table_ref} | {c.page} | {fila} | {esc(c.column)} | "
                   + " | ".join(esc(c.lecturas.get(r)) for r in readers)
                   + f" | **{esc(c.valor)}** | {c.elegido} | {c.motivo} |\n")
    return "".join(out)


def _portable(rec: DocumentRecord, out_dir: Path) -> DocumentRecord:
    """Copia para disco sin rutas de la máquina: `file_path` relativo al repo y los PNG de las figuras
    copiados a <out>/figuras/<doc_code>/ (`png_path` relativo a <out>)."""
    from shared.config import ROOT

    out = rec.model_copy(deep=True)
    fp = Path(rec.file_path)
    try:
        out.file_path = fp.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        out.file_path = fp.name
    for f in out.figures:
        src = Path(f.png_path) if f.png_path else None
        if src and src.exists():
            dest = out_dir / "figuras" / rec.doc_code / src.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dest)
            f.png_path = dest.relative_to(out_dir).as_posix()
        elif f.png_path:
            f.png_path = Path(f.png_path).name
    return out


def write_record(rec: DocumentRecord, out_dir: str | Path) -> tuple[Path, Path]:
    out_dir = Path(out_dir)
    docs = out_dir / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    jpath, mpath = docs / f"{rec.doc_code}.json", docs / f"{rec.doc_code}.md"
    port = _portable(rec, out_dir)
    jpath.write_text(port.model_dump_json(indent=2), encoding="utf-8")
    md_rec = port.model_copy(deep=True)
    for f in md_rec.figures:  # el .md vive en docs/: las figuras están en ../figuras/
        if f.png_path.startswith("figuras/"):
            f.png_path = "../" + f.png_path
    mpath.write_text(_front_matter(md_rec) + "\n" + _body(md_rec) + _figures_md(md_rec) + _coherence_md(md_rec)
                     + _reviews_md(md_rec), encoding="utf-8")
    return jpath, mpath


INDEX_FIELDS = ["doc_code", "version", "family", "tipo_documento", "rango_jerarquia", "es_referencia", "vigente",
                "estado_lista_doc", "subsistema", "clausulas_declaradas", "doc_date", "cutoff_date", "n_pages",
                "is_scanned", "n_secciones", "n_requisitos", "n_tablas", "n_filas", "n_figuras", "row_checks",
                "texto_corregido_pdf", "lectores", "celdas_mayoria", "celdas_dudosas", "n_coherencia", "coherencia",
                "n_personas", "warnings", "file_name"]


def write_index(records: list[DocumentRecord], out_dir: str | Path) -> Path:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for r in sorted(records, key=lambda x: (x.family, x.doc_code)):
        content = [t for t in r.tables if t.kind == "contenido"]
        rows.append({
            "doc_code": r.doc_code, "version": r.version, "family": r.family, "tipo_documento": r.tipo_documento,
            "rango_jerarquia": r.rango_jerarquia, "es_referencia": r.es_referencia, "vigente": r.vigencia.vigente,
            "estado_lista_doc": r.vigencia.estado, "subsistema": r.subsistema,
            "clausulas_declaradas": " ".join(r.clausulas_declaradas),
            "doc_date": r.doc_date.isoformat() if r.doc_date else "",
            "cutoff_date": r.cutoff_date.isoformat() if r.cutoff_date else "", "n_pages": r.n_pages,
            "is_scanned": r.is_scanned, "n_secciones": len(r.sections), "n_requisitos": len(r.requirements),
            "n_tablas": len(content), "n_filas": sum(len(t.rows) for t in content), "n_figuras": len(r.figures),
            "row_checks": "; ".join(f"{t.table_ref}: {t.row_check}" for t in content if t.row_check),
            "texto_corregido_pdf": (r.extraction.text_layer.get("cambiados", 0) if r.extraction else 0),
            "lectores": " ".join(r.extraction.scan_readers) if r.extraction else "",
            "celdas_mayoria": (r.extraction.consensus.get("mayoria", 0) if r.extraction else 0),
            "celdas_dudosas": sum(1 for c in r.cell_reviews if c.status == "dudoso"),
            "n_coherencia": len(r.coherencia),
            "coherencia": " | ".join(f"{c.tipo}: {c.detalle}" for c in r.coherencia),
            "n_personas": len(r.personas),
            "warnings": " | ".join(r.warnings), "file_name": r.file_name,
        })
    (out / "index.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    with open(out / "inventario.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=INDEX_FIELDS)
        w.writeheader()
        w.writerows(rows)
    return out / "index.json"
