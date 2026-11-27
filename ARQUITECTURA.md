# Arquitectura · Auditor Normativo Agéntico (Reto Airbus · IndesIAhack 2026)

**Objetivo:** 1 sola orden CLI, desatendida, que audita una carpeta de ~75 PDFs (~570 págs.) de NIMBUS Aerospace y genera `respuestas.csv` en **< 30 min** (límite oficial 45 min).

```bash
python run_audit.py --input <carpeta_pdfs> --output respuestas.csv
```

| Hito | Qué se entrega | Condición de éxito |
| :--- | :--- | :--- |
| **Jueves 13:00** | `respuestas.csv` de prueba sobre el corpus de trabajo | Formato válido + `puntuar.py` lo lee sin errores |
| **Jueves 18:30** | *Feature freeze* + llega el corpus oculto | `main` congelado, ejecución en frío ya probada 2 veces |
| **Jueves 19:15** | `respuestas.csv` final | `F1 ≥ 0,60` y `≥ 80 %` cláusulas exactas |
| **Viernes** | Pitch | Visor + trazabilidad + métricas |

> ⚠️ **La nota final se calcula con `puntuar.py … --sin-nucleo`.** Los 5 documentos de `00_nucleo` son idénticos en los dos corpus y **no puntúan**. Sirven para desarrollar, pero en la ejecución final se procesan los últimos.

---

## 0. Decisiones clave (léelas antes de escribir código)

1. **Lo que manda es la clave, no la intuición.** Sin núcleo, los 171 defectos de desarrollo se reparten así: **tabla 48 % · cruzado 27 % · prosa 20 % · figura 4 %**. El **motor determinista de tablas y cruces** es el camino crítico desde la hora 0. La visión es lo último.
2. **Dos fases, no un bucle ciego:** el 27 % de los defectos cruza documentos (REG-PER ↔ REG-ACC, REG-FOR ↔ REG-ACC, IVS ↔ SRS, SRS ↔ STD). Por eso **primero se extrae todo el corpus** (en paralelo y con caché) y se construye un `CorpusContext`. **Después** se audita documento a documento.
3. **Código para calcular, LLM para leer y razonar.** Plazos, fechas, conteos, P×I e IDs inexistentes o duplicados se resuelven en Python. El LLM extrae valores de la prosa, mapea columnas desconocidas y juzga la prosa ambigua.
4. **La ubicación se diseña contra `puntuar.py`** (ver §5). Es la causa nº 1 de perder puntos con un defecto bien detectado.
5. **Precisión > volumen.** Solo el estado `defecto` va al CSV. Las reglas deterministas no pasan por el verificador. Los hallazgos del LLM sí, y además con un tope por documento.
6. **Nada hardcodeado del corpus de trabajo:** umbrales desde `STD-SEC-001` vigente (según `LISTA-DOC`), reglas por **firma de columnas** (no por código de documento) y cláusulas desde el XML de EASA.

---

## 1. Qué dice la clave de desarrollo (19 docs · 213 defectos)

| Familia (sin núcleo) | Defectos | Canal dominante | Motor que lo resuelve |
| :--- | ---: | :--- | :--- |
| `05_registros_operativos` | 61 (36 %) | cruzado 32 · tabla 29 | **Reglas Python/Pandas + joins entre registros** |
| `01_especificaciones` | 58 (34 %) | prosa 32 · cruzado 11 · tabla 9 · figura 6 | LLM por requisito + **comparador de parámetros STD** |
| `04_proveedores` (escaneados) | 18 | tabla 18 | OCR DI → reglas (caducidades, respuestas «No», formación) |
| `08_evaluaciones_de_riesgos` | 15 | tabla 11 | Reglas (P×I, Alto sin tratamiento, resumen ≠ registro) |
| `06_verificacion` · `09_auditorias` · `07_interfaces` | 7 · 7 · 5 | tabla | Reglas + cruce IVS ↔ SRS |

- **Cláusulas:** `IS.I.OR.210` = 51 %; después vienen `.240`, `.235`, `.205` y `.220`. La cláusula `—` solo aparece en *Trazabilidad incorrecta* (referencia rota o ID duplicado).
- **Tipos:** No cumple 52 % · Inconsistencia 30 % · Trazabilidad 8 % · Cobertura 8 % · No verificable 3 %.
- **Figuras:** solo 12 defectos y con patrones repetidos entre SRS («conexión directa sin DMZ», «el diagrama omite la aprobación»). Si no funciona a las 17:00, se corta.

---

## 2. Flujo (4 fases + evaluación)

