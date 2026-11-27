"""Directorio de personas del corpus: quién aparece, con qué rol y dónde (determinista).

Fuentes: aprobaciones (Elaborado/Revisado/Aprobado), autores del historial y celdas de las
columnas de tipo «persona» de las tablas (Responsable, Verificado por, Auditor…). El rol es la
cabecera de la columna o, si la fila tiene una columna «Función»/«Rol», el valor de esa celda.

Sirve para (a) cruzar personas entre documentos (independencia, segregación de funciones, el
mismo auditor que audita su área…) y (b) señalar variantes de OCR: «1. Zabala» en un escaneado
cuando en los digitales solo existe «L. Zabala» → `variantes_ocr` (sugerencia, no corrección).
"""
from __future__ import annotations

import re
from collections import defaultdict

from .column_types import PERSON
from .layout import clean
from .models import DocumentRecord

OCR_INITIALS = {"1", "l", "I", "|"}


def _canon(name: str) -> str:
    """«M. Arroyo (RSI)» → «M. Arroyo»."""
    return re.sub(r"\s*\(.*?\)\s*$", "", clean(name)).strip()


def _surname(name: str) -> str:
    return _canon(name).split(".", 1)[-1].strip().lower()


def build_directory(records: list[DocumentRecord]) -> dict:
    people: dict[str, dict] = defaultdict(lambda: {"roles": set(), "apariciones": [], "documentos": set(),
                                                   "en_escaneados": False, "en_digitales": False})

    def add(rec: DocumentRecord, raw: str, rol: str, ubicacion: str):
        name = _canon(raw)
        if not name or not PERSON.match(clean(raw)):
            return
        p = people[name]
        p["roles"].add(rol)
        p["documentos"].add(rec.doc_code)
        p["en_escaneados" if rec.is_scanned else "en_digitales"] = True
        p["apariciones"].append({"doc": rec.doc_code, "rol": rol, "ubicacion": ubicacion})
        names_in_doc[rec.doc_code].add(name)

    names_in_doc: dict[str, set[str]] = defaultdict(set)
    for rec in records:
        for a in rec.aprobaciones:
            add(rec, a.nombre, a.rol or "Aprobación", "Aprobaciones")
        for h in rec.historial:
            add(rec, h.autor, "Autor (historial)", f"Historial v{h.version}")
        for t in rec.tables:
            pcols = [c for c, ty in t.column_types.items() if ty == "persona"]
            if not pcols:
                continue
            rcol = next((c for c in t.columns if c.lower().startswith(("función", "funcion", "rol"))), None)
            for i, r in enumerate(t.rows):
                ub = t.row_ubicaciones[i] if i < len(t.row_ubicaciones) else t.table_ref
                for c in pcols:
                    rol = clean(r.get(rcol, "")) if rcol and rcol != c and r.get(rcol) else c
                    add(rec, r.get(c, ""), rol, ub)
        rec.personas = sorted(names_in_doc.get(rec.doc_code, ()))

    # variantes de OCR: inicial «1.» / «l.» en escaneados frente a una única inicial real en digitales
    by_surname: dict[str, set[str]] = defaultdict(set)
    for n, p in people.items():
        if p["en_digitales"] and n[:1] not in OCR_INITIALS:
            by_surname[_surname(n)].add(n)
    variants = {}
    for n, p in people.items():
        if n[:1] in OCR_INITIALS and (cands := by_surname.get(_surname(n))) and len(cands) == 1:
            variants[n] = next(iter(cands))

    out = {n: {"roles": sorted(p["roles"]), "documentos": sorted(p["documentos"]),
               "n_apariciones": len(p["apariciones"]), "apariciones": p["apariciones"],
               **({"probable_lectura_de": variants[n]} if n in variants else {})}
           for n, p in sorted(people.items())}
    return {"personas": out, "variantes_ocr": variants}
