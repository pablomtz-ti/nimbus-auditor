---
doc_code: SRS-SEC-MPS
title: Especificación de Requisitos de Seguridad Subsistema MPS — Sistema de Planificación
  de Misión
subtitle: ''
version: '3.0'
tipo_documento: Especificación de requisitos de seguridad (SRS)
family: 01_especificaciones
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: MPS
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-03-03'
cutoff_date: null
n_pages: 16
is_scanned: false
file_name: Doc_007_SRS-SEC-MPS_especificacion_de_requisitos_de_seguridad_SINTETICO.pdf
sha256: ac29ee78a397de753289f632c6270210f97a10c89b6d3486fe281228d5aa55a5
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 96
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
- Tabla 4
- Tabla 5
- Tabla 6
- Tabla 7
- Tabla 8
- Tabla 9
- Tabla 10
figuras:
- Figura 1
- Figura 2
- Figura 3
docs_referenciados:
- ACT-MPS-01
- ACT-MPS-02
- ACT-MPS-03
- ACT-MPS-04
- ACT-MPS-05
- ANX-SEC-SUP
- ISMS-POL-NIMBUS
- POL-SEC
- POL-SEC-003
- POL-SEC-005
- PR-SEC
- PR-SEC-012
- PR-SEC-020
- PR-SEC-024
- PR-SEC-025
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 1426
  cambiados: 17
  sin_palabras: 30
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- B. Lozano
- C. Medrano
- D. Ochoa
- E. Pascual
- F. Quiroga
- H. Salcedo
- K. Vidal
- M. Arroyo
- O. Cifuentes
- P. Domingo
- Q. Echeverría
- S. Gallardo
- T. Herrero
- U. Iglesias
- V. Jurado
---

<!-- página 1 -->

# Especificación de Requisitos de Seguridad Subsistema MPS - Sistema de Planificación de Misión


<table>
<tr>
<td>Documento</td>
<td>SRS-SEC-MPS</td>
</tr>
<tr>
<td>Versión</td>
<td>3.0</td>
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
<td>Especificación de requisitos de seguridad (SRS)</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)</td>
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
<td>2025-05-04</td>
<td>S. Gallardo</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-08-16</td>
<td>S. Gallardo</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2025-11-20</td>
<td>F. Quiroga</td>
<td>Revisión tras auditoría interna</td>
</tr>
<tr>
<td>3.0</td>
<td>2026-02-25</td>
<td>H. Salcedo</td>
<td>Actualización por cambios en el sistema</td>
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
<td>H. Salcedo</td>
<td>2026-02-25</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-02-28</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-03-03</td>
</tr>
</table>


## 1. Introducción


### 1.1 Propósito

Este documento define los requisitos de seguridad de la información aplicables al subsistema MPS
(Sistema de Planificación de Misión) del segmento terrestre NIMBUS-GCS. Los requisitos se derivan
de la política ISMS-POL-NIMBUS, del estándar corporativo STD-SEC-001 y del marco Part-IS, y
constituyen la base para el diseño, la implementación y la verificación de los controles de seguridad
del subsistema.

El documento se dirige a los equipos de diseño, integración, verificación y seguridad, a los
proveedores que participan en el desarrollo y el mantenimiento del subsistema y, en el marco de
las actividades de supervisión, a la autoridad competente.


### 1.2 Alcance

<!-- página 2 -->

El alcance comprende los componentes del subsistema MPS enumerados en el apartado 2.2, sus
interfaces con los demás subsistemas del segmento terrestre y con sistemas de otras
organizaciones, y los accesos del personal de operación, administración y mantenimiento. Quedan
fuera del alcance el segmento aéreo, cubierto por una especificación independiente, y las redes
corporativas de propósito general, salvo en sus puntos de interconexión.


### 1.3 Definiciones y acrónimos


<table>
<caption>Tabla 1. Definiciones y acrónimos.</caption>
<tr>
<th>Término</th>
<th>Definición</th>
</tr>
<tr>
<td>MPS</td>
<td>Sistema de Planificación de Misión</td>
</tr>
<tr>
<td>GCS</td>
<td>Estación de control terrestre</td>
</tr>
<tr>
<td>ISMS</td>
<td>Sistema de gestión de seguridad de la información</td>
</tr>
<tr>
<td>RSI</td>
<td>Responsable de Seguridad de la Información</td>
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
<td>RMG</td>
<td>Pasarela de mantenimiento remoto</td>
</tr>
<tr>
<td>SLM</td>
<td>Sistema central de registro y monitorización de seguridad</td>
</tr>
<tr>
<td>Incidente</td>
<td>Evento de seguridad con impacto potencial en la seguridad operacional</td>
</tr>
<tr>
<td>Riesgo residual</td>
<td>Riesgo remanente tras aplicar las medidas de tratamiento</td>
</tr>
<tr>
<td>Autoridad competente</td>
<td>Autoridad de supervisión designada conforme al Reglamento (UE) 2023/203</td>
</tr>
</table>


### 1.4 Documentos de referencia


<table>
<caption>Tabla 2. Documentos de referencia.</caption>
<tr>
<th>Ref.</th>
<th>Código</th>
<th>Título</th>
</tr>
<tr>
<td>[R1]</td>
<td>Reglamento (UE) 2023/203</td>
<td>Part-IS.I.OR - requisitos de gestión de riesgos de seguridad de la información</td>
</tr>
<tr>
<td>[R2]</td>
<td>ISMS-POL-NIMBUS</td>
<td>Política del sistema de gestión de seguridad de la información</td>
</tr>
<tr>
<td>[R3]</td>
<td>STD-SEC-001</td>
<td>Estándar corporativo de parámetros de seguridad, versión 2.0</td>
</tr>
<tr>
<td>[R4]</td>
<td>POL-SEC-003</td>
<td>Política criptográfica y de gestión de claves</td>
</tr>
<tr>
<td>[R5]</td>
<td>PR-SEC-012</td>
<td>Procedimiento de respuesta a incidentes</td>
</tr>
<tr>
<td>[R6]</td>
<td>PR-SEC-020</td>
<td>Procedimiento de gestión de accesos</td>
</tr>
<tr>
<td>[R7]</td>
<td>PR-SEC-025</td>
<td>Procedimiento de evaluación y tratamiento de riesgos</td>
</tr>
<tr>
<td>[R8]</td>
<td>ANX-SEC-SUP</td>
<td>Anexo de seguridad para contratos con proveedores</td>
</tr>
</table>


### 1.5 Objetivos de seguridad