```text
Carpeta PDFs
 │
 ▼ FASE 1 · EXTRACTION (Pablo)                    ≤ 8 min · PARALELO (I/O, 8–16 hilos)
 │   Azure DI prebuilt-layout + caché SHA-256 → ParsedDocument por PDF
 │   (markdown, secciones §, requisitos por regex, tablas, figuras PNG, OCR, fecha de corte)
 │   Fallback: PyMuPDF si DI falla/timeout (marca warning, nunca aborta)
 │
 ▼ FASE 2 · CONTEXTO DEL CORPUS (Víctor + Jose)   ≤ 1 min
 │   LISTA-DOC → versiones vigentes → elige el STD-SEC-001 vigente → CorpusRules (std_params)
 │   Part-IS XML → mapa O(1) NormClause (+ Azure AI Search opcional)
 │   CorpusContext: índice de IDs (req/filas) por doc, DataFrames de registros, rules, docs
 │
 ▼ FASE 3 · AUDITORÍA POR DOCUMENTO (Jose)        ≤ 14 min · bucle externo SECUENCIAL
 │   Orden por rendimiento: 05 → 01 → 04 → 08 → 06 → 09 → 07 → 03 → 02 → 10 → 00 (núcleo al final)
 │   Por documento (paralelo interno vía llm_gateway):
 │     a) Reglas deterministas (tablas + cruces)            → Finding(source="rule")
 │     b) Comparador STD: LLM extrae (param, valor, unidad) → Python compara con dirección
 │     c) Auditor LLM por sección (prosa) con cita literal   → candidatos
 │     d) Visión solo sobre PNG de figuras (+ texto de su §) → candidatos
 │     e) Verificador (otra familia de modelo, 1 llamada por doc en lote) → confirma/refuta (c, d)
 │
 ▼ FASE 4 · VERIFY + SALIDA (Jose)                < 1 min
 │   Validador determinista (claves() de puntuar.py, IDs existen, cláusula, dedup, orden)
 │   ├─► respuestas.csv      (solo status=defecto; escritura progresiva + reescritura final atómica)
 │   └─► audit_traces.json   (todo: defecto/revisar/descartado + evidencia → FRONTEND Marian)
 │
 ▼ EVAL (Álvaro): puntuar.py (con y sin --sin-nucleo) + FP/FN por source_rule + timings.jsonl
```

**Presupuesto de tiempo (objetivo 25 min, con margen sobre 45):** un `DeadlineGuard` en `run_audit.py` mide el tiempo transcurrido.

> **Sin degradación por tiempo (26-nov):** se eliminaron las degradaciones automáticas (sin visión > 18 min, verificación ligera y pool `FAST` > 24 min, solo reglas > 35 min). Todos los documentos se auditan con calidad completa; si se supera `budget.total_s` solo se registra un aviso. La ejecución completa en frío mide ~6–8 min, muy por debajo del límite.

> **Cálculo honesto de latencia:** en un documento con LLM hay al menos 2 esperas encadenadas (auditor → verificador), unos 15–30 s. 75 docs × 25 s ≈ **31 min solo en la fase 3** con bucle puramente secuencial. Mitigaciones, ya incluidas:
> 1. Los registros, STD y LISTA-DOC (~14 docs) no llevan auditor de prosa.
> 2. El mapeo de columnas y la extracción de parámetros se hacen **en lote en la fase 2**, con caché por firma de cabecera.
> 3. Opción `--workers N` en la fase 3 (por defecto `1` para depurar). Los documentos son independientes dado el `CorpusContext` y un solo escritor serializa el CSV. **Se decide a las 16:00 con la ejecución en frío medida.**

---

## 3. Equipo, carpetas y contratos de cada uno

Nadie toca código fuera de su carpeta. La comunicación pasa **solo** por `shared/schemas.py` + `mock_data.json` de cada módulo. `main` siempre ejecutable (`python run_audit.py --mock` corre de punta a punta sin Azure).

| Persona · rama | Carpeta | Entrega (firma exacta) | Hecho cuando… |
| :--- | :--- | :--- | :--- |
| **Pablo** · `mod/extraction` | `extraction/` | `parse_pdf(path: Path) -> ParsedDocument` · `parse_corpus(dir: Path, workers=12) -> list[ParsedDocument]` | 75 PDFs en frío < 8 min. `doc_code` correcto en 75/75. Tablas de `05_` sin filas perdidas. 13 escaneados con OCR |
| **Víctor** · `mod/rag` | `rag/` | `get_clause(id) -> NormClause \| None` · `search_norm(q, top_k=5) -> list[NormClause]` · `load_corpus_rules(docs) -> CorpusRules` | STD vigente elegido por LISTA-DOC (no por nombre de fichero). Parámetros con `direction`. Cláusulas `IS.I.OR.200–260` + AMC/GM |
| **Jose** · `mod/agents` | `agents/` · `verify/` · `run_audit.py` | `audit_document(doc, ctx) -> list[Finding]` · `validate(findings, ctx) -> list[Finding]` · CLI | CSV válido en el kit, reglas de `05_` operativas, verificador y `DeadlineGuard` |
| **Marian** · `mod/frontend` | `frontend/` | Visor sobre `audit_traces.json` + `respuestas.csv` (y `eval/report.json`) | Funciona con `frontend/mock_data.json`, sin depender de la CLI |
| **Álvaro** · `mod/eval` | `eval/` · `agents/prompts/` · `docs/` | `python eval/run_eval.py respuestas.csv` → `eval/report.json` | Informe de F1, cláusulas, recall por canal y FP por `source_rule` en cada integración |

**Integraciones fijas a `main`:** 11:00 · 13:00 (entrega de prueba) · 15:00 · 17:00 · 18:15. PRs pequeños; los cambios en `shared/` solo con el OK de Jose y Víctor y subiendo `SCHEMA_VERSION`.

**Contingencia de carga:** Jose concentra el camino crítico. Las reglas viven en `agents/rules/` con **1 regla = 1 fichero** y un registro automático. Si a las 12:00 Jose va saturado, Víctor (que ya domina `CorpusRules`) o Pablo (que ya domina las tablas) añaden reglas nuevas sin tocar nada más.

---

## 4. Estructura de directorios

