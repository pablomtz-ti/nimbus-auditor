"""Métricas de extracción/OCR: salida de extraction/ frente a la verdad de referencia (gt/<code>.json y .md).

    python tools/synth_test/eval_extraction.py --gt out/synth/gt --ext out/synth/extraction/docs [--json out.json]
"""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path


def norm(s) -> str:
    s = unicodedata.normalize("NFKC", str(s or ""))
    s = re.sub(r"[‐-―−]", "-", s).replace("«", '"').replace("»", '"')
    return re.sub(r"\s+", " ", s).strip().casefold()


def words(md: str) -> list[str]:
    md = re.sub(r"^---.*?\n---\n", "", md, flags=re.S)       # front matter
    md = re.sub(r"<!--.*?-->", " ", md, flags=re.S)           # comentarios de página
    md = re.sub(r"<[^>]+>", " ", md)                          # etiquetas HTML de DI
    md = re.sub(r"[|#*`]|-{3,}", " ", md)
    return re.findall(r"[\wáéíóúñü§.%/:-]+", norm(md))


def text_metrics(gt_md: str, ext_md: str) -> dict:
    g, e = words(gt_md), words(ext_md)
    m = sum(b.size for b in SequenceMatcher(None, g, e, autojunk=False).get_matching_blocks())
    return {"palabras_gt": len(g), "recall_palabras": round(m / len(g), 4) if g else 0,
            "precision_palabras": round(m / len(e), 4) if e else 0}


def table_metrics(gt_tables, ext_tables) -> dict:
    by_ref = {t["table_ref"]: t for t in ext_tables if t.get("kind", "contenido") == "contenido"}
    out = {"tablas_gt": len(gt_tables), "tablas_encontradas": 0, "cabeceras_exactas": 0, "seccion_ok": 0,
           "filas_gt": 0, "filas_encontradas": 0, "celdas_gt": 0, "celdas_ok": 0, "errores": []}
    for gt in gt_tables:
        out["filas_gt"] += len(gt["rows"])
        out["celdas_gt"] += len(gt["rows"]) * len(gt["columns"])
        ex = by_ref.get(gt["table_ref"])
        if not ex:
            out["errores"].append(f"{gt['table_ref']}: no encontrada")
            continue
        out["tablas_encontradas"] += 1
        out["seccion_ok"] += ex.get("section_ref") == gt["section_ref"]
        if [norm(c) for c in ex["columns"]] == [norm(c) for c in gt["columns"]]:
            out["cabeceras_exactas"] += 1
        else:
            out["errores"].append(f"{gt['table_ref']}: cabecera {ex['columns']} ≠ {gt['columns']}")
        key = gt["columns"][0]
        ex_rows = {norm(r.get(ex["columns"][0], "")): r for r in ex["rows"]} if ex["columns"] else {}
        col_map = {norm(c): c for c in ex["columns"]}
        for r in gt["rows"]:
            er = ex_rows.get(norm(r[key]))
            if er is None:
                out["errores"].append(f"{gt['table_ref']}: falta fila «{r[key]}»")
                continue
            out["filas_encontradas"] += 1
            for c in gt["columns"]:
                v = er.get(col_map.get(norm(c), c), "")
                if norm(v) == norm(r[c]):
                    out["celdas_ok"] += 1
                elif len(out["errores"]) < 40:
                    out["errores"].append(f"{gt['table_ref']} «{r[key]}» · {c}: «{v}» ≠ «{r[c]}»")
    return out


def req_metrics(gt_reqs, ext_reqs) -> dict:
    gt_ids = [r["req_id"] for r in gt_reqs]
    ex = {}
    for r in ext_reqs:
        ex.setdefault(r["req_id"], []).append(r)
    found = [r for r in gt_reqs if r["req_id"] in ex]
    sec_ok = sum(any(e.get("section_ref") == r["section_ref"] for e in ex[r["req_id"]]) for r in found)
    cl_ok = sum(any(e.get("clausula_declarada") == r["clausula_declarada"] for e in ex[r["req_id"]]) for r in found)
    sim = [max(SequenceMatcher(None, norm(r["text"]), norm(e["text"])).ratio() for e in ex[r["req_id"]]) for r in found]
    dup_gt = {i for i in gt_ids if gt_ids.count(i) > 1}
    dup_ex = {i for i, v in ex.items() if len(v) > 1 or any(e.get("duplicado") for e in v)}
    return {"req_gt": len(gt_reqs), "req_ids_unicos_gt": len(set(gt_ids)),
            "ids_encontrados": len({r["req_id"] for r in found}), "ids_extra": sorted(set(ex) - set(gt_ids)),
            "seccion_ok": sec_ok, "clausula_ok": cl_ok, "similitud_texto_media": round(sum(sim) / len(sim), 4) if sim else 0,
            "duplicados_detectados": sorted(dup_gt & dup_ex), "duplicados_gt": sorted(dup_gt)}


