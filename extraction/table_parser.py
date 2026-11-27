"""Tablas DI → TableRecord sin perder filas.

- `table_ref` con la numeración del documento («Tabla 3»), tomada del caption de DI o del párrafo
  «Tabla N. …» inmediatamente anterior (DI no siempre lo asocia a la tabla).
- Tablas partidas entre páginas: misma nº de columnas, misma cabecera (o sin cabecera), página
  siguiente y sin caption ni encabezado de sección en medio → se unen en una sola.
- Cabeceras multi-fila y celdas fusionadas → una fila de cabecera normalizada.
- Celdas como texto literal (IDs y fechas sin tocar); el tipado se hace en agents/rules.
- ID de fila con las mismas regex que el puntuador (`shared.puntuar.PAT`) → `row_ubicaciones`.
"""
from __future__ import annotations

import re
from collections import Counter

from shared.puntuar import PAT

from .layout import bbox_of, clean, pages_of
from .models import TableRecord

ID_GAP = re.compile(r"\b([A-Z][A-Z0-9]*|\d+)-\s+(?=[A-Z0-9])")  # «C2L-SEC- 026» · «RSK- C2L- 01»
CAPTION = re.compile(r"^\s*(Tabla\s+(\d+))\s*[.:,]\s*(.*)$", re.IGNORECASE)
DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}(?:[ T]\d{2}:\d{2})?\b")  # con hora si la hay: la clave usa «OPC (2026-01-22 21:46)»
SUBSYSTEMS = {"C2L", "MPS", "MDR", "OPC", "RMG", "TLM", "XIG", "IAM", "SLM", "SUS"}
# Patrones de ID de fila (los del puntuador menos los que no identifican filas)
ROW_ID_PATTERNS = [re.compile(p) for p in PAT if not p.startswith(r"IS\.I")]
_USER_PAT = r"(?:u|adm)[\w-]*\d+|adm-turno-\w"
# OCR: ID partido en dos filas («P.» / «21») y separadores mal leídos («P. 01», «P: 32», «H-01 07»)
SPLIT_ID_HEAD = re.compile(r"^[A-Z]{1,4}(?:-\d{2})?\s*[.\-–:·,]?$")
SPLIT_ID_TAIL = re.compile(r"^\d{1,4}$")
# OCR de escaneados: «P. 01», «P: 32», «P+ 16», «p. 28», «P. 32.» (minúscula: 1 letra + separador + 2 cifras; punto final opcional)
LOOSE_ID = re.compile(r"^([A-Z]{1,4}(?:-\d{2})?)\s*[.\-–:·,+]?\s+(\d{2,4})\.?$"
                      r"|^([A-Z]{1,4}|[a-z](?=\s*[.:+]\s*\d{2}\.?$))\s*[.–:·,+]\s*(\d{2,4})\.?$")


def _regions(t: dict) -> list:
    from .models import BBox

    out = []
    for r in t.get("boundingRegions") or []:
        poly = r.get("polygon") or []
        if poly:
            xs, ys = poly[0::2], poly[1::2]
            out.append(BBox(page=r["pageNumber"], x0=min(xs), y0=min(ys), x1=max(xs), y1=max(ys)))
    return out


def _continues(head: str, nxt: str) -> bool:
    """¿La 1.ª celda de la fila siguiente continúa el ID de esta? («IF-» → «C2L-» → «01», «P.» → «21»)."""
    head, nxt = head.strip(), nxt.strip()
    if not head or not nxt:
        return False
    if head.endswith("-") and re.match(r"^[A-Z0-9]", nxt):
        return True
    return bool(SPLIT_ID_HEAD.match(head) and SPLIT_ID_TAIL.match(nxt))


def _join(a: str, b: str) -> str:
    a, b = a.strip(), b.strip()
    if not b or a == b or a.endswith(" " + b):  # vacía o replicada por rowSpan (ya unida antes)
        return a
    if not a:
        return b
    return a + b if a.endswith("-") else f"{a} {b}"  # «AES-» + «256» → «AES-256»


