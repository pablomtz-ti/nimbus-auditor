---
doc_code: SRS-SEC-NIMBUS-GCS
title: Especificación de Requisitos de Seguridad de la Información
subtitle: Plataforma de Control Terrestre NIMBUS-GCS
version: '3.0'
tipo_documento: ''
family: 00_nucleo
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: GCS
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-07-08'
cutoff_date: null
n_pages: 11
is_scanned: false
file_name: Doc_1_Especificacion_Requisitos_Seguridad_NIMBUS_SINTETICO.pdf
sha256: e608199ec8c7ce46e28abed1e1da0c73ddbaa51446d7d49eb7f373e8533865b7
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 56
tablas:
- Tabla s/n-1
- Tabla 1
- Tabla 2
- Tabla 3
- Tabla 4
- Tabla 5
- Tabla s/n-2
figuras:
- Figura 1
- Figura 2
- Figura 3
docs_referenciados:
- ISMS-POL-NIMBUS
- PR-SEC-012
texto_capa_pdf:
  reemplazados: 591
  sin_palabras: 34
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas: []
---

<!-- página 1 -->

# Especificación de Requisitos de Seguridad de la Información


## Plataforma de Control Terrestre NIMBUS-GCS


<table>
<tr>
<td>Documento</td>
<td>SRS-SEC-NIMBUS-GCS</td>
</tr>
<tr>
<td>Versión</td>
<td>3.0</td>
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
<td>Reglamento (UE) 2023/203, Anexo II (Part- IS.I.OR)</td>
</tr>
</table>


Documento de ejemplo generado para el reto. La organización, el sistema y los datos
son ficticios. No contiene información real ni clasificada.

Historial de revisiones


<table>
<tr>
<th>Versión</th>
<th>Fecha</th>
<th>Autor</th>
<th>Cambios</th>
</tr>
<tr>
<td>0.9</td>
<td>2026-01-15</td>
<td>Ingeniería de Seguridad</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-03-02</td>
<td>Ingeniería de Seguridad</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2026-05-20</td>
<td>Ingeniería de Seguridad</td>
<td>Ampliación tras análisis de riesgos del GCS v3</td>
</tr>
<tr>
<td>3.0</td>
<td>2026-07-08</td>
<td>Ingeniería de Seguridad</td>
<td>Modelo de amenazas, registro de riesgos y matriz de verificación</td>
</tr>
</table>


## 1. Introducción


### 1.1 Propósito

Este documento define los requisitos de seguridad de la información aplicables a la plataforma
de control terrestre (GCS) de NIMBUS-GCS. Los requisitos se derivan de la política del sistema
de gestión de seguridad de la información (ISMS) de la organización y del marco Part-IS, y
constituyen la base para el diseño, la implementación y la verificación de los controles de
seguridad del sistema. El documento se dirige a los equipos de diseño, integración, verificación
y seguridad, así como a la autoridad competente en el marco de las actividades de supervisión.

<!-- página 2 -->

### 1.2 Alcance

El alcance abarca el segmento terrestre: las estaciones de control de operadores, el enlace de
mando y control (C2) con la aeronave, el almacenamiento y tratamiento de datos de misión, las
interfaces con sistemas externos y los accesos de personal de operación y mantenimiento.
Queda fuera del alcance el segmento aéreo (aviónica embarcada), cubierto por una
especificación independiente, así como las redes corporativas de propósito general, salvo en sus
puntos de interconexión con el GCS.


### 1.3 Definiciones y acrónimos


<table>
<tr>
<th>Término</th>
<th>Definición</th>
</tr>
<tr>
<td>GCS</td>
<td>Ground Control Station - estación de control terrestre</td>
</tr>
<tr>
<td>C2</td>
<td>Command and Control - enlace de mando y control</td>
</tr>
<tr>
<td>ISMS</td>
<td>Information Security Management System</td>
</tr>
<tr>
<td>MFA</td>
<td>Autenticación multifactor</td>
</tr>
<tr>
<td>RBAC</td>
<td>Control de acceso basado en roles</td>
</tr>
<tr>
<td>DMZ</td>
<td>Zona desmilitarizada de red</td>
</tr>
<tr>
<td>Incidente</td>
<td>Evento de seguridad con impacto potencial en la seguridad operacional</td>
</tr>
<tr>
<td>Activo</td>
<td>Elemento de información o sistema con valor para la organización</td>
</tr>
<tr>
<td>Riesgo residual</td>
<td>Riesgo remanente tras aplicar las medidas de tratamiento</td>
</tr>
</table>


