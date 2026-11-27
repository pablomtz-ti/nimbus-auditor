---
doc_code: LOG-INC-AVS-2026
title: ''
subtitle: ''
version: '1.0'
tipo_documento: Registro del ISMS
family: 05_registros_operativos
rango_jerarquia: 5
es_referencia: false
vigente: null
estado_lista_doc: null
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-10-06'
cutoff_date: '2026-09-30'
n_pages: 5
is_scanned: true
file_name: LOG-INC-AVS-2026_prueba_SINTETICO.pdf
sha256: 226f0aad0ff7a8d27a4af474fbfb1e8f0cc564af97d2f13b9bcc7d2fd013e45b
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
- Tabla s/n-1
- Tabla 2
figuras: []
docs_referenciados:
- PR-SEC-012
- STD-SEC-001
texto_capa_pdf: {}
lectores_escaneado:
  di: azure-di prebuilt-layout 2024-11-30
  claude: az-opus
  gpt: az-gpt-sol
consenso:
  unanime: 257
  menor: 22
  mayoria: 3
  fila_faltante: 5
  tablas_sin_pareja: 1
celdas_dudosas: 0
coherencia:
- 'version: La versión no coincide entre portada «1.0», historial «1,0» (posible OCR)'
personas:
- M. Sorní
- N. Iturbe
- S. Barrios
---

<!-- página 1 -->

<table>
<tr>
<td>Documento</td>
<td>LOG-INC-AVS-2026</td>
</tr>
<tr>
<td>Versión</td>
<td>1.0</td>
</tr>
<tr>
<td>Clasificación</td>
<td>UNCLASSIFIED - DOCUMENTO SINTÉTICO DE PRUEBA</td>
</tr>
<tr>
<td>Organización</td>
<td>NIMBUS Aerospace (ficticia) - operador de sistemas aéreos no tripulados de defensa</td>
</tr>
<tr>
<td>Tipo de documento</td>
<td>Registro del ISMS</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)</td>
</tr>
</table>


# Registro de Incidentes de Seguridad Plataforma AVS en despliegue - tercer trimestre 2026

Documento de prueba generado para validar el pipeline. La organización, los sistemas, las personas y los datos
son ficticios. No contiene información real ni clasificada.


## Historial de revisiones


<table>
<tr>
<th>Versión</th>
<th>Fecha</th>
<th>Autor</th>
<th>Cambios</th>
</tr>
<tr>
<td>1,0</td>
<td>2026-10-06</td>
<td>M. Sorní</td>
<td>Cierre a fecha de corte</td>
</tr>
</table>


## Aprobaciones


<table>
<tr>
<th>Rol</th>
<th>Nombre</th>
<th>Fecha</th>
</tr>
<tr>
<td>Elaborado</td>
<td>M. Sorní</td>
<td>2026-10-02</td>
</tr>
<tr>
<td>Revisado</td>
<td>S. Barrios</td>
<td>2026-10-05</td>
</tr>
<tr>
<td>Aprobado</td>
<td>N. Iturbe</td>
<td>2026-10-06-</td>
</tr>
</table>

<!-- página 2 -->

# 1. Objeto

Registro de los incidentes de seguridad de la plataforma AVS durante el despliegue del tercer trimestre.
Conforme a STD-SEC-001 y PR-SEC-012, la respuesta a un incidente de severidad alta se inicia en 4 horas
como máximo; todo incidente notificable lleva su referencia de notificación; al cierre se documenta la causa raíz
y se verifica la recuperación. Fecha de corte: 2026-09-30.


# 2. Registro


