"""Evaluación de la extracción sobre un corpus ya extraído.

uso:  python -X utf8 eval/extraction/evaluar_extraccion.py data/extraccion [data/kit/clave_desarrollo.csv]

1. Digitales: celdas / requisitos / tablas / figuras contra la capa de texto del PDF (referencia exacta).
2. Escaneados: estadísticas del consenso DI + lectores LLM (no hay referencia para todos).
3. Metadatos: código, versión, fechas, historial, aprobaciones, vigencia (LISTA-DOC), fecha de corte.
4. Clave de desarrollo: qué defectos de la clave se pueden situar con lo extraído (ID, tabla, figura, §).
"""
import collections
import json
import re
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

DASH = re.compile(r"[‐‑‒–—−]")
HDR = re.compile(r"^.*DOCUMENTO SINT[ÉE]TICO.*$|^\s*P[áa]gina\s+\d+\s+de\s+\d+\s*$", re.M | re.I)


def norm(s):
    s = (s or "").replace("**", "").replace("…", "...").replace("×", "x").replace("·", ".").replace("→", "->")
    return re.sub(r"\s+", "", DASH.sub("-", s))


def main(out_dir):
    docs = [json.loads(f.read_text(encoding="utf-8")) for f in sorted(Path(out_dir, "docs").glob("*.json"))]
    dig, scan = [d for d in docs if not d["is_scanned"]], [d for d in docs if d["is_scanned"]]
    print(f"# {len(docs)} documentos · {len(dig)} digitales · {len(scan)} escaneados\n")

    # ---------------------------------------------------------------- digitales
    tot = collections.Counter()
    problems = []
    print("## Digitales")
    print(f"{'doc':24} {'celdas':>11} {'req pdf/ext':>11} {'tablas':>7} {'fig':>5}  incidencias")
    for d in dig:
        full = "".join(p.get_text() for p in pymupdf.open(ROOT / d["file_path"] if not Path(d["file_path"]).is_absolute() else d["file_path"]))
        F = norm(full)
        cells = [(t["table_ref"], c) for t in d["tables"] for r in t["rows"] for c in r.values() if norm(c)]
        cells += [(t["table_ref"], c) for t in d["tables"] for c in t["columns"] if not re.fullmatch(r"col\d+", c)]
        bad = [(r, c) for r, c in cells if norm(c) not in F]
        ids_pdf = set(re.findall(r"^\s*((?:[A-Z0-9]{2,4}-SEC|SEC-REQ)-\d{3}|DIR-\d{2})\s*[—–\-:.]", full, re.M))
        ids_ext = {r["req_id"] for r in d["requirements"]}
        caps = {f"Tabla {n}" for n in re.findall(r"^\s*Tabla (\d+)\.", full, re.M)}
        tabs = {t["table_ref"] for t in d["tables"] if t["numbered"]}
        figs = {f"Figura {n}" for n in re.findall(r"^\s*Figura (\d+)\.", full, re.M)}
        fext = {f["figure_ref"] for f in d["figures"] if "s/n" not in f["figure_ref"]}
        sn_tabs = [t["table_ref"] for t in d["tables"] if t["kind"] == "contenido" and not t["numbered"]]
        rc_bad = [f"{t['table_ref']}: {t['row_check']}" for t in d["tables"] if (t.get("row_check") or "").startswith("faltan")]
        inc = []
        if bad: inc.append(f"{len(bad)} celdas ≠ PDF")
        if ids_pdf - ids_ext: inc.append(f"faltan req {sorted(ids_pdf - ids_ext)[:4]}")
        if ids_ext - ids_pdf: inc.append(f"req extra {sorted(ids_ext - ids_pdf)[:4]}")
        if caps - tabs: inc.append(f"faltan {sorted(caps - tabs)}")
        if figs - fext: inc.append(f"faltan {sorted(figs - fext)}")
        if sn_tabs: inc.append(f"{len(sn_tabs)} tablas s/n")
        if rc_bad: inc.append("; ".join(rc_bad)[:120])
        tot.update(cells=len(cells), bad=len(bad), req_pdf=len(ids_pdf), req_ok=len(ids_pdf & ids_ext),
                   req_extra=len(ids_ext - ids_pdf), tabs_pdf=len(caps), tabs_ok=len(caps & tabs),
                   figs_pdf=len(figs), figs_ok=len(figs & fext), sn=len(sn_tabs), rc_bad=len(rc_bad))
        problems += [(d["doc_code"], r, c) for r, c in bad]
        print(f"{d['doc_code']:24} {len(cells) - len(bad):>5}/{len(cells):<5} {len(ids_pdf):>4}/{len(ids_ext & ids_pdf):<6} "
              f"{len(caps & tabs):>3}/{len(caps):<3} {len(figs & fext)}/{len(figs)}  {' · '.join(inc)}")
    pc = lambda a, b: f"{100 * a / b:.2f}%" if b else "—"  # noqa: E731
    print(f"\nTOTAL digitales: celdas {tot['cells'] - tot['bad']}/{tot['cells']} ({pc(tot['cells'] - tot['bad'], tot['cells'])}) · "
          f"requisitos {tot['req_ok']}/{tot['req_pdf']} ({pc(tot['req_ok'], tot['req_pdf'])}), extra {tot['req_extra']} · "
          f"tablas {tot['tabs_ok']}/{tot['tabs_pdf']} · figuras {tot['figs_ok']}/{tot['figs_pdf']} · "
          f"tablas s/n {tot['sn']} · control de filas con faltas {tot['rc_bad']}")
    if problems:
        print("\nCeldas que no coinciden con el PDF:")
        for p in problems[:40]:
            print(f"   {p[0]} [{p[1]}] {p[2][:110]!r}")

    # ---------------------------------------------------------------- escaneados
    print("\n## Escaneados (consenso)")
    print(f"{'doc':22} {'pág':>3} {'lectores':18} {'celdas':>6} {'unán.':>6} {'menor':>6} {'mayor.':>6} {'dudosas':>7} {'s/contr':>7}  avisos")
    st = collections.Counter()
    for d in scan:
        ex = d.get("extraction") or {}
        c = collections.Counter(ex.get("consensus") or {})
        n = sum(v for k, v in c.items() if k in ("unanime", "menor", "mayoria", "dudoso", "sin_contraste"))
        st.update(c)
        st["celdas"] += n
        w = [x for x in d["warnings"] if "LISTA-DOC" not in x and "celdas dudosas" not in x]
        print(f"{d['doc_code']:22} {d['n_pages']:>3} {'+'.join(ex.get('scan_readers', {})):18} {n:>6} {c['unanime']:>6} "
              f"{c['menor']:>6} {c['mayoria']:>6} {c['dudoso']:>7} {c['sin_contraste']:>7}  {' | '.join(w)[:90]}")
    if st["celdas"]:
        print(f"\nTOTAL escaneados: {st['celdas']} celdas · unánimes DI=Claude {pc(st['unanime'], st['celdas'])} · "
              f"solo formato {st['menor']} · dudosas {st['dudoso']} ({pc(st['dudoso'], st['celdas'])}) · "
              f"sin contraste {st['sin_contraste']} · tablas sin pareja {st['tablas_sin_pareja']} · filas que DI no vio {st['fila_faltante']}")

    # ---------------------------------------------------------------- global
    print("\n## Metadatos")
    fam = collections.Counter(d["family"] for d in docs)
    print("familias:", dict(sorted(fam.items())))
    codes = collections.Counter(d["doc_code"] for d in docs)
    print("doc_code repetidos:", {k: v for k, v in codes.items() if v > 1} or "ninguno")
    print("fuente doc_code:", dict(collections.Counter(d["doc_code_source"] for d in docs)))
    for k in ("version", "doc_date"):
        miss = [d["doc_code"] for d in docs if not d.get(k)]
        print(f"sin {k}: {miss or 'ninguno'}")
    print("sin historial:", [d["doc_code"] for d in docs if not d["historial"]] or "ninguno")
    print("sin aprobaciones:", [d["doc_code"] for d in docs if not d["aprobaciones"]] or "ninguno")
    vig = collections.Counter(str(d["vigencia"]["vigente"]) for d in docs)
    print("vigencia (LISTA-DOC):", dict(vig))
    print("no vigentes:", [(d["doc_code"], d["version"], d["vigencia"]["estado"]) for d in docs if d["vigencia"]["vigente"] is False])
    print("no figuran en LISTA-DOC:", [d["doc_code"] for d in docs if not d["vigencia"]["en_lista"]] or "ninguno")
    print("con cutoff_date:", sum(1 for d in docs if d["cutoff_date"]), "· registros (05) sin cutoff:",
          [d["doc_code"] for d in docs if d["family"] == "05_registros_operativos" and not d["cutoff_date"]] or "ninguno")
    secs = [d.get("extraction", {}).get("seconds", 0) for d in docs]
    print(f"segundos por documento (sin caché): media {sum(secs) / len(secs):.1f} · máx {max(secs):.1f}")
    wc = collections.Counter(re.sub(r"\d+", "N", w.split(":")[0])[:60] for d in docs for w in d["warnings"])
    print("avisos más frecuentes:", wc.most_common(8))
    coh = collections.Counter(c["tipo"] for d in docs for c in d.get("coherencia", []))
    print("avisos de coherencia:", dict(coh) or "ninguno")