Los objetivos de seguridad del subsistema MPS son preservar la confidencialidad de la información
que trata, la integridad de sus funciones y de sus datos, y la disponibilidad del servicio durante la
misión. Estos objetivos se concretan en los requisitos del capítulo 6 y se trazan a las cláusulas de
Part-IS en el capítulo 11.


### 1.6 Supuestos y restricciones

· El subsistema opera en instalaciones con control de acceso físico.

<!-- página 3 -->

· El personal ha superado los controles de habilitación aplicables a su función.

· Los servicios comunes de identidad (IAM), monitorización (SLM) y actualización (SUS) están
disponibles y cumplen sus propias especificaciones.

· Las medidas de seguridad no deben degradar las funciones críticas para la seguridad
operacional.


## 2. Descripción del subsistema


### 2.1 Función y contexto operativo

El subsistema MPS permite preparar, validar y cargar los planes de misión. Integra cartografía,
restricciones de espacio aéreo, perfiles de vuelo y cargas de pago, y genera el plan que
posteriormente se transfiere a las consolas de operador y a la aeronave.

El MPS intercambia datos con sistemas de planificación de otras organizaciones a través de la
pasarela de interfaces externas. Un plan de misión manipulado podría inducir una trayectoria
insegura, por lo que la integridad de los planes y de sus fuentes de datos es el objetivo de
seguridad prioritario.

El subsistema se compone de las estaciones de planificación, el servidor de validación y el almacén
de planes aprobados.

El presente capítulo es descriptivo y no establece requisitos verificables.


### 2.2 Activos


<table>
<caption>Tabla 3. Inventario de activos del subsistema.</caption>
<tr>
<th>ID</th>
<th>Activo</th>
<th>Propietario</th>
<th>Clasificación</th>
<th>Criticidad</th>
</tr>
<tr>
<td>ACT-MPS-01</td>
<td>Planes de misión aprobados</td>
<td>D. Ochoa</td>
<td>Restringido</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-MPS-02</td>
<td>Servidor de validación de planes</td>
<td>S. Gallardo</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-MPS-03</td>
<td>Bases de datos cartográficas</td>
<td>V. Jurado</td>
<td>Confidencial</td>
<td>Media</td>
</tr>
<tr>
<td>ACT-MPS-04</td>
<td>Restricciones de espacio aéreo</td>
<td>T. Herrero</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-MPS-05</td>
<td>Estaciones de planificación</td>
<td>U. Iglesias</td>
<td>Interno</td>
<td>Media</td>
</tr>
</table>


### 2.3 Arquitectura y zonas de confianza

La arquitectura lógica del subsistema MPS y sus zonas de confianza se muestran en la figura
siguiente. Los accesos de usuario se autentican en el servicio de identidad, el mantenimiento
remoto se canaliza por la pasarela RMG y los intercambios con sistemas externos terminan en la
DMZ.


<figure>
<figcaption>Figura 1. Arquitectura y zonas de confianza del subsistema MPS.</figcaption>

Usuarios

MFA

Servicio de identidad
(MFA)

sesión

Sistemas
externos

TLS

Pasarela DMZ

Cortafuegos

conexión directa

MPS
(zona operativa)

registros (TLS)

Monitorización
(SLM)

sesión grabada

Mantenimiento
remoto

VPN + MFA

Pasarela RMG

</figure>


### 2.4 Flujo de datos

<!-- página 4 -->

El flujo de la información tratada por el subsistema MPS, desde su recepción hasta su exportación,
se muestra en la figura siguiente. Todos los intercambios se realizan por canales cifrados.


<figure>
<figcaption>Figura 2. Flujo de datos del subsistema MPS.</figcaption>

Origen

TLS 1.3

Recepción y
validación

Procesado
MPS

TLS 1.2

Almacenamiento
(cifrado)

Exportación

TLS 1.3

Destino

</figure>


### 2.5 Ciclo de vida de los accesos

El ciclo de vida de los accesos, desde la solicitud aprobada por el propietario hasta la revocación, se
muestra en la figura siguiente.


<figure>
<figcaption>Figura 3. Ciclo de vida de los accesos.</figcaption>

Solicitud

Alta en IAM

Uso con MFA

Revisión
periódica

Revocación

</figure>


## 3. Modelo de amenazas

El modelo de amenazas identifica las amenazas consideradas en la evaluación de riesgos del
subsistema MPS y el requisito principal que las mitiga.


<table>
<caption>Tabla 4. Modelo de amenazas.</caption>
<tr>
<th>ID</th>
<th>Amenaza</th>
<th>Vector</th>
<th>Requisito principal</th>
</tr>
<tr>
<td>AMN- 01</td>
<td>Suplantación de identidad</td>
<td>Credenciales robadas o reutilizadas</td>
<td>MPS-SEC-024</td>
</tr>
<tr>
<td>AMN- 02</td>
<td>Acceso no autorizado</td>
<td>Acceso remoto o cuentas sin revocar</td>
<td>MPS-SEC-027</td>
</tr>
<tr>
<td>AMN- 03</td>
<td>Escalada de privilegios</td>
<td>Cuentas privilegiadas mal gestionadas</td>
<td>MPS-SEC-025</td>
</tr>
<tr>
<td>AMN- 04</td>
<td>Interceptación de comunicaciones</td>
<td>Canales sin cifrar o con cifrado débil</td>
<td>MPS-SEC-015</td>
</tr>
<tr>
<td>AMN- 05</td>
<td>Manipulación de software</td>
<td>Cadena de suministro o actualización</td>
<td>MPS-SEC-072</td>
</tr>
<tr>
<td>AMN- 06</td>
<td>Código malicioso</td>
<td>Soportes extraíbles o ficheros entrantes</td>
<td>MPS-SEC-068</td>
</tr>
<tr>
<td>AMN- 07</td>
<td>Fuga de información</td>
<td>Exportaciones o interfaces externas</td>
<td>MPS-SEC-085</td>
</tr>
<tr>
<td>AMN- 08</td>
<td>Alteración de registros</td>
<td>Acceso privilegiado al almacenamiento de logs</td>
<td>MPS-SEC-038</td>
</tr>
<tr>
<td>AMN- 09</td>
<td>Explotación de vulnerabilidades</td>
<td>Componentes sin parchear</td>
<td>MPS-SEC-075</td>
</tr>
<tr>
<td>AMN- 10</td>
<td>Denegación de servicio</td>
<td>Saturación de interfaces o de red</td>
<td>MPS-SEC-065</td>
</tr>
<tr>
<td>AMN- 11</td>
<td>Error u omisión del personal</td>
<td>Falta de formación o de procedimiento</td>
<td>MPS-SEC-058</td>
</tr>
<tr>
<td>AMN- 12</td>
<td>Compromiso de un proveedor</td>
<td>Accesos o software de terceros</td>
<td>MPS-SEC-053</td>
</tr>
<tr>
<td>AMN- 13</td>
<td>Pérdida de datos</td>
<td>Fallo de almacenamiento o borrado accidental</td>
<td>MPS-SEC-080</td>
</tr>
</table>