<table>
<caption>Tabla 1. Registro de incidentes.</caption>
<tr>
<th>ID</th>
<th>Detección</th>
<th>Sistema</th>
<th>Severidad</th>
<th>Descripción</th>
<th>Inicio respuesta</th>
<th>Notificable</th>
<th>Ref. notificación</th>
<th>Cierre</th>
<th>Causa raíz</th>
</tr>
<tr>
<td>INC-26B-201</td>
<td>2026-07-04 13:40</td>
<td>AVS</td>
<td>Media</td>
<td>Intento de acceso a lạ consola de mantenimiento con credenciales erróneas</td>
<td>2026-07-04 14:05</td>
<td>No</td>
<td></td>
<td>2026-07-06</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC:26B-202</td>
<td>2026-07-06 14:30</td>
<td>AVS</td>
<td>Baja</td>
<td>Pérdida temporal.del enlace táctico</td>
<td>2026-07-06 15:00</td>
<td>No</td>
<td></td>
<td>2026-07-08</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-203</td>
<td>2026-07-08 21:05</td>
<td>AVS</td>
<td>Alta</td>
<td>Certificado caducado en la pasarela de mantenimiento</td>
<td>2026-07-09 06:05</td>
<td>Si</td>
<td>NOT-2612</td>
<td>2026-07-10</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-204</td>
<td>2026-07-11 01:25</td>
<td>AVS</td>
<td>Media</td>
<td>Soporte extraíble sin registro de custodia</td>
<td>2026-07-11 02:05</td>
<td>No.</td>
<td></td>
<td>2026-07-13</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-205</td>
<td>2026-07-13 10:15</td>
<td>AVS</td>
<td>Baja</td>
<td>Alerta de integridad en el firmware del módem</td>
<td>2026-07-13 10:40</td>
<td>No</td>
<td></td>
<td>2026-07-15</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-206</td>
<td>2026-07-15 11:05</td>
<td>AVS</td>
<td>Media</td>
<td>Malware detectado en un portátil de mantenimiento</td>
<td>2026-07-15 11:35</td>
<td>No</td>
<td></td>
<td>2026-07-17</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-207</td>
<td>2026-07-17 13:25</td>
<td>AVS</td>
<td>Alta</td>
<td>Interferencia en la sincronización horaria</td>
<td>2026-07-17 14:00</td>
<td>Si</td>
<td>NOT-2616</td>
<td>2026-07-19</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-208</td>
<td>2026-07-19 23:15</td>
<td>AVS</td>
<td>Media</td>
<td>Fallo de descarga de registros tras la misión</td>
<td>2026-07-19 23:55</td>
<td>No</td>
<td></td>
<td>2026-07-21</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-209</td>
<td>2026-07-22 00:20</td>
<td>AVS</td>
<td>Alta</td>
<td>Acceso físico no autorizado al hangar de despliegue</td>
<td>2026-07-22 00:45</td>
<td>Sí</td>
<td></td>
<td>2026-07-24</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-210</td>
<td>2026-07-24 02:40</td>
<td>AVS®</td>
<td>Alta</td>
<td>Configuración de cortafuegos no conforme</td>
<td>20.26-07-24 03:10</td>
<td>·No</td>
<td></td>
<td>2026-07-26</td>
<td>Identificada y documentada</td>
</tr>
</table>

<!-- página 3 -->

