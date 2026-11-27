"""Contratos entre módulos. CONGELADO: cualquier cambio va por PR acordado y sube SCHEMA_VERSION.

Ver ARQUITECTURA.md §6.
"""
from __future__ import annotations

import hashlib
from datetime import date
from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field

SCHEMA_VERSION = "1.0"


class Canal(str, Enum):
    PROSA = "prosa"
    TABLA = "tabla"
    CRUZADO = "cruzado"
    FIGURA = "figura"


class Tipo(str, Enum):
    NO_CUMPLE = "No cumple"
    INCONSISTENCIA = "Inconsistencia"
    COBERTURA = "Cobertura faltante"
    TRAZABILIDAD = "Trazabilidad incorrecta"
    NO_VERIFICABLE = "No verificable"


class Status(str, Enum):
    DEFECTO = "defecto"
    REVISAR = "revisar"
    DESCARTADO = "descartado"


NO_CLAUSE = "—"  # U+2014, tal cual aparece en la clave oficial


# ---------------------------------------------------------------- Pablo → todos
class Section(BaseModel):
    ref: str  # "§5.6" (sin espacio tras §)
    title: str = ""
    page: int = 0
    text: str = ""


class Requirement(BaseModel):
    req_id: str  # "C2L-SEC-025" / "SEC-REQ-004" / "DIR-05"
    section_ref: str | None = None
    page: int = 0
    text: str  # texto literal completo
    cited_clauses: list[str] = []  # "IS.I.OR.210" citadas por el requisito
    refs: list[str] = []  # otros IDs que menciona


class TableData(BaseModel):
    table_ref: str  # "Tabla 3" (numeración del documento, no índice de DI)
    section_ref: str | None = None  # "§5"
    page: int = 0
    caption: str = ""
    columns: list[str]
    rows: list[dict[str, str]]  # celdas como texto literal

    def to_df(self):
        import pandas as pd

        return pd.DataFrame(self.rows, columns=self.columns)


class FigureCrop(BaseModel):
    figure_ref: str  # "Figura 2"
    section_ref: str | None = None
    page: int = 0
    caption: str = ""
    png_path: str = ""
    nearby_text: str = ""


class ParsedDocument(BaseModel):
    doc_code: str  # "SRS-SEC-C2L" (de la cabecera del PDF)
    version: str | None = None
    title: str = ""
    family: str  # "05_registros_operativos"
    file_path: str
    sha256: str = ""
    is_scanned: bool = False
    n_pages: int = 0
    doc_date: date | None = None
    cutoff_date: date | None = None  # «fecha de corte»; nunca usar date.today()
    markdown: str = ""
    sections: list[Section] = []
    requirements: list[Requirement] = []
    tables: list[TableData] = []
    figures: list[FigureCrop] = []
    known_ids: list[str] = []  # claves PAT presentes en el doc
    warnings: list[str] = []


# ---------------------------------------------------------------- Víctor → Jose
class NormClause(BaseModel):
    clause_id: str  # "IS.I.OR.230" (nivel que puntúa)
    point_id: str  # "IS.I.OR.230(a)(1)" o igual a clause_id
    rule_type: Literal["IR", "AMC", "GM"]
    title: str = ""
    text: str
    parent_id: str | None = None


class StdParam(BaseModel):
    key: str  # snake_case estable: "vuln_correccion_critica"
    label: str  # texto original del STD
    value: float
    unit: Literal["min", "h", "d", "mes", "año", "%", "caracteres", "version", "otro"]
    direction: Literal["max", "min", "eq"]  # max: doc > STD ⇒ defecto
    scope: str | None = None
    source_ref: str  # "STD-SEC-001 v3.0 §4, Tabla 2"


class DocVersion(BaseModel):
    doc_code: str
    version: str
    status: str  # literal de LISTA-DOC
    in_force: bool


class CorpusRules(BaseModel):
    std_code: str = "STD-SEC-001"
    std_version: str = ""
    std_params: dict[str, StdParam] = {}
    master_list: dict[str, DocVersion] = {}
    warnings: list[str] = []


# ---------------------------------------------------------------- Jose → Verify / CSV / Frontend / Eval
class Finding(BaseModel):
    # columnas de respuestas.csv
    documento: str
    ubicacion: str
    tipo: Tipo
    clausula: str = Field(pattern=r"^(IS\.I\.OR\.2\d{2}|—)$")
    justificacion: str = Field(max_length=300)
    # trazabilidad (solo audit_traces.json)
    finding_id: str = ""  # lo rellena el validador
    canal: Canal
    source: Literal["rule", "llm", "vision"]
    source_rule: str | None = None
    evidence_quote: str = ""
    evidence_page: int | None = None
    norm_refs: list[str] = []
    related_docs: list[str] = []
    figure_png: str | None = None
    confidence: float = Field(ge=0, le=1)
    auditor_model: str | None = None
    verifier_model: str | None = None
    verifier_verdict: Literal["confirmado", "refutado", "no_verificado"] = "no_verificado"
    status: Status = Status.REVISAR
    match_keys: list[str] = []
    notes: list[str] = []  # motivos de descarte / avisos del validador

    def csv_row(self) -> dict[str, str]:
        return {
            "documento": self.documento,
            "ubicacion": self.ubicacion,
            "tipo": self.tipo.value,
            "clausula": self.clausula,
            "justificacion": self.justificacion,
        }


CSV_COLUMNS = ["documento", "ubicacion", "tipo", "clausula", "justificacion"]


def make_finding_id(documento: str, keys: list[str]) -> str:
    raw = documento + "|" + "|".join(sorted(keys))
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:12]


class DocRun(BaseModel):
    doc_code: str
    family: str
    seconds: float
    n_defecto: int = 0
    n_revisar: int = 0
    error: str | None = None


class AuditTrace(BaseModel):
    """= audit_traces.json (contrato con el frontend de Marian)."""

    schema_version: str = SCHEMA_VERSION
    run_id: str
    started_at: str
    input_dir: str
    total_seconds: float = 0.0
    corpus_rules: CorpusRules
    docs: list[DocRun] = []
    findings: list[Finding] = []
