"""Consenso de tablas en páginas escaneadas: Document Intelligence + Claude + GPT (lecturas independientes).

Por cada tabla de DI en una página escaneada:
  1. Emparejar con la tabla de cada lector LLM: por número («Tabla 3»), por tipo (portada / historial /
     aprobaciones) y, si no, por página y forma.
  2. Alinear columnas (por cabecera; si no hay, por posición) y filas (por posición si coinciden en
     número; si no, por contenido con difflib).
  3. Votar celda a celda:
       · ≥ 2 lecturas iguales → mayoría (se toma el literal de un LLM: conserva «—», tildes).
       · sin mayoría → validador de formato de la columna (fecha ISO, cláusula IS.I.OR.2xx, ID);
         si no decide, preferencia por lector (claude > gpt > di, del benchmark de 10 documentos).
       · si la mayoría no cumple el formato y otra lectura sí → se mantiene la mayoría pero «dudoso».
  4. Nada se corrige en silencio: toda celda sin unanimidad queda en `rec.cell_reviews` con todas las
     lecturas, el valor elegido y el motivo. Los agentes deben tratar las «dudoso» como evidencia débil.

Los errores del PROPIO documento (fechas incoherentes puestas a propósito) se conservan: los
lectores tienen orden de copiar literal, y solo se cambia un valor si al menos dos lectores
independientes coinciden en otra lectura o el valor de DI no tiene formato válido.
"""
from __future__ import annotations

import difflib
import re
import unicodedata
from collections import defaultdict
from dataclasses import dataclass

from .layout import clean
from .models import CellReview, DocumentRecord, TableRecord
from .scan_readers import PageRead
from .table_parser import (ROW_ID_PATTERNS, _dedupe_columns, classify, hkey, index_table, normalize_ocr_id,
                           promote_header)

PREFERENCE = ("claude", "gpt", "di")  # desempate sin mayoría ni validador (benchmark: Claude 98,8 %, DI 90,5 %)
CAP = re.compile(r"^\s*Tabla\s+(\d+)\b", re.IGNORECASE)
EMPTY = "∅"
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
CLAUSE_OK = re.compile(r"^IS\.I\.OR\.2\d{2}$")
GENERIC_ID = re.compile(r"^[A-Z]{1,5}(?:-[A-Z0-9]{1,6})+$")


# ------------------------------------------------------------------ normalización para comparar
def canon(v: str | None) -> str | None:
    """Clave de comparación: espacios, negritas y variantes de guion no cuentan; tildes y cifras sí."""
    if v is None:
        return None
    s = unicodedata.normalize("NFC", str(v)).replace("**", "")
    s = re.sub(r"\s+", " ", s).strip()
    if s in ("", "-", "–", "—", "−", "--"):
        return EMPTY
    s = re.sub(r"\s(?:--|[-–—−])\s", " — ", s)
    return s


def _lenient(v: str | None) -> str:
    s = canon(v) or ""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)


# ------------------------------------------------------------------ validadores por columna
def validator_for(header: str, is_id_col: bool):
    h = hkey(header)
    if is_id_col or h in ("id", "ref", "ref.", "código", "codigo"):
        return lambda s: s == EMPTY or GENERIC_ID.match(s) is not None or any(
            rx.fullmatch(s) for rx in ROW_ID_PATTERNS)
    if "cláusula" in h or "clausula" in h:
        return lambda s: s == EMPTY or CLAUSE_OK.match(s) is not None
    if "fecha" in h or "válida hasta" in h or "valida hasta" in h or h in ("cierre", "límite", "limite"):
        # fecha ISO, o texto sin cifras («Abierto», «Sin fecha», «—»); «2026.03-12» o «:2026-10-22» no
        return lambda s: s == EMPTY or ISO_DATE.match(s) is not None or not re.search(r"\d", s)
    return None


# ------------------------------------------------------------------ tablas de los lectores
@dataclass
class LTab:
    key: str | None
    pages: list[int]
    cols: list[str]
    rows: list[list[str]]
    used: bool = False


def _llm_tables(reads: dict[int, PageRead]) -> list[LTab]:
    out: list[LTab] = []
    for page in sorted(reads):
        for i, t in enumerate(reads[page].tablas):
            cols = [clean(c.replace("**", "")) for c in t.cabeceras]
            rows = [[clean(str(c).replace("**", "")) for c in r] for r in t.filas]
            m = CAP.match(t.titulo or "")
            key = f"Tabla {int(m.group(1))}" if m else None
            prev = out[-1] if out else None
            width = len(cols) or (len(rows[0]) if rows else 0)
            prev_w = (len(prev.cols) or (len(prev.rows[0]) if prev.rows else 0)) if prev else -1
            cont = (prev is not None and i == 0 and prev.pages[-1] == page - 1 and width == prev_w and (
                t.continua or (key is not None and key == prev.key)
                or (key is None and cols and [hkey(c) for c in cols] == [hkey(c) for c in prev.cols])))
            if cont:
                assert prev is not None
                prev.rows += [r for r in rows if [hkey(c) for c in r] != [hkey(c) for c in prev.cols]]
                prev.pages.append(page)
                continue
            if key is None:
                c2, r2 = promote_header(cols, rows)
                kind = classify(c2 or [f"col{j + 1}" for j in range(width)], r2, page)
                key = kind if kind != "contenido" else None
            out.append(LTab(key=key, pages=[page], cols=cols, rows=rows))
    return out