<!-- página 5 -->

<table>
<tr>
<th>ID</th>
<th>Amenaza</th>
<th>Vector</th>
<th>Requisito principal</th>
</tr>
<tr>
<td>AMN- 14</td>
<td>Cambio no autorizado</td>
<td>Modificación sin evaluación ni aprobación</td>
<td>MPS-SEC-060</td>
</tr>
</table>


## 4. Parámetros de seguridad aplicables

La tabla siguiente resume los parámetros de seguridad del subsistema MPS. En caso de
discrepancia prevalece el texto del requisito correspondiente.


<table>
<caption>Tabla 5. Parámetros de seguridad del subsistema.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
<th>Requisito</th>
</tr>
<tr>
<td>Bloqueo de sesión por inactividad</td>
<td>2 horas</td>
<td>MPS-SEC- 028</td>
</tr>
<tr>
<td>Revisión de derechos de acceso</td>
<td>Cada 6 meses</td>
<td>MPS-SEC- 026</td>
</tr>
<tr>
<td>Revocación tras baja o cambio de función</td>
<td>30 días</td>
<td>MPS-SEC- 027</td>
</tr>
<tr>
<td>Conservación de registros de auditoría</td>
<td>48 meses</td>
<td>MPS-SEC- 036</td>
</tr>
<tr>
<td>Conservación de registros del ISMS</td>
<td>3 años</td>
<td>MPS-SEC- 037</td>
</tr>
<tr>
<td>Rotación de claves criptográficas</td>
<td>Cada 24 meses</td>
<td>MPS-SEC- 019</td>
</tr>
<tr>
<td>Versión mínima de TLS</td>
<td>TLS 1.2</td>
<td>MPS-SEC- 015</td>
</tr>
<tr>
<td>Corrección de vulnerabilidades (crítica / alta / media)</td>
<td>3 / 15 / 45 días</td>
<td>MPS-SEC- 075</td>
</tr>
<tr>
<td>Frecuencia de las copias de seguridad</td>
<td>Recomendada, sin frecuencia</td>
<td>MPS-SEC- 080</td>
</tr>
<tr>
<td>Prueba de restauración</td>
<td>Cada 4 meses</td>
<td>MPS-SEC- 081</td>
</tr>
<tr>
<td>Inicio de la respuesta (alta / media / baja)</td>
<td>4 h / 24 h / 72 h</td>
<td>MPS-SEC- 045</td>
</tr>
<tr>
<td>Notificación a la autoridad competente</td>
<td>Máximo 72 horas</td>
<td>MPS-SEC- 050</td>
</tr>
<tr>
<td>Revisión de la evaluación de riesgos</td>
<td>Cada 9 meses y ante cambios</td>
<td>MPS-SEC- 007</td>
</tr>
<tr>
<td>Formación en seguridad</td>
<td>En los 12 meses siguientes al acceso</td>
<td>MPS-SEC- 058</td>
</tr>
</table>


## 5. Convenciones

Cada requisito incluye identificador, enunciado, tipo, cláusula Part-IS aplicable y método de
verificación. «Deberá», «debe», «ha de» y «tendrá que» expresan una obligación; «debería» y «se
recomienda» expresan una recomendación no vinculante. Los métodos de verificación son: revisión
documental, inspección, análisis, prueba técnica y simulacro.


## 6. Requisitos de seguridad

<!-- página 6 -->

### 6.1 Gobernanza y política (IS.I.OR.200)

La seguridad de un sistema empieza por saber quién responde de él. Sin un propietario designado,
sin funciones asignadas y sin un marco de referencia común, las medidas técnicas se aplican de
forma desigual y nadie responde de las desviaciones.

MPS-SEC-001 - El subsistema MPS deberá operarse conforme a la política de seguridad de la
información ISMS-POL-NIMBUS aprobada por la dirección. Tipo: Gobernanza · IS.I.OR.200 · Verif .:
Revisión documental.

MPS-SEC-002 - Deben estar definidas, documentadas y asignadas las funciones y
responsabilidades de seguridad de la información del personal con acceso al subsistema MPS. Tipo:
Gobernanza · IS.I.OR.200 · Verif .: Revisión documental.

MPS-SEC-003 - El subsistema MPS ha de figurar en el alcance documentado del ISMS, con
identificación de sus interfaces con otros sistemas y con otras organizaciones. Tipo: Gobernanza ·
IS.I.OR.200 · Verif .: Revisión documental.

MPS-SEC-004 - Deberá designarse un propietario del subsistema MPS, responsable de la
aplicación de las medidas de seguridad definidas en esta especificación. Tipo: Gobernanza ·
IS.I.OR.200 · Verif .: Revisión documental.

MPS-SEC-005 - Toda excepción a los requisitos de esta especificación debe ser aprobada por el
RSI, documentarse con su justificación y revisarse como máximo cada 12 meses. Tipo: Gobernanza
· IS.I.OR.200 · Verif .: Revisión documental.

MPS-SEC-006 - Los parámetros de seguridad del subsistema MPS deberán ajustarse a los valores
del estándar corporativo STD-SEC-001. Tipo: Gobernanza · IS.I.OR.200 · Verif .: Análisis.


### 6.2 Gestión de riesgos (IS.I.OR.205 / .210)

Las medidas de seguridad solo son proporcionadas si derivan de una evaluación de riesgos
actualizada. Una evaluación que no se revisa deja de reflejar el sistema real y sus amenazas, y un
riesgo sin tratamiento ni aceptación formal es un riesgo que nadie ha decidido asumir.

MPS-SEC-007 - Debe realizarse una evaluación de riesgos de seguridad de la información del
subsistema MPS antes de su entrada en servicio, y revisarse al menos cada 9 meses y ante cambios
significativos en el sistema o en el entorno de amenazas. Tipo: Riesgo · IS.I.OR.205 · Verif .: Análisis.

MPS-SEC-008 - La evaluación de riesgos del subsistema MPS debe seguir la metodología
documentada en PR-SEC-025, de forma que sus resultados sean repetibles y comparables. Tipo:
Riesgo · IS.I.OR.205 · Verif .: Revisión documental.