#### 1.4 Referencias

· [R1] Reglamento (UE) 2023/203 - Part-IS.I.OR.

· [R2] ISMS-POL-NIMBUS - Política del Sistema de Gestión de Seguridad de la
Información.

· [R3] Easy Access Rules for Information Security (EASA).

· [R4] Procedimiento de respuesta a incidentes PR-SEC-012.


### 1.5 Objetivos de seguridad

Los objetivos de seguridad del GCS son preservar la confidencialidad de los datos de misión y
de operador, la integridad de las órdenes de mando y del software del sistema, y la
disponibilidad de las funciones de control durante la misión. Estos objetivos se concretan en
los requisitos del capítulo 5 y se trazan a las cláusulas Part-IS aplicables.


### 1.6 Supuestos y restricciones

Se asume que el GCS opera en instalaciones con control de acceso físico, que el personal ha
superado los controles de habilitación aplicables y que las redes corporativas disponen de sus

<!-- página 3 -->

propias medidas de seguridad. El sistema debe operar con enlaces de ancho de banda limitado y
latencia variable, lo que condiciona las medidas criptográficas aplicables al enlace C2.


## 2. Descripción general del sistema


### 2.1 Contexto operativo

El GCS de NIMBUS-GCS permite la planificación, ejecución y supervisión de misiones de
sistemas no tripulados. Los operadores interactúan con el sistema a través de consolas
dedicadas; el enlace C2 transmite órdenes a la aeronave y recibe telemetría. Los datos de misión
se almacenan en un repositorio interno y pueden intercambiarse con sistemas de planificación
externos. El presente capítulo es descriptivo y no establece requisitos verificables.


### 2.2 Arquitectura y zonas de confianza

La arquitectura lógica y las zonas de confianza se muestran en la Figura 1. Los accesos de
operador y de mantenimiento se canalizan a través de una pasarela de autenticación; el enlace
C2 se protege mediante un firewall y un dominio de segmentación.


<figure>
<figcaption>Figura 1. Arquitectura y zonas de confianza del segmento terrestre NIMBUS-GCS.</figcaption>

Operadores

login (MFA)

MFA

Pasarela MFA

Acceso
mantenimiento remoto

acceso

Sistema de
planificación externo

datos de misión

GCS (núcleo)

Firewall /
Segmentación

cifrado AES-256

Enlace C2

Aeronave (UAS)

</figure>


#### 2.3 Flujo de datos

El flujo de datos de misión entre los sistemas externos y el GCS se muestra en la Figura 2. Los
datos se ingieren desde los sistemas de planificación, se procesan en el núcleo, se almacenan en
el repositorio y pueden exportarse a sistemas consumidores.


<figure>
<figcaption>Figura 2. Flujo de datos de misión del GCS.</figcaption>

Sistema de
planificación externo

TLS 1.3

Ingesta

GCS (núcleo)

almacenamiento

Repositorio
de misión (cifrado)

datos de misión

Exportación

datos de misión

Sistema externo
(consumidor)

</figure>


##### 2.4 Topología de red

La topología de red y la segmentación entre zonas se muestran en la Figura 3. El GCS se
despliega en una red segmentada, separada de la red corporativa mediante una DMZ y un
firewall perimetral.

<!-- página 4 -->

<figure>
<figcaption>Figura 3. Topología de red del segmento terrestre.</figcaption>

DMZ

Internet

HTTPS

Pasarela web

firewall

Red GCS (segmentada)

Consolas de
operador

GCS (núcleo)

Controlador C2

RDP directo

Mantenimiento
remoto

</figure>


## 3. Modelo de amenazas

El modelo de amenazas identifica las amenazas consideradas en el análisis de riesgos del GCS y
el control principal asociado a cada una. Se recoge en la Tabla 1.