def _di_key(t: TableRecord) -> str | None:
    if t.numbered:
        return t.table_ref
    return t.kind if t.kind != "contenido" else None


def _has_header(t: TableRecord) -> bool:
    return not all(re.fullmatch(r"col\d+", c) for c in t.columns)


def _merge_split_di(rec: DocumentRecord, ltabs_by_reader: dict[str, list[LTab]]) -> None:
    """Tabla N partida en DI (la continuación quedó como «s/n») pero entera para los lectores → se une."""
    i = 0
    while i < len(rec.tables) - 1:
        t, nxt = rec.tables[i], rec.tables[i + 1]
        if (t.numbered and not nxt.numbered and nxt.kind == "contenido" and len(t.columns) == len(nxt.columns)
                and nxt.pages and t.pages and nxt.pages[0] in (t.pages[-1], t.pages[-1] + 1)):
            want = len(t.rows) + len(nxt.rows)
            if any(any(L.key == t.table_ref and len(L.rows) == want for L in ls) for ls in ltabs_by_reader.values()):
                for r in nxt.rows:
                    t.rows.append({c: v for c, v in zip(t.columns, r.values())})
                t.pages = sorted(set(t.pages) | set(nxt.pages))
                t.merged_from += 1
                rec.tables.pop(i + 1)
                rec.warnings.append(f"{t.table_ref}: continuación en pág. {nxt.pages[0]} unida (consenso)")
                continue
        i += 1


def _pair(t: TableRecord, ltabs: list[LTab]) -> LTab | None:
    key = _di_key(t)
    if key:
        for L in ltabs:
            if not L.used and L.key == key:
                L.used = True
                return L
    page = t.pages[0] if t.pages else 0
    cands = [L for L in ltabs if not L.used and L.pages[0] == page
             and (len(L.cols) or (len(L.rows[0]) if L.rows else 0)) == len(t.columns)]
    if cands:
        L = min(cands, key=lambda x: abs(len(x.rows) - len(t.rows)))
        L.used = True
        return L
    return None


def _fit_header(t: TableRecord, L: LTab) -> tuple[list[str], list[list[str]]]:
    """Iguala la convención de cabecera de DI y del lector (cabecera inventada o no detectada)."""
    cols, rows = list(L.cols), [list(r) for r in L.rows]
    if not _has_header(t) and cols:
        if len(t.rows) == len(rows) + 1:
            rows = [cols] + rows  # DI tomó la cabecera como fila
        cols = []  # el lector inventó cabeceras («Campo | Valor»)
    elif _has_header(t) and not cols and len(rows) == len(t.rows) + 1:
        cols, rows = rows[0], rows[1:]
    return cols, rows


def _col_map(t: TableRecord, cols: list[str], width: int) -> list[int | None]:
    n = len(t.columns)
    if _has_header(t) and cols:
        mapping: list[int | None] = []
        free = set(range(len(cols)))
        for j, c in enumerate(t.columns):
            best = max(free, key=lambda k: difflib.SequenceMatcher(None, hkey(c), hkey(cols[k])).ratio(), default=None)
            if best is not None and difflib.SequenceMatcher(None, hkey(c), hkey(cols[best])).ratio() >= 0.5:
                mapping.append(best)
                free.discard(best)
            else:
                mapping.append(j if j in free and len(cols) == n else None)
                free.discard(j)
        return mapping
    return [j if j < width else None for j in range(n)]


def _row_map(di_rows: list[list[str]], l_rows: list[list[str]]) -> list[int | None]:
    if len(di_rows) == len(l_rows):
        return list(range(len(di_rows)))
    sig = lambda r: _lenient(" ".join(r[:2]))  # noqa: E731
    sm = difflib.SequenceMatcher(None, [sig(r) for r in di_rows], [sig(r) for r in l_rows], autojunk=False)
    out: list[int | None] = [None] * len(di_rows)
    for tag, a0, a1, b0, b1 in sm.get_opcodes():
        if tag == "equal" or (tag == "replace" and a1 - a0 == b1 - b0):
            for k in range(a1 - a0):
                out[a0 + k] = b0 + k
    return out


