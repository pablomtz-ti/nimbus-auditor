"""Capa fina de orquestación con LangGraph sobre el pipeline existente (no lo sustituye).

    python -m agents.graph --parsed data/extraccion/docs --output out/grafo/respuestas.csv            # = run_audit
    python -m agents.graph --parsed data/extraccion/docs --comite --output out/grafo_comite/respuestas.csv
    python -m agents.graph --parsed data/extraccion/docs --only SRS-SEC-C2L --comite --revision        # demo HITL
    python -m agents.graph --mermaid out/grafo_agentes.md                                        # diagrama

Cada nodo llama a la MISMA función que agents/pipeline.py, en el mismo orden y con las mismas condiciones:
en modo lotes y con verificador único el resultado es idéntico al de run_audit (lo comprueba
tests/test_graph.py). Lo que añade el grafo:
  - enrutador explícito y trazable (por qué se activa o se salta cada agente, en `traza`);
  - comité de expertos verificadores por mayoría (--comite → agents/committee.py);
  - revisión humana opcional (--revision): el grafo se detiene con `interrupt()` y se reanuda con las
    decisiones; nunca en la ejecución que puntúa (allí no hay nadie a quien preguntar);
  - diagrama Mermaid generado desde el grafo real.
El estado solo guarda hallazgos (serializables); corpus, reglas y opciones viajan en `config["configurable"]`.
"""
from __future__ import annotations

import argparse
import logging
import sys
import time
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import UTC, datetime
from pathlib import Path
from typing import TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

from shared.schemas import Finding, Status
from shared.timing import timed

from . import committee, doc_auditor, rule_guard, std_comparator, verifier, vision_auditor
from .pipeline import RULES_ONLY_FAMILIES, AuditOptions, _safe
from .rules import run_rules

log = logging.getLogger(__name__)

AGENTS = ["reglas", "comparador_std", "auditor_prosa", "auditor_figuras", "comite_verificador", "validador",
          "revision_humana"]


class AuditState(TypedDict, total=False):
    doc_code: str
    ruta: dict[str, bool]          # agente → se ejecuta
    hallazgos: list[Finding]       # reglas + comparador STD (deterministas: no se verifican)
    candidatos: list[Finding]      # auditor de prosa + figuras (pasan por verificación)
    resultado: list[Finding]       # tras el validador
    traza: list[str]               # explicabilidad del recorrido


def _cfg(config) -> dict:
    return config["configurable"]


def _doc(state, config):
    return _cfg(config)["ctx"].doc(state["doc_code"])


# ------------------------------------------------------------------ nodos
def enrutador(state: AuditState, config) -> AuditState:
    c = _cfg(config)
    opts: AuditOptions = c["opts"]
    doc = _doc(state, config)
    ruta = {
        "reglas": True,
        "comparador_std": opts.llm,
        "auditor_prosa": opts.llm and doc.family not in RULES_ONLY_FAMILIES,
        "auditor_figuras": opts.llm and opts.vision and bool(doc.figures),
        "comite_verificador": False,  # se fija abajo: solo si algún auditor produce candidatos
        "validador": True,
        "revision_humana": bool(c.get("revision")),
    }
    ruta["comite_verificador"] = opts.llm and opts.verify and (ruta["auditor_prosa"] or ruta["auditor_figuras"])
    why = {
        "comparador_std": "sin LLM" if not opts.llm else "requisitos con cifras frente al STD vigente",
        "auditor_prosa": ("sin LLM" if not opts.llm else
                          f"familia {doc.family}: solo reglas" if doc.family in RULES_ONLY_FAMILIES else
                          "documento completo + Part-IS"),
        "auditor_figuras": ("sin LLM" if not opts.llm else "visión desactivada" if not opts.vision else
                            f"{len(doc.figures)} figuras" if doc.figures else "sin figuras"),
        "comite_verificador": ("sin LLM/verificación" if not (opts.llm and opts.verify) else
                               f"comité {', '.join(committee.experts())}" if c.get("comite") else "verificador único"),
    }
    traza = [f"enrutador: {a} {'✓' if on else '✗'}" + (f" ({why[a]})" if a in why else "") for a, on in ruta.items()]
    return {"ruta": ruta, "hallazgos": [], "candidatos": [], "traza": traza}


