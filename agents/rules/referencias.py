"""Referencias a documentos que no existen (todas las familias, regla de documento).

Una sección que remite a un documento del sistema documental (PR-SEC-099, POL-SEC-014…) que no está en el
corpus ni en LISTA-DOC rompe la trazabilidad → Trazabilidad incorrecta, cláusula «—».

Qué es un código de documento lo deciden los datos, no una lista fija: los prefijos (`PR-SEC`, `POL-SEC`…)
de los documentos que existen. Así no se confunde con IDs de requisito de la misma forma (`C2L-SEC-014`).
Las referencias entre requisitos las cubre `requisitos.referencia_rota`.
"""
from __future__ import annotations

import re

from shared.schemas import NO_CLAUSE, Canal, Tipo

from .base import make_rule_finding, rule

CODE = re.compile(r"\b[A-Z]{2,5}-[A-Z]{2,5}-\d{3}(?:-V\d+)?\b")
PREFIX = re.compile(r"^[A-Z]+-[A-Z]+")


def _known_docs(ctx) -> set[str]:
    return set(ctx.docs) | set(ctx.rules.master_list)


def _doc_prefixes(known: set[str]) -> set[str]:
    return {PREFIX.match(c).group(0) for c in known if CODE.fullmatch(c)}


@rule("referencias.documento_inexistente", requires=None)
def documento_inexistente(doc, table, df, ctx):
    known = _known_docs(ctx)
    prefixes = _doc_prefixes(known)
    out, seen = [], set()
    for s in doc.sections:
        for code in sorted(set(CODE.findall(s.text or ""))):
            if code in known or code == doc.doc_code or code in seen or PREFIX.match(code).group(0) not in prefixes:
                continue
            seen.add(code)
            out.append(make_rule_finding(
                doc, rule_id="referencias.documento_inexistente", ubicacion=s.ref, tipo=Tipo.TRAZABILIDAD,
                clausula=NO_CLAUSE,
                justificacion=f"{s.ref} remite a {code}, que no existe en el sistema documental (ni en el corpus ni "
                              "en LISTA-DOC): la referencia está rota.",
                evidence_quote=code, canal=Canal.PROSA, page=s.page))
    return out