```text
hack-ai03/
├── run_audit.py                  # CLI: --input --output [--workers 1] [--only DOC] [--no-vision] [--no-verify] [--mock]
├── config.yaml                   # Pools de modelos, concurrencia, umbrales, presupuesto de tiempo (sin secretos)
├── .env.example                  # AZURE_DI_*, AZURE_OPENAI_*, AZURE_SEARCH_*, DATABRICKS_HOST/TOKEN
├── .gitignore                    # .env, data/, .cache/, out/
├── pyproject.toml                # Dependencias fijadas
│
├── shared/                       # ── CONGELADO EN HORA 0 (cambios solo vía PR acordado) ──
│   ├── schemas.py                # Contratos Pydantic v2 (§6)
│   ├── puntuar.py                # COPIA LITERAL del oficial (no editar): se importa claves()
│   ├── config.py                 # config.yaml + .env
│   ├── llm_gateway.py            # Pools, round-robin, failover 429/5xx, JSON validado, caché de respuestas
│   ├── cache.py                  # Caché por SHA-256 (disco local; ADLS opcional)
│   └── timing.py                 # Context manager → eval/timings.jsonl
│
├── extraction/                   # ── PABLO ──
│   ├── doc_intelligence.py       # prebuilt-layout (markdown + tables + figures + OCR), reintentos, timeout
│   ├── table_parser.py           # Tablas DI → TableData (cabeceras multi-fila, celdas fusionadas, tablas partidas entre páginas)
│   ├── structure.py              # Secciones §N, requisitos (regex PAT), fecha del doc y fecha de corte
│   ├── figure_cropper.py         # Recorte PNG por bounding box + caption + texto de su sección
│   ├── doc_metadata.py           # doc_code (cabecera > nombre de fichero > tabla de núcleo), versión, familia
│   └── mock_data.json
│
├── rag/                          # ── VÍCTOR ──
│   ├── easa_xml_parser.py        # XML EASA → data/easa_clauses.json (IS.I.OR.200–260, IR/AMC/GM, subpuntos (a)(1))
│   ├── retriever.py              # Mapa O(1) en RAM (primario) + búsqueda híbrida en Azure AI Search (opcional)
│   ├── indexer.py                # Subida única a Azure AI Search
│   ├── corpus_rules.py           # LISTA-DOC → versiones vigentes; STD-SEC-001 vigente → StdParam con dirección
│   └── mock_data.json
│
├── agents/                       # ── JOSE (prompts con ÁLVARO) ──
│   ├── context.py                # Construye CorpusContext (fase 2)
│   ├── pipeline.py               # audit_document(): reglas → comparador STD → auditor → visión → verificador
│   ├── rules/                    # Nivel 3 determinista: 1 fichero = 1 familia de reglas, autorregistradas
│   │   ├── base.py               # @rule(id, applies_to=firma_columnas, clause, tipo, canal)
│   │   ├── column_roles.py       # Cabeceras → roles canónicos (alias + LLM FAST en lote, caché por firma)
│   │   ├── accesos.py  formacion.py  vulnerabilidades.py  copias.py  claves.py  cambios.py
│   │   ├── excepciones.py  incidentes.py  notificaciones.py  riesgos.py  verificacion.py
│   │   ├── auditorias.py  proveedores.py
│   │   └── trazabilidad.py       # IDs duplicados, referencias rotas, requisito inexistente, cobertura IVS↔SRS
│   ├── std_comparator.py         # (param, valor, unidad) extraído por LLM → compara con StdParam.direction
│   ├── doc_auditor.py            # Auditor LLM por sección (prosa, SRS, políticas, matriz)
│   ├── vision_auditor.py         # Figura PNG + texto de su § → contradicciones
│   ├── verifier.py               # Refutador en lote, otra familia de modelo
│   └── prompts/                  # .txt editables por Álvaro: doc_audit, matrix_audit, std_extract,
│                                 #   column_roles, figure_audit, verify
│
├── verify/                       # ── JOSE ──
│   ├── validator.py              # Reglas de §5 (claves, existencia de IDs, cláusula, dedup, orden)
│   └── writers.py                # CSV progresivo + reescritura atómica final + audit_traces.json
│
├── eval/                         # ── ÁLVARO ──
│   ├── run_eval.py               # puntuar.py (normal y --sin-nucleo) + report.json
│   ├── error_analysis.py         # FP/FN por source_rule, canal, familia; candidatos a umbral/tope
│   └── timings.jsonl
│
├── docs/                         # ── ÁLVARO ── README (Tabla 10 del jurado), decisiones, diagramas
└── frontend/                     # ── MARIAN ── navantia-frontend-main adaptado (solo lectura de JSON/CSV)
```

`data/` (no versionado): `data/normativa/easa_part_is/Easy Access Rules for Information Security — Revision from December 2025.xml`, corpus local y caché. **Cada persona lo descarga a su máquina**; no se sube a Git.

---

## 5. Reglas de ubicación y validación (alineadas con `puntuar.py`)

Cómo empareja el puntuador oficial (leído del código):

- Extrae de `ubicacion` dos conjuntos con `claves()`: **específicas** (`PAT`: `SEC-REQ-004`, `C2L-SEC-025`, `VUL-2026-071`, `E-1060`, `u1005`/`adm1014`, `H-01-07`, `R-19`, `P-05`, `MSG-07`, `DIR-05`, `IS.I.OR.205(a)`…) y **genéricas** (`GEN`: `Tabla 3`, `Figura 1`, `§5.6`, `«texto»`, `C2L`/`MPS`/…, `ABC (2026-05-11)`, `documento completo`).
- Si una clave específica coincide con un defecto libre del mismo documento, **acierta**.
- Si **cualquiera de los dos lados no tiene específicas**, gana el defecto libre con **más claves genéricas en común**.
- Si ambos lados tienen específicas pero distintas, **no hay coincidencia** (aunque coincida la `Tabla N`).
- Cada defecto se empareja **una sola vez** y las filas se procesan **en el orden del CSV**. La cláusula se compara por **igualdad exacta de cadena**.

