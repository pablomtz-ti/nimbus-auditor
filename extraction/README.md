# extraction/ — PDF → JSON + Markdown con metadatos

Extractor híbrido del corpus NIMBUS. Cada PDF se convierte en un `DocumentRecord`
(`models.py`) que se guarda como `<doc_code>.json` + `<doc_code>.md`. Los agentes consumen la
versión reducida `ParsedDocument` (`shared/schemas.py`, contrato congelado) vía `parse_corpus()`.

## Cómo funciona

| Contenido | Motor | Por qué |
|---|---|---|
| Estructura (secciones, tablas, celdas, figuras) | Azure Document Intelligence `prebuilt-layout` (`doc_intelligence.py`) + reglas (`structure.py`, `table_parser.py`) | DI sabe qué es cada cosa y dónde está |
| Texto de páginas **digitales** | PyMuPDF: palabras de la capa PDF dentro de cada caja de DI (`text_layer.py`) | DI hace OCR incluso en digitales y se equivoca; la capa PDF es exacta |
| Columnas que DI fusiona / tablas que no detecta | Posición de las palabras de la capa PDF (`text_layer.py`) | «Nombre Fecha» → dos columnas; pie «Tabla N.» sin tabla → rejilla PyMuPDF |
| Tablas de páginas **escaneadas** | Consenso DI + Claude Opus 5.5 + GPT 6.1 sol (`scan_readers.py`, `consensus.py`) | El OCR de DI falla en fotocopias; dos lectores independientes votan celda a celda |
| Metadatos | Reglas deterministas (`doc_metadata.py`, `column_types.py`, `coherence.py`, `people.py`) | Reproducible, sin coste |
| Figuras | Recorte PNG (`figures.py`); grafo con visión opcional (`--vision`) | |

**Consenso (escaneados).** Claude y GPT leen las tablas solo de la imagen, sin ver a DI. Por celda:
mayoría (≥ 2 iguales); si solo difieren en tildes/puntuación, la lectura que cumple el formato de la
columna; si no hay mayoría, el validador de formato (fecha ISO, `IS.I.OR.2xx`, ID) o la preferencia.
Nada se corrige en silencio: toda celda sin unanimidad queda en `cell_reviews` con todas las lecturas.
Los errores del propio documento se conservan (los lectores copian literal).

## Ejecutar

```bash
pip install -e .                       # pymupdf, azure-ai-documentintelligence, anthropic, openai…
python -m extraction --input data/corpus --out data/extraccion
python -m extraction --input data/corpus --out out/x --only REG-VUL-2026 SRS-SEC-C2L
python -m extraction --input data/corpus --out out/x --no-hybrid    # solo DI (sin capa PDF ni LLM)
python -m extraction --input data/corpus --out out/x --vision       # + grafo de las figuras
```

Variables en `.env` (ver `.env.example`): `AZURE_AI_ENDPOINT` / `AZURE_AI_KEY` (Document Intelligence),
`AZURE_LLM_KEY`, `AZURE_ANTHROPIC_RESOURCE` (Claude en Foundry), `AZURE_OPENAI_ENDPOINT`,
`AZURE_OPENAI_DEPLOYMENT_SOL` (GPT). Modelos y pools en `config.yaml` (`SCAN_CLAUDE`, `SCAN_GPT`).
Sin lectores LLM configurados, los escaneados se procesan solo con DI (con aviso).

Caché (`.cache/`): DI por SHA-256 del PDF, respuestas LLM por petición, registro por
`SHA + EXTRACTION_VERSION`. Reejecutar el corpus con caché tarda segundos. Si cambias el código del
extractor, sube `EXTRACTION_VERSION` (`models.py`) o borra `.cache/extraction/`.

## Salida (`data/extraccion/`)

```
docs/<doc_code>.json    DocumentRecord completo
docs/<doc_code>.md      front matter YAML + markdown + figuras + coherencia + revisión de celdas
figuras/<doc_code>/     recortes PNG de las figuras
index.json · inventario.csv   resumen por documento
personas.json           directorio de personas del corpus (roles, apariciones)
```

Campos principales de cada `DocumentRecord`:

- **Identificación y normativa**: `doc_code`, `version`, `title`, `tipo_documento`, `family`,
  `subsistema`, `marco_normativo`, `clausulas_declaradas`, `rango_jerarquia`, `es_referencia`.
- **Fechas y vigencia**: `doc_date` (aprobación), `cutoff_date` (fecha de corte), `historial`,
  `aprobaciones`, `vigencia` (cruce con LISTA-DOC).
- **Contenido**: `sections`, `requirements` (ubicación lista para el CSV, cláusulas, valores numéricos,
  lenguaje vago), `tables` (filas literales + `row_ids`, `row_ubicaciones`, `column_types`,
  `typed_rows` con fechas/plazos/sí-no normalizados), `figures`, `references`, `known_ids`.
- **Calidad**: `coherencia` (versiones, orden de fechas, independencia responsable/verificador;
  avisos, con `posible_ocr` en escaneados), `cell_reviews` (consenso), `extraction`, `warnings`.

## Evaluar

```bash
python -X utf8 eval/extraction/evaluar_extraccion.py data/extraccion data/kit/clave_desarrollo.csv
```

Resultado sobre el corpus de trabajo (75 documentos: 62 digitales, 13 escaneados):

| Métrica | Valor |
|---|---|
| Celdas digitales idénticas a la capa PDF | 99,99 % (35 782/35 786; las 4 restantes son textos unidos entre filas, correctos) |
| Tablas numeradas / figuras | 378/378 · 59/59 |
| Requisitos | 1082/1082 |
| Vigencia según LISTA-DOC | 75/75 |
| Escaneados: celdas dudosas tras el consenso | 5/3272 (0,15 %) |
| Escaneados con referencia manual (3 docs) | 99,85 % de celdas exactas |
| Defectos de `clave_desarrollo.csv` localizables | 205/213 (los 8 restantes son de documento completo o filas ausentes) |

Limitaciones conocidas: el texto corrido de los escaneados solo lo lee DI (sin consenso); la
preferencia entre lectores del consenso no está calibrada contra una referencia independiente;
`coherencia`, `column_types` y `personas` aún no viajan en `ParsedDocument`.
