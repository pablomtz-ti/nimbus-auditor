"""Genera los 5 PDF sintéticos de prueba + su verdad de referencia.

    python tools/synth_test/build.py --out out/synth

Salida:
    pdfs/*.pdf                    los documentos (SUP-SEC-RAP rasterizado como escaneado)
    gt/<code>.md                  markdown de salida esperado (lo que debería producir extraction/)
    gt/<code>.json                estructura esperada: secciones, requisitos y tablas celda a celda
    clave_test.csv                defectos (mismo formato que data/kit/clave_desarrollo.csv)
    requisitos_test.csv           requisitos → cláusula correcta + cumple / no cumple
"""
from __future__ import annotations

import argparse
import csv
import html
import importlib
import io
import json
import random
import sys
from pathlib import Path

import pymupdf
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402

CSS = """
body { font-family: sans-serif; font-size: 9.5pt; line-height: 1.35; }
h1 { font-size: 13pt; margin: 14pt 0 6pt 0; }
h2 { font-size: 11pt; margin: 10pt 0 4pt 0; }
.title { font-size: 15pt; font-weight: bold; margin: 8pt 0 10pt 0; }
p { margin: 0 0 6pt 0; text-align: justify; }
table { border-collapse: collapse; width: 100%; margin: 2pt 0 10pt 0; }
td, th { border: 0.6pt solid #444; padding: 2pt 3pt; font-size: 8pt; vertical-align: top; }
th { background-color: #e6e6e6; font-weight: bold; }
.cap { font-size: 8.5pt; font-style: italic; margin: 6pt 0 2pt 0; }
"""


def _req_text(rid, body, tipo, cl, verif):
    tail = f"Tipo: {tipo} · {cl}" + (f" · Verif.: {verif}." if verif else ".")
    return f"{rid} - {body} {tail}"


LONG = 12        # tablas con más filas: página nueva y trozos con la cabecera repetida (como el corpus real)
FIRST_CHUNK = 10
NEXT_CHUNK = 22


def segments(blocks, repeat_header: bool = True) -> list[list]:
    """Parte los bloques en segmentos que empiezan en página nueva. Una tabla larga va a página propia (con su
    título de sección) y se trocea repitiendo la cabecera en cada página."""
    if not repeat_header:
        return [blocks]
    segs, cur = [], []
    for i, b in enumerate(blocks):
        if b[0] == "table" and b[1] and len(b[4]) > LONG:
            head = []
            while cur and cur[-1][0] in ("h1", "h2", "p"):  # el título de su sección viaja con la tabla
                head.insert(0, cur.pop())
            if cur:
                segs.append(cur)
            _, ref, cap, cols, rows = b
            chunks = [rows[:FIRST_CHUNK]] + [rows[j:j + NEXT_CHUNK] for j in range(FIRST_CHUNK, len(rows), NEXT_CHUNK)]
            segs.append(head + [("table", ref, cap, cols, chunks[0])])
            segs += [[("table", None, "cont", cols, c)] for c in chunks[1:]]
            cur = []
        else:
            cur.append(b)
    if cur:
        segs.append(cur)
    return segs


def to_html(blocks) -> str:
    out = []
    for b in blocks:
        k = b[0]
        if k == "title":
            out.append(f'<p class="title">{html.escape(b[1])}</p>')
        elif k in ("h1", "h2"):
            out.append(f"<{k}>{html.escape(b[1])}</{k}>")
        elif k == "p":
            out.append(f"<p>{html.escape(b[1])}</p>")
        elif k == "req":
            out.append(f"<p>{html.escape(_req_text(*b[1:]))}</p>")
        elif k == "table":
            _, ref, cap, cols, rows = b
            if ref:
                out.append(f'<p class="cap">{html.escape(ref)}. {html.escape(cap)}.</p>')
            head = "" if ref is None and cap == "Portada" else "<tr>" + "".join(f"<th>{html.escape(c)}</th>" for c in cols) + "</tr>"
            body = "".join("<tr>" + "".join(f"<td>{html.escape(str(v))}</td>" for v in r) + "</tr>" for r in rows)
            out.append(f"<table>{head}{body}</table>")
    return "<html><body>" + "\n".join(out) + "</body></html>"


def to_markdown(code, blocks) -> str:
    md = []
    for b in blocks:
        k = b[0]
        if k == "title":
            md.append(f"# {b[1]}")
        elif k == "h1":
            md.append(f"# {b[1]}")
        elif k == "h2":
            md.append(f"## {b[1]}")
        elif k == "p":
            md.append(b[1])
        elif k == "req":
            md.append(_req_text(*b[1:]))
        elif k == "table":
            _, ref, cap, cols, rows = b
            if ref:
                md.append(f"{ref}. {cap}.")
            md.append("| " + " | ".join(cols) + " |")
            md.append("|" + "---|" * len(cols))
            md += ["| " + " | ".join(str(v) for v in r) + " |" for r in rows]
        md.append("")
    return "\n".join(md)