def reglas(state: AuditState, config) -> AuditState:
    doc = _doc(state, config)
    c = _cfg(config)
    with timed("rules", doc=doc.doc_code):
        found = _safe("rules", run_rules, doc, c["ctx"])
    with timed("rule_guard", doc=doc.doc_code):  # igual que pipeline.audit_document
        found = _safe("rule_guard", rule_guard.guard, found, doc, c["ctx"], c["opts"].llm) or found
    held = sum(f.status != Status.DEFECTO for f in found)
    return {"hallazgos": found, "traza": state["traza"] + [f"reglas: {len(found)} hallazgos"
                                                           + (f" ({held} retenidos por regla en masa)" if held else "")]}


def comparador_std(state: AuditState, config) -> AuditState:
    doc = _doc(state, config)
    with timed("std_comparator", doc=doc.doc_code):
        found = _safe("std_comparator", std_comparator.compare, doc, _cfg(config)["ctx"])
    return {"hallazgos": state["hallazgos"] + found, "traza": state["traza"] + [f"comparador_std: {len(found)}"]}


def auditor_prosa(state: AuditState, config) -> AuditState:
    c, doc = _cfg(config), _doc(state, config)
    with timed("doc_auditor", doc=doc.doc_code):
        found = _safe("doc_auditor", doc_auditor.audit, doc, c["ctx"], c["opts"].auditor_pool, state["hallazgos"])
    return {"candidatos": state["candidatos"] + found, "traza": state["traza"] + [f"auditor_prosa: {len(found)} candidatos"]}


def auditor_figuras(state: AuditState, config) -> AuditState:
    doc = _doc(state, config)
    with timed("vision", doc=doc.doc_code):
        found = _safe("vision", vision_auditor.audit, doc, _cfg(config)["ctx"])
    return {"candidatos": state["candidatos"] + found, "traza": state["traza"] + [f"auditor_figuras: {len(found)} candidatos"]}


def comite_verificador(state: AuditState, config) -> AuditState:
    c, doc = _cfg(config), _doc(state, config)
    cands = state["candidatos"]
    if not cands:
        return {"traza": state["traza"] + ["verificación: sin candidatos"]}
    fn = committee.verify if c.get("comite") else verifier.verify
    with timed("verifier", doc=doc.doc_code, n=len(cands)):
        cands = fn(cands, doc, c["ctx"], only_below=c["opts"].verify_only_below)
    ok = sum(f.verifier_verdict == "confirmado" for f in cands)
    modo = "comité" if c.get("comite") else "único"
    return {"candidatos": cands, "traza": state["traza"] + [f"verificación ({modo}): {ok}/{len(cands)} confirmados"]}


def validador(state: AuditState, config) -> AuditState:
    from verify import validate

    res = validate(state["hallazgos"] + state["candidatos"], _cfg(config)["ctx"])
    n = sum(f.status == Status.DEFECTO for f in res)
    return {"resultado": res, "traza": state["traza"] + [f"validador: {n} defectos de {len(res)}"]}


def revision_humana(state: AuditState, config) -> AuditState:
    """Pausa: presenta los hallazgos dudosos (REVISAR, no deterministas) y aplica la decisión humana."""
    res = state["resultado"]
    pend = [f for f in res if f.status == Status.REVISAR and f.source != "rule"]
    if not pend:
        return {"traza": state["traza"] + ["revisión humana: nada pendiente"]}
    decisions: dict[str, str] = interrupt({
        "doc_code": state["doc_code"],
        "pendientes": [{"finding_id": f.finding_id, "ubicacion": f.ubicacion, "tipo": f.tipo.value,
                        "clausula": f.clausula, "justificacion": f.justificacion, "cita": f.evidence_quote,
                        "confianza": f.confidence, "verificador": f.verifier_verdict, "notas": f.notes[-4:]}
                       for f in pend],
    })
    n_ok = n_no = 0
    for f in pend:
        d = (decisions or {}).get(f.finding_id)
        if d == "aceptar":
            f.status, n_ok = Status.DEFECTO, n_ok + 1
            f.notes.append("revisión humana: aceptado")
        elif d == "rechazar":
            f.status, n_no = Status.DESCARTADO, n_no + 1
            f.notes.append("revisión humana: rechazado")
    resumen = f"revisión humana: {n_ok} aceptados, {n_no} rechazados, {len(pend) - n_ok - n_no} sin decidir"
    return {"resultado": res, "traza": state["traza"] + [resumen]}


