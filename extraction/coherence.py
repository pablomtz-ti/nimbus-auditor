"""Comprobaciones de coherencia interna de cada documento (deterministas, sin LLM).

Son AVISOS (`rec.coherencia`), nunca correcciones: una incoherencia puede ser un defecto real
del documento —el corpus los contiene a propósito— o un error de lectura en un escaneado
(`posible_ocr=True` cuando alguna celda implicada quedó dudosa en el consenso de lectores).

  version        portada ≠ última versión del historial ≠ pie «Fin del documento X vY»
  orden_fechas   aprobaciones fuera de orden (elaborado ≤ revisado ≤ aprobado)
  historial      versiones o fechas del historial no crecientes; última fecha del historial
                 posterior a la aprobación
  independencia  en una misma fila, «Responsable» = «Verificado por» (quien verifica no puede
                 ser quien ejecuta la acción)
"""
from __future__ import annotations

import re
from datetime import date

from .layout import clean
from .models import CoherenceIssue, DocumentRecord

FOOTER = re.compile(r"Fin del documento\s+([A-Z][A-Z0-9-]+)\s+v\s*([0-9]+[.,:][0-9]+)", re.IGNORECASE)
ORDER = ["elaborado", "revisado", "aprobado"]


def _d(s: str | None) -> date | None:
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", s or "")
    if not m:
        return None
    try:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def _ver(s: str | None) -> tuple[int, ...] | None:
    m = re.fullmatch(r"\s*(\d+)[.,:](\d+)\s*", s or "")
    return (int(m.group(1)), int(m.group(2))) if m else None


def _person(s: str) -> str:
    return re.sub(r"\s*\(.*?\)\s*", "", clean(s)).replace(" ", "").lower()


def check_coherence(rec: DocumentRecord, page_texts: dict[int, str]) -> None:
    issues: list[CoherenceIssue] = []
    dubious = {(c.table_ref, c.row, c.column) for c in rec.cell_reviews if c.status == "dudoso"}
    dubious_tables = {c.table_ref for c in rec.cell_reviews if c.status == "dudoso"}

    def ocr(table_ref: str, row: int | None = None, column: str | None = None) -> bool:
        if not rec.is_scanned:
            return False
        if row is None:
            return table_ref in dubious_tables
        return (table_ref, row, column) in dubious

    # ---- versión: portada / historial / pie
    vals = {}
    if rec.version:
        vals["portada"] = rec.version
    if rec.historial:
        vals["historial"] = rec.historial[-1].version
    text = rec.markdown + "\n" + "\n".join(page_texts.get(p, "") for p in sorted(page_texts))
    if m := FOOTER.search(text):
        vals["pie"] = m.group(2)
    if len(vals) > 1 and len({v.strip() for v in vals.values()}) > 1:
        issues.append(CoherenceIssue(
            tipo="version", ubicacion="Portada / Historial / pie",
            detalle="La versión no coincide entre " + ", ".join(f"{k} «{v}»" for k, v in vals.items()),
            valores=vals, posible_ocr=rec.is_scanned))

    # ---- aprobaciones en orden
    ap = {a.rol.lower().split()[0]: a for a in rec.aprobaciones if a.rol}
    seq = [(r, _d(ap[r].fecha)) for r in ORDER if r in ap and _d(ap[r].fecha)]
    for (r1, d1), (r2, d2) in zip(seq, seq[1:]):
        if d2 < d1:
            row = next((i for i, a in enumerate(rec.aprobaciones) if a.rol.lower().startswith(r2)), None)
            issues.append(CoherenceIssue(
                tipo="orden_fechas", ubicacion="Aprobaciones",
                detalle=f"«{r2.capitalize()}» ({d2}) es anterior a «{r1.capitalize()}» ({d1})",
                valores={r1: str(d1), r2: str(d2)},
                posible_ocr=ocr("Aprobaciones", row, "Fecha")))

    # ---- historial creciente y coherente con la aprobación
    hist = [(h, _ver(h.version), _d(h.fecha)) for h in rec.historial]
    for (h1, v1, f1), (h2, v2, f2) in zip(hist, hist[1:]):
        if v1 and v2 and v2 <= v1:
            issues.append(CoherenceIssue(tipo="historial", ubicacion="Historial",
                                         detalle=f"Versión {h2.version} no es posterior a {h1.version}",
                                         valores={"anterior": h1.version, "siguiente": h2.version},
                                         posible_ocr=ocr("Historial")))
        if f1 and f2 and f2 < f1:
            issues.append(CoherenceIssue(tipo="historial", ubicacion="Historial",
                                         detalle=f"La versión {h2.version} ({f2}) tiene fecha anterior a la {h1.version} ({f1})",
                                         valores={h1.version: str(f1), h2.version: str(f2)},
                                         posible_ocr=ocr("Historial")))
    if hist and hist[-1][2] and "aprobado" in ap and (fa := _d(ap["aprobado"].fecha)) and hist[-1][2] > fa:
        issues.append(CoherenceIssue(tipo="historial", ubicacion="Historial / Aprobaciones",
                                     detalle=f"La última versión del historial ({hist[-1][0].version}, {hist[-1][2]}) "
                                             f"es posterior a la fecha de aprobación ({fa})",
                                     valores={"historial": str(hist[-1][2]), "aprobado": str(fa)},
                                     posible_ocr=ocr("Historial") or ocr("Aprobaciones")))

    # ---- independencia: responsable ≠ verificador en la misma fila
    for t in rec.tables:
        if t.kind != "contenido":
            continue
        low = {c: c.lower() for c in t.columns}
        resp = next((c for c, l in low.items() if l.startswith("responsable")), None)
        verif = next((c for c, l in low.items() if l.startswith("verificad") or l.startswith("verificador")), None)
        if not resp or not verif:
            continue
        for i, r in enumerate(t.rows):
            a, b = r.get(resp, ""), r.get(verif, "")
            if a and b and _person(a) and _person(a) == _person(b) and _person(a) not in ("—", "-"):
                ub = t.row_ubicaciones[i] if i < len(t.row_ubicaciones) else f"{t.table_ref}, fila {i + 1}"
                issues.append(CoherenceIssue(
                    tipo="independencia", ubicacion=ub,
                    detalle=f"«{resp}» y «{verif}» son la misma persona ({clean(a)})",
                    valores={resp: clean(a), verif: clean(b)},
                    posible_ocr=ocr(t.table_ref, i, resp) or ocr(t.table_ref, i, verif)))
    rec.coherencia = issues
