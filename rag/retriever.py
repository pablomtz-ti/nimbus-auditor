"""Recuperación: mapa O(1) de cláusulas + búsqueda híbrida (Azure AI Search → plan B local).

API:
    get_clause("IS.I.OR.230")                         -> NormClause | None   (consulta exacta, sin RAG)
    search("plazo de revocación de accesos", top_k=5,
           role="estandar", doc_code=None, chunk_type=None, family=None) -> list[SearchHit]
    search_norm("notificación de incidentes a la autoridad") -> list[NormClause]

Backends (variable RAG_BACKEND = auto | azure | local; por defecto auto):
    azure  → Azure AI Search híbrido (BM25 + vector Qwen3, fusión RRF de Azure) con filtros OData.
    local  → .cache/rag_index (de rag.indexer): BM25 propio + coseno numpy, fusión RRF.
    auto   → azure; si falla una vez, pasa a local el resto de la ejecución (nunca aborta).
"""
from __future__ import annotations

import json
import logging
import math
import re
import unicodedata
from collections import Counter, defaultdict
from functools import lru_cache

import numpy as np
from pydantic import BaseModel

from shared.config import env, load_config
from shared.schemas import NormClause

from .chunker import META_FIELDS, RAGChunk

log = logging.getLogger(__name__)

RRF_K = 60  # constante estándar de Reciprocal Rank Fusion
CANDIDATES = 50  # candidatos por rama antes de fusionar
AZURE_TIMEOUT_S = 8
RERANK_POOL = 25  # candidatos que relee el reranker


class Profile(BaseModel):
    """Cómo se busca según QUÉ se busca (ver PROFILES)."""

    w_bm25: float = 1.0  # peso de la rama léxica en la fusión RRF
    w_vec: float = 1.0  # peso de la rama vectorial
    rrf_k: int = RRF_K
    union: bool = False  # rerank sobre la unión de candidatos de cada rama (no sobre la fusión)
    bridge: bool = False  # añade términos ingleses de Part-IS a la consulta BM25 (rag.glossary)


# Pesos ajustados con rag.tune_profiles sobre la clave de desarrollo (sin núcleo, validación por documentos).
PROFILES: dict[str, Profile] = {
    # comportamiento anterior: RRF 1:1 y rerank sobre los primeros de la fusión
    "hibrido": Profile(),
    # localizar la evidencia en un documento (ES→ES, IDs y términos literales): pesa más BM25.
    # Ajuste/prueba por documentos (sin núcleo): @5 45→50 / 62→70; conjunto del reranker 136→148 de 163.
    "elemento": Profile(w_bm25=0.6, w_vec=0.4, rrf_k=10, union=True),
    # cláusula / AMC-GM de Part-IS (ES→EN). Ningún peso generaliza mejor que 1:1 entre las dos mitades;
    # sí lo hacen la unión (conjunto del reranker 102→108 de 160) y el puente de idioma (@3 70→74).
    "norma": Profile(union=True, bridge=True),
    # mismos IDs u obligaciones en otros documentos
    "cruce": Profile(w_bm25=0.5, w_vec=0.5, union=True),
}
DEFAULT_PROFILE = "hibrido"


def get_profile(profile: str | Profile | None) -> Profile:
    if isinstance(profile, Profile):
        return profile
    return PROFILES.get(profile or DEFAULT_PROFILE, PROFILES[DEFAULT_PROFILE])


class SearchHit(BaseModel):
    chunk: RAGChunk
    score: float
    backend: str  # "azure" | "local" (+"+rerank")


# =============================================================================== cláusulas (O(1))
@lru_cache(maxsize=1)
def _all_clauses() -> list[NormClause]:
    path = load_config().path(load_config().paths.easa_clauses)
    if not path.exists():  # se genera con: python -m rag.easa_xml_parser
        return []
    return [NormClause.model_validate(c) for c in json.loads(path.read_text(encoding="utf-8"))]


def load_norm_map() -> dict[str, NormClause]:
    out: dict[str, NormClause] = {}
    for c in _all_clauses():
        if c.rule_type == "IR" and c.point_id == c.clause_id:
            out[c.clause_id] = c
        else:
            out.setdefault(c.clause_id, c)
    return out


