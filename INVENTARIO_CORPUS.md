# Inventario de `databricks_shared/`

Qué hay en cada carpeta y para qué sirve.

**Leyenda**
- ★ = tiene clave de respuestas en el kit, así que se puede medir con `puntuar.py`.
- 🖼️ = escaneado, sin texto digital. Hay que leerlo con visión.

## Carpetas principales

| Carpeta / fichero | Qué es | Para qué sirve |
|---|---|---|
| `01_Guia_Reto_Airbus.pdf` | Guía oficial del reto | Reglas, formato del CSV, métricas |
| `02_paquete_inicio_NIMBUS/` | Los 9 PDF del nivel 1, el enunciado, la normativa base y el CSV de ejemplo | Arrancar. Los PDF son copias de documentos que ya están en `03_` |
| `03_corpus_trabajo_NIMBUS/` | **Corpus completo: 75 PDF en 11 carpetas** | Lo que audita la solución |
| `05_Presentacion_Reto_Airbus.pptx` | Presentación del reto | Contexto y criterios del jurado |
| `06_kit_desarrollo_equipos/` | `clave_desarrollo.csv` (213 defectos de 19 documentos) y `puntuar.py` | Medir precisión, recall y F1 durante el desarrollo |

## Corpus (`03_corpus_trabajo_NIMBUS/`)

| Carpeta | Contenido | Para qué sirve |
|---|---|---|
| `00_nucleo` | Caso de ejemplo: SRS-SEC-NIMBUS-GCS ★, ISMS-POL-NIMBUS ★, PR-SEC-012 ★, SUP-SEC-ACME ★, LOG-INC-2026 ★ | Primera prueba de punta a punta. El GCS es el del CSV de ejemplo |
| `01_especificaciones` | 10 SRS, uno por subsistema: C2L ★, MPS ★, MDR ★, OPC, RMG, TLM, XIG, IAM, SLM, SUS | Auditar requisitos (`XXX-SEC-nnn`), tablas y 3 figuras por documento |
| `02_politicas_y_estandares` | **STD-SEC-001 v3.0** (estándar de parámetros), **LISTA-DOC** (versiones en vigor), MAN-ISMS-001 y POL-SEC-002…006 | **Referencias para el RAG.** El estándar y LISTA-DOC no tienen defectos; las políticas sí se auditan |
| `03_procedimientos` | PR-SEC-020…031: accesos, cambios, vulnerabilidades, copias, claves, riesgos, reporte externo, proveedores, formación, registros, auditoría, hallazgos | Se auditan y además **contienen las reglas que se aplican a los registros** |
| `04_proveedores` | ANX-SEC-SUP (anexo contractual) y 8 declaraciones SUP-SEC-* 🖼️ (HAL ★, BOR, TEC, VIG, DAT, AER ★, KES, FOR) | Comparar lo que declara cada proveedor con lo que exige el anexo |
| `05_registros_operativos` | 11 registros en tablas: REG-PER, REG-ACC ★, REG-FOR ★, REG-VUL ★, REG-CAM, REG-EXC, LOG-INC-2025-S2, LOG-INC-2026-S1, REG-NOT, REG-BKP ★, REG-KEY | Nivel 3: pasar las tablas a dataframes, calcular plazos con código y cruzar registros entre sí |
| `06_verificacion` | IVS-SEC-C2L ★, MDR, RMG, IAM | Contrastar los resultados de verificación con el SRS correspondiente |
| `07_interfaces` | ICD-XIG-EXT, ICD-C2L-OPC ★, ICD-RMG-PRV, ICD-MPS-MDR | Auditar los mensajes y la seguridad del canal entre subsistemas |
| `08_evaluaciones_de_riesgos` | EVR-C2L ★, EVR-MDR, EVR-XIG, EVR-IAM ★, EVR-PRV | Auditar la tabla de riesgos (`R-nn`) y su tratamiento |
| `09_auditorias_y_revision` | AUD-2026-01 ★ / 02 / 03 🖼️ y ACT-RD-2025 / 2026 🖼️ | Nivel 4: leer con visión las auditorías internas y las actas de dirección |
| `10_cumplimiento_normativo` | MCM-PARTIS-001 | Matriz de cumplimiento de Part-IS. Se audita comparándola con el texto real del reglamento |

## Avisos importantes

- **STD-SEC-001-V2 está sustituido.** No hay que usarlo como referencia; la versión válida es la v3.0, según LISTA-DOC.
- **Part-IS no viene en el corpus.** Hay que descargarlo de EASA (en XML), quedarse con IS.I.OR.200 a 260 e indexarlo.
- **13 documentos están escaneados:** los 8 SUP-SEC-*, las 3 AUD y las 2 ACT-RD.
- **De dónde salen los defectos de la clave:** tablas 46 %, prosa 27 %, cruces entre documentos 22 %, figuras 6 %.
- **Código de cada documento:** está en la portada (`Documento XXX`) y en el metadato `/Title` del PDF. El pie de página lo trae sin guiones, así que no hay que tomarlo de ahí.

## Papel de cada grupo en la solución

| Papel | Documentos |
|---|---|
| Referencia (RAG) | Part-IS, STD-SEC-001 v3.0, LISTA-DOC, y en segundo plano políticas, procedimientos y ANX-SEC-SUP |
| Auditar como documento | Carpetas 00, 01, 02, 03, 06, 07, 08 y 10 |
| Auditar como datos (código) | Carpeta 05 |
| Necesitan visión | Escaneados de 04 y 09, y las figuras de los SRS y los ICD |
