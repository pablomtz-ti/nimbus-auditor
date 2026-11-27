# Normativa baseline — Part-IS de EASA

El documento a auditar se contrasta contra **Part-IS**, el marco de gestión de la seguridad de la información de EASA (Reglamentos (UE) 2022/1645 y 2023/203, con sus AMC y GM).

## Descarga (pública y gratuita)

EASA publica las *Easy Access Rules for Information Security* en la biblioteca de documentos de su web, en tres formatos:

- **PDF** (offline),
- **online** (navegable, con filtros y permalinks por artículo),
- **XML** (legible por máquina) → **el formato recomendado para este reto**: un chunk por cláusula, con el ID del punto como metadato, listo para indexar en el almacén vectorial.

Ruta: web de EASA → *Document Library* → *Easy Access Rules* → *Information Security (Regulations (EU) 2023/203 and 2022/1645)*.

> Las Easy Access Rules son una versión consolidada no oficial; la fuente auténtica es el Diario Oficial de la UE. Para un hackathon, la versión consolidada es la adecuada.

## Puntos de organización relevantes (IS.I.OR / IS.D.OR)

El documento de ejemplo usa el prefijo **IS.I.OR** (Reglamento 2023/203). Puntos más usados:

| Punto | Tema |
|---|---|
| IS.I.OR.200 | Sistema de gestión de seguridad de la información (ISMS) |
| IS.I.OR.205 | Evaluación de riesgos |
| IS.I.OR.210 | Tratamiento de riesgos |
| IS.I.OR.215 | Esquema de reporte interno |
| IS.I.OR.220 | Incidentes: detección, respuesta y recuperación |
| IS.I.OR.225 | Respuesta a hallazgos de la autoridad competente |
| IS.I.OR.230 | Esquema de reporte externo |
| IS.I.OR.235 | Subcontratación de actividades de seguridad |
| IS.I.OR.240 | Requisitos de personal |
| IS.I.OR.245 | Conservación de registros |
| IS.I.OR.250 | Manual del ISMS (ISMM) |
| IS.I.OR.255 | Cambios en el ISMS |
| IS.I.OR.260 | Mejora continua |

## Nota de preparación

Antes del evento conviene descargar el XML, trocear por punto IS.I.OR.xxx e indexarlo, de modo que los equipos arranquen con la normativa ya disponible en la plataforma (Azure AI Search) y se centren en la lógica de auditoría.

## Plazos y obligaciones del reglamento

Los plazos y las obligaciones que fija el reglamento **no se reproducen** ni en esta nota ni en el estándar corporativo STD-SEC-001: hay que obtenerlos del texto de Part-IS. Parte de los defectos del corpus solo se detecta contrastando los documentos con el texto del reglamento.

El resto de valores numéricos del corpus son corporativos y están en STD-SEC-001.