<table>
<caption>Tabla 1. Modelo de amenazas (extracto).</caption>
<tr>
<th>ID</th>
<th>Amenaza</th>
<th>Vector</th>
<th>Activo afectado</th>
<th>Control principal</th>
</tr>
<tr>
<td>AMN-01</td>
<td>Suplantación del enlace C2</td>
<td>Radiofrecuencia</td>
<td>Enlace C2</td>
<td>Cifrado y autenticación del enlace</td>
</tr>
<tr>
<td>AMN-02</td>
<td>Acceso no autorizado al GCS</td>
<td>Credenciales / acceso remoto</td>
<td>Núcleo del GCS</td>
<td>MFA y RBAC</td>
</tr>
<tr>
<td>AMN-03</td>
<td>Interferencia (jamming)</td>
<td>Radiofrecuencia</td>
<td>Enlace C2</td>
<td>Detección de interferencias y modo seguro</td>
</tr>
<tr>
<td>AMN-04</td>
<td>Manipulación del software</td>
<td>Cadena de suministro</td>
<td>Software del GCS</td>
<td>Verificación de integridad de actualizaciones</td>
</tr>
<tr>
<td>AMN-05</td>
<td>Fuga de datos de misión</td>
<td>Interfaces externas</td>
<td>Datos de misión</td>
<td>Cifrado en tránsito y control de interfaces</td>
</tr>
<tr>
<td>AMN-06</td>
<td>Alteración de registros</td>
<td>Acceso privilegiado</td>
<td>Registros de auditoría</td>
<td>Protección e integridad de logs</td>
</tr>
</table>

<!-- página 5 -->

## 4. Convenciones

Cada requisito incluye: identificador (SEC-REQ-nnn), enunciado ("deberá"), tipo, cláusula Part-
IS aplicable y método de verificación. Los requisitos emplean "deberá" para obligaciones y
"debería" para recomendaciones.


## 5. Requisitos de seguridad


### 5.1 Gobernanza y política (IS.I.OR.200)

SEC-REQ-001 - El GCS deberá operarse conforme a la política de seguridad de la información
aprobada por la dirección de NIMBUS Aerospace. Tipo: Gobernanza · IS.I.OR.200 · Verif .: revisión
documental.

SEC-REQ-002 - Deberán estar definidas y asignadas las funciones y responsabilidades de
seguridad de la información del personal con acceso al GCS. Tipo: Gobernanza · IS.I.OR.200 · Verif .:
revisión documental.

SEC-REQ-003 - El alcance del ISMS aplicable al GCS deberá estar documentado y mantenido
actualizado. Tipo: Gobernanza ·IS.I.OR.200 · Verif .: revisión documental.


### 5.2 Gestión de riesgos (IS.I.OR.205 / .210)

SEC-REQ-004 - Antes de cada despliegue operativo del GCS deberá realizarse una evaluación
de riesgos de seguridad de la información que identifique amenazas, vulnerabilidades e impacto
potencial sobre la seguridad operacional. Tipo: Riesgo ·IS.I.OR.205 · Verif .: análisis del informe de
riesgos.

SEC-REQ-005 - Para cada riesgo identificado deberá definirse una medida de tratamiento con
un responsable y un plazo asignados. Tipo: Riesgo · IS.I.OR.210 · Verif .: revisión del plan de
tratamiento.

SEC-REQ-006 - El riesgo residual tras el tratamiento deberá ser aceptado formalmente por la
dirección. Tipo: Riesgo · IS.I.OR.210 · Verif .: revisión de registros de aceptación.

SEC-REQ-007 - La metodología de evaluación de riesgos deberá estar documentada y ser
repetible. Tipo: Riesgo · IS.I.OR.205 · Verif .: revisión documental.

5.3 Medidas técnicas de tratamiento (IS.I.OR.210)

SEC-REQ-008 - El enlace C2 entre el GCS y la aeronave deberá cifrarse en tránsito con un
algoritmo estándar de la industria no inferior a AES-256. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
prueba técnica.

SEC-REQ-009 - Se recomienda cifrar los datos de misión almacenados en reposo en el
repositorio del GCS. Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de configuración.

SEC-REQ-010 - Todo acceso remoto al GCS deberá requerir autenticación multifactor (MFA).
Tipo: Tratamiento · IS.I.OR.210 · Verif .: prueba técnica.

<!-- página 6 -->