def get_clause(clause_id: str) -> NormClause | None:
    return load_norm_map().get(clause_id)


# =============================================================================== filtros
Filter = str | list[str] | tuple[str, ...] | set[str] | None


def _filters(**kw) -> dict[str, str | bool | list[str]]:
    """Valor str/bool = igualdad; lista = «cualquiera de» (p. ej. solo los documentos vigentes)."""
    out: dict = {}
    for k, v in kw.items():
        if isinstance(v, bool):
            out[k] = v
        elif v:
            out[k] = v if isinstance(v, str) else sorted(v)
    return out


def _odata(filters: dict[str, str | list[str]]) -> str | None:
    def q(v: str) -> str:
        return v.replace("'", "''")

    parts = []
    for k, v in filters.items():
        if isinstance(v, bool):
            parts.append(f"{k} eq {'true' if v else 'false'}")
        elif isinstance(v, str):
            parts.append(f"{k} eq '{q(v)}'")
        else:  # search.in con separador '|' (los códigos no lo contienen)
            parts.append(f"search.in({k}, '{q('|'.join(v))}', '|')")
    return " and ".join(parts) or None


# =============================================================================== backend local
_TOKEN_RE = re.compile(r"[a-z0-9]+(?:[.\-][a-z0-9]+)*")


def _tokens(text: str) -> list[str]:
    t = unicodedata.normalize("NFKD", text.lower())
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    return [w for w in _TOKEN_RE.findall(t) if len(w) > 1]


class _LocalIndex:
    """BM25 (k1=1.5, b=0.75) + coseno sobre vectores normalizados, con filtros por metadatos."""

    def __init__(self, chunks: list[RAGChunk], vectors: np.ndarray):
        self.chunks = chunks
        self.vectors = vectors
        self.postings: dict[str, list[tuple[int, int]]] = defaultdict(list)
        self.lengths = np.zeros(len(chunks), dtype=np.float32)
        for i, c in enumerate(chunks):
            toks = _tokens(c.text)
            self.lengths[i] = len(toks)
            for term, tf in Counter(toks).items():
                self.postings[term].append((i, tf))
        self.avgdl = float(self.lengths.mean()) if len(chunks) else 1.0

    def _mask(self, filters: dict) -> np.ndarray:
        mask = np.ones(len(self.chunks), dtype=bool)
        for field, value in filters.items():
            allowed = {value} if isinstance(value, (str, bool)) else set(value)
            mask &= np.array([getattr(c, field) in allowed for c in self.chunks])
        return mask

    def _bm25(self, query: str, mask: np.ndarray) -> np.ndarray:
        scores = np.zeros(len(self.chunks), dtype=np.float32)
        n = len(self.chunks)
        for term in set(_tokens(query)):
            plist = self.postings.get(term)
            if not plist:
                continue
            idf = math.log(1 + (n - len(plist) + 0.5) / (len(plist) + 0.5))
            for i, tf in plist:
                denom = tf + 1.5 * (1 - 0.75 + 0.75 * self.lengths[i] / self.avgdl)
                scores[i] += idf * tf * 2.5 / denom
        scores[~mask] = 0
        return scores

    def branches(self, query: str, qvec: np.ndarray | None, filters: dict, n: int = CANDIDATES,
                 bm_query: str | None = None) -> tuple[list[int], list[int]]:
        """Rankings de cada rama por separado: (BM25, vector), n candidatos cada uno."""
        mask = self._mask(filters)
        if not mask.any():
            return [], []
        bm = self._bm25(bm_query or query, mask)
        lex = [int(i) for i in np.argsort(-bm)[:n] if bm[i] > 0]
        vec: list[int] = []
        if qvec is not None and self.vectors.shape[1] == len(qvec):
            cos = self.vectors @ qvec
            cos[~mask] = -np.inf
            vec = [int(i) for i in np.argsort(-cos)[:n] if np.isfinite(cos[i])]
        return lex, vec

    def search(self, query: str, qvec: np.ndarray | None, top_k: int, filters: dict,
               profile: Profile | None = None, bm_query: str | None = None, union: int = 0) -> list[SearchHit]:
        """RRF ponderado de las dos ramas. `union`>0: devuelve la unión de los `union` primeros de cada rama
        (ordenada por la fusión), que es lo que relee el reranker."""
        prof = profile or PROFILES[DEFAULT_PROFILE]
        lex, vec = self.branches(query, qvec, filters, max(CANDIDATES, union), bm_query)
        fused: dict[int, float] = defaultdict(float)
        for w, ranking in ((prof.w_bm25, lex), (prof.w_vec, vec)):
            if w > 0:
                for rank, i in enumerate(ranking[:CANDIDATES]):
                    fused[i] += w / (prof.rrf_k + rank + 1)
        if union:
            pool = set(lex[:union] if prof.w_bm25 > 0 else []) | set(vec[:union] if prof.w_vec > 0 else [])
            best = sorted(((i, fused.get(i, 0.0)) for i in pool), key=lambda x: -x[1])
        else:
            best = sorted(fused.items(), key=lambda x: -x[1])[:top_k]
        return [SearchHit(chunk=self.chunks[i], score=round(s, 6), backend="local") for i, s in best]