MPS-SEC-009 - Deberá mantenerse un inventario actualizado de los activos del subsistema MPS,
con su propietario y su clasificación. Tipo: Riesgo · IS.I.OR.205 · Verif .: Inspección.

MPS-SEC-010 - La evaluación de riesgos ha de considerar las interfaces del subsistema MPS con
otras organizaciones y los riesgos derivados de ellas. Tipo: Riesgo · IS.I.OR.205 · Verif .: Análisis.

MPS-SEC-011 - Para cada riesgo identificado ha de definirse una medida de tratamiento con un
responsable y un plazo asignados. Tipo: Riesgo · IS.I.OR.210 · Verif .: Revisión documental.

MPS-SEC-012 - El riesgo residual tras el tratamiento deberá ser aceptado formalmente por la
dirección antes de la entrada en operación del subsistema MPS. Tipo: Riesgo · IS.I.OR.210 · Verif .:
Revisión documental.

MPS-SEC-013 - Los riesgos de nivel alto no podrán aceptarse sin tratamiento; su plan de
tratamiento tendrá que aprobarse en un máximo de 30 días desde su identificación. Tipo: Riesgo ·

<!-- página 7 -->

IS.I.OR.210 · Verif .: Revisión documental.

MPS-SEC-014 - La eficacia de las medidas de tratamiento ha de verificarse tras su implantación y
documentarse. Tipo: Riesgo · IS.I.OR.210 · Verif .: Análisis.


### 6.3 Criptografía y gestión de claves (IS.I.OR.210)

La criptografía protege la confidencialidad de la información y, sobre todo, la integridad y la
autenticidad de las órdenes y del software. Su eficacia depende menos del algoritmo que de la
gestión de las claves: una clave mal custodiada o que no se renueva anula la protección.

MPS-SEC-015 - Las comunicaciones del subsistema MPS deberán cifrarse en tránsito mediante
TLS 1.2 o superior, o un mecanismo de robustez equivalente aprobado en POL-SEC-003. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MPS-SEC-016 - Se recomienda que los datos clasificados como Confidencial o Restringido
almacenados por el subsistema MPS se cifren en reposo. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

MPS-SEC-017 - El subsistema MPS ha de emplear únicamente algoritmos aprobados en POL-SEC-
003; quedan prohibidos DES, 3DES, RC4, MD5 y SHA-1. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

MPS-SEC-018 - Las claves criptográficas del subsistema MPS han de generarse con un generador
aleatorio aprobado y custodiarse en un módulo de seguridad protegido. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

MPS-SEC-019 - Las claves criptográficas del subsistema MPS tendrán que renovarse al menos
cada 24 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

MPS-SEC-020 - Cada clave del subsistema MPS tendrá que tener un custodio designado y figurar
en el inventario de claves conforme a PR-SEC-024. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

MPS-SEC-021 - No deben almacenarse credenciales ni claves en claro en el código, la
configuración o los registros del subsistema MPS. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MPS-SEC-022 - La integridad y el origen de los mensajes críticos intercambiados por el
subsistema MPS han de garantizarse mediante autenticación criptográfica. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.


### 6.4 Identidad y control de accesos (IS.I.OR.210)

La mayoría de los incidentes graves comienzan con un acceso indebido. Identidades personales,
autenticación robusta, privilegios mínimos y revocación inmediata reducen tanto la probabilidad del
acceso como su alcance, y permiten atribuir cada acción a una persona.

MPS-SEC-023 - Cada usuario del subsistema MPS tendrá que disponer de un identificador único y
personal; quedan prohibidas las cuentas compartidas. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

MPS-SEC-024 - Todo acceso remoto y todo acceso privilegiado al subsistema MPS debe requerir
autenticación multifactor (MFA). Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MPS-SEC-025 - El acceso a las funciones del subsistema MPS ha de concederse mediante control
de acceso basado en roles (RBAC) y según el principio de mínimo privilegio. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

<!-- página 8 -->

MPS-SEC-026 - Los derechos de acceso al subsistema MPS han de ser revisados por su
propietario al menos cada 6 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

MPS-SEC-027 - Los accesos al subsistema MPS deben revocarse en un máximo de 30 días tras la
baja o el cambio de función del personal. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.

MPS-SEC-028 - Las sesiones interactivas del subsistema MPS tendrán que bloquearse
automáticamente tras 2 horas de inactividad. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba
técnica.

MPS-SEC-029 - Las contraseñas del subsistema MPS deben tener una longitud mínima de 14
caracteres y la cuenta debe bloquearse tras 5 intentos fallidos consecutivos. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.

MPS-SEC-030 - Tendrá que aplicarse segregación de funciones: quien solicita un acceso al
subsistema MPS no podrá aprobarlo. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

MPS-SEC-031 - Los accesos de terceros al subsistema MPS tendrán que estar limitados en el
tiempo, ser aprobados por el propietario y estar supervisados. Tipo: Tratamiento · IS.I.OR.210 .
Verif .: Revisión documental.

MPS-SEC-032 - Todo uso del acceso de emergencia al subsistema MPS tendrá que registrarse,
justificarse y ser revisado por el RSI en un máximo de 5 días laborables. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

MPS-SEC-033 - Toda alta o modificación de acceso al subsistema MPS tendrá que tramitarse
mediante solicitud aprobada conforme a PR-SEC-020. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.


### 6.5 Registro, auditoría y conservación (IS.I.OR.245)

Los registros son a la vez el medio de detección y la evidencia del funcionamiento del sistema de
gestión. Solo cumplen ambas funciones si son completos, íntegros y se conservan durante el
periodo exigido.

MPS-SEC-034 - El subsistema MPS debe registrar todos los intentos de acceso, con éxito o sin él,
indicando usuario, fecha, hora, origen y resultado. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba
técnica.

MPS-SEC-035 - El subsistema MPS tendrá que registrar todas las acciones privilegiadas y los
cambios de configuración de seguridad. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

MPS-SEC-036 - Los registros de auditoría del subsistema MPS tendrán que conservarse durante
un mínimo de 48 meses. Tipo: Registros · IS.I.OR.245 · Verif .: Inspección.

MPS-SEC-037 - Los registros del ISMS asociados al subsistema MPS (evaluaciones de riesgos,
incidentes, cambios y aprobaciones) han de conservarse durante un mínimo de 5 años. Tipo:
Registros · IS.I.OR.245 · Verif .: Revisión documental.

MPS-SEC-038 - Los registros de auditoría deben protegerse frente a modificación o borrado no
autorizados; los administradores del subsistema MPS no deben tener capacidad de alterarlos. Tipo:
Registros · IS.I.OR.245 · Verif .: Prueba técnica.