def structure(code, blocks) -> dict:
    """Verdad de referencia estructurada para medir la extracción."""
    sections, reqs, tables, cur_sec = [], [], [], None
    for b in blocks:
        k = b[0]
        if k in ("h1", "h2") and b[1][:1].isdigit():
            ref = "§" + b[1].split()[0].rstrip(".")
            cur_sec = ref
            sections.append({"ref": ref, "title": b[1].split(" ", 1)[1] if " " in b[1] else ""})
        elif k == "req":
            reqs.append({"req_id": b[1], "section_ref": cur_sec, "text": _req_text(*b[1:]),
                         "clausula_declarada": b[4], "verificacion": b[5]})
        elif k == "table" and b[1]:
            _, ref, cap, cols, rows = b
            tables.append({"table_ref": ref, "section_ref": cur_sec, "caption": cap, "columns": cols,
                           "rows": [dict(zip(cols, map(str, r))) for r in rows]})
    return {"doc_code": code, "family": C.FAMILY[code], "is_scanned": code in C.SCANNED,
            "sections": sections, "requirements": reqs, "tables": tables}


def render_pdf(html_docs: list[str], path: Path) -> None:
    writer = pymupdf.DocumentWriter(str(path))
    mediabox = pymupdf.paper_rect("a4")
    where = mediabox + (50, 50, -50, -60)
    for html_doc in html_docs:  # cada segmento empieza en página nueva
        story = pymupdf.Story(html=html_doc, user_css=CSS)
        more = True
        while more:
            dev = writer.begin_page(mediabox)
            more, _ = story.place(where)
            story.draw(dev)
            writer.end_page()
    writer.close()


def stamp_footer(path: Path, code: str, version: str) -> None:
    doc = pymupdf.open(path)
    for i, page in enumerate(doc):
        page.insert_text((50, page.rect.height - 30), f"{code} v{version} - DOCUMENTO SINTÉTICO DE PRUEBA · pág. {i + 1}/{len(doc)}",
                         fontsize=7, color=(0.35, 0.35, 0.35))
    doc.saveIncr()
    doc.close()


def scan(path: Path, seed: int = 5) -> None:
    """Rasteriza a 150 ppp, gris, ligera rotación, desenfoque, ruido y JPEG → PDF solo imagen (sin capa de texto)."""
    rnd = random.Random(seed)
    src = pymupdf.open(path)
    out = pymupdf.open()
    for page in src:
        pix = page.get_pixmap(dpi=150, colorspace=pymupdf.csGRAY)
        img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("L")
        img = img.rotate(rnd.uniform(-0.8, 0.8), resample=Image.BICUBIC, fillcolor=255, expand=False)
        img = img.filter(ImageFilter.GaussianBlur(0.6))
        px = img.load()
        w, h = img.size
        for _ in range(w * h // 180):  # «polvo» del escáner
            x, y = rnd.randrange(w), rnd.randrange(h)
            px[x, y] = rnd.choice((0, 90, 160))
        buf = io.BytesIO()
        img.save(buf, "JPEG", quality=62)
        p = out.new_page(width=page.rect.width, height=page.rect.height)
        p.insert_image(p.rect, stream=buf.getvalue())
    src.close()
    out.save(path)
    out.close()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path("out/synth"))
    ap.add_argument("--no-repeat-header", action="store_true",
                    help="Tablas largas sin cabecera repetida en cada página (prueba de robustez)")
    ap.add_argument("--content", default="content", help="Módulo de contenido: content (lote 1) | content2 (lote 2)")
    a = ap.parse_args(argv)
    global C
    C = importlib.import_module(a.content)
    (a.out / "pdfs").mkdir(parents=True, exist_ok=True)
    (a.out / "gt").mkdir(parents=True, exist_ok=True)
    for code, fn in C.DOCS.items():
        blocks = fn()
        version = next(r[1] for r in blocks[0][4] if r[0] == "Versión")
        pdf = a.out / "pdfs" / f"{code}_prueba_SINTETICO.pdf"
        render_pdf([to_html(s) for s in segments(blocks, not a.no_repeat_header)], pdf)
        stamp_footer(pdf, code, version)
        if code in C.SCANNED:
            scan(pdf)
        (a.out / "gt" / f"{code}.md").write_text(to_markdown(code, blocks), encoding="utf-8")
        (a.out / "gt" / f"{code}.json").write_text(json.dumps(structure(code, blocks), ensure_ascii=False, indent=1),
                                                   encoding="utf-8")
        n = pymupdf.open(pdf).page_count
        print(f"{code:14} {n:2d} págs  {'escaneado' if code in C.SCANNED else 'digital'}  → {pdf}")
    gold = C.gold()
    with open(a.out / "clave_test.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(gold[0]))
        w.writeheader()
        w.writerows(gold)
    reqs = C.requisitos()
    if reqs:
        with open(a.out / "requisitos_test.csv", "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(reqs[0]))
            w.writeheader()
            w.writerows(reqs)
    print(f"clave: {len(gold)} defectos · requisitos: {len(reqs)} ({sum(r['veredicto'] == 'no cumple' for r in reqs)} no cumplen)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
