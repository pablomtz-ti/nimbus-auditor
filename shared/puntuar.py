"""Puntúa las respuestas de un equipo contra la clave (completa o parcial).
Los hallazgos sobre documentos que no aparecen en la clave se ignoran.

Uso: python3 puntuar.py gold_set.csv respuestas.csv [--sin-nucleo]
--sin-nucleo excluye los 5 documentos originales (idénticos en los dos corpus): úsese en la evaluación final.
respuestas.csv necesita las columnas: documento, ubicacion, clausula (tipo y justificacion son opcionales).
Un hallazgo acierta si coincide el documento y comparte con un defecto de la clave su identificador más
específico (ID de requisito/fila, o en su defecto tabla, figura o apartado). Cada defecto se empareja una sola vez.
"""
import csv, re, sys
from collections import Counter

PAT = [r"[A-Z0-9]{2,4}-SEC-\d{3}", r"DIR-\d{2}", r"RSK-[A-Z0-9]+-\d{2}", r"IF-[A-Z0-9]+-\d{2}", r"RFC-\d{4}-\d{3}", r"VUL-\d{4}-\d{3}", r"KEY-\d{3}",
       r"EXC-\d{3}", r"NOT-\d{4}", r"INC-\d{2}[AB]-\d{3}", r"H-\d{2}-\d{2}", r"MSG-\d{2}", r"\bR-\d{2}\b", r"\bP-\d{2}\b", r"E-\d{4}", r"(?:u|adm)[\w-]*\d+|adm-turno-\w",
       r"ARD-\d{4}-\d{2}", r"SEC-REQ-\d{3}", r"INC-\d{4}-\d{3}", r"MC-\d{2}", r"IS\.I\.OR\.\d{3}\([a-z]\)(?:\(\d+\))?"]
GEN = [r"Tabla \d+", r"Figura \d+", r"§\s?\d+(?:\.\d+)*", r"Capítulo \d+", r"documento completo", r"procedimiento completo", r"«[^»]+»", r"[A-Z]{3} \(\d{4}-\d{2}-\d{2}[^)]*\)", r"\b(?:C2L|MPS|MDR|OPC|RMG|TLM|XIG|IAM|SLM|SUS)\b"]


def claves(u):
    esp = {m for p in PAT for m in re.findall(p, u)}
    gen = {m.replace("§ ", "§") for p in GEN for m in re.findall(p, u)}
    return esp, gen


def main(fg, fr, sin_nucleo=False):
    gold = list(csv.DictReader(open(fg, encoding="utf-8-sig")))
    resp = list(csv.DictReader(open(fr, encoding="utf-8-sig")))
    docs = {g["doc"] for g in gold}
    fuera = [x for x in resp if x.get("documento", "").strip() not in docs]
    if fuera:      # la clave puede cubrir solo parte del corpus: lo demás no se puntúa
        print(f"(Se ignoran {len(fuera)} hallazgos de documentos que no están en la clave.)")
        resp = [x for x in resp if x.get("documento", "").strip() in docs]
    if sin_nucleo:
        nuc = {g["doc"] for g in gold if g["familia"] == "00_nucleo"} | {"SRS-SEC-NIMBUS-GCS", "ISMS-POL-NIMBUS", "PR-SEC-012", "SUP-SEC-ACME", "LOG-INC-2026"}
        gold = [g for g in gold if g["familia"] != "00_nucleo"]
        resp = [r for r in resp if r.get("documento", "").strip() not in nuc]
    libres = {g["id"]: g for g in gold}
    tp, clok, hit = 0, 0, []
    for r in resp:
        e, g_ = claves(r.get("ubicacion", ""))
        mejor = None
        for g in libres.values():
            if g["doc"] != r.get("documento", "").strip():
                continue
            ge, gg = claves(g["ubicacion"])
            if e & ge:
                mejor = g
                break
            if not (e and ge) and len(g_ & gg) > len(claves(mejor["ubicacion"])[1] & g_ if mejor else ()):
                mejor = g
        if mejor:
            tp += 1; hit.append(mejor); del libres[mejor["id"]]
            clok += r.get("clausula", "").strip() == mejor["clausula"]
    P = tp / len(resp) if resp else 0
    R = tp / len(gold)
    F = 2 * P * R / (P + R) if P + R else 0
    print(f"Hallazgos presentados: {len(resp)} | aciertos: {tp} | defectos en la clave: {len(gold)}")
    print(f"Precisión {P:.3f} | Recall {R:.3f} | F1 {F:.3f} | cláusula correcta en aciertos: {clok}/{tp}")
    for campo in ("canal", "dificultad", "familia"):
        tot, ac = Counter(g[campo] for g in gold), Counter(g[campo] for g in hit)
        print(f"  Recall por {campo}: " + " · ".join(f"{k} {ac[k]}/{tot[k]}" for k in sorted(tot)))


if __name__ == "__main__":
    main(*[a for a in sys.argv[1:] if not a.startswith("--")][:2], sin_nucleo="--sin-nucleo" in sys.argv)
