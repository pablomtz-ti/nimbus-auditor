---
doc_code: ANX-SEC-SUP
title: Anexo de Seguridad para Contratos con Proveedores
subtitle: NIMBUS Aerospace
version: '2.0'
tipo_documento: Anexo contractual (documento de referencia)
family: 04_proveedores
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.235
clausulas_declaradas:
- IS.I.OR.235
doc_date: '2026-06-12'
cutoff_date: null
n_pages: 4
is_scanned: false
file_name: Doc_036_ANX-SEC-SUP_anexo_de_seguridad_para_contratos_con_proveedore_SINTETICO.pdf
sha256: 182850ac7e9ca82428639cac7c706b4486757e1055048725dfd73b5d5f7621ba
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
figuras: []
docs_referenciados:
- POL-SEC-004
- PR-SEC-027
- SUP-SEC
texto_capa_pdf:
  reemplazados: 157
  cambiados: 3
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- J. Uriarte
- M. Arroyo
- O. Cifuentes
---

<!-- página 1 -->

# Anexo de Seguridad para Contratos con Proveedores


## NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>ANX-SEC-SUP</td>
</tr>
<tr>
<td>Versión</td>
<td>2.0</td>
</tr>
<tr>
<td>Clasificación</td>
<td>UNCLASSIFIED - DOCUMENTO SINTÉTICO (uso IndeslAhack)</td>
</tr>
<tr>
<td>Organización</td>
<td>NIMBUS Aerospace (ficticia) - operador de sistemas no tripulados</td>
</tr>
<tr>
<td>Tipo de documento</td>
<td>Anexo contractual (documento de referencia)</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.235</td>
</tr>
</table>


Documento de ejemplo generado para el reto. La organización, los sistemas, las personas y los datos son
ficticios. No contiene información real ni clasificada.


## Historial de revisiones


<table>
<tr>
<th>Versión</th>
<th>Fecha</th>
<th>Autor</th>
<th>Cambios</th>
</tr>
<tr>
<td>0.9</td>
<td>2025-11-24</td>
<td>J. Uriarte</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-02-24</td>
<td>O. Cifuentes</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2026-06-06</td>
<td>J. Uriarte</td>
<td>Revisión tras auditoría interna</td>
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
<td>J. Uriarte</td>
<td>2026-06-06</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-06-09</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-06-12</td>
</tr>
</table>


## 1. Objeto

Este anexo recoge los requisitos de seguridad de la información que NIMBUS Aerospace exige a los
proveedores que realizan actividades de seguridad por su cuenta o que acceden a su información o
a sus sistemas. Forma parte inseparable del contrato y prevalece sobre las condiciones generales
del proveedor.

NIMBUS Aerospace conserva la responsabilidad sobre las actividades contratadas y las supervisa
conforme a POL-SEC-004 y PR-SEC-027. El proveedor acredita el cumplimiento mediante la
declaración de seguridad (cuestionario SUP-SEC), que responde punto por punto a los requisitos de
este anexo.


## 2. Definiciones


### Tabla 1. Definiciones.

<!-- página 2 -->

<table>
<tr>
<th>Término</th>
<th>Definición</th>
</tr>
<tr>
<td>Proveedor</td>
<td>Organización que presta el servicio contratado</td>
</tr>
<tr>
<td>Subcontratista</td>
<td>Tercero al que el proveedor encarga parte del servicio</td>
</tr>
<tr>
<td>Incidente</td>
<td>Evento de seguridad que puede afectar a la información o a los sistemas de NIMBUS Aerospace</td>
</tr>
<tr>
<td>RMG</td>
<td>Pasarela de mantenimiento remoto de NIMBUS Aerospace</td>
</tr>
</table>


## 3. Requisitos

Los requisitos siguientes son de obligado cumplimiento durante toda la vigencia del contrato.

REQ-SUP-01 - El proveedor deberá designar un responsable de seguridad de la información y
comunicarlo a NIMBUS Aerospace. (IS.I.OR.235)

REQ-SUP-02 - El proveedor deberá disponer de una política de seguridad aprobada por su
dirección y revisada al menos cada 12 meses. (IS.I.OR.235)

REQ-SUP-03 - El proveedor deberá evaluar al menos cada 12 meses los riesgos de seguridad de
los servicios que presta a NIMBUS Aerospace. (IS.I.OR.235)

REQ-SUP-04 - Todo acceso del proveedor a sistemas o información de NIMBUS Aerospace deberá
requerir autenticación multifactor. (IS.I.OR.235)

REQ-SUP-05 - El personal del proveedor deberá utilizar cuentas nominativas; quedan prohibidas
las cuentas compartidas. (IS.I.OR.235)

REQ-SUP-06 - El proveedor deberá revocar los accesos de su personal en un máximo de 24 horas
tras su baja o cambio de función, y comunicarlo a NIMBUS Aerospace. (IS.I.OR.235)

