# Reto Airbus · Auditoría de cumplimiento normativo con IA agéntica
### IndesIAhack 2026 · Guía para los equipos

## 1. El reto en una frase

Construid una solución que **audite la documentación de seguridad de una organización** y diga, con evidencia, **qué incumple, dónde y por qué**.

La organización es **NIMBUS Aerospace**, un operador ficticio de sistemas no tripulados. Todos los documentos son sintéticos. Contienen defectos plantados a propósito.

## 2. Contra qué se audita

De mayor a menor rango:

1. **Part-IS de EASA** (normativa pública; ver `NORMATIVA_baseline.md`). Sus plazos y obligaciones no se repiten en los documentos internos: hay que tomarlos del texto del reglamento.
2. **STD-SEC-001** — el estándar corporativo de NIMBUS. Fija los valores numéricos corporativos (plazos, longitudes, periodos) y los criterios de control operativo. No tiene defectos.
3. **LISTA-DOC** — la lista maestra: dice qué documentos y qué versiones están en vigor.
4. Políticas, manual, procedimientos y especificaciones: deben respetar lo anterior.
5. Registros, informes y declaraciones: demuestran si lo anterior se cumple en la práctica.

## 3. Qué es un defecto

| Tipo | Ejemplo |
|---|---|
| No cumple | Un plazo de 45 días donde el estándar exige 7 |
| Inconsistencia | El texto dice una cosa y la tabla, el diagrama u otro documento dice otra |
| Cobertura faltante | Un paso u obligación que la norma exige y el documento omite |
| Trazabilidad incorrecta | Un requisito que cita una cláusula que no le corresponde, o un identificador duplicado |
| No verificable | Un requisito tan vago que no se puede comprobar («con la debida diligencia») |

**No todo lo que parece un defecto lo es.** Un documento puede ser más exigente que el estándar sin incumplirlo, y hay casos que solo se aclaran consultando otro documento. Señalar de más penaliza.

## 4. Empezad por aquí: cuatro niveles

No se espera que ningún equipo lo cubra todo en el tiempo disponible. Avanzad por niveles y aseguraos de que cada uno funciona antes de pasar al siguiente.

| Nivel | Qué documentos | Qué hay que construir |
|---|---|---|
| **1 · Arranque** | 9 PDF: el estándar (STD-SEC-001 v3.0), la lista maestra (LISTA-DOC), dos especificaciones (C2L y MPS) y los 5 documentos de `00_nucleo` | Indexar el estándar y Part-IS; un agente que revise cada requisito contra ellos y devuelva hallazgos con su ubicación exacta |
| **2 · Volumen y normativa** | Resto de especificaciones, políticas, procedimientos, informes de verificación, interfaces, evaluaciones de riesgos y la matriz de cumplimiento de Part-IS | Que la solución escale a decenas de documentos sin mezclar unos con otros; contraste entre texto y tablas; contraste con el texto del reglamento, citando el punto |
| **3 · Datos** | Registros operativos (cuentas, formación, vulnerabilidades, cambios, incidentes, copias, claves) | Extraer las tablas a datos estructurados, calcular plazos con código y cruzar unos registros con otros. Los registros no explican sus reglas: están en el estándar y en los procedimientos |
| **4 · Multimodal** | Documentos escaneados (declaraciones de proveedor, auditorías, actas) y diagramas | OCR o visión; contraste entre lo que dibuja una figura y lo que dice el texto |

En el paquete de inicio, los 9 PDF del nivel 1 están en la carpeta `nivel_1_documentos`. El corpus completo son 75 documentos (unas 570 páginas) en la carpeta `entrega_equipos`.

## 5. Formato de salida

Un fichero CSV con una fila por defecto:

`documento, ubicacion, tipo, clausula, justificacion`

- **documento**: el código del documento (p. ej. `SRS-SEC-C2L`).
- **ubicacion**: el identificador más preciso posible: requisito (`C2L-SEC-025`), fila de un registro, `Tabla 4`, `Figura 2`, directriz (`DIR-05`) o apartado (`§7`).
- **tipo**: uno de los cinco de la tabla anterior.
- **clausula**: el punto de Part-IS afectado (p. ej. `IS.I.OR.210`).
- **justificacion**: una frase con la evidencia («Revocación en 30 días; el estándar vigente exige 24 horas»).

`ejemplo_respuestas_SRS-SEC-NIMBUS-GCS.csv` es la respuesta correcta completa para uno de los documentos de ejemplo. Usadla para entender el formato y para probar vuestra solución.

## 6. Cómo se evalúa

- La puntuación final se calcula sobre **un corpus distinto**, con la misma estructura y otros defectos, que no veréis antes. Vuestra solución se ejecuta sobre él sin modificarla. Lo que se premia es una solución que generaliza, no una lista de hallazgos hecha a mano.
- Se mide **precisión** (cuántos de vuestros hallazgos son defectos reales) y **cobertura** (cuántos defectos reales encontráis), combinadas en F1. También cuenta acertar la cláusula.
- El jurado valora además la arquitectura, la explicabilidad de cada hallazgo y la visualización de resultados (ver la presentación del reto).

## 7. Consejos

- La ubicación exacta importa: un hallazgo sin identificador no se puede emparejar con la clave.
- Comprobad siempre qué versión de un documento está en vigor antes de usarla como referencia.
- Comparar documentos parecidos entre sí no basta: lo que decide es el estándar y el reglamento.
- Para fechas y plazos, haced que el agente calcule con código en lugar de «leer» la tabla.
- Mejor pocos hallazgos bien fundamentados que muchos dudosos.
