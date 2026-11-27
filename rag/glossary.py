"""Puente de idioma ES → EN para la búsqueda léxica (BM25) sobre la normativa en inglés (Part-IS).

Los hallazgos y los documentos están en español; Part-IS en inglés. Los vectores cruzan idiomas, pero
BM25 no: sin términos comunes no puntúa. `expand_en(query)` añade a la consulta los términos ingleses
de Part-IS que corresponden a los españoles presentes. Solo se usa en la rama BM25 del perfil «norma»
(el vector y el reranker reciben la consulta original).

Vocabulario genérico de seguridad de la información / Part-IS, no derivado de la clave de evaluación.
"""
from __future__ import annotations

import re
import unicodedata

# español (sin tildes, minúsculas; raíz suficiente para variantes) → términos de Part-IS
GLOSSARY: dict[str, str] = {
    "sistema de gestion": "information security management system ISMS",
    "sgsi": "information security management system ISMS",
    "evaluacion de riesgo": "risk assessment",
    "analisis de riesgo": "risk assessment",
    "tratamiento de riesgo": "risk treatment measures",
    "riesgo residual": "residual risk acceptance",
    "aceptacion del riesgo": "risk acceptance",
    "medidas de tratamiento": "risk treatment measures",
    "incidente": "information security incident",
    "deteccion": "detection",
    "respuesta": "response",
    "recuperacion": "recovery",
    "notificacion": "reporting notify",
    "autoridad competente": "competent authority",
    "autoridad": "competent authority",
    "reporte interno": "internal reporting scheme",
    "notificacion interna": "internal reporting scheme",
    "hallazgo": "findings",
    "no conformidad": "findings corrective action",
    "accion correctiva": "corrective action",
    "causa raiz": "root cause",
    "auditoria": "compliance monitoring audit",
    "cumplimiento": "compliance monitoring",
    "revision por la direccion": "management review",
    "mejora continua": "continuous improvement",
    "mejora": "continuous improvement",
    "personal": "personnel requirements",
    "competencia": "competence training",
    "formacion": "training awareness",
    "concienciacion": "awareness",
    "responsable": "responsible person accountable manager",
    "gerente responsable": "accountable manager",
    "segregacion": "segregation of duties",
    "independencia": "independent",
    "contratista": "contracted activities",
    "proveedor": "contracted activities supplier",
    "subcontrat": "contracted activities",
    "externaliz": "contracted activities",
    "registro": "record-keeping records",
    "conservacion": "retention records",
    "trazabilidad": "traceability records",
    "documentacion": "documentation manual",
    "manual": "information security management manual exposition",
    "cambio": "management of changes",
    "gestion de cambios": "management of changes",
    "impacto": "impact assessment",
    "aprobacion": "approval",
    "acceso": "access control",
    "privilegio": "privileged access",
    "cifrado": "encryption cryptographic",
    "criptograf": "cryptographic",
    "clave": "keys cryptographic",
    "vulnerabilidad": "vulnerability",
    "parche": "patch vulnerability",
    "copia de seguridad": "backup",
    "copias de seguridad": "backup",
    "continuidad": "continuity",
    "interfaz": "interfaces",
    "interfaces": "interfaces",
    "seguridad operacional": "aviation safety",
    "seguridad aerea": "aviation safety",
    "aviacion": "aviation safety",
    "politica": "information security policy",
    "objetivo": "objectives",
    "alcance": "scope",
    "periodic": "regular intervals periodically",
    "intervalos": "planned intervals",
    "plazo": "time period",
    "verificacion": "verification",
    "monitorizacion": "monitoring",
    "vigilancia": "monitoring",
    "registro de eventos": "logging",
    "log": "logging",
}

_PATTERNS = sorted(GLOSSARY, key=len, reverse=True)


def _fold(text: str) -> str:
    t = unicodedata.normalize("NFKD", text.lower())
    return "".join(ch for ch in t if not unicodedata.combining(ch))


def expand_en(query: str) -> str:
    """Consulta + términos ingleses de Part-IS para los conceptos españoles que contiene."""
    folded = _fold(query)
    extra: list[str] = []
    for es in _PATTERNS:
        if re.search(rf"\b{re.escape(es)}", folded):
            en = GLOSSARY[es]
            if en not in extra:
                extra.append(en)
    return f"{query}\n{' '.join(extra)}" if extra else query