SEC-REQ-011 - Para tareas de mantenimiento remoto, se permitirá el acceso al GCS mediante
usuario y contraseña. Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de configuración.

SEC-REQ-012 - Las sesiones de operador deberán cerrarse automáticamente tras un periodo
de inactividad configurable. Tipo: Tratamiento · IS.I.OR.210 · Verif .: prueba técnica.

SEC-REQ-013 - El acceso a las funciones del GCS deberá concederse según el principio de
mínimo privilegio. Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de permisos.

SEC-REQ-014 - El sistema deberá ser resiliente frente a ciberataques. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: -.

SEC-REQ-015 - El GCS deberá verificar la integridad de las actualizaciones de software antes
de su instalación. Tipo: Tratamiento · IS.I.OR.210 · Verif .: prueba técnica.

SEC-REQ-016 - El GCS deberá detectar interferencias o intentos de suplantación en el enlace
C2 y alertar al operador. Tipo: Tratamiento · IS.I.OR.210 · Verif .: prueba técnica.

5.4 Control de accesos (IS.I.OR.210)

SEC-REQ-017 - Cada usuario del GCS deberá disponer de un identificador único y personal.
Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de configuración.

SEC-REQ-018 - El acceso a funciones críticas deberá protegerse mediante control de acceso
basado en roles (RBAC). Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de configuración.

SEC-REQ-019 - Las cuentas administrativas deberán requerir MFA en todos los casos. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: prueba técnica.

SEC-REQ-020 - Los derechos de acceso deberán revisarse al menos cada 6 meses. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: revisión de registros.

SEC-REQ-021 - Cuando se aplique RBAC, no será necesaria la revisión periódica de los
derechos de acceso. Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de configuración.

SEC-REQ-022 - Los accesos deberán revocarse de forma inmediata ante la baja o el cambio de
función del personal. Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de procedimiento.

SEC-REQ-023 - La política de contraseñas deberá exigir una complejidad mínima y una
caducidad definida. Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de configuración.

5.5 Registro y auditoría (IS.I.OR.245)

SEC-REQ-024 - El GCS deberá registrar todos los intentos de acceso, con identificación de
usuario, fecha y resultado. Tipo: Registros · IS.I.OR.245 · Verif .: revisión de logs.

SEC-REQ-025 - Los registros de auditoría del GCS deberán conservarse durante un periodo
mínimo de 30 días. Tipo: Registros · IS.I.OR.245 · Verif .: revisión de configuración.

SEC-REQ-026 - Los registros de auditoría deberán protegerse frente a modificación o borrado
no autorizados. Tipo: Registros · IS.I.OR.245 · Verif .: prueba técnica.

<!-- página 7 -->

SEC-REQ-027 - Los relojes de los componentes del GCS deberán sincronizarse con una fuente
de tiempo fiable para garantizar la correlación de registros. Tipo: Registros · IS.I.OR.245 . Verif .:
revisión de configuración.

5.6 Incidentes (IS.I.OR.220)

SEC-REQ-028 - El GCS deberá disponer de medios para detectar eventos de seguridad. Tipo:
Incidentes · IS.I.OR.220 · Verif .: prueba de simulacro.

SEC-REQ-029 - Ante un incidente de seguridad, deberá activarse el procedimiento de
respuesta dentro de los plazos definidos por la organización. Tipo: Incidentes · IS.I.OR.220 · Verif .:
prueba de simulacro.

SEC-REQ-030 - Los incidentes deberán clasificarse según su impacto en la seguridad
operacional. Tipo: Incidentes · IS.I.OR.220 · Verif .: revisión de procedimiento.

SEC-REQ-031 - El GCS deberá cumplir los requisitos de detección definidos en SEC-REQ-099.
Tipo: Incidentes · IS.I.OR.220 · Verif .: revisión documental.

5.7 Reporte (IS.I.OR.215 / .230)

SEC-REQ-032 - Todo evento de seguridad detectado en el GCS deberá comunicarse al
responsable de seguridad de la información mediante el esquema de reporte interno. Tipo:
Reporte · IS.I.OR.215 · Verif .: revisión de procedimiento.

SEC-REQ-033 - Los incidentes con impacto en la seguridad operacional deberán notificarse a
la autoridad competente. Tipo: Reporte · IS.I.OR.230 · Verif .: revisión de procedimiento.