**Formato canónico de `ubicacion`** (copiar el estilo de la clave):

| Caso | Formato | Ejemplo |
| :--- | :--- | :--- |
| Requisito | `ID (§X)` | `C2L-SEC-025 (§6.4)` |
| Contradicción entre requisitos | `ID ↔ NNN` (el ID defectuoso primero) | `SEC-REQ-011 ↔ 010` |
| Fila de tabla con ID | `Tabla N (§X), ID` | `Tabla 3 (§5), R-19` · `Tabla 1, VUL-2026-071` · `Tabla 1, cuenta u1005` |
| Fila sin ID (sistema + fecha) | `Tabla N, SIS (fecha)` | `Tabla 2, OPC (2026-01-22 21:46)` |
| Fila por texto de celda | `Tabla N (§X), «celda»` | `Tabla 1 (§3), «Protocolo de transporte»` |
| Figura | `Figura N (§X)` | `Figura 1 (§2.3)` |
| Apartado / prosa | `§X` o `§X ↔ §Y` | `§13` |
| Resumen ≠ detalle | `Tabla N (§X) ↔ tabla de resultados` | `Tabla 4 (§6) ↔ registro de riesgos` |

**Validador (`verify/validator.py`), en este orden:**

1. `documento` ∈ códigos parseados del corpus.
2. `esp, gen = shared.puntuar.claves(ubicacion)`: hay que tener `esp ∪ gen ≠ ∅`. **Nunca `Documento` a secas** (no casa con ninguna regex y no puntúa nunca).
3. **Anti-alucinación:** cada clave específica tiene que existir literalmente en el texto del documento (o en el documento cruzado citado). Cada `Tabla N`/`Figura N` tiene que existir en `ParsedDocument`.
4. **Anti-claves espurias:** si `claves()` encuentra un ID que no querías (p. ej. `(?:u|adm)[\w-]*\d+` casa con `resumen_2026`), se limpia la ubicación. Solo se incluye el ID **del elemento defectuoso**: el que lo contradice va en la justificación (un ID extra distinto rompe el emparejamiento genérico).
5. `clausula` ∈ `^IS\.I\.OR\.2\d{2}$` y existe en el mapa EASA, o `—` (solo para *Trazabilidad incorrecta* por referencia rota o ID duplicado). `tipo` ∈ los 5 literales exactos.
6. **Dedup:** dos hallazgos colisionan si son del mismo documento y comparten una clave específica, o si ninguno tiene específicas y sus conjuntos genéricos son iguales. Se queda el de `source="rule"` y, a igualdad, el de mayor `confidence`. *(En la clave nunca se repite un ID específico dentro de un documento.)*
7. **Tope LLM por documento:** máximo `max_llm_findings_per_doc` (por defecto 12, calibrado por Álvaro). Los de `rule` no tienen tope.
8. **Orden de escritura:** primero las filas con clave específica y después las solo genéricas, para que una genérica no «robe» un defecto que casaría con una específica.
9. CSV en UTF-8 (`newline=""`, `csv.QUOTE_MINIMAL`), cabecera `documento,ubicacion,tipo,clausula,justificacion`, `—` = U+2014. Justificación de 1 frase con cifra o cita («Revocación en 72 h; STD-SEC-001 v3.0 exige 24 h»).

---

## 6. Contratos (`shared/schemas.py`) — congelados en hora 0