<table>
<tr>
<th>ID</th>
<th>Detección®</th>
<th>Sistema</th>
<th>Severidad</th>
<th>Descripción</th>
<th>Inicio respuesta</th>
<th>Notificable</th>
<th>Ref. notificación</th>
<th>Cierre</th>
<th>Causa raíz</th>
</tr>
<tr>
<td>INC-26B-211</td>
<td>2026-07-26 05:15</td>
<td>AVS</td>
<td>Media</td>
<td>Intento de acceso à la consola de mantenimiento con credenciales erróneas</td>
<td>2026-07-26 05:50</td>
<td>No</td>
<td></td>
<td>2026-07-28</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-212</td>
<td>2026-07-28 06:35</td>
<td>AVS</td>
<td>Baja</td>
<td>Pérdida temporal del enlace táctico</td>
<td>2026-07-28 07:15</td>
<td>No</td>
<td></td>
<td>2026-07-30</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-213</td>
<td>2026-07-30 09:55</td>
<td>AVS</td>
<td>Media®</td>
<td>Certificado caducado en la pasarela de mantenimiento</td>
<td>2026-07-30 10:20</td>
<td>No</td>
<td></td>
<td>2026-08-01</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-214</td>
<td>2026-08-01 17:00</td>
<td>AVS</td>
<td>Alfa</td>
<td>Soporte extraíble sin registro de custodia</td>
<td>2026-08-01 17:30</td>
<td>No</td>
<td></td>
<td>2026-08-03</td>
<td></td>
</tr>
<tr>
<td>INC-26B-215</td>
<td>2026-08-03 21:35</td>
<td>AVS</td>
<td>Media</td>
<td>Alerta de integridad en. el.firmware del módem</td>
<td>2026-08-03 22:10</td>
<td>No</td>
<td></td>
<td>2026-08-05</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-216</td>
<td>2026-08-05 22:1.0</td>
<td>AVȘ</td>
<td>Baja</td>
<td>Malware detectado en un portátil de mantenimiento</td>
<td>2026-08-05. 22:50</td>
<td>No</td>
<td></td>
<td>2026-08-07.</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-217</td>
<td>2026-08-08 00:45</td>
<td>AVS</td>
<td>Alta</td>
<td>Interferencia en la sincronización horaria</td>
<td>2026-08-08 01:10</td>
<td>Sí</td>
<td>NOT-2626</td>
<td>2026-08:10</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-218</td>
<td>2026-08-10 06:35</td>
<td>AVS</td>
<td>Media®</td>
<td>Fallo de descarga de registros tras la misión</td>
<td>2026-08-10 07:05</td>
<td>No</td>
<td></td>
<td>2026-08-12</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-219</td>
<td>2026-08-12 13:10</td>
<td>AVS</td>
<td>Baja</td>
<td>Acceso físico no autorizado al hangar de despliegue</td>
<td>2026-08:12 13:45</td>
<td>No</td>
<td></td>
<td>2026-08-14</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-220</td>
<td>2026-08-14 17:30</td>
<td>AVS</td>
<td>Media.</td>
<td>Configuración de cortafuegos no conforme</td>
<td>2026-08-14 18:10</td>
<td>No</td>
<td></td>
<td>2026-08-16</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>ING-26B-221</td>
<td>2026-08-16 23:20</td>
<td>AVS</td>
<td>Alta</td>
<td>Intento de acceso a la consola de mantenimiento con credenciales erróneas</td>
<td>2026-08-16 23:45</td>
<td>Sí</td>
<td>NOT-2630</td>
<td>2026-08-18</td>
<td>Identificada y documentadi</td>
</tr>
<tr>
<td>INC-26B-222</td>
<td>2026-08-19 04:10</td>
<td>AVS</td>
<td>Media</td>
<td>Pérdida temporal del enlace táctico</td>
<td>2026-08-19 04:40.</td>
<td>No</td>
<td></td>
<td>2026-08-21</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-223</td>
<td>2026-08-21 06:00</td>
<td>AVS</td>
<td>Baja</td>
<td>Certificado caducado en la pasarela de mantenimiento</td>
<td>2026-08-21 06:35</td>
<td>No</td>
<td></td>
<td>2026-08-18</td>
<td>Identificada y documentada</td>
</tr>
</table>

<!-- página 4 -->

<table>
<tr>
<th rowspan="2">INC-26B-224</th>
<th rowspan="2">2026-08-23 10:20</th>
<th>AVS</th>
<th>Alta</th>
<th rowspan="2">Soporte extraíble sin registro de custodia</th>
<th rowspan="2">2026-08-23 11:00</th>
<th rowspan="2">No</th>
<th rowspan="2"></th>
<th>2026-08-25</th>
<th rowspan="2">Identificada y documentada</th>
</tr>
<tr>
<th></th>
<th></th>
<th></th>
</tr>
<tr>
<td>INC-26B-225</td>
<td>2026-08-25 19:40</td>
<td>AVS</td>
<td>Media</td>
<td>Alerta de integridad en el firmware del módem</td>
<td>2026-08-25 20:05</td>
<td>No</td>
<td></td>
<td>2026-08-27</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-226</td>
<td>2026-08-28 00:30</td>
<td>AVS</td>
<td>Baja</td>
<td>Malware detectado en un portátil de mantenimiento</td>
<td>2026-08-28 01:00</td>
<td>No</td>
<td></td>
<td>2026-08-30</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-227</td>
<td>2026-08-30 04:35</td>
<td>AVS</td>
<td>Media</td>
<td>Interferencia en la sincronización horaria</td>
<td>2026-08-30 05:10</td>
<td>No</td>
<td></td>
<td>2026-09-01</td>
<td>Identificada y documentada</td>
</tr>
<tr>
<td>INC-26B-228</td>
<td>2026-09-01 06:25</td>
<td>AVS</td>
<td>Alta</td>
<td>Fallo de descarga de registros tras la misión</td>
<td>2026-09-01 07:05</td>
<td>No</td>
<td></td>
<td>2026-09-03</td>
<td>Idențificada y documentada</td>
</tr>
</table>