def key_locatability(out_dir, key_csv):
    """Defectos de la clave que se pueden situar: su ID existe (requisito, fila…), o su tabla/figura/§."""
    import csv
    from shared.puntuar import PAT

    docs = {}
    for f in Path(out_dir, "docs").glob("*.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        docs[d["doc_code"]] = d
    key = list(csv.DictReader(open(key_csv, encoding="utf-8-sig")))
    ok, miss = 0, []
    for k in key:
        d, u = docs.get(k["doc"]), k["ubicacion"]
        if d is None:
            miss.append((k["id"], k["doc"], u, "documento no extraído"))
            continue
        ids = {m for p in PAT for m in re.findall(p, u)}
        have = set(d["known_ids"]) | {r["req_id"] for r in d["requirements"]} | {i for t in d["tables"] for i in t["row_ids"] if i}
        refs = set(re.findall(r"(Tabla \d+|Figura \d+)", u))
        secs = set(re.findall(r"§\d+(?:\.\d+)*", u))
        if ids:
            hit = ids <= have
        elif refs:
            hit = refs <= ({t["table_ref"] for t in d["tables"]} | {f["figure_ref"] for f in d["figures"]})
        else:
            hit = bool(secs) and secs <= {s["ref"] for s in d["sections"]}
        ok += hit
        if not hit:
            miss.append((k["id"], k["doc"], u, ""))
    print("\n## Clave de desarrollo")
    print(f"defectos localizables: {ok}/{len(key)} ({100 * ok / len(key):.1f}%)")
    print("no localizables (documento completo o filas que faltan en el propio documento):")
    for m in miss:
        print("  ", m)


if __name__ == "__main__":
    main(sys.argv[1])
    if len(sys.argv) > 2:
        key_locatability(sys.argv[1], sys.argv[2])
