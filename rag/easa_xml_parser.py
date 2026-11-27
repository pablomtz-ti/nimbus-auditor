"""XML oficial EASA (Easy Access Rules for Information Security, dic. 2025) → data/easa_clauses.json.

El XML es un documento Word (WordprocessingML). Cada artículo es un control de contenido `<w:sdt>`;
sus metadatos van aparte, en el índice `<er:document>` como `<er:topic sdt-id=… source-title=…>`,
enlazados por `sdt-id` == `w:sdtPr/w:id/@w:val`.
Nos quedamos con los topics de Part-IS.I.OR (IS.I.OR.200–260): IR + AMC + GM.

    IR  «IS.I.OR.205 Information security risk assessment»       → point_id = clause_id = IS.I.OR.205
    AMC «AMC1 IS.I.OR.205(a) Information security risk …»        → point_id = "AMC1 IS.I.OR.205(a)"
    GM  «GM2 IS.I.OR.215(a)&(b) …»                                → point_id = "GM2 IS.I.OR.215(a)&(b)"
parent_id de AMC/GM = clause_id del IR.

Uso:  python -m rag.easa_xml_parser          (lee data/normativa/easa_part_is/*.xml)
Descarga: https://www.easa.europa.eu/en/downloads/138790/en (zip con el XML)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from shared.config import load_config
from shared.schemas import NormClause

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W}
_W = f"{{{W}}}"

_TITLE_RE = re.compile(
    r"^(?:(?P<kind>AMC|GM)(?P<n>\d+)\s+)?(?P<point>IS\.I\.OR\.(?P<num>2\d{2})(?P<sub>(?:\([a-z0-9]+\)|&)*))\s*(?P<title>.*)$"
)


def _clean_title(s: str) -> str:
    return re.sub(r"&amp;?", "&", s).replace(" ", " ").strip()


def _para_text(p) -> str:
    out = []
    for el in p.iter(f"{_W}t", f"{_W}tab", f"{_W}br"):
        if el.tag == f"{_W}t":
            out.append(el.text or "")
        else:
            out.append("\t" if el.tag == f"{_W}tab" else "\n")
    return "".join(out).strip()


def _block_text(content, skip: set) -> str:
    """Párrafos y tablas del sdtContent en orden; tablas como «celda | celda» por fila.
    `skip`: sdt anidados que son otros topics (su texto va en su propia cláusula)."""

    def inside_skip(el) -> bool:
        return any(a in skip for a in el.iterancestors())

    lines: list[str] = []
    for el in content.iter(f"{_W}p", f"{_W}tbl"):
        if inside_skip(el):
            continue
        if el.tag == f"{_W}tbl":
            for tr in el.iter(f"{_W}tr"):
                cells = [" ".join(_para_text(p) for p in tc.iter(f"{_W}p")).strip() for tc in tr.iter(f"{_W}tc")]
                if any(cells):
                    lines.append(" | ".join(cells))
        elif not any(a.tag == f"{_W}tbl" for a in el.iterancestors()):  # párrafos de tabla ya cubiertos
            if t := _para_text(el):
                lines.append(t)
    text = "\n".join(lines)
    return re.sub(r"[ \t]+", " ", re.sub(r"\n{3,}", "\n\n", text)).strip()


def _sdt_id(sdt) -> str | None:
    el = sdt.find(f"{_W}sdtPr/{_W}id")
    return el.get(f"{_W}val") if el is not None else None


def parse_file(path: Path) -> list[NormClause]:
    from lxml import etree

    parser = etree.XMLParser(resolve_entities=False, no_network=True, huge_tree=True, remove_comments=True)
    root = etree.parse(str(path), parser).getroot()

    topics: dict[str, dict] = {}  # sdt-id → metadatos de los topics IS.I.OR.2xx
    for e in root.iter():
        if isinstance(e.tag, str) and e.tag.endswith("}topic") and e.get("sdt-id"):
            m = _TITLE_RE.match(_clean_title(e.get("source-title", "")))
            if m:
                topics[e.get("sdt-id")] = m.groupdict()

    sdts = {i: s for s in root.iter(f"{_W}sdt") if (i := _sdt_id(s)) in topics}
    all_topic_sdts = set(sdts.values())
    out: list[NormClause] = []
    seen: set[str] = set()
    for sid, sdt in sdts.items():
        m = topics[sid]
        content = sdt.find(f"{_W}sdtContent")
        if content is None:
            continue
        clause_id = f"IS.I.OR.{m['num']}"
        kind = m["kind"] or "IR"
        point_id = clause_id if kind == "IR" else f"{kind}{m['n']} {m['point']}"
        if point_id in seen:
            continue
        seen.add(point_id)
        nested = {s for s in all_topic_sdts if s is not sdt and sdt in set(s.iterancestors())}
        out.append(NormClause(
            clause_id=clause_id,
            point_id=point_id,
            rule_type=kind,
            title=m["title"].strip(),
            text=_block_text(content, nested),
            parent_id=None if kind == "IR" else clause_id,
        ))
    return out


def parse_xml() -> list[NormClause]:
    xml_dir = load_config().path(load_config().paths.easa_xml_dir)
    files = sorted(xml_dir.glob("*.xml"))
    if not files:
        sys.exit(f"No hay XML en {xml_dir} (descarga: https://www.easa.europa.eu/en/downloads/138790/en)")
    clauses: list[NormClause] = []
    for f in files:
        clauses.extend(parse_file(f))
    return clauses


def main() -> None:
    clauses = parse_xml()
    out = load_config().path(load_config().paths.easa_clauses)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps([c.model_dump() for c in clauses], ensure_ascii=False, indent=1), encoding="utf-8")
    by_type: dict[str, int] = {}
    for c in clauses:
        by_type[c.rule_type] = by_type.get(c.rule_type, 0) + 1
    print(f"{len(clauses)} cláusulas {by_type} · {len({c.clause_id for c in clauses})} puntos → {out}")


if __name__ == "__main__":
    main()