```python
from datetime import date
from enum import Enum
from typing import Literal
from pydantic import BaseModel, Field

SCHEMA_VERSION = "1.0"

class Canal(str, Enum):
    PROSA = "prosa"; TABLA = "tabla"; CRUZADO = "cruzado"; FIGURA = "figura"

class Tipo(str, Enum):
    NO_CUMPLE = "No cumple"; INCONSISTENCIA = "Inconsistencia"
    COBERTURA = "Cobertura faltante"; TRAZABILIDAD = "Trazabilidad incorrecta"
    NO_VERIFICABLE = "No verificable"

class Status(str, Enum):
    DEFECTO = "defecto"; REVISAR = "revisar"; DESCARTADO = "descartado"

# ---------- Pablo → todos ----------
class Section(BaseModel):
    ref: str                       # "§5.6" (sin espacio)
    title: str
    page: int
    text: str

class Requirement(BaseModel):
    req_id: str                    # "C2L-SEC-025" / "SEC-REQ-004" / "DIR-05"
    section_ref: str | None
    page: int
    text: str                      # texto literal completo del requisito
    cited_clauses: list[str] = []  # "IS.I.OR.210" citadas por el propio requisito
    refs: list[str] = []           # otros IDs que menciona (para referencias rotas)

class TableData(BaseModel):
    table_ref: str                 # "Tabla 3" (numeración del documento, no de DI)
    section_ref: str | None        # "§5"
    page: int
    caption: str
    columns: list[str]             # cabeceras normalizadas (strip, sin saltos)
    rows: list[dict[str, str]]     # celdas como texto literal; tipado en agents/rules
    def to_df(self): ...           # pandas.DataFrame(self.rows, columns=self.columns)

class FigureCrop(BaseModel):
    figure_ref: str                # "Figura 2"
    section_ref: str | None
    page: int
    caption: str
    png_path: str
    nearby_text: str               # texto de la misma § (para contraste)

class ParsedDocument(BaseModel):
    doc_code: str                  # "SRS-SEC-C2L" (de la cabecera del PDF)
    version: str | None            # "3.0"
    title: str
    family: str                    # "05_registros_operativos" (carpeta o prefijo de código)
    file_path: str
    sha256: str
    is_scanned: bool
    n_pages: int
    doc_date: date | None
    cutoff_date: date | None       # «fecha de corte» de registros/auditorías (¡no usar date.today()!)
    markdown: str
    sections: list[Section]
    requirements: list[Requirement]
    tables: list[TableData]
    figures: list[FigureCrop]
    known_ids: list[str]           # todas las claves PAT presentes en el doc (para el validador)
    warnings: list[str] = []

# ---------- Víctor → Jose ----------
class NormClause(BaseModel):
    clause_id: str                 # "IS.I.OR.230" (nivel punto, el que puntúa)
    point_id: str                  # "IS.I.OR.230(a)(1)" o igual a clause_id
    rule_type: Literal["IR", "AMC", "GM"]
    title: str
    text: str
    parent_id: str | None

class StdParam(BaseModel):
    key: str                       # "revocacion_acceso_baja" (snake_case estable)
    label: str                     # texto original del STD
    value: float
    unit: Literal["min", "h", "d", "mes", "año", "%", "caracteres", "version", "otro"]
    direction: Literal["max", "min", "eq"]   # max: valor del doc > STD ⇒ defecto (más exigente NO es defecto)
    scope: str | None              # "crítica", "privilegiada", ...
    source_ref: str                # "STD-SEC-001 v3.0 §4, Tabla 2"

class DocVersion(BaseModel):
    doc_code: str
    version: str
    status: str                    # literal de LISTA-DOC ("En vigor", "Obsoleto", ...)
    in_force: bool

class CorpusRules(BaseModel):
    std_code: str                  # "STD-SEC-001"
    std_version: str               # la vigente según LISTA-DOC
    std_params: dict[str, StdParam]
    master_list: dict[str, DocVersion]
    warnings: list[str] = []       # p. ej. "2 versiones de STD-SEC-001; vigente 3.0"

# ---------- Jose → Verify / CSV / Frontend / Eval ----------
class Finding(BaseModel):
    # columnas de respuestas.csv
    documento: str
    ubicacion: str
    tipo: Tipo
    clausula: str = Field(pattern=r"^(IS\.I\.OR\.2\d{2}|—)$")
    justificacion: str = Field(max_length=300)
    # trazabilidad (solo audit_traces.json)
    finding_id: str                # sha1(documento|claves ordenadas)[:12]
    canal: Canal
    source: Literal["rule", "llm", "vision"]
    source_rule: str | None        # "vulnerabilidades.plazo_correccion" / "doc_audit.v3"
    evidence_quote: str            # cita literal del documento
    evidence_page: int | None
    norm_refs: list[str] = []      # ["STD-SEC-001 v3.0 §4", "IS.I.OR.210(a)"]
    related_docs: list[str] = []   # ["REG-PER-2026"] en cruces
    figure_png: str | None = None
    confidence: float = Field(ge=0, le=1)
    auditor_model: str | None = None
    verifier_model: str | None = None
    verifier_verdict: Literal["confirmado", "refutado", "no_verificado"] = "no_verificado"
    status: Status
    match_keys: list[str] = []     # claves() calculadas por el validador
    notes: list[str] = []          # motivos de descarte / avisos del validador (visibles en el frontend)

class DocRun(BaseModel):
    doc_code: str; family: str; seconds: float
    n_defecto: int; n_revisar: int; error: str | None = None

class AuditTrace(BaseModel):       # = audit_traces.json (contrato de Marian)
    schema_version: str = SCHEMA_VERSION
    run_id: str; started_at: str; input_dir: str; total_seconds: float
    corpus_rules: CorpusRules
    docs: list[DocRun]
    findings: list[Finding]        # incluye revisar y descartado
```

`CorpusContext` (en `agents/context.py`, no se serializa): `docs: dict[doc_code, ParsedDocument]`, `rules: CorpusRules`, `norm: dict[clause_id, NormClause]`, `id_index: dict[id, list[doc_code]]` y `registers: dict[doc_code, dict[table_ref, DataFrame tipado]]`.

**Mocks:** cada módulo publica su `mock_data.json` generado con `Model.model_dump_json()` a partir de un documento real (`SRS-SEC-NIMBUS-GCS` y `REG-VUL-2026`) antes de las 11:00.

---

## 7. Motores por canal

### 7.1 Nivel 3 · Reglas deterministas (`agents/rules/`) — el 48 % + 27 % de la nota

- **Tipado:** `column_roles.py` mapea cabeceras a roles canónicos (`id`, `persona`, `fecha_alta`, `fecha_baja`, `severidad`, `fecha_deteccion`, `fecha_correccion`, `fecha_limite`, `estado`, `evidencia`, `mfa`, `privilegiada`, `resultado`, `rto`, `tiempo_real`, `probabilidad`, `impacto`, `nivel`, `verificador`, `responsable`…). Primero con alias por regex; lo desconocido con 1 llamada `FAST` **en lote** en la fase 2, con caché por firma de cabecera. Las fechas se parsean con `dayfirst=False` (ISO en el corpus) y error a `NaT`, nunca excepción.
- **Umbrales:** siempre `ctx.rules.std_params[...]`. Si falta el parámetro, la regla **no se dispara** (va a `revisar`), no se inventa el valor.
- **Fecha de referencia:** `doc.cutoff_date` → `doc.doc_date` → nunca `today()`.
- **6 patrones genéricos** (las reglas concretas son instancias de estos):