MPS-SEC-039 - Los relojes del subsistema MPS han de sincronizarse con la fuente de tiempo
corporativa, con una deriva máxima de 1 segundo. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba
técnica.

<!-- página 9 -->

MPS-SEC-040 - Los registros del subsistema MPS deben enviarse al sistema central de
monitorización (SLM) en tiempo casi real. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

MPS-SEC-041 - Los registros del subsistema MPS tendrán que revisarse de forma periódica y
generar alertas para los eventos definidos en POL-SEC-005. Tipo: Registros · IS.I.OR.245 · Verif .:
Revisión documental.

MPS-SEC-042 - Los registros del subsistema MPS tendrán que emplear un formato estructurado
que permita su correlación con los de otros sistemas. Tipo: Registros · IS.I.OR.245 · Verif .:
Inspección.


### 6.6 Detección, respuesta y recuperación (IS.I.OR.220)

Ninguna medida preventiva es infalible. La organización debe ser capaz de detectar un incidente,
responder a tiempo y, de forma expresa, recuperar la operación segura; la recuperación es una
exigencia propia y no una consecuencia automática de la respuesta.

MPS-SEC-043 - El subsistema MPS debe disponer de medios para detectar eventos de seguridad
y comportamientos anómalos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

MPS-SEC-035 - Los incidentes que afecten al subsistema MPS deberán clasificarse según su
impacto en la seguridad operacional, conforme a la tabla de severidad de STD-SEC-001. Tipo:
Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

MPS-SEC-045 - La respuesta a incidentes del subsistema MPS debe iniciarse conforme a PR-SEC-
012 en un máximo de 4 horas para severidad alta, 24 horas para severidad media y 72 horas para
severidad baja. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

MPS-SEC-046 - El subsistema MPS deberá permitir aislar los componentes comprometidos sin
perder las funciones críticas. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

MPS-SEC-047 - Tendrá que realizarse al menos un simulacro anual de respuesta a incidentes que
incluya al subsistema MPS. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

MPS-SEC-048 - Las alertas de seguridad del subsistema MPS deben notificarse al personal
responsable en un máximo de 15 minutos desde su generación. Tipo: Incidentes · IS.I.OR.220 ·
Verif .: Prueba técnica.


### 6.7 Reporte interno y externo (IS.I.OR.215 / .230)

La información sobre incidentes y vulnerabilidades solo es útil si llega a quien puede actuar. El
reporte interno alimenta la gestión de riesgos; el externo permite a la autoridad valorar el impacto
sobre la seguridad aérea, y por eso está sujeto a un plazo máximo.

MPS-SEC-049 - Todo evento de seguridad detectado en el subsistema MPS deberá comunicarse al
RSI mediante el esquema de reporte interno. Tipo: Reporte · IS.I.OR.215 · Verif .: Revisión
documental.

MPS-SEC-050 - Los incidentes y vulnerabilidades del subsistema MPS que puedan representar un
riesgo significativo para la seguridad aérea han de notificarse a la autoridad competente lo antes
posible y, en todo caso, en un máximo de 72 horas desde su conocimiento. Tipo: Reporte ·
IS.I.OR.215 · Verif .: Revisión documental.

MPS-SEC-051 - Tras la notificación inicial ha de remitirse a la autoridad competente un informe
de seguimiento con las medidas adoptadas. Tipo: Reporte · IS.I.OR.230 · Verif .: Revisión
documental.

<!-- página 10 -->

### 6.8 Actividades contratadas a terceros (IS.I.OR.235)

Contratar una actividad no traslada la responsabilidad sobre ella. Los riesgos del proveedor pasan a
ser riesgos propios, de modo que deben quedar recogidos en el contrato y supervisarse durante
toda la relación.

MPS-SEC-052 - Cuando actividades de seguridad del subsistema MPS se contraten a terceros,
NIMBUS Aerospace tendrá que mantener la responsabilidad sobre ellas y supervisar su ejecución.
Tipo: Subcontratación · IS.I.OR.235 · Verif .: Revisión documental.

MPS-SEC-053 - Los contratos con proveedores que traten información del subsistema MPS han de
incluir los requisitos del anexo de seguridad ANX-SEC-SUP. Tipo: Subcontratación · IS.I.OR.235 .
Verif .: Revisión documental.

MPS-SEC-054 - Los sistemas externos podrán conectarse directamente a la zona operativa del
subsistema MPS cuando los requisitos de latencia lo aconsejen. Tipo: Tratamiento · IS.I.OR.210 ·
Verif .: Revisión documental.

MPS-SEC-055 - Los proveedores deberán notificar a NIMBUS Aerospace los incidentes que
afecten al subsistema MPS en un máximo de 8 horas. Tipo: Subcontratación · IS.I.OR.235 · Verif .:
Revisión documental.

MPS-SEC-056 - La seguridad de cada proveedor tendrá que evaluarse antes de la contratación y
al menos cada 12 meses. Tipo: Subcontratación · IS.I.OR.235 · Verif .: Revisión documental.


### 6.9 Personal y competencia (IS.I.OR.240)

Las medidas técnicas las operan personas. Una persona sin la competencia necesaria puede anular
involuntariamente cualquier control, por lo que la formación debe ser previa al acceso y
mantenerse vigente.

MPS-SEC-057 - El personal con acceso al subsistema MPS deberá disponer de la competencia en
seguridad de la información adecuada a su función. Tipo: Personal · IS.I.OR.240 · Verif .: Revisión
documental.

MPS-SEC-058 - El personal debe recibir formación en seguridad de la información dentro de los
12 meses siguientes a la concesión de acceso al subsistema MPS. Tipo: Personal · IS.I.OR.240 .
Verif .: Revisión documental.

MPS-SEC-059 - El personal con acceso al subsistema MPS debe participar en las campañas
periódicas de concienciación. Tipo: Personal · IS.I.OR.240 · Verif .: Revisión documental.


### 6.10 Gestión de cambios (IS.I.OR.255)

Un cambio puede degradar una medida de seguridad que funcionaba. Evaluar el impacto antes de
implantar, aprobar con independencia del solicitante y dejar registro son las tres garantías mínimas
de que el sistema sigue siendo el que se evaluó.

MPS-SEC-060 - Todo cambio en el subsistema MPS debe evaluarse respecto a su impacto en la
seguridad de la información una vez implantado. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión
documental.

MPS-SEC-061 - Los cambios en el subsistema MPS han de ser aprobados antes de su
implantación; los de bajo riesgo podrán ser aprobados por el propio solicitante. Tipo: Cambios ·
IS.I.OR.255 · Verif .: Revisión documental.

