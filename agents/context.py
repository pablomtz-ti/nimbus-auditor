"""Fase 2: CorpusContext compartido por toda la auditoría (cruces entre documentos)."""
from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass, field

from shared.schemas import CorpusRules, NormClause, ParsedDocument

_ID_GAP = re.compile(r"(?<=[A-Z0-9])-\s+(?=[A-Z0-9])")


@dataclass
class CorpusContext:
    docs: dict[str, ParsedDocument]
    rules: CorpusRules
    norm: dict[str, NormClause]
    id_index: dict[str, list[str]] = field(default_factory=dict)  # ID → doc_codes donde aparece
    warnings: list[str] = field(default_factory=list)
    rag: bool = False  # índice semántico de Part-IS listo (rag.ensure_norm_index) → el verificador añade AMC/GM

    def doc(self, code: str) -> ParsedDocument | None:
        return self.docs.get(code)

    def docs_with_prefix(self, prefix: str) -> list[ParsedDocument]:
        return [d for c, d in self.docs.items() if c.startswith(prefix)]

    def known_ids(self, code: str) -> set[str]:
        d = self.docs.get(code)
        return set(d.known_ids) if d else set()


def build_context(docs: list[ParsedDocument], rules: CorpusRules, norm: dict[str, NormClause]) -> CorpusContext:
    from extraction.structure import find_known_ids

    by_code: dict[str, ParsedDocument] = {}
    warnings: list[str] = []
    for d in docs:
        # IDs partidos por la extracción («RSK- MPS- 08», «MSG- 07»): se reconocen también reparados
        repaired = _ID_GAP.sub("-", d.markdown)
        d.known_ids = sorted(set(d.known_ids) | set(find_known_ids(repaired)))
        if d.doc_code in by_code:
            warnings.append(f"doc_code duplicado: {d.doc_code} ({d.file_path})")
            continue
        by_code[d.doc_code] = d

    index: dict[str, list[str]] = defaultdict(list)
    for code, d in by_code.items():
        for i in d.known_ids:
            index[i].append(code)

    return CorpusContext(docs=by_code, rules=rules, norm=norm, id_index=dict(index), warnings=warnings + rules.warnings)
