---
doc_code: PR-SEC-041
title: ''
subtitle: ''
version: '1.0'
tipo_documento: Procedimiento del ISMS
family: 03_procedimientos
rango_jerarquia: 4
es_referencia: false
vigente: null
estado_lista_doc: null
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-05-06'
cutoff_date: null
n_pages: 2
is_scanned: false
file_name: PR-SEC-041_prueba_SINTETICO.pdf
sha256: c59afe77770240adb3c584094b3bbf54912fb165cfef2ba6ee6c6fbd834a4685
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
figuras: []
docs_referenciados:
- ICD-AVS-RAP
- PR-SEC-012
- PR-SEC-099
- SRS-SEC-AVS
texto_capa_pdf:
  reemplazados: 158
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- N. Iturbe
- R. Calvo
- S. Barrios
---

<!-- página 1 -->

<table>
<tr>
<td>Documento</td>
<td>PR-SEC-041</td>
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
<td>Procedimiento del ISMS</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)</td>
</tr>
</table>


# Procedimiento de Mantenimiento Remoto del Subsistema AVS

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
<td>1.0</td>
<td>2026-05-06</td>
<td>S. Barrios</td>
<td>Primera edición</td>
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
<td>S. Barrios</td>
<td>2026-04-29</td>
</tr>
<tr>
<td>Revisado</td>
<td>R. Calvo</td>
<td>2026-05-04</td>
</tr>
<tr>
<td>Aprobado</td>
<td>N. Iturbe</td>
<td>2026-05-06</td>
</tr>
</table>


## 1. Objeto y alcance

Este procedimiento regula las sesiones de mantenimiento remoto que los proveedores contratados y el personal
interno realizan sobre el subsistema AVS, desde la solicitud hasta el cierre y la revisión posterior. Desarrolla
SRS-SEC-AVS e ICD-AVS-RAP.


## 2. Roles


<table>
<caption>Tabla 1. Roles del procedimiento.</caption>
<tr>
<th>Rol</th>
<th>Responsable</th>
</tr>
<tr>
<td>Solicitud de la sesión</td>
<td>Técnico del proveedor o interno</td>
</tr>
<tr>
<td>Aprobación de la sesión</td>
<td>Propietario del subsistema AVS</td>
</tr>
<tr>
<td>Ejecución de la sesión</td>
<td>Técnico autorizado</td>
</tr>
<tr>
<td>Revisión de las grabaciones</td>
<td>—</td>
</tr>
<tr>
<td>Custodia de las grabaciones</td>
<td>Responsable de seguridad (RSI)</td>
</tr>
</table>


## 3. Principios

Toda sesión remota exige autenticación multifactor del técnico, se realiza a través de la pasarela de
mantenimiento, se graba completa y requiere la aprobación previa del propietario del subsistema, que nunca
puede ser la misma persona que ejecuta la sesión.


## 4. Desarrollo


### 4.1 Solicitud y acceso

El técnico solicita la sesión con al menos 24 horas de antelación indicando el ticket asociado. Si la pasarela de
mantenimiento no está disponible, el técnico podrá conectarse directamente con su usuario y contraseña para
no retrasar la intervención.

<!-- página 2 -->

### 4.2 Aprobación

El propietario del subsistema aprueba la sesión en la herramienta de tickets. Cuando el propietario no esté
disponible, la sesión podrá aprobarla el propio técnico que la va a ejecutar, dejando constancia en el ticket.


### 4.3 Ejecución

Durante la sesión el técnico solo actúa sobre los componentes indicados en el ticket. Si durante la sesión
detecta un posible incidente de seguridad, lo anotará en el informe de intervención y lo comunicará al RSI en el
resumen mensual de actividad.


### 4.4 Cierre y grabaciones

Al terminar, el técnico cierra la sesión y adjunta el informe de intervención al ticket. Las grabaciones de las
sesiones se conservarán durante 3 meses y después se eliminarán.


## 5. Registros


<table>
<caption>Tabla 2. Registros del procedimiento.</caption>
<tr>
<th>Registro</th>
<th>Conservación</th>
<th>Custodia</th>
</tr>
<tr>
<td>Ticket de la sesión</td>
<td>24 meses</td>
<td>Propietario del subsistema</td>
</tr>
<tr>
<td>Grabación de la sesión</td>
<td>24 meses</td>
<td>RSI</td>
</tr>
<tr>
<td>Informe de intervención</td>
<td>24 meses</td>
<td>Propietario del subsistema</td>
</tr>
</table>


## 6. Documentos relacionados


<table>
<caption>Tabla 3. Documentos relacionados.</caption>
<tr>
<th>Código</th>
<th>Título</th>
</tr>
<tr>
<td>SRS-SEC-AVS</td>
<td>Especificación de requisitos de seguridad del subsistema AVS</td>
</tr>
<tr>
<td>ICD-AVS-RAP</td>
<td>Control de interfaz AVS - Rapace</td>
</tr>
<tr>
<td>PR-SEC-012</td>
<td>Procedimiento de gestión de incidentes</td>
</tr>
</table>


## 7. Indicadores

El RSI revisa trimestralmente el número de sesiones, las aprobadas fuera de plazo y las incidencias, conforme a
PR-SEC-012 y al procedimiento de revisión de accesos PR-SEC-099.