| Patrón | Ejemplos de la clave | Cláusula típica |
| :--- | :--- | :--- |
| Δ entre 2 fechas > límite STD (por severidad o ámbito) | Vulnerabilidad crítica corregida en 61 d (máx. 7) · incidencia de copia corregida en 10 d (máx. 24 h) · 316 d entre pruebas (máx. 6 meses) | 210 · 220 |
| Fecha vs fecha de corte (vencido, caducado, antigüedad) | Hallazgo abierto con fecha límite vencida · última prueba hace 270 d · certificación caducada antes de la declaración · formación de proveedor con > 12 meses | 260 · 220 · 235 · 240 |
| Campo obligatorio vacío / «No» / «N/A» / sin evidencia | Cuenta privilegiada sin MFA · cerrada sin verificación · «Conforme» sin evidencia · respuesta P-05 «No» | 210 · 260 · 235 |
| Valor derivado mal calculado | P×I = 16 marcado «Medio» · fecha límite calculada con 90 d para una crítica · resumen 95/0 frente a detalle 92/3 · «Satisfactoria» con 15 h frente a RTO 4 h | 205 · 210 · 245 · 220 |
| Join entre registros o documentos | Cuenta activa de persona dada de baja (REG-PER) · formación posterior al alta de cuenta (REG-ACC) · puntuación < 80 % con cuenta activa · requisito de SRS no verificado en IVS | 210 · 240 |
| Integridad de IDs | Requisito verificado que no existe en el SRS · referencia a `SEC-REQ-099` inexistente · ID duplicado | 210 · `—` |
| Segregación / rol | Cierre verificado por el propio responsable · subcontratista sin autorización | 260 · 235 |

- Cada regla devuelve `Finding(source="rule", confidence=0.95, status=defecto)` con la ubicación en el formato de §5 y una justificación con las cifras calculadas.
- **Cobertura del corpus oculto:** hay registros sin clave (`REG-KEY`, `REG-CAM`, `REG-EXC`, `REG-NOT`, `LOG-INC-*`). Aplicadles los mismos patrones (rotación de claves, cambios sin aprobación o evaluación previa, excepciones caducadas, notificación a la autoridad fuera del plazo **de Part-IS**, que se toma del XML y no del STD).

### 7.2 Comparador de parámetros STD (`std_comparator.py`) — el «cruzado» de especificaciones

1. El LLM (`FAST`, JSON) extrae de cada requisito o celda: `{req_id, param_key ∈ std_params, valor, unidad, cita}`.
2. Python normaliza unidades y compara según `direction`. Es defecto solo si es **menos exigente** que el STD vigente.
3. Genera `Inconsistencia`/`No cumple` con la ubicación `C2L-SEC-026 (§6.4)` y la justificación «2 h frente a los 15 min de STD-SEC-001 v3.0».

**Ojo:** las celdas de tablas resumen también cuentan (`Tabla 5 (§4) ↔ C2L-SEC-075`: «30/90/180 días»).

### 7.3 Auditor LLM de prosa (`doc_auditor.py`)

- **Entrada por llamada:** una sección del documento con sus requisitos literales, el texto IR de las cláusulas candidatas (todas cuando la sección es corta; si no, top-k de `search_norm`), los `std_params` relevantes y la lista de los 5 tipos con sus criterios.
- **Salida JSON:** `[{ubicacion, tipo, clausula, evidence_quote, razon, confidence}]`. Si `evidence_quote` no aparece literalmente en el documento, se descarta.
- **Detectores previos baratos (candidatos, no defectos):**
  - Léxico de no verificable: «debida diligencia», «adecuado», «resiliente», «en la medida de lo posible».
  - Léxico de no obligatorio: «se recomienda», «podrá», «cuando sea posible».
  - Cláusula citada ≠ tema del requisito (trazabilidad).
  - Cobertura frente a Part-IS: por ejemplo, la §5.6 cubre detección y respuesta pero no la recuperación de `.220`.
- **Prompt anti-FP:** «más exigente que el estándar NO es defecto», «si depende de otro documento, consulta el contexto antes de afirmar» y «ante la duda, no lo reportes».

### 7.4 Visión (`vision_auditor.py`) — al final, opcional

PNG de la figura + caption + `nearby_text` → JSON `{elementos, flujos, contradicciones:[{descripcion, texto_contradicho}]}`. Solo emite si la contradicción cita una frase literal del texto. Patrones vistos: flujo que omite una etapa que el texto exige, conexión directa que se salta la DMZ o el firewall, y canal sin protección.

### 7.5 Contraste multi-modelo sin romper la latencia

| Rol | Pool | Modelos (por defecto) | Se usa en |
| :--- | :--- | :--- | :--- |
| Auditor | `REASONING` | `claude-opus-5-5` → `claude-sonnet-5-5` (Microsoft Foundry) | Prosa, matriz |
| Extractor | `FAST` | `claude-haiku-5-5` → `gpt-6` luna | Columnas, parámetros STD |
| Verificador | `VERIFY` | **Otra familia:** `gpt-6.2` sol → `gpt-6.1` terra → `gpt-6` luna (Azure OpenAI, Responses API) | Candidatos LLM y de visión |
| Visión | `VISION` | `gpt-6.2` sol → `gpt-6.1` terra → `claude-opus-5-5` | Figuras |
| Lectura de escaneados | `SCAN_CLAUDE` / `SCAN_GPT` | `claude-opus-5-5` / `gpt-6.2` sol (→ terra → luna) | Consenso de tablas con DI (extraction/) |