def repair_split_rows(rows: list[list[str]]) -> tuple[list[list[str]], int]:
    """Une filas que DI/OCR partió por un ID que no cabe en la celda («IF-» / «C2L-» / «01», «P.» / «21»)."""
    out: list[list[str]] = []
    merged = 0
    for r in rows:
        prev = out[-1] if out else None
        if prev and r and prev[0] and _continues(prev[0], r[0]):
            out[-1] = [_join(a, b) for a, b in zip(prev, r)] + prev[len(r):]
            merged += 1
        elif prev and r and prev[0] and _is_wrap_row(prev[0], r, prev):
            # línea de continuación de la fila anterior: ID vacío (o el final del ID repetido por rowSpan,
            # «INC-2026-004» → «004») y casi todas las demás celdas vacías («sostenida del enlace C2»)
            out[-1] = [prev[0]] + [_join(a, b) for a, b in zip(prev[1:], r[1:])] + prev[len(r):]
            merged += 1
        else:
            out.append(list(r))
    return out, merged


def _is_wrap_row(prev_id: str, r: list[str], prev: list[str] | None = None) -> bool:
    first = r[0].strip()
    if first and not prev_id.strip().endswith(first):
        return False
    filled = sum(1 for c in r[1:] if c.strip())
    if len(r) >= 3 and filled <= max(1, (len(r) - 1) // 3):
        return True
    # misma fila partida con los valores replicados por rowSpan: cada celda es igual, vacía o continúa
    # un texto cortado con guion («AES-» → «256»). Dos filas IDÉNTICAS no se unen (puede ser un duplicado real).
    if prev is not None and first and first == prev_id.strip() and r != prev:
        pairs = list(zip(prev[1:], r[1:]))
        split_evidence = any(a.strip().endswith("-") and b.strip() and a.strip() != b.strip() for a, b in pairs)
        compatible = all(a.strip() == b.strip() or not a.strip() or not b.strip() or a.strip().endswith("-")
                         for a, b in pairs)
        return split_evidence and compatible
    return False


def normalize_ocr_id(cell: str) -> str:
    """«P. 01» → «P-01» · «P: 32» → «P-32». Solo celdas que son SOLO un ID con separador raro."""
    s = cell.strip()
    if m := LOOSE_ID.match(s):
        pre, num = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
        return f"{pre.rstrip('-').upper()}-{num}"
    return cell


def parse_caption(text: str) -> tuple[str, str] | None:
    """«Tabla 3. Clasificación de datos.» → ("Tabla 3", "Tabla 3. Clasificación de datos.")."""
    m = CAPTION.match(text or "")
    if not m or len(text) > 250:
        return None
    return f"Tabla {int(m.group(2))}", clean(text)


# ------------------------------------------------------------------ rejilla
def grid(table: dict) -> tuple[list[str], list[list[str]]]:
    """Celdas DI → (columnas, filas de datos). Las celdas con rowSpan se replican hacia abajo."""
    n_rows, n_cols = table.get("rowCount", 0), table.get("columnCount", 0)
    cells = table.get("cells") or []
    m: list[list[str | None]] = [[None] * n_cols for _ in range(n_rows)]
    header_rows: set[int] = set()
    for c in cells:
        r, col = c.get("rowIndex", 0), c.get("columnIndex", 0)
        rs, cs = c.get("rowSpan", 1) or 1, c.get("columnSpan", 1) or 1
        txt = clean(c.get("content"))
        if c.get("kind") == "columnHeader":
            header_rows.update(range(r, r + rs))
        for rr in range(r, min(r + rs, n_rows)):
            for cc in range(col, min(col + cs, n_cols)):
                # colSpan: el texto en la primera columna; rowSpan: se replica (dato literal por fila)
                m[rr][cc] = txt if (cc == col) else (m[rr][cc] or "")
    # cabecera = filas iniciales consecutivas marcadas como columnHeader
    n_header = 0
    while n_header < n_rows and n_header in header_rows:
        n_header += 1
    if n_header:
        cols = []
        for cc in range(n_cols):
            parts: list[str] = []
            for rr in range(n_header):
                v = m[rr][cc] or ""
                if v and v not in parts:
                    parts.append(v)
            cols.append(" / ".join(parts) or f"col{cc + 1}")
    else:
        cols = []
    rows = [[ID_GAP.sub(r"\1-", v or "") for v in m[rr]] for rr in range(n_header, n_rows)]
    rows, _ = repair_split_rows(rows)
    for r in rows:
        if r:
            r[0] = normalize_ocr_id(r[0])
    return cols, rows


def _dedupe_columns(cols: list[str], n: int) -> list[str]:
    cols = (cols + [f"col{i + 1}" for i in range(len(cols), n)])[:n]
    out, seen = [], Counter()
    for c in cols:
        seen[c] += 1
        out.append(c if seen[c] == 1 else f"{c} ({seen[c]})")
    return out


def classify(columns: list[str], rows: list[list[str]], page: int) -> str:
    # cabeceras multi-fila de escaneados: «Halcón Software Services / Documento» → partes sueltas
    flat = {p.strip().lower() for x in columns for p in clean(x).split(" / ")} | {clean(r[0]).lower() for r in rows if r}
    if page <= 2 and "documento" in flat and ("versión" in flat or "version" in flat):
        return "portada"
    low = [hkey(c) for c in columns]
    if {"versión", "fecha", "autor"} <= set(low) or {"version", "fecha", "autor"} <= set(low):
        return "historial"
    # «Control del documento» (núcleo): Versión | Fecha | Responsable | Estado, a veces con el título
    # pegado por DI a la cabecera («Control del Versión», «documento Fecha»)
    tokens = {w for c in low for w in c.split()}
    # Solo en la portada (pág. 1) y sin columna «Código»: la lista maestra de LISTA-DOC (Código | Título |
    # Versión | Fecha | Estado, pág. 2) NO es un historial.
    if page == 1 and ({"versión", "fecha"} <= tokens or {"version", "fecha"} <= tokens) \
            and tokens & {"autor", "responsable", "estado", "cambios"} \
            and not tokens & {"rol", "código", "codigo", "título", "titulo"}:
        return "historial"
    if low[:3] == ["rol", "nombre", "fecha"]:
        return "aprobaciones"
    return "contenido"


def hkey(c: str) -> str:
    """Cabecera comparable: sin puntuación ni espacios extra («ID:» = «ID», «Versión.» = «Versión»)."""
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s/]", "", clean(c))).strip().lower()


