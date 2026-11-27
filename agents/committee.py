"""Comité de expertos verificadores: varios modelos de familias distintas votan cada candidato LLM.

Mismo prompt y mismo esquema que el verificador único (agents/verifier.py, que no se toca): cada experto es
un pool de config.yaml con UN endpoint (COMITE_*), así nadie hereda el reparto ni el respaldo de otro.

Decisión por mayoría de los expertos que responden:
    confirmados > refutados  → «confirmado»     refutados ≥ confirmados → «refutado»
    menos de QUORUM respuestas → «no_verificado» (queda en REVISAR: nunca se publica sin quórum)
Cada voto queda en `notes` (explicabilidad: quién votó qué y por qué).
Las reglas deterministas no pasan por el comité (igual que con el verificador único).
"""
from __future__ import annotations

import logging
from concurrent.futures import ThreadPoolExecutor

from shared.config import load_config
from shared.llm_gateway import get_gateway
from shared.schemas import Finding, ParsedDocument, Status

from . import verifier
from .doc_auditor import load_prompt, norm_text, std_params_text
from .verifier import BATCH, Verdicts, _cand_text

log = logging.getLogger(__name__)
PREFIX = "COMITE_"
QUORUM = 2


def experts() -> list[str]:
    """Pools COMITE_* de config.yaml que tienen algún endpoint habilitado."""
    cfg = load_config()
    enabled = {n for n, e in cfg.endpoints.items() if e.enabled}
    return [p for p, eps in cfg.pools.items() if p.startswith(PREFIX) and set(eps) & enabled]


def _prompt(batch: list[Finding], doc: ParsedDocument, ctx) -> str:
    clauses = sorted({f.clausula for f in batch if f.clausula in ctx.norm})
    prompt = load_prompt("verify_documento")
    fields = {"doc_code": doc.doc_code, "std_params": std_params_text(ctx), "norm_text": norm_text(ctx, clauses),
              "doc_text": verifier._context(doc, batch), "candidates": _cand_text(batch)}
    if hasattr(verifier, "amc_text"):  # mismo prompt que el verificador único (AMC/GM del RAG si está activo)
        fields["amc_text"] = verifier.amc_text(batch, ctx)
    for k, v in fields.items():
        prompt = prompt.replace("{" + k + "}", v)
    from . import rag_context

    return rag_context.with_siblings(prompt, doc, batch)  # igual que el verificador único


def _ask(expert: str, prompt: str, n: int) -> tuple[str, dict[int, tuple[str, str]]]:
    """→ (modelo, {índice: (veredicto, motivo)}); {} si el experto no responde (se abstiene)."""
    try:
        res = get_gateway().chat(expert, [{"role": "user", "content": prompt}], schema=Verdicts, max_tokens=3000,
                                 timeout=180)
    except Exception as e:  # noqa: BLE001 — un experto caído se abstiene, no tumba el comité
        log.warning("comité: %s no responde (%r)", expert, e)
        return expert, {}
    votes = {v.index: (v.verdict, v.motivo) for v in (res.parsed.items if res.parsed else []) if 0 <= v.index < n}
    return res.model, votes


def decide(votes: list[str]) -> str:
    yes, no = votes.count("confirmado"), votes.count("refutado")
    if yes + no < QUORUM:
        return "no_verificado"
    return "confirmado" if yes > no else "refutado"


def _committee_batch(batch: list[Finding], doc: ParsedDocument, ctx, panel: list[str]) -> None:
    prompt = _prompt(batch, doc, ctx)
    with ThreadPoolExecutor(max_workers=len(panel)) as pool:
        answers = list(pool.map(lambda e: _ask(e, prompt, len(batch)), panel))
    for i, f in enumerate(batch):
        cast = [(model, v[i]) for model, v in answers if i in v]
        verdict = decide([vv for _, (vv, _) in cast])
        f.verifier_verdict = verdict
        f.verifier_model = "comité(" + ", ".join(m for m, _ in cast) + ")"
        yes = sum(vv == "confirmado" for _, (vv, _) in cast)
        f.notes.append(f"comité: {yes}/{len(cast)} confirman → {verdict}")
        f.notes += [f"  {m}: {vv} — {mot[:160]}" for m, (vv, mot) in cast]


def verify(candidates: list[Finding], doc: ParsedDocument, ctx, only_below: float | None = None,
           panel: list[str] | None = None) -> list[Finding]:
    """Misma firma que verifier.verify (sustituible en el grafo); `only_below` igual que allí."""
    panel = panel or experts()
    todo = []
    for f in candidates:
        f.status = Status.REVISAR
        if only_below is not None and f.confidence >= only_below:
            f.verifier_verdict = "confirmado"
            f.notes.append("verificación ligera: confianza alta, sin comité")
        else:
            todo.append(f)
    if len(panel) < QUORUM:  # sin quórum posible: verificador único de siempre
        log.warning("comité: solo %d expertos disponibles → verificador único", len(panel))
        return verifier.verify(candidates, doc, ctx, only_below=only_below)
    for i in range(0, len(todo), BATCH):
        _committee_batch(todo[i:i + BATCH], doc, ctx, panel)
    log.info("comité %s (%s): %d/%d confirmados", doc.doc_code, ", ".join(panel),
             sum(f.verifier_verdict == "confirmado" for f in candidates), len(candidates))
    return candidates