@lru_cache(maxsize=4)
def _local_index(model: str | None = None) -> _LocalIndex | None:
    from .embedder import embed_model
    from .indexer import local_index_dir

    model = model or embed_model()
    d = local_index_dir(model)
    if not (d / "chunks.json").exists() or not (d / "vectors.npy").exists():
        log.warning("Índice local no encontrado en %s (ejecuta: python -m rag.indexer --chunks ...)", d)
        return None
    chunks = [RAGChunk.model_validate(c) for c in json.loads((d / "chunks.json").read_text(encoding="utf-8"))]
    vectors = np.load(d / "vectors.npy")
    meta_f = d / "meta.json"
    built_with = json.loads(meta_f.read_text())["embed_model"] if meta_f.exists() else "databricks-qwen3-embedding-0-6b"
    if built_with != model:  # vectores de otro modelo no son comparables: solo BM25
        log.warning("Índice local hecho con %s pero se consulta con %s: solo BM25 (reindexa)", built_with, model)
        vectors = np.zeros((len(chunks), 0), dtype=np.float32)
    return _LocalIndex(chunks, vectors)


# =============================================================================== backend azure
_azure_down: set[str] = set()  # modelos cuyo índice de Azure falló en esta ejecución


@lru_cache(maxsize=4)
def _azure_client(model: str | None = None):
    from azure.core.credentials import AzureKeyCredential
    from azure.search.documents import SearchClient

    from .indexer import index_name

    load_config()
    endpoint, key = env("AZURE_SEARCH_ENDPOINT"), env("AZURE_SEARCH_API_KEY")
    if not endpoint or not key:
        raise RuntimeError("Faltan AZURE_SEARCH_ENDPOINT / AZURE_SEARCH_API_KEY")
    return SearchClient(endpoint, index_name(model), AzureKeyCredential(key), connection_timeout=AZURE_TIMEOUT_S,
                        read_timeout=AZURE_TIMEOUT_S)


_SELECT = [
    "id", "doc_code", "version", "family", "role", "chunk_type", "ubicacion", "section_ref", "page",
    "text", "raw_text", "token_count", "cited_clauses", "specific_keys", "generic_keys", *META_FIELDS,
]
_SELECT_LEGACY = _SELECT[:15]  # índices creados antes de los metadatos v1.4 (sin --recreate)


def _azure_query(client, *, text: str | None, qvec: np.ndarray | None, w_vec: float, top: int,
                 filters: dict) -> list:
    from azure.search.documents.models import VectorizedQuery

    vq = None
    if qvec is not None and w_vec > 0:
        vq = [VectorizedQuery(vector=qvec.tolist(), k_nearest_neighbors=max(CANDIDATES, top), fields="vector",
                              weight=w_vec)]
    kw = {"search_text": text, "vector_queries": vq, "filter": _odata(filters), "top": top}
    try:
        return list(client.search(select=_SELECT, **kw))
    except Exception as exc:  # índice antiguo sin los campos nuevos: se lee con el esquema viejo
        if "select" not in str(exc).lower() and "field" not in str(exc).lower():
            raise
        return list(client.search(select=_SELECT_LEGACY, **kw))


