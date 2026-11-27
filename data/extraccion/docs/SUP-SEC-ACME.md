---
doc_code: SUP-SEC-ACME
title: Declaración de Seguridad de la Información del Proveedor
subtitle: ''
version: '1.0'
tipo_documento: ''
family: 00_nucleo
rango_jerarquia: 5
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: ''
clausulas_declaradas: []
doc_date: null
cutoff_date: null
n_pages: 2
is_scanned: false
file_name: Doc_4_Declaracion_Seguridad_Proveedor_SINTETICO.pdf
sha256: d163efbae6e37cefcf8630e9f920f41e086e4784e7d69267456f72e450c35b78
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
figuras: []
docs_referenciados: []
texto_capa_pdf:
  reemplazados: 117
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas: []
---

<!-- página 1 -->

# Declaración de Seguridad de la Información del Proveedor

Cuestionario de seguridad - respuesta del proveedor


<table>
<tr>
<td>Documento</td>
<td>SUP-SEC-ACME</td>
</tr>
<tr>
<td>Versión</td>
<td>1.0</td>
</tr>
<tr>
<td>Clasificación</td>
<td>UNCLASSIFIED - DOCUMENTO SINTÉTICO (uso IndesIAhack)</td>
</tr>
<tr>
<td>Proveedor</td>
<td>ACME Subsystems (ficticio)</td>
</tr>
<tr>
<td>Contratante</td>
<td>NIMBUS Aerospace (ficticia)</td>
</tr>
<tr>
<td>Marco de referencia</td>
<td>Requisitos de seguridad de NIMBUS (Part- IS.I.OR.235 y asociados)</td>
</tr>
</table>


Documento de ejemplo generado para el reto. Empresas y datos ficticios. No contiene
información real ni clasificada.


## 1. Objeto

ACME Subsystems presta servicios de mantenimiento de software para el GCS de NIMBUS-GCS.
Esta declaración responde al cuestionario de seguridad de la información que NIMBUS exige a
sus proveedores como parte de la supervisión de actividades contratadas.


### 2. Cuestionario respondido


<table>
<caption>Tabla 1. Respuestas del proveedor.</caption>
<tr>
<th>#</th>
<th>Pregunta</th>
<th>Respuesta del proveedor</th>
<th>Evidencia</th>
</tr>
<tr>
<td>P-01</td>
<td>¿Cifra los datos en tránsito en las interfaces con NIMBUS?</td>
<td>Sí, TLS 1.2 o superior.</td>
<td>Informe de configuración</td>
</tr>
<tr>
<td>P-02</td>
<td>¿Aplica MFA a los accesos a sistemas que tratan información de NIMBUS?</td>
<td>Sí, en todos los accesos remotos.</td>
<td>Política de accesos</td>
</tr>
<tr>
<td>P-03</td>
<td>¿Notifica a NIMBUS los incidentes de seguridad sin demora indebida?</td>
<td>Solo a petición de NIMBUS.</td>
<td>—</td>
</tr>
<tr>
<td>P-04</td>
<td>¿Permite a NIMBUS auditar o supervisar</td>
<td>No.</td>
<td>—</td>
</tr>
</table>

<!-- página 2 -->

<table>
<tr>
<th>#</th>
<th>Pregunta</th>
<th>Respuesta del proveedor</th>
<th>Evidencia</th>
</tr>
<tr>
<td></td>
<td>las actividades de seguridad contratadas?</td>
<td></td>
<td></td>
</tr>
<tr>
<td>P-05</td>
<td>¿Subcontrata parte de las actividades de seguridad a terceros?</td>
<td>Sí, a terceros, sin notificación previa a NIMBUS.</td>
<td>—</td>
</tr>
<tr>
<td>P-06</td>
<td>¿Durante cuánto tiempo conserva los registros de seguridad asociados al servicio?</td>
<td>3 meses.</td>
<td>Procedimiento interno</td>
</tr>
<tr>
<td>P-07</td>
<td>¿Dispone de un responsable de seguridad de la información designado?</td>
<td>Sí.</td>
<td>Organigrama</td>
</tr>
<tr>
<td>P-08</td>
<td>¿Forma a su personal en seguridad de la información?</td>
<td>Sí, con periodicidad anual.</td>
<td>Registros de formación</td>
</tr>
</table>


#### 3. Declaración

El proveedor declara que la información facilitada es veraz y se compromete a comunicar
cualquier cambio sustancial en sus medidas de seguridad.