# ------------------------------------------------------------------ votación
def vote(cands: dict[str, str | None], valid) -> tuple[str, str, str, str]:
    """→ (valor, status, elegido, motivo). status: unanime | mayoria | dudoso | sin_contraste."""
    avail = {k: v for k, v in cands.items() if v is not None}
    if len(avail) <= 1:
        v = avail.get("di", next(iter(avail.values()), ""))
        return v, "sin_contraste", next(iter(avail), "di"), "un solo lector"
    groups: dict[str, list[str]] = defaultdict(list)
    for k, v in avail.items():
        groups[canon(v)].append(k)
    ok = (lambda g: True) if valid is None else valid
    rank = lambda g: (len(groups[g]), ok(g), -min(PREFERENCE.index(m) for m in groups[g]))  # noqa: E731
    best = max(groups, key=rank)
    members = sorted(groups[best], key=PREFERENCE.index)
    rep = next((avail[m] for m in members if m != "di"), avail[members[0]])  # literal de un LLM si lo hay
    if canon(rep) == EMPTY:  # entre «» y «—», el guion impreso
        rep = next((avail[m] for m in members if avail[m].strip()), rep)
    n = len(groups[best])
    if n == len(avail):
        return rep, "unanime", "+".join(members), ""
    # Solo difieren en tildes / puntuación / espacios (mismas letras y cifras): ahí los OCR flojos fallan
    # IGUAL (correlados: «Sí:» por «Sí;», «Linea»), así que no se vota: manda el lector más fiable
    # cuya lectura cumpla el formato de la columna («2026.03-12» → «2026-03-12», «P. 22» → «P-22»).
    if len({_lenient(v) for v in avail.values()}) == 1:
        order = sorted(avail, key=PREFERENCE.index)
        m = next((k for k in order if ok(canon(avail[k]))), order[0])
        return avail[m], "menor", f"fiabilidad({m})", "difieren solo en tildes/puntuación/formato"
    if n >= 2:
        if valid is not None and not ok(best) and any(ok(g) for g in groups if g != best):
            return rep, "dudoso", f"mayoria({','.join(members)})", "la mayoría no cumple el formato de la columna"
        top = next((r for r in PREFERENCE if r in avail), None)
        if top is not None and top not in members:
            # el lector más fiable discrepa: dos lectores pueden fallar igual en una fotocopia (DI y GPT-6
            # leyeron «2025-01-29» donde pone «2026-01-29»). Se mantiene la mayoría, pero a la vista.
            return rep, "dudoso", f"mayoria({','.join(members)})", f"{top} discrepa: {avail[top]!r}"
        return rep, "mayoria", f"mayoria({','.join(members)})", ""
    if valid is not None:
        valid_groups = [g for g in groups if ok(g)]
        if len(valid_groups) == 1:
            m = sorted(groups[valid_groups[0]], key=PREFERENCE.index)[0]
            return avail[m], "dudoso", f"formato({m})", "sin mayoría; solo esta lectura cumple el formato"
    m = members[0]
    return rep, "dudoso", f"preferencia({m})", "sin mayoría ni formato decisivo"