def _azure_search(query: str, qvec: np.ndarray | None, top_k: int, filters: dict,
                  model: str | None = None, profile: Profile | None = None, bm_query: str | None = None,
                  union: int = 0) -> list[SearchHit]:
    """Híbrido de Azure con el peso del vector relativo al texto (w_vec / w_bm25).
    `union`>0: dos consultas (solo BM25 y solo vector) y se devuelve la unión, como en el índice local."""
    prof = profile or PROFILES[DEFAULT_PROFILE]
    client = _azure_client(model)
    text = bm_query or query
    if union:
        seen: dict[str, dict] = {}
        lex = _azure_query(client, text=text, qvec=None, w_vec=0, top=union, filters=filters) if prof.w_bm25 > 0 else []
        vec = _azure_query(client, text=None, qvec=qvec, w_vec=1.0, top=union, filters=filters) if prof.w_vec > 0 else []
        fused: dict[str, float] = defaultdict(float)
        for w, ranking in ((prof.w_bm25, lex), (prof.w_vec, vec)):
            for rank, r in enumerate(ranking):
                seen.setdefault(r["id"], dict(r))
                fused[r["id"]] += w / (prof.rrf_k + rank + 1)
        order = sorted(fused.items(), key=lambda x: -x[1])
        return [SearchHit(chunk=RAGChunk.from_search_doc(seen[i]), score=round(s, 6), backend="azure")
                for i, s in order]
    w_rel = prof.w_vec / prof.w_bm25 if prof.w_bm25 > 0 else 1.0
    results = _azure_query(client, text=text if prof.w_bm25 > 0 else None, qvec=qvec, w_vec=w_rel, top=top_k,
                           filters=filters)
    return [SearchHit(chunk=RAGChunk.from_search_doc(dict(r)), score=float(r["@search.score"]), backend="azure")
            for r in results]


# =============================================================================== API
def search(
    query: str,
    top_k: int = 5,
    *,
    role: Filter = None,
    doc_code: Filter = None,
    chunk_type: Filter = None,
    family: Filter = None,
    task: str | None = None,
    backend: str | None = None,
    rerank: bool = True,
    model: str | None = None,
    vigente: bool | None = None,
    subsistema: Filter = None,
    profile: str | Profile | None = None,
    **extra_filters: Filter | bool,
) -> list[SearchHit]:
    """Búsqueda híbrida (palabras + significado) con filtros por metadatos. Nunca lanza excepción.

    Cada filtro admite un valor o una lista, p. ej. doc_code=["STD-SEC-001", "LISTA-DOC"]
    para buscar solo en las versiones vigentes.

    `model`: modelo de embeddings (y por tanto índice) a consultar; por defecto RAG_EMBED_MODEL.
    `vigente=True` deja solo documentos vigentes según LISTA-DOC (la normativa no lleva el campo: no filtrar
    a la vez por role="normativa"). `extra_filters`: cualquier otro campo de META_FIELDS (sistema="OPC"…).

    `profile`: hibrido (por defecto, el de siempre) | elemento | norma | cruce — pesos BM25/vector, unión de
    candidatos para el reranker y puente de idioma (ver PROFILES).

    Con rerank=True se traen RERANK_POOL candidatos (o la unión de RERANK_POOL por rama si el perfil lo pide)
    y Cohere los reordena; el score pasa a ser la relevancia del reranker (0-1). Si falla, queda la fusión.
    """
    prof = get_profile(profile)
    pool = max(RERANK_POOL, top_k) if rerank else top_k
    filters = _filters(role=role, doc_code=doc_code, chunk_type=chunk_type, family=family, vigente=vigente,
                       subsistema=subsistema, **extra_filters)
    hits = _retrieve(query, pool, filters, task=task, backend=backend, model=model, profile=prof,
                     union=pool if (rerank and prof.union) else 0)
    if not rerank or len(hits) <= 1:
        return hits[:top_k]
    from .reranker import rerank as _rerank

    order = _rerank(query, [h.chunk.text for h in hits], top_n=top_k)
    if order is None:
        return hits[:top_k]
    return [hits[i].model_copy(update={"score": round(s, 4), "backend": f"{hits[i].backend}+rerank"})
            for i, s in order[:top_k]]