Todos los LLM van por los recursos comunes de Azure (Microsoft Foundry, clave `AZURE_LLM_KEY`); **sin Databricks**. Embeddings: `text-embedding-3-large` (3072 dims). `pool_mode: priority`: cada pool usa siempre su primer endpoint y los siguientes solo si falla o no tiene deployment.

- El verificador recibe **todos los candidatos del documento en 1 llamada** (lotes de ≤ 10 en paralelo) con la cita, el texto normativo y el parámetro STD. Responde `confirmado`/`refutado` + motivo. `refutado` ⇒ `descartado`. Si no responde a tiempo ⇒ `revisar` (no se escribe).
- Las reglas deterministas **no se verifican** (ahorra más de la mitad de las llamadas).
- `status = defecto` si `confidence ≥ τ` (por defecto 0,6, lo calibra Álvaro) y el veredicto ≠ `refutado`.

### 7.6 `shared/llm_gateway.py`

```python
gateway.chat(pool: Literal["FAST","REASONING","VERIFY","VISION"], messages, *,
             schema: type[BaseModel] | None = None, images: list[str] = [],
             temperature: float = 0, max_tokens: int = 2000, timeout: int = 60) -> LLMResult
# LLMResult: text, parsed (validado con Pydantic, 1 reintento si falla), model, latency_ms, tokens_in/out
gateway.embed(texts: list[str]) -> list[list[float]]
```

- Round-robin por pool, failover en `429`/`5xx`/timeout al siguiente endpoint, backoff con *jitter*. Semáforo global (`max_concurrency: 16`) más uno por endpoint.
- Clientes compatibles con la API de OpenAI y de Anthropic; endpoints y claves solo desde `.env`/`config.yaml`.
- **Caché de respuestas** por `sha256(modelo + mensajes)`: las reejecuciones sobre el corpus de trabajo son casi gratis y deterministas.
- **Proveedores externos (FreeLLM y claves extra): desactivados por defecto.** Los endpoints de Databricks y Azure bastan. Activarlos solo con el OK de los mentores, porque los PDFs saldrían de la plataforma.

### 7.7 Mapa tema → cláusula (semilla para prompts y reglas)

| Tema | Cláusula |
| :--- | :--- |
| Gobernanza del ISMS | `IS.I.OR.200` |
| Evaluación de riesgos, interfaces con terceros, periodicidad de la evaluación | `.205` |
| Controles técnicos: accesos, MFA, cifrado, vulnerabilidades, segmentación, TLS, sesiones | `.210` |
| Reporte interno | `.215` |
| Incidentes: detección, respuesta y recuperación; copias de seguridad y restauración | `.220` |
| Hallazgos de la autoridad | `.225` |
| Notificación externa a la autoridad | `.230` |
| Proveedores y subcontratación | `.235` |
| Personal, formación y concienciación | `.240` |
| Registros, retención y logs de auditoría | `.245` |
| Manual (ISMM) | `.250` |
| Cambios | `.255` |
| Auditorías internas, no conformidades y mejora | `.260` |

---

## 8. Detalles de extracción que rompen la nota si se ignoran

- **`doc_code`:** de la cabecera del PDF. Si no, del nombre (`^Doc_\d+_([A-Z0-9]+(?:-[A-Z0-9]+)+)_`). Los ficheros de núcleo no llevan código en el nombre (`Doc_1_Especificacion…` → `SRS-SEC-NIMBUS-GCS`, `Doc_2_Politica…` → `ISMS-POL-NIMBUS`, `Doc_3_Procedimiento…` → `PR-SEC-012`, `Doc_4_Declaracion…` → `SUP-SEC-ACME`, `Doc_5_Registro…` → `LOG-INC-2026`; verificar con la cabecera). `LOG-INC-2026` ≠ `LOG-INC-2026-S1`.
- **Versiones:** el corpus trae `STD-SEC-001` **y** `STD-SEC-001-V2`. La vigente la decide `LISTA-DOC`, nunca el nombre de fichero ni «la más alta». Ninguna versión del STD se audita (el STD no tiene defectos). LISTA-DOC se usa solo como referencia, salvo que Álvaro vea valor en auditarla.
- **Familia:** carpeta padre `NN_*`. Si la entrada viene plana, se deduce del prefijo (`SRS`→01, `STD/POL/MAN/LISTA`→02, `PR`→03, `SUP/ANX`→04, `REG/LOG`→05, `IVS`→06, `ICD`→07, `EVR`→08, `AUD/ACT`→09, `MCM`→10).
- **Tablas:** numeración del documento («Tabla 3»), no índice de DI. Hay que unir las tablas partidas entre páginas y no perder la primera fila si DI la toma por cabecera. Los `ID`/fechas se conservan como texto literal.
- **Escaneados (13):** DI con OCR. Se marca `is_scanned` y se reduce la confianza de los hallazgos LLM (no la de las reglas sobre fechas bien parseadas).
- **Rendimiento:** 8–16 peticiones de DI concurrentes, con timeout de 120 s por documento y reintento 1 vez. La caché por SHA-256 hace que el núcleo (idéntico) salga instantáneo en el corpus oculto.

---

