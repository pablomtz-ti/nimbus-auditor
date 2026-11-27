"""PDF digitales: estructura de Document Intelligence + caracteres exactos de la capa PDF (PyMuPDF).

DI hace OCR también sobre páginas digitales y a veces se equivoca («IndeslAhack», «soportes de
soportes»). La capa de texto del PDF es exacta, pero el detector de tablas de PyMuPDF es pobre
(pierde espacios, rompe ligaduras, corta tablas por página). Así que:

    DI decide QUÉ es cada cosa y DÓNDE está (celda, párrafo, pie de tabla/figura, bbox).
    PyMuPDF dice QUÉ PONE: palabras de la capa PDF cuyo centro cae dentro de esa caja.

Se modifica el dict de DI in situ (solo `content` de celdas, párrafos y captions; los offsets no
cambian), antes de `structure.build_record`, para que requisitos, tablas e IDs salgan del texto exacto.
Salvaguardas: si en la caja no hay palabras (texto dibujado como imagen) o el texto se parece poco
al de DI (caja mal alineada que captura palabras vecinas), se conserva el de DI.
"""
from __future__ import annotations

import difflib
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

PT_PER_IN = 72.0
PAD_IN = 0.03  # holgura de la caja de DI (pulgadas)
MIN_RATIO = 0.6  # parecido mínimo DI ↔ capa PDF para aceptar el reemplazo
_ALNUM = re.compile(r"[\w]")
_DI_MARKS = re.compile(r":(?:un)?selected:")


def _letters(s: str) -> str:
    s = unicodedata.normalize("NFKC", _DI_MARKS.sub("", s or "")).lower()
    return "".join(ch for ch in s if ch.isalnum())


def _join(words: list[tuple]) -> str:
    """Palabras (x0,y0,x1,y1,texto,bloque,línea,nº) en orden del PDF → texto.

    · «AES-» + «256» → «AES-256» (ID o código partido en dos líneas: sin espacio).
    · «documen-» + «tación» en otra línea, ambas minúsculas → «documentación» (guion de corte).
    """
    out = ""
    prev = None
    for w in words:
        t = w[4]
        if prev is None:
            out = t
        else:
            p = prev[4]
            new_line = (w[5], w[6]) != (prev[5], prev[6])
            if p.endswith("-") and new_line and len(p) > 1 and p[-2].islower() and t[:1].islower():
                out = out[:-1] + t
            elif p.endswith(("-", "/")) and _ALNUM.match(t[:1] or " ") and len(p) > 1:
                out += t
            else:
                out += " " + t
        prev = w
    return out


class PageWords:
    def __init__(self, page):
        # sort=False: orden de la capa PDF (bloque, línea, palabra) = orden de lectura del autor
        self.words = [(w[0] / PT_PER_IN, w[1] / PT_PER_IN, w[2] / PT_PER_IN, w[3] / PT_PER_IN, w[4], w[5], w[6], w[7])
                      for w in page.get_text("words", sort=False)]

    def inside(self, poly: list[float]) -> list[tuple]:
        xs, ys = poly[0::2], poly[1::2]
        x0, x1, y0, y1 = min(xs) - PAD_IN, max(xs) + PAD_IN, min(ys) - PAD_IN, max(ys) + PAD_IN
        return [w for w in self.words if x0 <= (w[0] + w[2]) / 2 <= x1 and y0 <= (w[1] + w[3]) / 2 <= y1]


# ------------------------------------------------------------------ columnas fusionadas por DI
GAP_MIN_IN = 0.6  # hueco horizontal entre grupos de palabras de la cabecera que delata dos columnas


def _x_clusters(words: list[tuple]) -> list[list[float]]:
    """Intervalos x ocupados por las palabras (unidos si los separa menos de GAP_MIN_IN)."""
    out: list[list[float]] = []
    for a, b in sorted((w[0], w[2]) for w in words):
        if out and a - out[-1][1] < GAP_MIN_IN:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def _rect(poly: list[float]) -> tuple[float, float, float, float]:
    xs, ys = poly[0::2], poly[1::2]
    return min(xs), min(ys), max(xs), max(ys)


