"""VÍCTOR · rag/. API pública (contrato, ARQUITECTURA.md §3):

    get_clause(clause_id) -> NormClause | None
    search_norm(query, top_k=5) -> list[NormClause]
    amc_guidance(query, clause_ids, top_k=3) -> list[RAGChunk]   (AMC/GM para el verificador)
    ensure_norm_index() -> dict                                  (índice local de Part-IS)
    search(query, top_k=5, role=, doc_code=, chunk_type=, family=) -> list[SearchHit]
    load_norm_map() -> dict[clause_id, NormClause]
    load_corpus_rules(docs) -> CorpusRules
"""
from __future__ import annotations

import json
from pathlib import Path

from shared.schemas import CorpusRules, NormClause

from .chunker import (
    ChunkingProfile,
    RAGChunk,
    chunk_corpus,
    chunk_document_record,
    chunk_extracted_dir,
    chunk_from_json_and_md,
    chunk_norm_clauses,
    chunk_parsed_document,
    load_doc_from_json_and_md,
)
from .corpus_rules import load_corpus_rules
from .indexer import ensure_norm_index
from .retriever import SearchHit, amc_guidance, get_clause, load_norm_map, search, search_norm

MOCK_FILE = Path(__file__).with_name("mock_data.json")


def load_mock() -> tuple[CorpusRules, dict[str, NormClause]]:
    data = json.loads(MOCK_FILE.read_text(encoding="utf-8"))
    rules = CorpusRules.model_validate(data["corpus_rules"])
    norm = {c["clause_id"]: NormClause.model_validate(c) for c in data["clauses"]}
    return rules, norm


__all__ = [
    "ChunkingProfile",
    "RAGChunk",
    "SearchHit",
    "amc_guidance",
    "chunk_corpus",
    "chunk_document_record",
    "chunk_extracted_dir",
    "chunk_from_json_and_md",
    "chunk_norm_clauses",
    "chunk_parsed_document",
    "ensure_norm_index",
    "get_clause",
    "load_corpus_rules",
    "load_doc_from_json_and_md",
    "load_mock",
    "load_norm_map",
    "search",
    "search_norm",
]