# ------------------------------------------------------------------ grafo
# Transiciones posibles (solo estas: el diagrama refleja el flujo real, no «todos con todos»).
TRANSITIONS: dict[str, list[str]] = {
    "reglas": ["comparador_std", "validador"],                                  # sin LLM → validador directo
    "comparador_std": ["auditor_prosa", "auditor_figuras", "validador"],        # registros: solo reglas + STD
    "auditor_prosa": ["auditor_figuras", "comite_verificador", "validador"],
    "auditor_figuras": ["comite_verificador", "validador"],
    "validador": ["revision_humana", END],                                      # revisión humana solo en demo
}


def _route(after: str):
    """Arista condicional: el siguiente agente activo de la ruta entre las transiciones permitidas."""
    order = AGENTS[AGENTS.index(after) + 1:]
    allowed = TRANSITIONS[after]

    def route(state: AuditState) -> str:
        nxt = next((a for a in order if state["ruta"].get(a)), END)
        if nxt not in allowed:  # no debería ocurrir: el enrutador solo activa rutas coherentes
            raise RuntimeError(f"transición no prevista {after} → {nxt}")
        return nxt

    return route


def build_graph(checkpointer=None):
    g = StateGraph(AuditState)
    g.add_node("enrutador", enrutador)
    for name in AGENTS:
        g.add_node(name, globals()[name])
    g.add_edge(START, "enrutador")
    g.add_edge("enrutador", "reglas")
    for node, targets in TRANSITIONS.items():
        g.add_conditional_edges(node, _route(node), targets)
    g.add_edge("comite_verificador", "validador")
    g.add_edge("revision_humana", END)
    return g.compile(checkpointer=checkpointer)


def audit_document_graph(doc, ctx, opts: AuditOptions, *, comite: bool = False) -> list[Finding]:
    """Equivalente a validate(audit_document(...)) en modo lotes (sin revisión humana)."""
    out = build_graph().invoke({"doc_code": doc.doc_code},
                               config={"configurable": {"ctx": ctx, "opts": opts, "comite": comite}})
    return out["resultado"]