5.8 Subcontratación (IS.I.OR.235)

SEC-REQ-034 - Cuando actividades de seguridad del GCS se contraten a terceros, NIMBUS
Aerospace deberá mantener la responsabilidad sobre dichas actividades y supervisar su
ejecución. Tipo: Subcontratación · IS.I.OR.235 · Verif .: revisión de contratos.

SEC-REQ-035 - Los contratos con proveedores que traten información del GCS deberán incluir
requisitos de seguridad de la información. Tipo: Subcontratación · IS.I.OR.235 · Verif .: revisión de
contratos.

5.9 Personal (IS.I.OR.240)

SEC-REQ-036 - El personal con acceso al GCS deberá disponer de la competencia y la
formación en seguridad de la información adecuadas a su función. Tipo: Personal . IS.I.OR.240 .
Verif .: revisión de registros de formación.

SEC-REQ-037 - El personal deberá recibir concienciación en seguridad de la información con
periodicidad definida. Tipo: Personal · IS.I.OR.255 · Verif .: revisión de registros de formación.

<!-- página 8 -->

#### 5.10 Gestión de cambios (IS.I.OR.255)

SEC-REQ-038 - Todo cambio en la configuración de seguridad del GCS deberá evaluarse
respecto a su impacto en la seguridad de la información antes de su implantación. Tipo:
Cambios · IS.I.OR.255 · Verif .: revisión del registro de cambios.

SEC-REQ-039 - Los cambios deberán registrarse con su justificación, aprobación y fecha. Tipo:
Cambios · IS.I.OR.255 · Verif .: revisión del registro de cambios.


#### 5.11 Continuidad y medidas adicionales (IS.I.OR.210)

SEC-REQ-040 - Ante la pérdida del enlace C2, el GCS deberá activar el modo seguro definido en
el procedimiento de contingencia. Tipo: Tratamiento · IS.I.OR.210 · Verif .: prueba de simulacro.

SEC-REQ-041 - Los datos de misión deberán respaldarse con una periodicidad que permita su
recuperación ante un incidente. Tipo: Tratamiento · IS.I.OR.210 · Verif .: prueba de recuperación.

SEC-REQ-042 - El GCS deberá segmentarse a nivel de red respecto a las redes corporativas
generales. Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de arquitectura.

SEC-REQ-043 - Las claves criptográficas del enlace C2 deberán gestionarse y renovarse de
forma segura. Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de procedimiento.

SEC-REQ-044 - El GCS deberá disponer de una configuración de seguridad de referencia
(baseline) documentada. Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de configuración.

SEC-REQ-045 - Las vulnerabilidades conocidas deberán gestionarse mediante un proceso de
parcheo con plazos acordes a su severidad. Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de
procedimiento.

SEC-REQ-046 - Los eventos de seguridad deberán monitorizarse y generar alertas al personal
responsable. Tipo: Tratamiento · IS.I.OR.210 · Verif .: prueba técnica.

SEC-REQ-047 - La información tratada por el GCS deberá clasificarse según su sensibilidad.
Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión documental.

SEC-REQ-048 - Los soportes que contengan información del GCS deberán eliminarse de forma
segura al final de su vida útil. Tipo: Tratamiento · IS.I.OR.210 · Verif .: revisión de procedimiento.

SEC-REQ-049 - Los registros de incidentes deberán conservarse para su análisis posterior.
Tipo: Registros · IS.I.OR.245 · Verif .: revisión de registros.

SEC-REQ-050 - Deberá realizarse una prueba de seguridad del GCS antes de cada entrada en
servicio. Tipo: Tratamiento · IS.I.OR.210 · Verif .: informe de pruebas.

5.12 Requisitos de interfaces y datos externos (IS.I.OR.210)

Los requisitos relativos a las interfaces con sistemas externos se recogen en la Tabla 2.

Tabla 2. Requisitos de interfaces y datos externos.

<!-- página 9 -->