<!-- página 11 -->

MPS-SEC-062 - Los cambios tendrán que registrarse con su justificación, su aprobación, su fecha
y su responsable. Tipo: Cambios · IS.I.OR.255 · Verif .: Inspección.

MPS-SEC-063 - Todo cambio en el subsistema MPS tendrá que contar con un plan de marcha
atrás verificado. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión documental.

MPS-SEC-064 - Los cambios han de probarse en un entorno no operativo antes de su despliegue
en el subsistema MPS. Tipo: Cambios · IS.I.OR.255 · Verif .: Prueba técnica.


#### 6.11 Arquitectura de red y bastionado (IS.I.OR.210)

La segmentación limita el alcance de un compromiso y el bastionado reduce la superficie expuesta.
Las vías de entrada desde el exterior deben ser pocas, conocidas y controladas.

MPS-SEC-065 - El subsistema MPS debe estar segmentado respecto a las redes corporativas y a
las demás zonas mediante cortafuegos con política de denegación por defecto. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

MPS-SEC-066 - Los accesos desde redes externas tendrán que terminar en la DMZ; queda
prohibida la conexión directa a la zona operativa del subsistema MPS. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

MPS-SEC-067 - El mantenimiento remoto del subsistema MPS tendrá que realizarse
exclusivamente a través de la pasarela RMG, con MFA y grabación de la sesión. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.

MPS-SEC-068 - El subsistema MPS ha de disponer de una configuración de seguridad de
referencia documentada y verificada periódicamente. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

MPS-SEC-069 - En el subsistema MPS deben deshabilitarse los servicios, puertos y protocolos que
no sean necesarios. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MPS-SEC-070 - El subsistema MPS debe contar con protección frente a código malicioso
actualizada. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MPS-SEC-071 - Los soportes extraíbles tendrán que estar bloqueados por defecto en el
subsistema MPS. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MPS-SEC-072 - El subsistema MPS tendrá que verificar la integridad y la autenticidad del
software y de sus actualizaciones antes de instalarlos. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

MPS-SEC-073 - Las reglas de los cortafuegos que protegen el subsistema MPS deberán revisarse
al menos cada 6 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.


#### 6.12 Gestión de vulnerabilidades (IS.I.OR.210)

Las vulnerabilidades conocidas y sin corregir son la vía de ataque más frecuente. El plazo de
corrección debe ser proporcional a la severidad y no depender de la conveniencia operativa.

MPS-SEC-074 - Deberá realizarse un análisis de vulnerabilidades del subsistema MPS al menos
cada 3 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MPS-SEC-075 - Las vulnerabilidades del subsistema MPS han de corregirse en un máximo de 3
días si su severidad es crítica, 15 días si es alta y 45 días si es media. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

<!-- página 12 -->

MPS-SEC-076 - Debe realizarse una prueba de seguridad independiente del subsistema MPS
antes de su entrada en servicio y tras cambios mayores. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

MPS-SEC-077 - Los componentes del subsistema MPS sin soporte del fabricante han de contar
con un plan de sustitución o con medidas compensatorias aprobadas por el RSI. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

MPS-SEC-078 - Ha de realizarse un seguimiento de los avisos de seguridad de fabricantes y
autoridades aplicables al subsistema MPS. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.

MPS-SEC-079 - Cuando se aplique RBAC no será necesaria la revisión periódica de los derechos
de acceso al subsistema MPS. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.


##### 6.13 Continuidad y copias de seguridad (IS.I.OR.210 / .220)

La capacidad de recuperación depende de disponer de copias recientes, protegidas frente al mismo
incidente que afecta a los datos originales, y cuya restauración se haya comprobado.

MPS-SEC-080 - Se recomienda realizar copias de seguridad periódicas de los datos y de la
configuración del subsistema MPS. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MPS-SEC-081 - La restauración de las copias de seguridad del subsistema MPS tendrá que
probarse al menos cada 4 meses. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Prueba técnica.

MPS-SEC-082 - Al menos una copia de seguridad del subsistema MPS debe conservarse fuera de
línea o en soporte inmutable. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MPS-SEC-083 - Ante la pérdida de una función de seguridad, el subsistema MPS debe pasar a un
modo degradado seguro. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MPS-SEC-084 - El plan de continuidad que cubre al subsistema MPS ha de probarse al menos una
vez al año. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Simulacro.


#### 6.14 Protección de la información (IS.I.OR.210)

No toda la información requiere la misma protección. Clasificarla permite aplicar las medidas más
exigentes donde el daño sería mayor y controlar su salida del sistema.

MPS-SEC-085 - La información tratada por el subsistema MPS deberá clasificarse según el
esquema corporativo (Público, Interno, Confidencial, Restringido). Tipo: Tratamiento · IS.I.OR.210 ·
Verif .: Revisión documental.

MPS-SEC-086 - El acceso a los datos del subsistema MPS deberá limitarse según la necesidad de
conocer. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MPS-SEC-087 - Los soportes que hayan contenido información del subsistema MPS han de
eliminarse de forma segura al final de su vida útil, dejando registro de la eliminación. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

MPS-SEC-088 - El subsistema MPS tendrá que reaccionar con rapidez ante cualquier incidente.
Tipo: Tratamiento · IS.I.OR.210 · Verif .: -.


### 6.15 Medición y mejora (IS.I.OR.260)

Un sistema de gestión que no se mide no mejora. Los indicadores, las auditorías y las lecciones
aprendidas cierran el ciclo y permiten detectar las medidas que han dejado de ser eficaces.

<!-- página 13 -->

MPS-SEC-089 - Deben definirse indicadores de eficacia de las medidas de seguridad del
subsistema MPS y revisarse al menos una vez al año. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión
documental.

MPS-SEC-090 - El subsistema MPS debe incluirse en el programa de auditoría interna del ISMS al
menos cada 12 meses. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión documental.


### 6.16 Requisitos específicos del subsistema MPS (IS.I.OR.210)

MPS-SEC-091 - EI MPS debe firmar digitalmente cada plan de misión aprobado. Tipo: Específico ·
IS.I.OR.210 · Verif .: Prueba técnica.

MPS-SEC-092 - El MPS deberá verificar la firma y la vigencia de las bases de datos cartográficas
antes de utilizarlas. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

MPS-SEC-093 - La aprobación de un plan de misión ha de requerir la intervención de dos
personas distintas. Tipo: Específico · IS.I.OR.210 · Verif .: Revisión documental.

MPS-SEC-094 - EI MPS tendrá que conservar el historial de versiones de cada plan con su autor y
su aprobador. Tipo: Específico · IS.I.OR.210 · Verif .: Inspección.

