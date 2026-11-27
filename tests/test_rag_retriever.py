"""Pruebas offline del buscador local (sin Databricks ni Azure)."""
import numpy as np

from rag.chunker import RAGChunk
from rag.retriever import _LocalIndex, _odata


def _chunk(cid, doc, text, role="estandar"):
    return RAGChunk(chunk_id=cid, doc_code=doc, family="02_x", role=role, chunk_type="section",
                    ubicacion="§1", text=text, raw_text=text)


def _index():
    chunks = [
        _chunk("a", "STD-SEC-001", "Longitud mínima de contraseña: 14 caracteres"),
        _chunk("b", "STD-SEC-001-V2", "Longitud mínima de contraseña: 8 caracteres"),
        _chunk("c", "SRS-SEC-C2L", "Cifrado de datos en reposo con AES-256", role="auditado"),
    ]
    vecs = np.eye(3, dtype=np.float32)
    return _LocalIndex(chunks, vecs)


def test_bm25_sin_acentos_encuentra_el_chunk():
    hits = _index().search("contrasena minima", None, 3, {})
    assert {h.chunk.chunk_id for h in hits} == {"a", "b"}


def test_filtro_lista_solo_vigentes():
    hits = _index().search("contraseña", None, 3, {"doc_code": ["STD-SEC-001"]})
    assert [h.chunk.chunk_id for h in hits] == ["a"]


def test_vector_y_filtro_por_role():
    hits = _index().search("algo sin palabras comunes", np.array([0, 0, 1], dtype=np.float32), 3,
                           {"role": "auditado"})
    assert [h.chunk.chunk_id for h in hits] == ["c"]


def test_odata():
    assert _odata({"role": "estandar"}) == "role eq 'estandar'"
    assert _odata({"doc_code": ["B", "A"]}) == "search.in(doc_code, 'B|A', '|')"


def test_indice_de_otro_modelo_cae_a_bm25():
    """Si los vectores del índice no casan con la consulta (otro modelo), se ignora la rama vectorial."""
    idx = _LocalIndex(_index().chunks, np.zeros((3, 0), dtype=np.float32))
    hits = idx.search("contraseña", np.ones(4, dtype=np.float32), 3, {})
    assert {h.chunk.chunk_id for h in hits} == {"a", "b"}


def _patch_retrieve(monkeypatch, order):
    import rag.reranker as rr
    import rag.retriever as rt

    hits = _index().search("contraseña cifrado", None, 3, {})
    monkeypatch.setattr(rt, "_retrieve", lambda *a, **k: hits)
    monkeypatch.setattr(rr, "rerank", lambda q, docs, top_n=None: order)
    return rt, hits


def test_rerank_reordena(monkeypatch):
    rt, hits = _patch_retrieve(monkeypatch, [(1, 0.9), (0, 0.2)])
    out = rt.search("x", top_k=2)
    assert [h.chunk.chunk_id for h in out] == [hits[1].chunk.chunk_id, hits[0].chunk.chunk_id]
    assert out[0].score == 0.9 and out[0].backend.endswith("+rerank")


def test_rerank_caido_mantiene_orden(monkeypatch):
    rt, hits = _patch_retrieve(monkeypatch, None)
    out = rt.search("x", top_k=2)
    assert [h.chunk.chunk_id for h in out] == [h.chunk.chunk_id for h in hits[:2]]


# ------------------------------------------------------------------ RAG en el verificador (AMC/GM)
def _norm_chunk(point, clause, rule_type):
    raw = f"{point} [{rule_type}] — título\ntexto de {point}"
    return RAGChunk(chunk_id=point.replace(".", "_").replace("(", "_").replace(")", "") + rule_type,
                    doc_code="EASA-PART-IS", family="normativa", role="normativa", chunk_type="clause",
                    ubicacion=point, section_ref=clause, text=raw, raw_text=raw, cited_clauses=[clause])


def test_amc_guidance_solo_amc_gm_de_la_clausula(monkeypatch):
    import rag.retriever as rt
    from rag.retriever import SearchHit

    chunks = [_norm_chunk("IS.I.OR.230", "IS.I.OR.230", "IR"),
              _norm_chunk("IS.I.OR.230(a)", "IS.I.OR.230", "AMC"),
              _norm_chunk("IS.I.OR.205(a)", "IS.I.OR.205", "AMC"),
              _norm_chunk("IS.I.OR.230(c)", "IS.I.OR.230", "GM")]
    hits = [SearchHit(chunk=c, score=1.0, backend="local") for c in chunks]
    monkeypatch.setattr(rt, "search", lambda *a, **k: hits)
    got = rt.amc_guidance("notificación de incidentes", ["IS.I.OR.230"], top_k=3)
    assert [c.ubicacion for c in got] == ["IS.I.OR.230(a)", "IS.I.OR.230(c)"]
    assert rt.amc_guidance("x", []) == []


def test_amc_guidance_no_lanza_si_falla_la_busqueda(monkeypatch):
    import rag.retriever as rt

    def boom(*a, **k):
        raise RuntimeError("sin red")

    monkeypatch.setattr(rt, "search", boom)
    assert rt.amc_guidance("algo", ["IS.I.OR.230"]) == []