def split_merged_columns(layout: dict, pdf_path: str | Path, digital_pages: set[int]) -> int:
    """DI a veces une dos columnas («Nombre Fecha» → una celda «R. Ferrer 2026-03-29»).

    En páginas digitales se detecta con la capa PDF: la cabecera tiene grupos de palabras separados
    por un hueco grande y NINGUNA palabra de las celdas de datos cruza ese hueco. Entonces se parte
    la columna por el centro del hueco (también las celdas de datos). Devuelve nº de columnas creadas.
    """
    import pymupdf

    created = 0
    with pymupdf.open(pdf_path) as pdf:
        cache: dict[int, PageWords] = {}

        def words_in(cell: dict) -> list[tuple] | None:
            regs = cell.get("boundingRegions") or []
            if len(regs) != 1 or regs[0]["pageNumber"] not in digital_pages:
                return None
            n = regs[0]["pageNumber"]
            if n not in cache:
                cache[n] = PageWords(pdf[n - 1])
            return cache[n].inside(regs[0].get("polygon") or [])

        for t in layout.get("tables") or []:
            # 1) celdas con columnSpan = n cuyo texto son n grupos separados («ID Activo» sobre 2 columnas)
            extra = []
            for c in t.get("cells") or []:
                n = c.get("columnSpan") or 1
                ws = words_in(c) if n > 1 else None
                if not ws:
                    continue
                cl = _x_clusters(ws)
                if len(cl) != n:
                    continue
                x0, y0, x1, y1 = _rect(c["boundingRegions"][0]["polygon"])
                cuts = [(cl[i][1] + cl[i + 1][0]) / 2 for i in range(n - 1)]
                edges = [x0] + cuts + [x1]
                for i in range(n):
                    a, b = edges[i], edges[i + 1]
                    part = _join([w for w in ws if a <= (w[0] + w[2]) / 2 < b])
                    poly = [a, y0, b, y0, b, y1, a, y1]
                    if i == 0:
                        c.update(content=part, columnSpan=1)
                        c["boundingRegions"][0]["polygon"] = poly
                    else:
                        nc = {k2: v for k2, v in c.items() if k2 not in ("content", "boundingRegions", "spans")}
                        nc.update(columnIndex=c["columnIndex"] + i, columnSpan=1, content=part, spans=[],
                                  boundingRegions=[{"pageNumber": c["boundingRegions"][0]["pageNumber"], "polygon": poly}])
                        extra.append(nc)
                created += n - 1
            t["cells"] = (t.get("cells") or []) + extra
            # 2) columnas enteras fusionadas («Nombre Fecha»)
            col = 0
            while col < t.get("columnCount", 0):
                cells = t.get("cells") or []
                head = next((c for c in cells if c.get("rowIndex") == 0 and c.get("columnIndex") == col), None)
                column = [c for c in cells if c.get("columnIndex") == col]
                if (head is None or (head.get("rowSpan") or 1) > 1
                        or any((c.get("columnSpan") or 1) > 1 for c in column)
                        or any(c.get("columnIndex", 0) < col < c.get("columnIndex", 0) + (c.get("columnSpan") or 1)
                               for c in cells)):
                    col += 1
                    continue
                hw = words_in(head)
                clusters = _x_clusters(hw) if hw else []
                if len(clusters) < 2:
                    col += 1
                    continue
                cuts = [(clusters[i][1] + clusters[i + 1][0]) / 2 for i in range(len(clusters) - 1)]
                data = [c for c in column if c.get("rowIndex", 0) > 0]
                ok, seen = True, 0
                for c in data:
                    ws = words_in(c)
                    if ws is None:
                        ok = False
                        break
                    seen += bool(ws)
                    if any(w[0] < x < w[2] for w in ws for x in cuts):  # una palabra cruza el corte
                        ok = False
                        break
                if not ok or seen == 0:
                    col += 1
                    continue
                k = len(cuts)
                for c in cells:  # desplazar las columnas de la derecha
                    if c.get("columnIndex", 0) > col:
                        c["columnIndex"] += k
                t["columnCount"] += k
                new_cells = []
                for c in column:
                    x0, y0, x1, y1 = _rect(c["boundingRegions"][0]["polygon"])
                    edges = [x0] + cuts + [x1]
                    ws = words_in(c) or []
                    for i in range(k + 1):
                        a, b = edges[i], edges[i + 1]
                        part = [w for w in ws if a <= (w[0] + w[2]) / 2 < b]
                        poly = [a, y0, b, y0, b, y1, a, y1]
                        txt = _join(part)
                        if i == 0:
                            c["content"] = txt
                            c["boundingRegions"][0]["polygon"] = poly
                        else:
                            nc = {k2: v for k2, v in c.items() if k2 not in ("content", "boundingRegions", "spans")}
                            nc.update(columnIndex=col + i, content=txt, spans=[],
                                      boundingRegions=[{"pageNumber": c["boundingRegions"][0]["pageNumber"], "polygon": poly}])
                            new_cells.append(nc)
                t["cells"] = cells + new_cells
                t["_columnas_separadas"] = t.get("_columnas_separadas", 0) + k
                created += k
                col += k + 1
    return created