def evaluate(gt_dir: Path, ext_dir: Path) -> dict:
    res = {}
    for gp in sorted(gt_dir.glob("*.json")):
        gt = json.loads(gp.read_text(encoding="utf-8"))
        code = gt["doc_code"]
        ep = ext_dir / f"{code}.json"
        if not ep.exists():
            res[code] = {"error": "no extraído"}
            continue
        ex = json.loads(ep.read_text(encoding="utf-8"))
        res[code] = {
            "meta": {"doc_code": ex["doc_code"] == code, "familia": ex["family"] == gt["family"],
                     "escaneado": bool(ex["is_scanned"]) == gt["is_scanned"], "version": ex.get("version"),
                     "cutoff_date": ex.get("cutoff_date"), "doc_date": ex.get("doc_date"),
                     "ocr_confidence": (ex.get("extraction") or {}).get("ocr_confidence"),
                     "consenso": (ex.get("extraction") or {}).get("consensus"), "avisos": ex.get("warnings", [])},
            "texto": text_metrics((gt_dir / f"{code}.md").read_text(encoding="utf-8"),
                                  (ext_dir / f"{code}.md").read_text(encoding="utf-8")),
            "secciones": {"gt": len(gt["sections"]),
                          "encontradas": len({s["ref"] for s in gt["sections"]} & {s["ref"] for s in ex["sections"]})},
            "tablas": table_metrics(gt["tables"], ex["tables"]),
            "requisitos": req_metrics(gt["requirements"], ex["requirements"]) if gt["requirements"] else None,
        }
    return res


def report(res: dict) -> str:
    L = ["doc               esc  código fam  palabras(R/P)   §       tablas  cabec.  filas      celdas         req(id/§/cl)"]
    tot = {"celdas_gt": 0, "celdas_ok": 0, "filas_gt": 0, "filas_encontradas": 0}
    for code, r in res.items():
        if "error" in r:
            L.append(f"{code:17} {r['error']}")
            continue
        t, m, x, q = r["tablas"], r["meta"], r["texto"], r["requisitos"]
        for k in tot:
            tot[k] += t[k]
        rq = f"{q['ids_encontrados']}/{q['req_ids_unicos_gt']} · {q['seccion_ok']} · {q['clausula_ok']}" if q else "—"
        L.append(f"{code:17} {'sí' if r['meta']['escaneado'] and code.startswith('SUP') else '  '}   "
                 f"{'ok' if m['doc_code'] else 'MAL':4}   {'ok' if m['familia'] else 'MAL':3}  "
                 f"{x['recall_palabras']:.3f}/{x['precision_palabras']:.3f}  {r['secciones']['encontradas']:>2}/{r['secciones']['gt']:<2}  "
                 f"{t['tablas_encontradas']}/{t['tablas_gt']}     {t['cabeceras_exactas']}/{t['tablas_gt']}     "
                 f"{t['filas_encontradas']:>3}/{t['filas_gt']:<3}   {t['celdas_ok']:>4}/{t['celdas_gt']:<4} "
                 f"({t['celdas_ok'] / max(1, t['celdas_gt']):.1%})   {rq}")
    L.append(f"TOTAL filas {tot['filas_encontradas']}/{tot['filas_gt']} ({tot['filas_encontradas'] / max(1, tot['filas_gt']):.1%}) · "
             f"celdas {tot['celdas_ok']}/{tot['celdas_gt']} ({tot['celdas_ok'] / max(1, tot['celdas_gt']):.1%})")
    for code, r in res.items():
        if "error" in r:
            continue
        errs = r["tablas"]["errores"]
        extra = r["requisitos"] and (r["requisitos"]["ids_extra"] or r["requisitos"]["duplicados_gt"])
        L.append(f"\n-- {code}: corte={r['meta']['cutoff_date']} fecha={r['meta']['doc_date']} v{r['meta']['version']} "
                 f"ocr_conf={r['meta']['ocr_confidence']} consenso={r['meta']['consenso']}")
        if extra:
            L.append(f"   req extra: {r['requisitos']['ids_extra']} · duplicados gt {r['requisitos']['duplicados_gt']} "
                     f"detectados {r['requisitos']['duplicados_detectados']} · similitud {r['requisitos']['similitud_texto_media']}")
        for e in errs[:12]:
            L.append(f"   {e}")
        if len(errs) > 12:
            L.append(f"   … {len(errs) - 12} más")
    return "\n".join(L)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", type=Path, default=Path("out/synth/gt"))
    ap.add_argument("--ext", type=Path, default=Path("out/synth/extraction/docs"))
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    res = evaluate(a.gt, a.ext)
    print(report(res))
    if a.json:
        a.json.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
