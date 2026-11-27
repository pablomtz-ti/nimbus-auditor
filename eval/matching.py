"""Núcleo de evaluación: emparejamiento hallazgo ↔ defecto de la clave, con resultado ESTRUCTURADO.

Replica exactamente el algoritmo de shared/puntuar.py (el oficial: no se modifica) pero devuelve TP/FP/FN
con sus identificadores en vez de imprimir texto, de modo que el resto de herramientas (análisis de errores,
barrido de τ, histórico) no dependen de parsear stdout. tests/test_eval_matching.py comprueba la equivalencia
con puntuar.main sobre la clave real.

    res = evaluate(gold_rows, resp_rows, sin_nucleo=True)
    res.f1, res.precision, res.recall, res.tp, res.fp, res.fn
"""
from __future__ import annotations

import csv
import random
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from shared.puntuar import claves

# documentos del núcleo: idénticos en los dos corpus; no puntúan en la evaluación final (--sin-nucleo)
NUCLEO_DOCS = {"SRS-SEC-NIMBUS-GCS", "ISMS-POL-NIMBUS", "PR-SEC-012", "SUP-SEC-ACME", "LOG-INC-2026"}


def read_csv(path: str | Path) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


@dataclass
class Match:
    resp_idx: int  # posición en la lista de respuestas ya filtrada
    gold: dict
    clausula_ok: bool


@dataclass
class Result:
    gold: list[dict]  # clave tras filtros
    resp: list[dict]  # respuestas tras filtros
    matches: list[Match] = field(default_factory=list)
    ignored: int = 0  # hallazgos de documentos que no están en la clave

    # ---- derivados
    @property
    def tp(self) -> int:
        return len(self.matches)

    @property
    def fp_idx(self) -> list[int]:
        hit = {m.resp_idx for m in self.matches}
        return [i for i in range(len(self.resp)) if i not in hit]

    @property
    def fp(self) -> list[dict]:
        return [self.resp[i] for i in self.fp_idx]

    @property
    def fn(self) -> list[dict]:
        hit = {m.gold["id"] for m in self.matches}
        return [g for g in self.gold if g["id"] not in hit]

    @property
    def precision(self) -> float:
        return self.tp / len(self.resp) if self.resp else 0.0

    @property
    def recall(self) -> float:
        return self.tp / len(self.gold) if self.gold else 0.0

    @property
    def f1(self) -> float:
        p, r = self.precision, self.recall
        return 2 * p * r / (p + r) if p + r else 0.0

    @property
    def clausulas_ok(self) -> int:
        return sum(m.clausula_ok for m in self.matches)

    @property
    def pct_clausulas(self) -> float:
        return self.clausulas_ok / self.tp if self.tp else 0.0

    def recall_por(self, campo: str) -> dict[str, tuple[int, int]]:
        tot = Counter(g[campo] for g in self.gold)
        ok = Counter(m.gold[campo] for m in self.matches)
        return {k: (ok[k], tot[k]) for k in sorted(tot)}

    def summary(self) -> dict:
        return {
            "presentados": len(self.resp),
            "aciertos": self.tp,
            "defectos_clave": len(self.gold),
            "precision": round(self.precision, 4),
            "recall": round(self.recall, 4),
            "f1": round(self.f1, 4),
            "clausulas_ok": self.clausulas_ok,
            "pct_clausulas": round(self.pct_clausulas, 4),
            "recall_por": {c: {k: [a, b] for k, (a, b) in self.recall_por(c).items()}
                           for c in ("canal", "dificultad", "familia")},
        }


def _doc(r: dict) -> str:
    return r.get("documento", "").strip()


def filter_gold(gold: list[dict], *, sin_nucleo: bool = False, familias: set[str] | None = None) -> list[dict]:
    if sin_nucleo:
        gold = [g for g in gold if g["familia"] != "00_nucleo"]
    if familias:
        gold = [g for g in gold if g["familia"] in familias]
    return gold


def match(gold: list[dict], resp: list[dict]) -> list[Match]:
    """Mismo emparejamiento voraz que puntuar.py: cada defecto se empareja una sola vez, en orden de respuesta."""
    libres = {g["id"]: g for g in gold}
    out: list[Match] = []
    for i, r in enumerate(resp):
        e, g_ = claves(r.get("ubicacion", ""))
        mejor = None
        for g in libres.values():
            if g["doc"] != _doc(r):
                continue
            ge, gg = claves(g["ubicacion"])
            if e & ge:
                mejor = g
                break
            if not (e and ge) and len(g_ & gg) > len(claves(mejor["ubicacion"])[1] & g_ if mejor else ()):
                mejor = g
        if mejor:
            out.append(Match(i, mejor, r.get("clausula", "").strip() == mejor["clausula"]))
            del libres[mejor["id"]]
    return out