<!-- página 5 -->

# 3. Resumen


<table>
<caption>Tabla 2. Incidentes por severidad.</caption>
<tr>
<th>Severidad</th>
<th>Número</th>
</tr>
<tr>
<td>Alta</td>
<td>8</td>
</tr>
<tr>
<td>Media</td>
<td>13</td>
</tr>
<tr>
<td>Baja</td>
<td>7</td>
</tr>
<tr>
<td>Total</td>
<td>28</td>
</tr>
</table>


---

## Coherencia interna (avisos)

> Pueden ser defectos del documento o errores de lectura (columna «OCR»). No se ha corregido nada.

| Tipo | Ubicación | Detalle | OCR |
|---|---|---|---|
| version | Portada / Historial / pie | La versión no coincide entre portada «1.0», historial «1,0» | posible |


---

## Revisión de celdas (consenso de lectores)

> Las tablas de arriba son el markdown de DI. El JSON contiene las celdas ya votadas.

| Estado | Tabla | Pág. | Fila | Columna | claude | di | gpt | Valor final | Elegido | Motivo |
|---|---|---|---|---|---|---|---|---|---|---|
| fila_faltante | Tabla 1 | 2 |  | (fila) | INC-26B-224 \| 2026-08-23 10:20 \| AVS \| Alta \| Soporte extraíble sin registro de custodia \| 2026-08-23 11:00 \| No \| — \| 2026-08-25 \| Identificada y documentada | ∅ | INC-26B-224 \| 2026-08-23 10:20 \| AVS \| Alta \| Soporte extraíble sin registro de custodia \| 2026-08-23 11:00 \| No \| — \| 2026-08-25 \| Identificada y documentada | **«vacía»** | claude | fila leída por los LLM y no por DI |
| fila_faltante | Tabla 1 | 2 |  | (fila) | INC-26B-225 \| 2026-08-25 19:40 \| AVS \| Media \| Alerta de integridad en el firmware del módem \| 2026-08-25 20:05 \| No \| — \| 2026-08-27 \| Identificada y documentada | ∅ | INC-26B-225 \| 2026-08-25 19:40 \| AVS \| Media \| Alerta de integridad en el firmware del módem \| 2026-08-25 20:05 \| No \| — \| 2026-08-27 \| Identificada y documentada | **«vacía»** | claude | fila leída por los LLM y no por DI |
| fila_faltante | Tabla 1 | 2 |  | (fila) | INC-26B-226 \| 2026-08-28 00:30 \| AVS \| Baja \| Malware detectado en un portátil de mantenimiento \| 2026-08-28 01:00 \| No \| — \| 2026-08-30 \| Identificada y documentada | ∅ | INC-26B-226 \| 2026-08-28 00:30 \| AVS \| Baja \| Malware detectado en un portátil de mantenimiento \| 2026-08-28 01:00 \| No \| — \| 2026-08-30 \| Identificada y documentada | **«vacía»** | claude | fila leída por los LLM y no por DI |
| fila_faltante | Tabla 1 | 2 |  | (fila) | INC-26B-227 \| 2026-08-30 04:35 \| AVS \| Media \| Interferencia en la sincronización horaria \| 2026-08-30 05:10 \| No \| — \| 2026-09-01 \| Identificada y documentada | ∅ | INC-26B-227 \| 2026-08-30 04:35 \| AVS \| Media \| Interferencia en la sincronización horaria \| 2026-08-30 05:10 \| No \| — \| 2026-09-01 \| Identificada y documentada | **«vacía»** | claude | fila leída por los LLM y no por DI |
| fila_faltante | Tabla 1 | 2 |  | (fila) | INC-26B-228 \| 2026-09-01 06:25 \| AVS \| Alta \| Fallo de descarga de registros tras la misión \| 2026-09-01 07:05 \| No \| — \| 2026-09-03 \| Identificada y documentada | ∅ | INC-26B-228 \| 2026-09-01 06:25 \| AVS \| Alta \| Fallo de descarga de registros tras la misión \| 2026-09-01 07:05 \| No \| — \| 2026-09-03 \| Identificada y documentada | **«vacía»** | claude | fila leída por los LLM y no por DI |
| mayoria | Tabla 1 | 2 | INC-26B-214 | Severidad | Alta | Alfa | Alta | **Alta** | mayoria(claude,gpt) |  |
| mayoria | Tabla 1 | 2 | INC-26B-221 | ID | INC-26B-221 | ING-26B-221 | INC-26B-221 | **INC-26B-221** | mayoria(claude,gpt) |  |
| mayoria | Tabla 1 | 2 | INC-26B-221 | Causa raíz | Identificada y documentada | Identificada y documentadi | Identificada y documentada | **Identificada y documentada** | mayoria(claude,gpt) |  |
| menor | Aprobaciones | 1 | 2 | Fecha | 2026-10-06 | 2026-10-06- | 2026-10-06 | **2026-10-06** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-201 | Descripción | Intento de acceso a la consola de mantenimiento con credenciales erróneas | Intento de acceso a lạ consola de mantenimiento con credenciales erróneas | Intento de acceso a la consola de mantenimiento con credenciales erróneas | **Intento de acceso a la consola de mantenimiento con credenciales erróneas** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-202 | ID | INC-26B-202 | INC:26B-202 | INC-26B-202 | **INC-26B-202** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-202 | Descripción | Pérdida temporal del enlace táctico | Pérdida temporal.del enlace táctico | Pérdida temporal del enlace táctico | **Pérdida temporal del enlace táctico** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-203 | Notificable | Sí | Si | Sí | **Sí** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-204 | Notificable | No | No. | No | **No** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-207 | Notificable | Sí | Si | Sí | **Sí** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-210 | Sistema | AVS | AVS® | AVS | **AVS** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-210 | Inicio respuesta | 2026-07-24 03:10 | 20.26-07-24 03:10 | 2026-07-24 03:10 | **2026-07-24 03:10** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-210 | Notificable | No | ·No | No | **No** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-211 | Descripción | Intento de acceso a la consola de mantenimiento con credenciales erróneas | Intento de acceso à la consola de mantenimiento con credenciales erróneas | Intento de acceso a la consola de mantenimiento con credenciales erróneas | **Intento de acceso a la consola de mantenimiento con credenciales erróneas** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-213 | Severidad | Media | Media® | Media | **Media** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-215 | Descripción | Alerta de integridad en el firmware del módem | Alerta de integridad en. el.firmware del módem | Alerta de integridad en el firmware del módem | **Alerta de integridad en el firmware del módem** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-216 | Detección | 2026-08-05 22:10 | 2026-08-05 22:1.0 | 2026-08-05 22:10 | **2026-08-05 22:10** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-216 | Sistema | AVS | AVȘ | AVS | **AVS** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-216 | Inicio respuesta | 2026-08-05 22:50 | 2026-08-05. 22:50 | 2026-08-05 22:50 | **2026-08-05 22:50** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-216 | Cierre | 2026-08-07 | 2026-08-07. | 2026-08-07 | **2026-08-07** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-217 | Cierre | 2026-08-10 | 2026-08:10 | 2026-08-10 | **2026-08-10** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-218 | Severidad | Media | Media® | Media | **Media** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-219 | Inicio respuesta | 2026-08-12 13:45 | 2026-08:12 13:45 | 2026-08-12 13:45 | **2026-08-12 13:45** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-220 | Severidad | Media | Media. | Media | **Media** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
| menor | Tabla 1 | 2 | INC-26B-222 | Inicio respuesta | 2026-08-19 04:40 | 2026-08-19 04:40. | 2026-08-19 04:40 | **2026-08-19 04:40** | fiabilidad(claude) | difieren solo en tildes/puntuación/formato |
