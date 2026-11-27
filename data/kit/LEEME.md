# Kit de desarrollo — Reto Airbus, IndesIAhack 2026

Para que podáis medir vuestra solución mientras la construís.

## Qué hay

- `clave_desarrollo.csv`: los 213 defectos plantados en 19 de los 75 documentos del corpus de trabajo (hay documentos de casi todas las familias). Cada fila indica el documento, la ubicación exacta, el tipo de defecto, la cláusula de Part-IS y el motivo.
- `puntuar.py`: el mismo programa con el que se calculará la puntuación final. Solo necesita Python 3, sin instalar nada.

## Cómo se usa

    python3 puntuar.py clave_desarrollo.csv respuestas.csv

`respuestas.csv` es la salida de vuestra solución, con las columnas `documento, ubicacion, tipo, clausula, justificacion` (ver el enunciado). El programa devuelve precisión, cobertura (recall), F1, porcentaje de cláusulas acertadas y la cobertura por tipo de documento. Los hallazgos sobre documentos que no están en la clave se ignoran: ni suman ni restan.

Un hallazgo cuenta como acierto si coincide el documento y el identificador de la ubicación (requisito, fila del registro, directriz, tabla o figura). Por eso la ubicación tiene que ser exacta.

## Qué documentos cubre la clave

SRS-SEC-NIMBUS-GCS, ISMS-POL-NIMBUS, PR-SEC-012, SUP-SEC-ACME, LOG-INC-2026, SRS-SEC-C2L, SRS-SEC-MPS, SRS-SEC-MDR, SUP-SEC-HAL, SUP-SEC-AER, REG-ACC-2026, REG-FOR-2026, REG-VUL-2026, REG-BKP-2026, IVS-SEC-C2L, ICD-C2L-OPC, EVR-C2L, EVR-IAM, AUD-2026-01

## Importante

- De los otros 56 documentos no se da la clave: sirven para comprobar que vuestra solución no está ajustada solo a los que conocéis.
- La puntuación final se calcula sobre un corpus distinto, con la misma estructura y otros defectos. Memorizar esta clave no sirve; sirve una solución que generalice.
