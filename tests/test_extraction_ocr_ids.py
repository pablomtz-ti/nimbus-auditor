"""IDs y fechas de filas tal como los necesita puntuar.claves() (casos reales del OCR del corpus)."""
import pytest

from extraction.table_parser import DATE, normalize_ocr_id, row_ubicacion


@pytest.mark.parametrize("raw,expected", [
    ("P. 01", "P-01"), ("P: 32", "P-32"), ("P+ 16", "P-16"), ("p. 28", "P-28"), ("P. 32.", "P-32"),
    ("AES 256", "AES-256"),
    ("de 2026", "de 2026"), ("a 2026", "a 2026"), ("Sí 12", "Sí 12"), ("x 12", "x 12"),  # no son IDs
])
def test_normalize_ocr_id(raw, expected):
    assert normalize_ocr_id(raw) == expected


def test_fecha_con_hora_en_ubicacion():
    assert DATE.search("2026-01-22 21:46").group(0) == "2026-01-22 21:46"
    row = ["2026-01-22 21:46", "OPC", "Fallo de verificación"]
    assert row_ubicacion("Tabla 2", "§3", row, None, include_section=False) == "Tabla 2, OPC (2026-01-22 21:46)"