<table>
<tr>
<th>ID</th>
<th>Requisito</th>
<th>Tipo</th>
<th>Cláusula</th>
<th>Verificación</th>
</tr>
<tr>
<td>SEC-REQ-051</td>
<td>El intercambio de datos con sistemas externos deberá cifrarse en tránsito.</td>
<td>Tratamiento</td>
<td>IS.I.OR.210</td>
<td>Prueba técnica</td>
</tr>
<tr>
<td>SEC-REQ-052</td>
<td>Las interfaces externas deberán autenticar mutuamente a ambos extremos.</td>
<td>Tratamiento</td>
<td>IS.I.OR.210</td>
<td>Prueba técnica</td>
</tr>
<tr>
<td>SEC-REQ-053</td>
<td>Los datos de misión exportados deberán registrarse para auditoría.</td>
<td>Registros</td>
<td>IS.I.OR.200</td>
<td>Revisión de logs</td>
</tr>
<tr>
<td>SEC-REQ-054</td>
<td>El acceso de sistemas externos deberá limitarse a las interfaces autorizadas.</td>
<td>Tratamiento</td>
<td>IS.I.OR.210</td>
<td>Revisión de arquitectura</td>
</tr>
<tr>
<td>SEC-REQ-055</td>
<td>Los certificados de las interfaces externas deberán renovarse antes de su caducidad.</td>
<td>Tratamiento</td>
<td>IS.I.OR.210</td>
<td>Revisión de procedimiento</td>
</tr>
<tr>
<td>SEC-REQ-056</td>
<td>Las transferencias de datos deberán validarse frente a esquema antes de su procesamiento.</td>
<td>Tratamiento</td>
<td>IS.I.OR.210</td>
<td>Prueba técnica</td>
</tr>
</table>


### 5.13 Clasificación de datos (IS.I.OR.210)

La clasificación de los tipos de datos tratados por el GCS y las medidas asociadas se recogen en la
Tabla 3.

<!-- página 10 -->

<table>
<caption>Tabla 3. Clasificación de datos y medidas asociadas.</caption>
<tr>
<th>Tipo de dato</th>
<th>Clasificación</th>
<th>Cifrado requerido</th>
<th>Retención</th>
</tr>
<tr>
<td>Datos de misión</td>
<td>Interno</td>
<td>No</td>
<td>12 meses</td>
</tr>
<tr>
<td>Credenciales de operador</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Según política</td>
</tr>
<tr>
<td>Registros de auditoría</td>
<td>Interno</td>
<td>Sí</td>
<td>30 días (ver SEC- REQ-025)</td>
</tr>
<tr>
<td>Telemetría de la</td>
<td rowspan="2">Restringido</td>
<td rowspan="2">Sí</td>
<td rowspan="2">6 meses</td>
</tr>
<tr>
<td>aeronave</td>
</tr>
<tr>
<td>Datos de</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Vida del sistema</td>
</tr>
</table>

configuración del


C2


## 6. Registro de riesgos

El registro de riesgos resultante de la última evaluación se recoge en la Tabla 4. Cada riesgo se
asocia a una medida de tratamiento y al requisito que la implementa.


<table>
<caption>Tabla 4. Registro de riesgos (extracto).</caption>
<tr>
<th>ID</th>
<th>Riesgo</th>
<th>Nivel</th>
<th>Tratamiento</th>
<th>Requisito</th>
</tr>
<tr>
<td>RSK-01</td>
<td>Compromiso del enlace C2</td>
<td>Alto</td>
<td>Cifrado y autenticación del enlace</td>
<td>SEC-REQ-008</td>
</tr>
<tr>
<td>RSK-02</td>
<td>Acceso remoto no autorizado</td>
<td>Alto</td>
<td>MFA en accesos remotos</td>
<td>SEC-REQ-010</td>
</tr>
<tr>
<td>RSK-03</td>
<td>Exfiltración por interfaz externa</td>
<td>Alto</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>RSK-04</td>
<td>Pérdida de datos de misión</td>
<td>Medio</td>
<td>Copias de seguridad</td>
<td>SEC-REQ-041</td>
</tr>
<tr>
<td>RSK-05</td>
<td>Manipulación de software</td>
<td>Medio</td>
<td>Verificación de integridad</td>
<td>SEC-REQ-015</td>
</tr>
<tr>
<td>RSK-06</td>
<td>Interferencia del enlace</td>
<td>Medio</td>
<td>Detección y modo seguro</td>
<td>SEC-REQ-016, 040</td>
</tr>
</table>