def _retrieve(query: str, top_k: int, filters: dict, *, task: str | None, backend: str | None,
              model: str | None = None, profile: Profile | None = None, union: int = 0) -> list[SearchHit]:
    from .embedder import embed_model

    model = model or embed_model()
    prof = profile or PROFILES[DEFAULT_PROFILE]
    bm_query = None
    if prof.bridge:
        from .glossary import expand_en

        bm_query = expand_en(query)
    mode = (backend or env("RAG_BACKEND") or "auto").lower()

    try:
        from .embedder import embed_query

        qvec = embed_query(query, task, model=model) if task else embed_query(query, model=model)
    except Exception as exc:  # sin embeddings → solo palabras clave
        log.warning("search: embeddings no disponibles (%s); solo BM25", type(exc).__name__)
        qvec = None

    if mode in ("auto", "azure") and model not in _azure_down:
        try:
            return _azure_search(query, qvec, top_k, filters, model, prof, bm_query, union)
        except Exception as exc:
            log.warning("search: Azure AI Search no disponible (%s: %s) → índice local",
                        type(exc).__name__, str(exc)[:120])
            if mode == "auto":
                _azure_down.add(model)
            else:
                return []

    idx = _local_index(model)
    return idx.search(query, qvec, top_k, filters, prof, bm_query, union) if idx else []


_RULE_TYPE_RE = re.compile(r"\[(IR|AMC|GM)\]")
NORM_TASK = (
    "Dado un hallazgo de auditoría en español, recupera el punto de EASA Part-IS (IS.I.OR) "
    "en inglés que establece la obligación aplicable"
)


def search_norm(query: str, top_k: int = 5, *, model: str | None = None, rerank: bool = True,
                backend: str | None = None, profile: str | Profile = "norma") -> list[NormClause]:
    """Puntos de Part-IS más relevantes para la consulta (dedup por point_id)."""
    by_point = {c.point_id: c for c in _all_clauses()}
    out: dict[str, NormClause] = {}
    for h in search(query, top_k=top_k * 3, role="normativa", task=NORM_TASK, model=model, rerank=rerank,
                    backend=backend, profile=profile):
        c = h.chunk
        point = c.ubicacion
        if point in out:
            continue
        if point in by_point:
            out[point] = by_point[point]
        else:
            m = _RULE_TYPE_RE.search(c.raw_text)
            clause_id = c.section_ref or (c.cited_clauses[0] if c.cited_clauses else point)
            out[point] = NormClause(
                clause_id=clause_id, point_id=point, rule_type=m.group(1) if m else "IR",
                title="", text=c.raw_text, parent_id=None,
            )
        if len(out) >= top_k:
            break
    if out:
        return list(out.values())

    # Fallback léxico sobre easa_clauses.json si no hay chunks de normativa indexados
    terms = {t for t in query.lower().split() if len(t) > 3}
    scored = [(sum(t in c.text.lower() for t in terms), c) for c in _all_clauses()]
    return [c for s, c in sorted(scored, key=lambda x: -x[0]) if s > 0][:top_k]


def amc_guidance(query: str, clause_ids: list[str] | set[str], top_k: int = 3) -> list[RAGChunk]:
    """AMC/GM de las cláusulas indicadas más relevantes para la consulta (búsqueda semántica + BM25).

    Pensado para el verificador: el texto IR ya va completo en el prompt; esto añade la orientación
    interpretativa (no vinculante) que mejor encaja con el hallazgo. Nunca lanza excepción → [] si falla.
    """
    wanted = set(clause_ids)
    if not wanted or not query.strip():
        return []
    try:
        hits = search(query, top_k=top_k * 8, role="normativa", task=NORM_TASK, rerank=False, profile="norma")
    except Exception as exc:  # noqa: BLE001
        log.warning("amc_guidance: búsqueda no disponible (%s)", type(exc).__name__)
        return []
    out: list[RAGChunk] = []
    seen: set[str] = set()
    for h in hits:
        c = h.chunk
        m = _RULE_TYPE_RE.search(c.raw_text or c.text)
        clause = c.section_ref or (c.cited_clauses[0] if c.cited_clauses else "")
        if clause not in wanted or not m or m.group(1) == "IR" or c.ubicacion in seen:
            continue
        seen.add(c.ubicacion)
        out.append(c)
        if len(out) >= top_k:
            break
    return out