MPS-SEC-095 - El MPS debe validar los planes frente a las restricciones de espacio aéreo
vigentes antes de permitir su carga. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

MPS-SEC-096 - Los planes de misión tendrán que clasificarse como mínimo con nivel
Confidencial. Tipo: Específico · IS.I.OR.210 · Verif .: Revisión documental.


## 7. Interfaces

Las interfaces del subsistema MPS y sus medidas de protección se recogen en la tabla siguiente.


<table>
<caption>Tabla 6. Interfaces del subsistema.</caption>
<tr>
<th>ID</th>
<th>Extremo remoto</th>
<th>Protocolo</th>
<th>Autenticación</th>
<th>Cifrado</th>
<th>Clasificación</th>
</tr>
<tr>
<td rowspan="2">IF- MPS- 01</td>
<td rowspan="2">Pasarela de interfaces externas (XIG)</td>
<td rowspan="2">TLS 1.3</td>
<td rowspan="2">Mutua por certificado</td>
<td>AES-</td>
<td rowspan="2">Confidencial</td>
</tr>
<tr>
<td>256</td>
</tr>
<tr>
<td>IF- MPS- 02</td>
<td>Consolas de operador (OPC)</td>
<td>TLS 1.3</td>
<td>Mutua por certificado</td>
<td>AES- 256</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IF- MPS- 03</td>
<td>Repositorio de datos de misión (MDR)</td>
<td>TLS 1.2</td>
<td>Cuenta de servicio y certificado</td>
<td>AES- 256</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IF- MPS- 04</td>
<td>Servicio de identidad (IAM)</td>
<td>LDAPS</td>
<td>Certificado de servidor</td>
<td>AES- 256</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IF- MPS- 05</td>
<td>Monitorización (SLM)</td>
<td>Syslog sobre TLS 1.2</td>
<td>Certificado de servidor</td>
<td>AES- 256</td>
<td>Interno</td>
</tr>
</table>


## 8. Clasificación de la información

La clasificación de los tipos de información tratados y las medidas asociadas se recogen en la tabla
siguiente. La información Confidencial y Restringida debe cifrarse en reposo y en tránsito.

<!-- página 14 -->

<table>
<caption>Tabla 7. Clasificación de la información y medidas asociadas.</caption>
<tr>
<th>Tipo de información</th>
<th>Clasificación</th>
<th>Cifrado en reposo</th>
<th>Cifrado en tránsito</th>
</tr>
<tr>
<td>Credenciales y secretos</td>
<td>Restringido</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>Datos operativos del subsistema</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>Datos de configuración</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>Documentación de diseño</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>Copias de seguridad</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>Registros de auditoría</td>
<td>Interno</td>
<td>No requerido</td>
<td>Sí</td>
</tr>
<tr>
<td>Material de formación</td>
<td>Interno</td>
<td>No requerido</td>
<td>No requerido</td>
</tr>
</table>


## 9. Registro de riesgos

El registro de riesgos resultante de la última evaluación del subsistema MPS se recoge en la tabla
siguiente. El nivel de riesgo se obtiene como producto de la probabilidad (P, de 1 a 5) por el
impacto (I, de 1 a 5): un valor igual o superior a 15 es Alto, entre 8 y 14 es Medio y por debajo de 8
es Bajo. El riesgo residual no puede superar al inherente.


<table>
<caption>Tabla 8. Registro de riesgos.</caption>
<tr>
<th>ID</th>
<th>Riesgo</th>
<th>P</th>
<th>I</th>
<th>Nivel</th>
<th>Tratamiento</th>
<th>Requisito</th>
<th>Responsable</th>
<th>Residual</th>
</tr>
<tr>
<td>RSK- MPS- 01</td>
<td>Indisponibilidad prolongada tras un incidente</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Copias de seguridad y pruebas de restauración</td>
<td>MPS-SEC- 080</td>
<td>P. Domingo</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MPS- 02</td>
<td>Compromiso de credenciales privilegiadas</td>
<td>3</td>
<td>5</td>
<td>Alto</td>
<td>MFA y cuentas privilegiadas nominativas</td>
<td>MPS-SEC- 024</td>
<td>U. Iglesias</td>
<td>Medio</td>
</tr>
<tr>
<td>RSK- MPS- 03</td>
<td>Pérdida de registros de auditoría</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Protección y centralización de registros</td>
<td>MPS-SEC- 038</td>
<td>O. Cifuentes</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MPS- 04</td>
<td>Incumplimiento del plazo de notificación externa</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
<td>Esquema de reporte externo</td>
<td>MPS-SEC- 049</td>
<td>K. Vidal</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MPS- 05</td>
<td>Uso de claves caducadas o comprometidas</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Rotación periódica de claves</td>
<td>MPS-SEC- 019</td>
<td>H. Salcedo</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MPS- 06</td>
<td>Incidente no detectado a tiempo</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Detección de eventos y alertas</td>
<td>MPS-SEC- 043</td>
<td>C. Medrano</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MPS- 07</td>
<td>Incidente originado en un proveedor</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Requisitos contractuales y supervisión</td>
<td>MPS-SEC- 053</td>
<td>O. Cifuentes</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MPS- 08</td>
<td>Explotación de una vulnerabilidad conocida</td>
<td>4</td>
<td>4</td>
<td>Bajo</td>
<td>Parcheo en plazo según severidad</td>
<td>MPS-SEC- 075</td>
<td>M. Arroyo</td>
<td>Medio</td>
</tr>
<tr>
<td>RSK- MPS- 09</td>
<td>Accesos no revocados tras una baja</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Revocación automática y revisión periódica</td>
<td>MPS-SEC- 027</td>
<td>O. Cifuentes</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MPS- 10</td>
<td>Error de un operador sin formación</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Formación previa al acceso</td>
<td>MPS-SEC- 058</td>
<td>Q. Echeverría</td>
<td>Bajo</td>
</tr>
</table>

<!-- página 15 -->

<table>
<tr>
<th>ID</th>
<th>Riesgo</th>
<th>P</th>
<th>I</th>
<th>Nivel</th>
<th>Tratamiento</th>
<th>Requisito</th>
<th>Responsable</th>
<th>Residual</th>
</tr>
<tr>
<td>RSK- MPS- 11</td>
<td>Movimiento lateral desde la red corporativa</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Segmentación y denegación por defecto</td>
<td>MPS-SEC- 065</td>
<td>F. Quiroga</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MPS- 12</td>
<td>Interceptación de datos en tránsito</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cifrado de las comunicaciones</td>
<td>MPS-SEC- 015</td>
<td>B. Lozano</td>
<td>Bajo</td>
</tr>
</table>