def test_embed_model_solo_azure(monkeypatch):
    """Sin RAG_EMBED_MODEL: text-embedding-3-large (Azure). Un modelo de Databricks se rechaza sin llamar."""
    import pytest

    import rag.embedder as em

    monkeypatch.setattr(em, "env", lambda k: None)
    assert em.embed_model() == em.DEFAULT_MODEL == "text-embedding-3-large"
    monkeypatch.setattr(em, "env", lambda k: {"RAG_EMBED_MODEL": "text-embedding-3-small"}.get(k))
    assert em.embed_model() == "text-embedding-3-small"
    with pytest.raises(em.EmbedConfigError):
        em._call_model(["x"], "databricks-qwen3-embedding-0-6b")


def test_error_de_configuracion_no_se_reintenta(monkeypatch):
    import pytest

    import rag.embedder as em

    calls = []

    def fail(texts, model, input_type="document"):
        calls.append(1)
        raise em.EmbedConfigError("Falta AZURE_OPENAI_ENDPOINT")

    monkeypatch.setattr(em, "_call_model", fail)
    with pytest.raises(em.EmbedConfigError):
        em._embed_batch(["x"], "text-embedding-3-large")
    assert len(calls) == 1


def test_verificador_sin_rag_no_busca():
    from types import SimpleNamespace

    from agents.verifier import amc_text

    assert amc_text([], SimpleNamespace(rag=False, norm={})) == "(no disponible)"


def test_filtro_booleano_local_y_odata():
    idx = _index()
    idx.chunks[0].vigente = True
    idx.chunks[1].vigente = False
    hits = idx.search("contraseña", None, 3, {"vigente": True})
    assert [h.chunk.chunk_id for h in hits] == ["a"]
    assert _odata({"vigente": False, "role": "estandar"}) == "vigente eq false and role eq 'estandar'"


def test_indice_local_por_modelo(monkeypatch, tmp_path):
    import rag.indexer as ix

    monkeypatch.setattr(ix, "load_config", lambda: type("C", (), {"path": lambda self, p: tmp_path,
                                                                   "paths": type("P", (), {"cache_dir": "."})()})())
    a, b = ix.local_index_dir("text-embedding-3-large"), ix.local_index_dir("embed-v-4-0")
    assert a != b and a.name == "text-embedding-3-large"


def test_cohere_distingue_documento_y_consulta(monkeypatch):
    import rag.embedder as em

    seen = []

    def fake(texts, model, input_type):
        seen.append(input_type)
        return [[1.0, 0.0] for _ in texts]

    monkeypatch.setattr(em, "_call_cohere", fake)
    monkeypatch.setattr(em, "_cache", lambda: type("C", (), {"get": lambda s, k: None, "put": lambda s, k, v: None})())
    assert em.provider("embed-v-4-0") == "cohere" and em.provider("text-embedding-3-large") == "azure_openai"
    em.embed_texts(["doc"], model="embed-v-4-0")
    em.embed_query("consulta", model="embed-v-4-0")
    assert seen == ["document", "query"]


def test_perfil_pesos_y_union():
    """Con peso 0 en el vector manda BM25; la unión devuelve los candidatos de ambas ramas."""
    from rag.retriever import Profile

    idx = _index()
    qv = np.array([0, 0, 1], dtype=np.float32)  # el vector apunta a «c»; BM25 a «a»/«b»
    solo_bm25 = idx.search("contraseña", qv, 3, {}, Profile(w_bm25=1, w_vec=0))
    assert {h.chunk.chunk_id for h in solo_bm25} == {"a", "b"}
    solo_vec = idx.search("contraseña", qv, 1, {}, Profile(w_bm25=0, w_vec=1))
    assert [h.chunk.chunk_id for h in solo_vec] == ["c"]
    union = idx.search("contraseña", qv, 1, {}, Profile(union=True), union=2)
    assert {"c"} <= {h.chunk.chunk_id for h in union} and len(union) >= 2


def test_puente_de_idioma():
    from rag.glossary import expand_en

    q = expand_en("No se exige evaluación de riesgos ni notificación a la autoridad competente")
    assert "risk assessment" in q and "competent authority" in q
    assert expand_en("texto sin términos") == "texto sin términos"


def test_perfil_por_defecto_es_el_de_siempre():
    from rag.retriever import PROFILES, get_profile

    assert get_profile(None) == PROFILES["hibrido"]
    assert get_profile(None).w_bm25 == get_profile(None).w_vec and not get_profile(None).union


def test_hermanos_solo_si_se_activa(monkeypatch):
    from types import SimpleNamespace

    import agents.rag_context as rc

    prompt = "cabecera\nDocumento:\n<<<\ntexto\n>>>"
    doc = SimpleNamespace(doc_code="SRS-X", family="01_especificaciones")
    monkeypatch.setattr(rc, "sibling_context", lambda d, b: "Fragmentos de OTROS documentos…\n[SRS-Y · §3]\nalgo")
    monkeypatch.delenv("RAG_SIBLINGS", raising=False)
    assert rc.with_siblings(prompt, doc, []) == prompt  # apagado: el prompt no cambia (misma caché que antes)
    monkeypatch.setenv("RAG_SIBLINGS", "1")
    out = rc.with_siblings(prompt, doc, [])
    assert out.index("[SRS-Y · §3]") < out.index("Documento:\n<<<") and out.endswith("texto\n>>>")