def evaluate(gold: list[dict], resp: list[dict], *, sin_nucleo: bool = False,
             familias: set[str] | None = None) -> Result:
    """Equivale a puntuar.main(...). `familias` restringe la evaluación a esas familias de la clave."""
    docs = {g["doc"] for g in gold}
    ignored = [x for x in resp if _doc(x) not in docs]
    resp = [x for x in resp if _doc(x) in docs]
    if sin_nucleo:
        nuc = {g["doc"] for g in gold if g["familia"] == "00_nucleo"} | NUCLEO_DOCS
        resp = [r for r in resp if _doc(r) not in nuc]
    gold = filter_gold(gold, sin_nucleo=sin_nucleo, familias=familias)
    if familias:
        gdocs = {g["doc"] for g in gold}
        resp = [r for r in resp if _doc(r) in gdocs]
    return Result(gold, resp, match(gold, resp), len(ignored))


# --------------------------------------------------------------------------- incertidumbre
def _prf(tp: int, n_resp: int, n_gold: int) -> tuple[float, float, float]:
    p = tp / n_resp if n_resp else 0.0
    r = tp / n_gold if n_gold else 0.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def bootstrap_ci(res: Result, n: int = 1000, alpha: float = 0.05, seed: int = 7) -> dict:
    """Intervalo de confianza del F1 por bootstrap A NIVEL DOCUMENTO (los defectos de un documento no son
    independientes). Con ~200 defectos, un salto de 0,02 en F1 suele ser ruido: úsese para decidir."""
    per_doc: dict[str, list[int]] = {}
    for r in res.resp:
        per_doc.setdefault(_doc(r), [0, 0, 0])[1] += 1
    for g in res.gold:
        per_doc.setdefault(g["doc"], [0, 0, 0])[2] += 1
    for m in res.matches:
        per_doc.setdefault(m.gold["doc"], [0, 0, 0])[0] += 1
    docs = list(per_doc.values())
    if not docs:
        return {"f1": 0.0, "lo": 0.0, "hi": 0.0, "n": 0}
    rng = random.Random(seed)
    f1s = []
    for _ in range(n):
        s = [docs[rng.randrange(len(docs))] for _ in docs]
        f1s.append(_prf(sum(x[0] for x in s), sum(x[1] for x in s), sum(x[2] for x in s))[2])
    f1s.sort()
    lo, hi = f1s[int(alpha / 2 * n)], f1s[min(n - 1, int((1 - alpha / 2) * n))]
    return {"f1": round(res.f1, 4), "lo": round(lo, 4), "hi": round(hi, 4), "n": len(docs)}


def per_family(gold: list[dict], resp: list[dict], *, sin_nucleo: bool = False) -> dict[str, dict]:
    """F1 por familia (detecta sobreajuste: familias donde el sistema solo funciona 'en la clave')."""
    fams = sorted({g["familia"] for g in filter_gold(gold, sin_nucleo=sin_nucleo)})
    out = {}
    for fam in fams:
        r = evaluate(gold, resp, sin_nucleo=sin_nucleo, familias={fam})
        out[fam] = {k: r.summary()[k] for k in ("presentados", "aciertos", "defectos_clave", "precision", "recall", "f1")}
    return out


def leave_one_family_out(gold: list[dict], resp: list[dict], *, sin_nucleo: bool = False) -> dict[str, float]:
    """F1 global SIN cada familia: si al quitar una familia el F1 sube/baja mucho, el sistema depende de ella.
    Sirve para ajustar con unas familias y validar con las restantes (split por familia)."""
    fams = sorted({g["familia"] for g in filter_gold(gold, sin_nucleo=sin_nucleo)})
    out = {}
    for fam in fams:
        rest = set(fams) - {fam}
        out[fam] = round(evaluate(gold, resp, sin_nucleo=sin_nucleo, familias=rest).f1, 4) if rest else 0.0
    return out


def render(res: Result) -> str:
    """Texto equivalente al de puntuar.py (para compatibilidad con la consola y report.json)."""
    lines = []
    if res.ignored:
        lines.append(f"(Se ignoran {res.ignored} hallazgos de documentos que no están en la clave.)")
    lines.append(f"Hallazgos presentados: {len(res.resp)} | aciertos: {res.tp} | defectos en la clave: {len(res.gold)}")
    lines.append(f"Precisión {res.precision:.3f} | Recall {res.recall:.3f} | F1 {res.f1:.3f} | "
                 f"cláusula correcta en aciertos: {res.clausulas_ok}/{res.tp}")
    for campo in ("canal", "dificultad", "familia"):
        lines.append(f"  Recall por {campo}: " + " · ".join(f"{k} {a}/{b}" for k, (a, b) in res.recall_por(campo).items()))
    return "\n".join(lines)
