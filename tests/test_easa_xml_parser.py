"""Parser EASA con un XML mínimo con la misma estructura que el oficial (topics enlazados por sdt-id)."""
from rag.easa_xml_parser import parse_file

XML = """<?xml version="1.0" encoding="utf-8"?>
<pkg:package xmlns:pkg="http://schemas.microsoft.com/office/2006/xmlPackage">
 <pkg:part><pkg:xmlData>
  <er:document xmlns:er="http://www.easa.europa.eu/erules-export"><er:toc>
   <er:topic sdt-id="1" source-title="IS.I.OR.230 Information security external reporting scheme" TypeOfContent="IR;"/>
   <er:topic sdt-id="2" source-title="AMC1 IS.I.OR.215(a)&amp;amp(b) Internal reporting" TypeOfContent="AMC;"/>
   <er:topic sdt-id="3" source-title="IS.D.OR.230 Otra parte" TypeOfContent="IR;"/>
  </er:toc></er:document>
 </pkg:xmlData></pkg:part>
 <pkg:part><pkg:xmlData>
  <w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
   <w:sdt><w:sdtPr><w:id w:val="1"/></w:sdtPr><w:sdtContent>
     <w:p><w:r><w:t>(b) report within 72 hours</w:t></w:r></w:p>
     <w:sdt><w:sdtPr><w:id w:val="2"/></w:sdtPr><w:sdtContent>
       <w:p><w:r><w:t>Texto del AMC anidado</w:t></w:r></w:p>
     </w:sdtContent></w:sdt>
   </w:sdtContent></w:sdt>
   <w:sdt><w:sdtPr><w:id w:val="3"/></w:sdtPr><w:sdtContent><w:p><w:r><w:t>IS.D</w:t></w:r></w:p></w:sdtContent></w:sdt>
  </w:body></w:document>
 </pkg:xmlData></pkg:part>
</pkg:package>"""


def test_parse_topics(tmp_path):
    f = tmp_path / "easa.xml"
    f.write_text(XML, encoding="utf-8")
    by_point = {c.point_id: c for c in parse_file(f)}
    assert set(by_point) == {"IS.I.OR.230", "AMC1 IS.I.OR.215(a)&(b)"}  # IS.D.OR fuera
    ir = by_point["IS.I.OR.230"]
    assert ir.rule_type == "IR" and ir.parent_id is None and "72 hours" in ir.text
    assert "AMC anidado" not in ir.text  # el topic anidado no se duplica en su padre
    amc = by_point["AMC1 IS.I.OR.215(a)&(b)"]
    assert amc.rule_type == "AMC" and amc.clause_id == "IS.I.OR.215" and amc.parent_id == "IS.I.OR.215"