REQ-SUP-07 - El acceso remoto a los sistemas de NIMBUS Aerospace deberá realizarse
exclusivamente a través de la pasarela de mantenimiento RMG. (IS.I.OR.235)

REQ-SUP-08 - Las comunicaciones con NIMBUS Aerospace deberán cifrarse en tránsito con TLS
1.2 o superior. (IS.I.OR.235)

REQ-SUP-09 - La información Confidencial o Restringida de NIMBUS Aerospace deberá cifrarse en
reposo con AES-256. (IS.I.OR.235)

REQ-SUP-10 - El proveedor deberá corregir las vulnerabilidades en un máximo de 7 días
(críticas), 30 días (altas) y 90 días (medias). (IS.I.OR.235)

REQ-SUP-11 - El proveedor deberá disponer de protección actualizada frente a código malicioso.
(IS.I.OR.235)

REQ-SUP-12 - El proveedor deberá registrar los accesos a la información y a los sistemas de
NIMBUS Aerospace y conservar esos registros al menos 24 meses. (IS.I.OR.245)

REQ-SUP-13 - El proveedor deberá notificar a NIMBUS Aerospace todo incidente de seguridad que
pueda afectarle en un máximo de 24 horas desde su detección. (IS.I.OR.235)

REQ-SUP-14 - El proveedor deberá cooperar en la investigación de incidentes y preservar las
evidencias. (IS.I.OR.220)

REQ-SUP-15 - El proveedor deberá permitir a NIMBUS Aerospace y a la autoridad competente
auditar las actividades contratadas. (IS.I.OR.235)

<!-- página 3 -->

REQ-SUP-16 - El proveedor no deberá subcontratar actividades del servicio sin autorización
previa y por escrito de NIMBUS Aerospace. (IS.I.OR.235)

REQ-SUP-17 - El proveedor deberá trasladar los requisitos de este anexo a sus subcontratistas.
(IS.I.OR.235)

REQ-SUP-18 - El personal del proveedor deberá recibir formación en seguridad antes de acceder
a información de NIMBUS Aerospace y renovarla al menos cada 12 meses. (IS.I.OR.240)

REQ-SUP-19 - El personal del proveedor con acceso deberá haber firmado un acuerdo de
confidencialidad. (IS.I.OR.240)

REQ-SUP-20 - La información de NIMBUS Aerospace deberá mantenerse separada de la de otros
clientes. (IS.I.OR.235)

REQ-SUP-21 - El proveedor deberá realizar copias de seguridad diarias y probar su restauración al
menos cada 6 meses. (IS.I.OR.220)

REQ-SUP-22 - El proveedor deberá disponer de un plan de continuidad probado al menos una vez
al año. (IS.I.OR.220)

REQ-SUP-23 - El proveedor deberá evaluar el impacto de sus cambios y avisar con antelación a
NIMBUS Aerospace de los que puedan afectarle. (IS.I.OR.255)

REQ-SUP-24 - El software entregado a NIMBUS Aerospace deberá estar firmado y entregarse por
el canal acordado. (IS.I.OR.235)

REQ-SUP-25 - El proveedor deberá mantener un inventario de los componentes de terceros
incluidos en el software entregado. (IS.I.OR.235)

REQ-SUP-26 - El proveedor deberá conservar los registros del servicio al menos 5 años.
(IS.I.OR.245)

REQ-SUP-27 - Al finalizar el contrato el proveedor deberá devolver o destruir la información de
NIMBUS Aerospace y certificarlo. (IS.I.OR.235)

REQ-SUP-28 - La información de NIMBUS Aerospace no deberá tratarse fuera de la Unión Europea
sin autorización previa. (IS.I.OR.235)

REQ-SUP-29 - Las instalaciones del proveedor deberán contar con control de acceso físico.
(IS.I.OR.235)

REQ-SUP-30 - El proveedor deberá analizar las vulnerabilidades de sus sistemas al menos cada 3
meses. (IS.I.OR.235)

REQ-SUP-31 - El proveedor deberá comunicar a NIMBUS Aerospace todo cambio sustancial en sus
medidas de seguridad. (IS.I.OR.235)

REQ-SUP-32 - El proveedor deberá disponer de un punto de contacto para incidentes disponible
de forma permanente. (IS.I.OR.235)


## 4. Verificación del cumplimiento

El proveedor presentará la declaración de seguridad antes de la firma y la actualizará al menos
cada 12 meses. Toda respuesta afirmativa debe ir acompañada de una evidencia; una respuesta sin
evidencia se considera no acreditada. Las certificaciones que se aporten deben estar vigentes en la
fecha de la declaración.

<!-- página 4 -->

## 5. Incumplimiento

El incumplimiento de un requisito de este anexo da lugar a una no conformidad, que el proveedor
deberá corregir en 30 días si es mayor o en 90 días si es menor. El incumplimiento reiterado es
causa de resolución del contrato.

Fin del documento ANX-SEC-SUP v2.0.