# ------------------------------------------------------------------ CLI
def _ask_human(payload: dict) -> dict[str, str]:
    print(f"\n=== Revisión humana · {payload['doc_code']} · {len(payload['pendientes'])} hallazgos dudosos ===")
    decisions = {}
    for i, p in enumerate(payload["pendientes"], 1):
        print(f"\n[{i}] {p['ubicacion']} · {p['tipo']} · {p['clausula']} · confianza {p['confianza']:.2f}"
              f" · verificador: {p['verificador']}\n    {p['justificacion']}\n    cita: «{p['cita'][:200]}»")
        for n in p["notas"]:
            print(f"    {n}")
        a = input("    ¿[a]ceptar / [r]echazar / [Enter] dejar pendiente? ").strip().lower()
        if a.startswith("a"):
            decisions[p["finding_id"]] = "aceptar"
        elif a.startswith("r"):
            decisions[p["finding_id"]] = "rechazar"
    return decisions


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Auditoría como grafo LangGraph (comité de expertos + revisión humana)")
    p.add_argument("--parsed", type=Path, nargs="+", help="JSON ya parseados, una o varias carpetas (como run_audit --parsed)")
    p.add_argument("--input", type=Path, help="Carpeta de PDFs (extracción completa)")
    p.add_argument("--output", type=Path, default=Path("out/grafo/respuestas.csv"))
    p.add_argument("--only", nargs="*", default=None)
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--comite", action="store_true", help="Verificación por comité de expertos (mayoría)")
    p.add_argument("--revision", action="store_true", help="Revisión humana interactiva de los dudosos")
    p.add_argument("--no-llm", action="store_true")
    p.add_argument("--no-vision", action="store_true")
    p.add_argument("--no-verify", action="store_true")
    p.add_argument("--no-rag", action="store_true")
    p.add_argument("--mermaid", type=Path, help="Escribe el diagrama del grafo (Mermaid) y termina si no hay corpus")
    a = p.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

    if a.mermaid:
        a.mermaid.parent.mkdir(parents=True, exist_ok=True)
        a.mermaid.write_text("```mermaid\n" + build_graph().get_graph().draw_mermaid() + "```\n", encoding="utf-8")
        print(f"diagrama → {a.mermaid}")
        if not (a.parsed or a.input):
            return 0

    from langgraph.checkpoint.memory import InMemorySaver

    import run_audit
    from rag import load_corpus_rules, load_norm_map
    from shared.config import load_config
    from shared.schemas import AuditTrace, DocRun
    from verify import ResultWriter

    from . import build_context

    cfg = load_config()
    guard = run_audit.DeadlineGuard(cfg.budget)
    if a.parsed:
        docs = run_audit.load_parsed_dirs(a.parsed)
    else:
        from extraction import parse_corpus

        docs = parse_corpus(a.input, workers=cfg.concurrency.extraction_workers)
    rules = load_corpus_rules(docs)
    ctx = build_context(docs, rules, load_norm_map())
    if not a.no_llm and not a.no_rag:  # igual que run_audit: índice de Part-IS para las AMC/GM del verificador
        try:
            from rag import ensure_norm_index

            info = ensure_norm_index()
            ctx.rag = info.get("status") in ("built", "reused")
            log.info("índice RAG de Part-IS %s", info)
        except Exception as e:  # noqa: BLE001
            log.warning("índice RAG no disponible (%r); verificación sin AMC/GM", e)
    trace = AuditTrace(run_id=uuid.uuid4().hex[:8], started_at=datetime.now(UTC).isoformat(),
                       input_dir=" ".join(map(str, a.parsed)) if a.parsed else str(a.input), corpus_rules=rules)
    writer = ResultWriter(a.output, trace, a.output.with_name("audit_traces.json"))
    graph = build_graph(checkpointer=InMemorySaver() if a.revision else None)

    def run_one(doc):
        t0 = time.perf_counter()
        conf = {"configurable": {"ctx": ctx, "opts": guard.options(a), "comite": a.comite, "revision": a.revision,
                                 "thread_id": f"{doc.doc_code}-{uuid.uuid4().hex[:6]}"}}
        out = graph.invoke({"doc_code": doc.doc_code}, config=conf)
        while a.revision and out.get("__interrupt__"):  # el grafo espera a la persona
            out = graph.invoke(Command(resume=_ask_human(out["__interrupt__"][0].value)), config=conf)
        found = out["resultado"]
        for line in out["traza"]:
            log.debug("%s · %s", doc.doc_code, line)
        run = DocRun(doc_code=doc.doc_code, family=doc.family, seconds=round(time.perf_counter() - t0, 2),
                     n_defecto=sum(f.status == Status.DEFECTO for f in found),
                     n_revisar=sum(f.status == Status.REVISAR for f in found))
        return run, found, out["traza"]

    queue = run_audit.order_docs(docs, cfg, a.only)
    workers = 1 if a.revision else max(1, a.workers)  # la revisión es interactiva: de uno en uno
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for i, fut in enumerate(as_completed([pool.submit(run_one, d) for d in queue]), 1):
            run, found, traza = fut.result()
            trace.docs.append(run)
            writer.add(found)
            log.info("[%d/%d] %s · %d defectos · %d revisar · %.1fs · %s", i, len(queue), run.doc_code, run.n_defecto,
                     run.n_revisar, run.seconds, " → ".join(t.split(":")[0] for t in traza if not t.startswith("enrutador")))
    trace.total_seconds = round(guard.elapsed(), 1)
    writer.flush()
    log.info("Fin: %d defectos → %s (%.0fs)", len(writer.defects()), a.output, trace.total_seconds)
    return 0


if __name__ == "__main__":
    sys.exit(main())