# ------------------------------------------------------------------ aplicación al documento
def apply_consensus(rec: DocumentRecord, reads: dict[str, dict[int, PageRead]], scanned_pages: set[int],
                    page_texts: dict[int, str]) -> dict[str, int]:
    """Vota las tablas de las páginas escaneadas y las reescribe en `rec`. Devuelve contadores."""
    counts: dict[str, int] = defaultdict(int)
    if not reads:
        return dict(counts)
    ltabs = {name: _llm_tables(r) for name, r in reads.items()}
    _merge_split_di(rec, ltabs)
    reviews: list[tuple[TableRecord, CellReview]] = []

    for t in rec.tables:
        if not t.pages or not set(t.pages) <= scanned_pages:
            continue
        partners = {}
        for name, ls in ltabs.items():
            if (L := _pair(t, ls)) is not None:
                cols, rows = _fit_header(t, L)
                width = len(cols) or (len(rows[0]) if rows else 0)
                partners[name] = (cols, rows, _col_map(t, cols, width))
        if not partners:
            counts["tablas_sin_pareja"] += 1
            continue
        di_rows = [list(r.values()) for r in t.rows]
        row_maps = {name: _row_map(di_rows, rows) for name, (_, rows, _) in partners.items()}
        id_idx = t.columns.index(t.id_column) if t.id_column in t.columns else (0 if t.columns and hkey(t.columns[0]) in ("id", "ref") else None)
        page = t.pages[0]

        # cabecera
        new_cols = list(t.columns)
        if _has_header(t):
            for j, c in enumerate(t.columns):
                cands = {"di": c} | {n: (p[0][p[2][j]] if p[2][j] is not None and p[2][j] < len(p[0]) else None)
                                     for n, p in partners.items()}
                val, st, chosen, why = vote(cands, None)
                counts[st] += 1
                new_cols[j] = val
                if st != "unanime":
                    reviews.append((t, CellReview(table_ref=t.table_ref, page=page, row=None, column=c,
                                                  lecturas=cands, valor=val, elegido=chosen, status=st, motivo=why)))
        # filas
        new_rows: list[list[str]] = []
        for i, r in enumerate(di_rows):
            out_row = list(r)
            for j, c in enumerate(t.columns):
                cands: dict[str, str | None] = {"di": r[j] if j < len(r) else ""}
                for n, (cols, rows, cmap) in partners.items():
                    ri, cj = row_maps[n][i], cmap[j]
                    cands[n] = rows[ri][cj] if ri is not None and cj is not None and cj < len(rows[ri]) else None
                if j == id_idx:
                    cands = {k: (normalize_ocr_id(v) if v else v) for k, v in cands.items()}
                val, st, chosen, why = vote(cands, validator_for(c, j == id_idx))
                counts[st] += 1
                out_row[j] = val
                if st != "unanime":
                    reviews.append((t, CellReview(table_ref=t.table_ref, page=page, row=i, column=new_cols[j],
                                                  lecturas=cands, valor=val, elegido=chosen, status=st, motivo=why)))
            new_rows.append(out_row)
        # filas que TODOS los lectores LLM ven y DI no (no se añaden: se avisa)
        if all(len(rows) > len(di_rows) for _, rows, _ in partners.values()):
            n, (_, rows, _) = next(iter(partners.items()))
            for ri in sorted(set(range(len(rows))) - {x for x in row_maps[n] if x is not None}):
                reviews.append((t, CellReview(table_ref=t.table_ref, page=page, row=None, column="(fila)",
                                              lecturas={k: " | ".join(p[1][ri]) if ri < len(p[1]) else None
                                                        for k, p in partners.items()},
                                              valor="", elegido=n, status="fila_faltante",
                                              motivo="fila leída por los LLM y no por DI")))
                counts["fila_faltante"] += 1

        # filas que SOLO ve DI (título o sello leídos como fila: «Aprobaciones | | | REGISTRO DE ENTRADA…»)
        llm_partners = [n for n in partners]
        unmatched = [i for i in range(len(di_rows)) if all(row_maps[n][i] is None for n in llm_partners)]
        # Solo se quita si, sin esas filas, DI y TODOS los lectores LLM tienen exactamente el mismo nº de filas.
        # Si no cuadra, el fallo suele ser de alineamiento (DI partió o unió filas): se conserva y se marca.
        safe = (len(llm_partners) >= 2 and unmatched
                and all(len(p[1]) == len(di_rows) - len(unmatched) for p in partners.values()))
        drop = set(unmatched) if safe else set()
        for i, r in enumerate(di_rows):
            if i in unmatched:
                reviews.append((t, CellReview(table_ref=t.table_ref, page=page, row=i, column="(fila)",
                                              lecturas={"di": " | ".join(r), **{n: None for n in llm_partners}},
                                              valor="" if i in drop else " | ".join(r), elegido="mayoria" if i in drop else "di",
                                              status="fila_solo_di",
                                              motivo=("eliminada: ningún lector LLM la ve y sin ella los recuentos cuadran"
                                                      if i in drop else "solo la ve DI; se conserva (posible fila "
                                                      "partida/unida por DI o un único lector LLM)"))))
                counts["fila_solo_di"] += 1
        if drop:
            new_rows = [r for i, r in enumerate(new_rows) if i not in drop]
            reviews = [(tt, cr) for tt, cr in reviews
                       if not (tt is t and cr.row in drop and cr.status != "fila_solo_di")]

        cols = _dedupe_columns(new_cols, len(new_cols))
        t.columns = cols
        t.rows = [dict(zip(cols, r)) for r in new_rows]
        if t.kind == "contenido" and not t.numbered and page <= 2:  # p. ej. «Versión.» → historial
            kind = classify(cols, new_rows, page)
            if kind != "contenido":
                t.kind, t.table_ref = kind, kind.capitalize()
        index_table(t, new_rows, rec.family, page_texts, rec.tables)

    for t, cr in reviews:  # row_id definitivo (tras votar el ID)
        cr.table_ref = t.table_ref
        if cr.row is not None and t.row_ids and cr.row < len(t.row_ids):
            cr.row_id = t.row_ids[cr.row]
        rec.cell_reviews.append(cr)
    dud = sum(1 for _, cr in reviews if cr.status == "dudoso")
    if dud:
        rec.warnings.append(f"{dud} celdas dudosas tras el consenso DI/LLM (ver cell_reviews)")
    return dict(counts)
