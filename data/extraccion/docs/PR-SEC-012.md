---
doc_code: PR-SEC-012
title: Procedimiento de Respuesta a Incidentes de Seguridad de la Información
subtitle: ''
version: '2.0'
tipo_documento: ''
family: 00_nucleo
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.220 / .230 / .245
clausulas_declaradas:
- IS.I.OR.220
- IS.I.OR.230
- IS.I.OR.245
doc_date: null
cutoff_date: null
n_pages: 2
is_scanned: false
file_name: Doc_3_Procedimiento_Respuesta_Incidentes_NIMBUS_SINTETICO.pdf
sha256: 277379a46dd605e8afa41ea4ec6d555c3bbc8c004b7c2dffa5dc75ff982ac73f
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
figuras: []
docs_referenciados:
- ISMS-POL
- ISMS-POL-NIMBUS
texto_capa_pdf:
  reemplazados: 60
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas: []
---

<!-- página 1 -->

# Procedimiento de Respuesta a Incidentes de Seguridad de la Información

NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>PR-SEC-012</td>
</tr>
<tr>
<td>Versión</td>
<td>2.0</td>
</tr>
<tr>
<td>Clasificación</td>
<td>UNCLASSIFIED - DOCUMENTO SINTÉTICO (uso IndesIAhack)</td>
</tr>
<tr>
<td>Organización</td>
<td>NIMBUS Aerospace (ficticia) - operador de sistemas no tripulados</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Part- IS.I.OR.220 / .230 / .245</td>
</tr>
</table>


Documento de ejemplo generado para el reto. Organización y contenido ficticios. No
contiene información real ni clasificada.


## 1. Objeto

Este procedimiento define las actividades de detección, respuesta y gestión de los incidentes de
seguridad de la información de NIMBUS Aerospace, en desarrollo de la política ISMS-POL-
NIMBUS y del marco Part-IS.


## 2. Alcance

Aplica a todos los incidentes de seguridad que afecten a los sistemas dentro del alcance del
ISMS, incluido el GCS de NIMBUS-GCS.


## 3. Roles


<table>
<caption>Tabla 1. Roles del procedimiento.</caption>
<tr>
<th>Rol</th>
<th>Responsabilidad en el procedimiento</th>
</tr>
<tr>
<td>Operador de turno</td>
<td>Lidera la respuesta al incidente y coordina las acciones</td>
</tr>
<tr>
<td>RSI</td>
<td>Es informado de los incidentes y recibe el informe de cierre</td>
</tr>
<tr>
<td>Propietario del sistema</td>
<td>Aplica las medidas técnicas de contención</td>
</tr>
</table>


### 4. Clasificación de severidad

La severidad del incidente se determina según la Tabla 3 de la política ISMS-POL-NIMBUS (alta,
media, baja), que fija los plazos de respuesta aplicables.

<!-- página 2 -->

## 5. Desarrollo del procedimiento

1\.
Detección. El evento se detecta por monitorización o por reporte interno y se registra
en la herramienta de gestión de incidentes.

2\.
Triaje y clasificación. El operador de turno clasifica el evento y determina si
constituye un incidente y su severidad.

3\.
Contención. El propietario del sistema aplica las medidas de contención para limitar el
impacto.

4\.
Cierre. Una vez contenido el incidente, se cierra y se documenta en el informe de
incidente.


### 6. Notificación

Los incidentes se comunican internamente al RSI mediante el esquema de reporte interno. El
RSI valorará, caso por caso, si procede informar a terceros.


#### 7. Cierre y lecciones aprendidas

El informe de cierre recoge la causa, las acciones realizadas y las lecciones aprendidas, que se
trasladan a la mejora continua del ISMS.


##### 8. Registros

Los informes de incidente se conservan conforme a la política de registros. Los incidentes de
severidad baja no se registran.