def _looks_header(row: list[str]) -> bool:
    """Fila con pinta de cabecera: todas las celdas con texto corto, sin cifras ni punto final."""
    cells = [clean(c) for c in row]
    return bool(cells) and all(c and len(c) <= 40 and not re.search(r"\d", c) and not c.endswith(".")
                               for c in cells)


META_HEADERS = ({"versión", "fecha", "autor"}, {"version", "fecha", "autor"}, {"rol", "nombre", "fecha"})


def promote_header(cols: list[str], rows: list[list[str]]) -> tuple[list[str], list[list[str]]]:
    """Historial/aprobaciones sin cabecera marcada por DI: la 1.ª fila ES la cabecera."""
    if cols or not rows:
        return cols, rows
    first = {hkey(c) for c in rows[0]}
    if any(h <= first for h in META_HEADERS):
        return rows[0], rows[1:]
    return cols, rows


# ------------------------------------------------------------------ IDs de fila
def _match_id(cell: str) -> tuple[str, str] | None:
    for rx in ROW_ID_PATTERNS:
        if m := rx.search(cell):
            return rx.pattern, m.group(0)
    return None


def detect_id_column(columns: list[str], rows: list[list[str]]) -> tuple[int | None, str | None]:
    """Columna cuyos valores son IDs específicos en ≥ 50 % de las filas (y su patrón)."""
    if not rows:
        return None, None
    best: tuple[int, int, str] | None = None
    for ci in range(len(columns)):
        pats = Counter()
        for r in rows:
            cell = r[ci] if ci < len(r) else ""
            hit = _match_id(cell) if cell else None
            if hit and cell.startswith(hit[1]):  # el ID abre la celda (no un ID citado dentro de un texto)
                pats[hit[0]] += 1
        if pats:
            pat, n = pats.most_common(1)[0]
            if n >= max(1, len(rows) // 2) and (best is None or n > best[1]):
                best = (ci, n, pat)
        if best and ci >= 1:  # el ID casi siempre está en las dos primeras columnas
            break
    return (best[0], best[2]) if best else (None, None)


def row_identifier(row: list[str], id_col: int | None) -> str | None:
    if id_col is not None and id_col < len(row):
        if hit := _match_id(row[id_col]):
            return hit[1]
    return None


def row_ubicacion(table_ref: str, section_ref: str | None, row: list[str], row_id: str | None,
                  include_section: bool) -> str:
    prefix = f"{table_ref} ({section_ref})" if (section_ref and include_section) else table_ref
    if row_id:
        return f"{prefix}, {row_id}"
    sis = next((c for c in row if c in SUBSYSTEMS), None)
    date = next((m.group(0) for c in row if (m := DATE.search(c))), None)
    if sis and date:
        return f"{prefix}, {sis} ({date})"
    first = next((c for c in row if c), "")
    return f"{prefix}, «{first[:80]}»" if first else prefix


# ------------------------------------------------------------------ ensamblado en orden de lectura
class TableAssembler:
    """Se alimenta con los bloques en orden de lectura (ver structure.py)."""

    def __init__(self, family: str, page_texts: dict[int, str] | None = None, orphan_builder=None):
        self.family = family
        self.page_texts = page_texts or {}
        self.tables: list[TableRecord] = []
        self.pending_caption: tuple[str, str] | None = None
        self._pending_meta: tuple[int, float | None, str | None] = (0, None, None)  # página, borde inferior, §
        # (página, borde_inferior_pulgadas) → (cabecera, filas) | None: tabla que DI no detectó
        self.orphan_builder = orphan_builder
        self.warnings: list[str] = []
        self.heading_since_last = True
        self._last_content: TableRecord | None = None
        self._last_pages: list[int] = []
        self._unnumbered = 0
        self._grids: dict[int, list[list[str]]] = {}  # id(table) → filas crudas (para row ids)

    # eventos ----------------------------------------------------------
    def on_paragraph(self, text: str, role: str | None, page: int = 0, bottom: float | None = None,
                     section_ref: str | None = None) -> bool:
        """Devuelve True si el párrafo era un caption de tabla."""
        if cap := parse_caption(text):
            self._flush_orphan()  # el pie anterior se quedó sin tabla
            self.pending_caption = cap
            self._pending_meta = (page, bottom, section_ref)
            return True
        if role in ("sectionHeading", "title"):
            self.heading_since_last = True
        return False

    def on_heading(self) -> None:
        self._flush_orphan()
        self.heading_since_last = True

    def _flush_orphan(self) -> None:
        """Pie «Tabla N.» sin tabla de DI detrás: se reconstruye con la capa PDF o se registra vacía."""
        if not self.pending_caption:
            return
        (ref, caption), (page, bottom, sec) = self.pending_caption, self._pending_meta
        self.pending_caption = None
        built = self.orphan_builder(page, bottom) if (self.orphan_builder and bottom is not None) else None
        cols, rows = built if built else ([], [])
        cols = _dedupe_columns([clean(c) for c in cols], len(cols))
        rec = TableRecord(table_ref=ref, numbered=True, kind="contenido", section_ref=sec, caption=caption,
                          pages=[page] if page else [], columns=cols, rows=[dict(zip(cols, r)) for r in rows])
        self._grids[id(rec)] = rows
        self.tables.append(rec)
        self.warnings.append(f"{ref}: no detectada por DI; " + (
            f"reconstruida con la capa PDF ({len(rows)} filas)" if built else "sin filas en el documento (solo pie)"))
        self._last_content, self._last_pages, self.heading_since_last = rec, rec.pages, False

    def on_table(self, t: dict, section_ref: str | None) -> TableRecord:
        cols, rows = promote_header(*grid(t))
        pages = pages_of(t)
        page = pages[0] if pages else 0
        di_caption = clean((t.get("caption") or {}).get("content"))
        cap = parse_caption(di_caption) if di_caption else None
        cap = cap or self.pending_caption
        if not cols and cap and len(rows) >= 2 and _looks_header(rows[0]) and not _looks_header(rows[1]):
            cols, rows = rows[0], rows[1:]  # DI no marcó la cabecera (columnHeader) de una tabla numerada

        prev = self._last_content
        width = len(cols) or (len(rows[0]) if rows else 0)
        is_cont = (
            cap is None and prev is not None and not self.heading_since_last
            and len(prev.columns) == width
            and (not cols or [hkey(c) for c in cols] == [hkey(c) for c in prev.columns])
            and self._last_pages and page in (self._last_pages[-1], self._last_pages[-1] + 1)
        )
        if is_cont:
            assert prev is not None
            data = [r for r in rows if [hkey(c) for c in r] != [hkey(c) for c in prev.columns]]
            # reparar filas partidas SOBRE la tabla unida: el ID puede cortarse justo en el salto de página
            # («INC-2026-» al final de la pág. 1, «004» al principio de la pág. 2)
            joined, _ = repair_split_rows(self._grids[id(prev)] + data)
            self._grids[id(prev)] = joined
            prev.rows = [dict(zip(prev.columns, r)) for r in joined]
            prev.pages = sorted(set(prev.pages) | set(pages))
            prev.merged_from += 1
            self._last_pages = prev.pages
            self.pending_caption = None
            return prev

        n_cols = len(cols) or (len(rows[0]) if rows else 0)
        cols = _dedupe_columns(cols, n_cols)
        kind = classify(cols, rows, page)
        if kind == "historial":  # «Control del Versión» (título pegado por DI) → «Versión»
            canon = {"versión": "Versión", "version": "Versión", "fecha": "Fecha", "autor": "Autor",
                     "responsable": "Responsable", "estado": "Estado", "cambios": "Cambios"}
            new = [next((v for k, v in canon.items() if k in hkey(c).split()), c) for c in cols]
            if len(set(new)) == len(new):
                cols = new
        if cap:
            ref, caption, numbered = cap[0], cap[1], True
        elif kind == "contenido":
            self._unnumbered += 1
            ref, caption, numbered = f"Tabla s/n-{self._unnumbered}", "", False
        else:
            ref, caption, numbered = kind.capitalize(), "", False
        rec = TableRecord(table_ref=ref, numbered=numbered, kind=kind, section_ref=section_ref, caption=caption,
                          pages=pages, bbox=bbox_of(t), columns=cols,
                          rows=[dict(zip(cols, r)) for r in rows])
        self._grids[id(rec)] = rows
        self.tables.append(rec)
        self.pending_caption = None
        if kind == "contenido":
            self._last_content = rec
            self._last_pages = pages
            self.heading_since_last = False
        return rec

    # cierre -----------------------------------------------------------
    def finalize(self) -> list[TableRecord]:
        self._flush_orphan()
        for rec in self.tables:
            index_table(rec, self._grids[id(rec)], self.family, self.page_texts, self.tables)
        return self.tables


# ------------------------------------------------------------------ índice de filas (también tras el consenso)
def index_table(rec: TableRecord, rows: list[list[str]] | None, family: str, page_texts: dict[int, str],
                all_tables: list[TableRecord]) -> None:
    """id_column, row_ids, row_ubicaciones y row_check de una tabla de contenido."""
    if rec.kind != "contenido":
        return
    rows = rows if rows is not None else [[r.get(c, "") for c in rec.columns] for r in rec.rows]
    registro = family == "05_registros_operativos"
    id_col, pat = detect_id_column(rec.columns, rows)
    rec.id_column = rec.columns[id_col] if id_col is not None else None
    rec.row_ids = [row_identifier(r, id_col) for r in rows]
    rec.row_ubicaciones = [row_ubicacion(rec.table_ref, rec.section_ref, r, rid, include_section=not registro)
                           for r, rid in zip(rows, rec.row_ids)]
    rec.row_check = _row_check(rec, pat, page_texts, all_tables)


def _row_check(rec: TableRecord, pat: str | None, page_texts: dict[int, str], tables: list[TableRecord]) -> str | None:
    """Cuenta IDs al inicio de línea en el texto digital (PyMuPDF) de las páginas de la tabla."""
    if not pat:
        return None
    text = "\n".join(page_texts.get(p, "") for p in rec.pages)
    text = PAGE_HEADER.sub("", text)  # «PR-SEC-022 v3.0 — DOCUMENTO SINTÉTICO…» no es una fila
    text = re.sub(r"-[ \t]*\n[ \t]*(?=[A-Z0-9])", "-", text)  # ID partido en líneas («IF-\nC2L-\n01»)
    if not text.strip():
        return "sin texto digital (escaneado)"
    anchored = re.compile(rf"^\s*({pat})\b", re.MULTILINE) if pat != _USER_PAT else re.compile(
        rf"^\s*({pat})", re.MULTILINE)
    raw = {m.group(1) for m in anchored.finditer(text)}
    got = {r for r in rec.row_ids if r}
    # cualquier ID presente en alguna celda de las tablas de esas páginas (celdas con listas o rangos
    # «C2L-SEC-001 ... C2L-SEC-006», o varias tablas en la misma página) cuenta como no perdido
    rx = re.compile(pat)
    seen = set(got)
    for t in tables:
        if t.kind == "contenido" and set(t.pages) & set(rec.pages):
            seen |= {m.group(0) for row in t.rows for cell in row.values() for m in rx.finditer(cell)}
    missing = raw - seen
    if not missing:
        return f"ok {len(got)}/{len(raw)}"
    return f"faltan {len(missing)}: {', '.join(sorted(missing)[:10])}"


PAGE_HEADER = re.compile(r"^.*DOCUMENTO SINT[ÉE]TICO.*$", re.MULTILINE | re.IGNORECASE)