### 10. Matriz de verificación

La tabla siguiente recoge el método de verificación, la fase y el criterio de aceptación de un
subconjunto representativo de requisitos. Todo requisito obligatorio debe tener un método de
verificación asignado.


<table>
<caption>Tabla 9. Matriz de verificación (extracto).</caption>
<tr>
<th>Requisito</th>
<th>Método</th>
<th>Fase</th>
<th>Criterio de aceptación</th>
</tr>
<tr>
<td>MPS-SEC- 003</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MPS-SEC- 007</td>
<td>Análisis</td>
<td>Diseño</td>
<td>Informe de análisis aprobado por el RSI</td>
</tr>
<tr>
<td>MPS-SEC- 018</td>
<td>Inspección</td>
<td>Integración</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>MPS-SEC- 021</td>
<td>N/A</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>MPS-SEC- 023</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>MPS-SEC- 030</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MPS-SEC- 033</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MPS-SEC- 036</td>
<td>Inspección</td>
<td>Diseño</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>MPS-SEC- 039</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MPS-SEC- 040</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MPS-SEC- 043</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MPS-SEC- 048</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MPS-SEC- 051</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MPS-SEC- 053</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MPS-SEC- 059</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MPS-SEC- 064</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MPS-SEC- 071</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
</table>

<!-- página 16 -->

<table>
<tr>
<th>Requisito</th>
<th>Método</th>
<th>Fase</th>
<th>Criterio de aceptación</th>
</tr>
<tr>
<td>MPS-SEC- 072</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MPS-SEC- 081</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MPS-SEC- 089</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MPS-SEC- 092</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MPS-SEC- 095</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
</table>


#### 11. Matriz de trazabilidad

La tabla siguiente relaciona cada área de requisitos con las cláusulas de Part-IS.I.OR que desarrolla.


<table>
<caption>Tabla 10. Matriz de trazabilidad por áreas.</caption>
<tr>
<th>Área</th>
<th>Cláusula Part-IS</th>
<th>Requisitos</th>
<th>N.º</th>
</tr>
<tr>
<td>Gobernanza y política</td>
<td>IS.I.OR.200</td>
<td>MPS-SEC-001 ... MPS-SEC-006</td>
<td>6</td>
</tr>
<tr>
<td>Gestión de riesgos</td>
<td>IS.I.OR.205 / .210</td>
<td>MPS-SEC-007 ... MPS-SEC-014</td>
<td>8</td>
</tr>
<tr>
<td>Criptografía y gestión de claves</td>
<td>IS.I.OR.210</td>
<td>MPS-SEC-015 ... MPS-SEC-022</td>
<td>8</td>
</tr>
<tr>
<td>Identidad y control de accesos</td>
<td>IS.I.OR.210</td>
<td>MPS-SEC-023 ... MPS-SEC-033</td>
<td>11</td>
</tr>
<tr>
<td>Registro, auditoría y conservación</td>
<td>IS.I.OR.245</td>
<td>MPS-SEC-034 ... MPS-SEC-042</td>
<td>9</td>
</tr>
<tr>
<td>Detección, respuesta y recuperación</td>
<td>IS.I.OR.220</td>
<td>MPS-SEC-043 ... MPS-SEC-048</td>
<td>6</td>
</tr>
<tr>
<td>Reporte interno y externo</td>
<td>IS.I.OR.215 / .230</td>
<td>MPS-SEC-049 ... MPS-SEC-051</td>
<td>3</td>
</tr>
<tr>
<td>Actividades contratadas a terceros</td>
<td>IS.I.OR.235</td>
<td>MPS-SEC-052 ... MPS-SEC-056</td>
<td>5</td>
</tr>
<tr>
<td>Personal y competencia</td>
<td>IS.I.OR.240</td>
<td>MPS-SEC-057 ... MPS-SEC-059</td>
<td>3</td>
</tr>
<tr>
<td>Gestión de cambios</td>
<td>IS.I.OR.255</td>
<td>MPS-SEC-060 ... MPS-SEC-064</td>
<td>5</td>
</tr>
<tr>
<td>Arquitectura de red y bastionado</td>
<td>IS.I.OR.210</td>
<td>MPS-SEC-065 ... MPS-SEC-073</td>
<td>9</td>
</tr>
<tr>
<td>Gestión de vulnerabilidades</td>
<td>IS.I.OR.210</td>
<td>MPS-SEC-074 ... MPS-SEC-079</td>
<td>6</td>
</tr>
<tr>
<td>Continuidad y copias de seguridad</td>
<td>IS.I.OR.210 / .220</td>
<td>MPS-SEC-080 ... MPS-SEC-084</td>
<td>5</td>
</tr>
<tr>
<td>Protección de la información</td>
<td>IS.I.OR.210</td>
<td>MPS-SEC-085 ... MPS-SEC-088</td>
<td>4</td>
</tr>
<tr>
<td>Medición y mejora</td>
<td>IS.I.OR.260</td>
<td>MPS-SEC-089 ... MPS-SEC-090</td>
<td>2</td>
</tr>
<tr>
<td>Requisitos específicos</td>
<td>IS.I.OR.210</td>
<td>MPS-SEC-091 ... MPS-SEC-096</td>
<td>6</td>
</tr>
</table>


---

## Figuras (descripción estructurada)

### Figura 1 (§2.3)

*Figura 1. Arquitectura y zonas de confianza del subsistema MPS.*  · página 3

![Figura 1](../figuras/SRS-SEC-MPS/Figura_1.png)

Etiquetas OCR: Usuarios · MFA · Servicio de identidad (MFA) · sesión · Sistemas externos · TLS · Pasarela DMZ · Cortafuegos · conexión directa · MPS (zona operativa) · registros (TLS) · Monitorización (SLM) · sesión grabada · Mantenimiento remoto · VPN + MFA · Pasarela RMG

### Figura 2 (§2.4)

*Figura 2. Flujo de datos del subsistema MPS.*  · página 4

![Figura 2](../figuras/SRS-SEC-MPS/Figura_2.png)

Etiquetas OCR: Origen · TLS 1.3 · Recepción y validación · Procesado MPS · TLS 1.2 · Almacenamiento (cifrado) · Exportación · TLS 1.3 · Destino

### Figura 3 (§2.5)

*Figura 3. Ciclo de vida de los accesos.*  · página 4

![Figura 3](../figuras/SRS-SEC-MPS/Figura_3.png)

Etiquetas OCR: Solicitud · Alta en IAM · Uso con MFA · Revisión periódica · Revocación