## 7. Matriz de verificación (extracto)

La Tabla 5 resume el método de verificación y la fase de un subconjunto de requisitos.

Tabla 5. Matriz de verificación (extracto).

<!-- página 11 -->

<table>
<tr>
<th>Requisito</th>
<th>Método</th>
<th>Fase</th>
<th>Criterio de aceptación</th>
</tr>
<tr>
<td>SEC-REQ-008</td>
<td>Prueba</td>
<td>Integración</td>
<td>Enlace cifrado AES- 256 verificado</td>
</tr>
<tr>
<td>SEC-REQ-010</td>
<td>N/A</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>SEC-REQ-015</td>
<td>Prueba</td>
<td>Integración</td>
<td>Firma de actualización validada</td>
</tr>
<tr>
<td>SEC-REQ-024</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Registro de accesos presente</td>
</tr>
<tr>
<td>SEC-REQ-040</td>
<td>Prueba</td>
<td>Aceptación</td>
<td>Modo seguro activado ante pérdida de C2</td>
</tr>
</table>


## 8. Matriz de trazabilidad (extracto)


<table>
<tr>
<th>Área</th>
<th>Cláusula Part-IS</th>
<th>Requisitos</th>
</tr>
<tr>
<td>Gobernanza</td>
<td>IS.I.OR.200</td>
<td>SEC-REQ-001 .. 003</td>
</tr>
<tr>
<td>Riesgos</td>
<td>IS.I.OR.205/.210</td>
<td>SEC-REQ-004 .. 007</td>
</tr>
<tr>
<td>Medidas técnicas</td>
<td>IS.I.OR.210</td>
<td>SEC-REQ-008 .. 023, 040 .. 048, 050 .. 056</td>
</tr>
<tr>
<td>Registros</td>
<td>IS.I.OR.245</td>
<td>SEC-REQ-024 .. 027, 049</td>
</tr>
<tr>
<td>Incidentes</td>
<td>IS.I.OR.220</td>
<td>SEC-REQ-028 .. 031</td>
</tr>
<tr>
<td>Reporte</td>
<td>IS.I.OR.215/.230</td>
<td>SEC-REQ-032 .. 033</td>
</tr>
<tr>
<td>Subcontratación</td>
<td>IS.I.OR.235</td>
<td>SEC-REQ-034 .. 035</td>
</tr>
<tr>
<td>Personal</td>
<td>IS.I.OR.240</td>
<td>SEC-REQ-036 .. 037</td>
</tr>
<tr>
<td>Cambios</td>
<td>IS.I.OR.255</td>
<td>SEC-REQ-038 .. 039</td>
</tr>
</table>

Fin del documento SRS-SEC-NIMBUS-GCS v3.0.


---

## Figuras (descripción estructurada)

### Figura 1 (§2.2)

*Figura 1. Arquitectura y zonas de confianza del segmento terrestre NIMBUS-GCS.*  · página 3

![Figura 1](../figuras/SRS-SEC-NIMBUS-GCS/Figura_1.png)

Etiquetas OCR: Operadores · login (MFA) · MFA · Pasarela MFA · Acceso mantenimiento remoto · acceso · Sistema de planificación externo · datos de misión · GCS (núcleo) · Firewall / Segmentación · cifrado AES-256 · Enlace C2 · Aeronave (UAS)

### Figura 2 (§2.3)

*Figura 2. Flujo de datos de misión del GCS.*  · página 3

![Figura 2](../figuras/SRS-SEC-NIMBUS-GCS/Figura_2.png)

Etiquetas OCR: Sistema de planificación externo · TLS 1.3 · Ingesta · GCS (núcleo) · almacenamiento · Repositorio de misión (cifrado) · datos de misión · Exportación · datos de misión · Sistema externo (consumidor)

### Figura 3 (§2.4)

*Figura 3. Topología de red del segmento terrestre.*  · página 4

![Figura 3](../figuras/SRS-SEC-NIMBUS-GCS/Figura_3.png)

Etiquetas OCR: DMZ · Internet · HTTPS · Pasarela web · firewall · Red GCS (segmentada) · Consolas de operador · GCS (núcleo) · Controlador C2 · RDP directo · Mantenimiento remoto