def table_below_caption(pdf_path: str | Path, page: int, caption_bottom_in: float, max_gap_in: float = 1.5
                        ) -> tuple[list[str], list[list[str]]] | None:
    """Tabla que DI no detectó: rejilla de líneas de PyMuPDF justo bajo el pie «Tabla N.», con el texto
    de cada celda tomado de la capa PDF (las celdas de find_tables pierden espacios y ligaduras)."""
    import pymupdf

    with pymupdf.open(pdf_path) as pdf:
        if not 1 <= page <= len(pdf):
            return None
        pg = pdf[page - 1]
        try:
            found = pg.find_tables().tables
        except Exception:  # noqa: BLE001
            return None
        y_cap = caption_bottom_in * PT_PER_IN
        cands = [tb for tb in found if -6 <= tb.bbox[1] - y_cap <= max_gap_in * PT_PER_IN]
        if not cands:
            return None
        tb = min(cands, key=lambda x: x.bbox[1])
        pw = PageWords(pg)
        grid: list[list[str]] = []
        for row in tb.rows:
            out = []
            for cell in row.cells:
                if cell is None:
                    out.append("")
                    continue
                x0, y0, x1, y1 = (v / PT_PER_IN for v in cell)
                out.append(_join(pw.inside([x0, y0, x1, y0, x1, y1, x0, y1])))
            grid.append(out)
    if not grid:
        return None
    return grid[0], grid[1:]


def reconcile_digital(layout: dict, pdf_path: str | Path, digital_pages: set[int]) -> dict[str, int]:
    """Sustituye el texto OCR de DI por el de la capa PDF en las páginas digitales. Devuelve estadísticas."""
    import pymupdf

    stats = defaultdict(int)
    if not digital_pages:
        return dict(stats)
    with pymupdf.open(pdf_path) as pdf:
        pages = {n: PageWords(pdf[n - 1]) for n in digital_pages if 1 <= n <= len(pdf)}

    def fix(obj: dict | None) -> None:
        if not obj or not obj.get("boundingRegions"):
            return
        regs = obj["boundingRegions"]
        if any(r["pageNumber"] not in pages for r in regs):
            return  # toca una página escaneada: se deja el OCR (lo trata el consenso)
        words: list[tuple] = []
        for r in regs:
            words += pages[r["pageNumber"]].inside(r.get("polygon") or [])
        di_text = obj.get("content") or ""
        if not words:
            if _letters(di_text):
                stats["sin_palabras"] += 1
            return
        seen, uniq = set(), []
        for w in words:  # una palabra puede caer en dos regiones contiguas
            k = (round(w[0], 3), round(w[1], 3), w[4])
            if k not in seen:
                seen.add(k)
                uniq.append(w)
        text = _join(uniq)
        a, b = _letters(di_text), _letters(text)
        if a and difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() < MIN_RATIO:
            stats["discrepantes"] += 1
            return
        stats["reemplazados"] += 1
        if a != b:
            stats["cambiados"] += 1
        obj["content"] = text

    for t in layout.get("tables") or []:
        for c in t.get("cells") or []:
            fix(c)
        fix(t.get("caption"))
        for fn in t.get("footnotes") or []:
            fix(fn)
    for p in layout.get("paragraphs") or []:
        fix(p)
    for f in layout.get("figures") or []:
        fix(f.get("caption"))
    return dict(stats)