## 9. Plan del día (anclado a las entregas; ajustad a la hora real de inicio)

| Bloque | Qué sale funcionando | Hito / criterio de corte |
| :--- | :--- | :--- |
| **A · Hasta 11:00** | `shared/` congelado (schemas, gateway, `puntuar.py` copiado). Pablo: DI + caché en los 9 PDFs del nivel 1 y en `05_`. Víctor: `easa_clauses.json` + LISTA-DOC + STD vigente → `CorpusRules`. Jose: `run_audit.py` de punta a punta con mocks + validador. Álvaro: `run_eval.py` + ejemplo GCS puntuado. Marian: visor con mock. | `run_audit.py --mock` genera un CSV que `puntuar.py` acepta |
| **B · 11:00–13:00** | Extracción de los 75 en frío (medir tiempo). Primeras reglas de `05_` (vulnerabilidades, accesos, formación, copias). Auditor de prosa en SRS. | **13:00: CSV de prueba entregado** (aunque sea solo con reglas + SRS) |
| **C · 13:00–16:00** | Comparador STD, joins entre registros, riesgos, auditorías, IVS ↔ SRS, proveedores (OCR). Verificador. Álvaro: FP por `source_rule` y calibración de τ y del tope. | `F1 ≥ 0,50` con `--sin-nucleo` sobre el kit. **16:00: ejecución completa en frío medida → decidir `--workers`** |
| **D · 16:00–18:15** | Visión (solo si C está estable), matriz Part-IS, revisión manual de una muestra de los 56 sin clave. Marian: visor conectado a la ejecución real. | `F1 ≥ 0,60`, cláusulas ≥ 80 %, 2 ejecuciones en frío < 30 min. **Si la visión no funciona a las 17:00, se corta** |
| **18:15–18:30** | Merge final, tag `v-final`, `pip install` limpio en la máquina de ejecución, `.env` comprobado | *Feature freeze* |
| **18:30–19:15** | Ejecución sobre el corpus oculto. Plan B: si algo falla a mitad, se reejecuta (la caché conserva lo ya extraído). Plan C: `--no-vision --no-verify` | Entrega de `respuestas.csv` |

---

## 10. Riesgos de 1 día y mitigación

| Riesgo | Impacto | Mitigación |
| :--- | :--- | :--- |
| La extracción con DI en frío se lleva 20+ min | Fuera de tiempo | Concurrencia 8–16, timeout por documento, fallback a PyMuPDF, medir a las 13:00 |
| Bucle secuencial con LLM > 30 min | Fuera de tiempo | Sin LLM en registros, extracción en lote en la fase 2, `--workers`, `DeadlineGuard` |
| Ubicación bien detectada pero sin coincidencia | Pierde TP y suma FP | Formato canónico de §5, `claves()` oficial en el validador, orden específicas → genéricas |
| Usar el STD obsoleto | Decenas de FP/FN | Selección por LISTA-DOC y warning visible en `audit_traces.json` |
| Sobreajuste a los 19 docs de la clave | F1 cae en el corpus oculto | Reglas por firma de columnas, prompts sin ejemplos del corpus salvo el de GCS, revisión de una muestra de los 56 |
| FP del LLM en prosa | Baja la precisión | Cita literal obligatoria, verificador de otra familia, τ calibrado, tope por documento |
| Rate limit (429) a mitad de la ejecución final | Documentos sin auditar | Pools multi-endpoint, failover, caché, escritura progresiva, degradación por tiempo |
| Cambios de contrato a media tarde | Integración rota | `SCHEMA_VERSION`, mocks por módulo, integraciones a horas fijas |
| Escaneados con OCR ruidoso (fechas e IDs) | FP en reglas | Validar el formato de los IDs con `PAT` y descartar las filas con fechas imparseables (`revisar`) |

---

## 11. Recursos (Databricks del hackathon, perfil CLI `<perfil>`)

- **Paquete de inicio:** `/Shared/02_paquete_inicio_NIMBUS/` (`nivel_1_documentos/`, `ENUNCIADO_por_niveles.md`, `NORMATIVA_baseline.md`, `ejemplo_respuestas_SRS-SEC-NIMBUS-GCS.csv`)
- **Corpus completo:** `/Shared/03_corpus_trabajo_NIMBUS/` (75 PDFs, carpetas `00_`–`10_`)
- **Kit de evaluación:** `/Shared/06_kit_desarrollo_equipos/` (`puntuar.py`, `clave_desarrollo.csv`, `LEEME.md`)
- **Volumen ADLS (caché y artefactos):** volumen del workspace del equipo
- **Endpoints READY:** `databricks-claude-opus-5-5`, `databricks-claude-sonnet-5-5`, `databricks-claude-haiku-5-5`, `databricks-gpt-oss-120b`, `databricks-gpt-oss-20b`, `databricks-qwen35-122b-a10b`, `databricks-llama-4-maverick`, embeddings `databricks-qwen3-embedding-0-6b`
- **Azure:** Document Intelligence (`prebuilt-layout`), OpenAI (`GPT-5.5`, `GPT-5.4 mini`), AI Search
- **Part-IS:** XML de EASA (dic. 2025) en `data/normativa/easa_part_is/` (local, no versionado)
- **Frontend base:** `navantia-frontend-main` (Next.js + shadcn/ui + Recharts). El backend antiguo se descarta.

```bash
# Descarga del kit (ejemplo)
databricks workspace export /Shared/06_kit_desarrollo_equipos/puntuar.py --file shared/puntuar.py --format AUTO -p <perfil>
```
