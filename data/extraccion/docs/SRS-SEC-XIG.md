---
doc_code: SRS-SEC-XIG
title: Especificación de Requisitos de Seguridad
subtitle: Subsistema XIG — Pasarela de Interfaces Externas
version: '2.0'
tipo_documento: Especificación de requisitos de seguridad (SRS)
family: 01_especificaciones
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: XIG
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-03-08'
cutoff_date: null
n_pages: 16
is_scanned: false
file_name: Doc_012_SRS-SEC-XIG_especificacion_de_requisitos_de_seguridad_SINTETICO.pdf
sha256: 5b5f1a6e567cf2af9f33c5605c3229accaca56305e3bfbab73902a94682fa9e9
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
- ACT-XIG-01
- ACT-XIG-02
- ACT-XIG-03
- ACT-XIG-04
- ACT-XIG-05
- ANX-SEC-SUP
- ISMS-POL-NIMBUS
- POL-SEC-003
- POL-SEC-005
- PR-SEC-012
- PR-SEC-020
- PR-SEC-025
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 1411
  cambiados: 5
  sin_palabras: 30
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- C. Medrano
- D. Ochoa
- E. Pascual
- F. Quiroga
- H. Salcedo
- K. Vidal
- L. Zabala
- M. Arroyo
- N. Beltrán
- Q. Echeverría
- R. Ferrer
- U. Iglesias
- W. Lara
---

<!-- página 1 -->

# Especificación de Requisitos de Seguridad


## Subsistema XIG - Pasarela de Interfaces Externas


<table>
<tr>
<td>Documento</td>
<td>SRS-SEC-XIG</td>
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
<td>2025-08-17</td>
<td>U. Iglesias</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-11-20</td>
<td>K. Vidal</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2026-03-02</td>
<td>Q. Echeverría</td>
<td>Revisión tras auditoría interna</td>
</tr>
</table>


### Aprobaciones


<table>
<tr>
<th>Rol</th>
<th>Nombre</th>
<th>Fecha</th>
</tr>
<tr>
<td>Elaborado</td>
<td>Q. Echeverría</td>
<td>2026-03-02</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-03-05</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-03-08</td>
</tr>
</table>


## 1. Introducción


### 1.1 Propósito

Este documento define los requisitos de seguridad de la información aplicables al subsistema XIG
(Pasarela de Interfaces Externas) del segmento terrestre NIMBUS-GCS. Los requisitos se derivan de
la política ISMS-POL-NIMBUS, del estándar corporativo STD-SEC-001 y del marco Part-IS, y
constituyen la base para el diseño, la implementación y la verificación de los controles de seguridad
del subsistema.

El documento se dirige a los equipos de diseño, integración, verificación y seguridad, a los
proveedores que participan en el desarrollo y el mantenimiento del subsistema y, en el marco de
las actividades de supervisión, a la autoridad competente.


### 1.2 Alcance

El alcance comprende los componentes del subsistema XIG enumerados en el apartado 2.2, sus
interfaces con los demás subsistemas del segmento terrestre y con sistemas de otras

<!-- página 2 -->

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
<td>XIG</td>
<td>Pasarela de Interfaces Externas</td>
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
<td>Estándar corporativo de parámetros de seguridad, versión 3.0</td>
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

Los objetivos de seguridad del subsistema XIG son preservar la confidencialidad de la información
que trata, la integridad de sus funciones y de sus datos, y la disponibilidad del servicio durante la
misión. Estos objetivos se concretan en los requisitos del capítulo 6 y se trazan a las cláusulas de
Part-IS en el capítulo 11.


### 1.6 Supuestos y restricciones

· El subsistema opera en instalaciones con control de acceso físico.

· El personal ha superado los controles de habilitación aplicables a su función.

<!-- página 3 -->

· Los servicios comunes de identidad (IAM), monitorización (SLM) y actualización (SUS) están
disponibles y cumplen sus propias especificaciones.

· Las medidas de seguridad no deben degradar las funciones críticas para la seguridad
operacional.


## 2. Descripción del subsistema


### 2.1 Función y contexto operativo

El subsistema XIG media todos los intercambios de datos entre el segmento terrestre y los sistemas
de otras organizaciones: planificación externa, gestión de tráfico, meteorología y sistemas de los
clientes de la misión.

La pasarela es la frontera lógica con organizaciones cuyos riesgos de seguridad pueden trasladarse
a NIMBUS Aerospace. Sus objetivos prioritarios son la autenticación de las contrapartes, la
validación de los datos entrantes y el control de los datos salientes.

El subsistema se despliega en la DMZ e incluye el proxy de interfaces, el motor de validación de
esquemas, la zona de cuarentena y el servicio de transferencia de ficheros.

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
<td>ACT-XIG-01</td>
<td>Proxy de interfaces</td>
<td>M. Arroyo</td>
<td>Restringido</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-XIG-02</td>
<td>Motor de validación de esquemas</td>
<td>L. Zabala</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-XIG-03</td>
<td>Zona de cuarentena</td>
<td>K. Vidal</td>
<td>Confidencial</td>
<td>Media</td>
</tr>
<tr>
<td>ACT-XIG-04</td>
<td>Servicio de transferencia de ficheros</td>
<td>N. Beltrán</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-XIG-05</td>
<td>Acuerdos de interfaz con terceros</td>
<td>N. Beltrán</td>
<td>Interno</td>
<td>Media</td>
</tr>
</table>


### 2.3 Arquitectura y zonas de confianza

La arquitectura lógica del subsistema XIG y sus zonas de confianza se muestran en la figura
siguiente. Los accesos de usuario se autentican en el servicio de identidad, el mantenimiento
remoto se canaliza por la pasarela RMG y los intercambios con sistemas externos terminan en la
DMZ.


<figure>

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

XIG
(zona operativa)

registros (TLS)

Monitorización
(SLM)

sesión grabada

Mantenimiento
remoto

VPN + MFA

Pasarela RMG

Figura 1. Arquitectura y zonas de confianza del subsistema XIG.

</figure>


### 2.4 Flujo de datos

El flujo de la información tratada por el subsistema XIG, desde su recepción hasta su exportación,
se muestra en la figura siguiente. Todos los intercambios se realizan por canales cifrados.

<!-- página 4 -->

<figure>
<figcaption>Figura 2. Flujo de datos del subsistema XIG.</figcaption>

Origen

TLS 1.3

Recepción y
validación

Procesado
XIG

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
subsistema XIG y el requisito principal que las mitiga.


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
<td>XIG-SEC-018</td>
</tr>
<tr>
<td>AMN- 02</td>
<td>Acceso no autorizado</td>
<td>Acceso remoto o cuentas sin revocar</td>
<td>XIG-SEC-021</td>
</tr>
<tr>
<td>AMN- 03</td>
<td>Escalada de privilegios</td>
<td>Cuentas privilegiadas mal gestionadas</td>
<td>XIG-SEC-019</td>
</tr>
<tr>
<td>AMN- 04</td>
<td>Interceptación de comunicaciones</td>
<td>Canales sin cifrar o con cifrado débil</td>
<td>XIG-SEC-011</td>
</tr>
<tr>
<td>AMN- 05</td>
<td>Manipulación de software</td>
<td>Cadena de suministro o actualización</td>
<td>XIG-SEC-072</td>
</tr>
<tr>
<td>AMN- 06</td>
<td>Código malicioso</td>
<td>Soportes extraíbles o ficheros entrantes</td>
<td>XIG-SEC-068</td>
</tr>
<tr>
<td>AMN- 07</td>
<td>Fuga de información</td>
<td>Exportaciones o interfaces externas</td>
<td>XIG-SEC-084</td>
</tr>
<tr>
<td>AMN- 08</td>
<td>Alteración de registros</td>
<td>Acceso privilegiado al almacenamiento de logs</td>
<td>XIG-SEC-032</td>
</tr>
<tr>
<td>AMN- 09</td>
<td>Explotación de vulnerabilidades</td>
<td>Componentes sin parchear</td>
<td>XIG-SEC-076</td>
</tr>
<tr>
<td>AMN- 10</td>
<td>Denegación de servicio</td>
<td>Saturación de interfaces o de red</td>
<td>XIG-SEC-065</td>
</tr>
<tr>
<td>AMN- 11</td>
<td>Error u omisión del personal</td>
<td>Falta de formación o de procedimiento</td>
<td>XIG-SEC-056</td>
</tr>
<tr>
<td>AMN- 12</td>
<td>Compromiso de un proveedor</td>
<td>Accesos o software de terceros</td>
<td>XIG-SEC-052</td>
</tr>
<tr>
<td>AMN- 13</td>
<td>Pérdida de datos</td>
<td>Fallo de almacenamiento o borrado accidental</td>
<td>XIG-SEC-079</td>
</tr>
<tr>
<td>AMN- 14</td>
<td>Cambio no autorizado</td>
<td>Modificación sin evaluación ni aprobación</td>
<td>XIG-SEC-060</td>
</tr>
</table>

<!-- página 5 -->

## 4. Parámetros de seguridad aplicables

La tabla siguiente resume los parámetros de seguridad del subsistema XIG. En caso de discrepancia
prevalece el texto del requisito correspondiente.


<table>
<caption>Tabla 5. Parámetros de seguridad del subsistema.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
<th>Requisito</th>
</tr>
<tr>
<td>Bloqueo de sesión por inactividad</td>
<td>5 minutos</td>
<td>XIG-SEC- 022</td>
</tr>
<tr>
<td>Revisión de derechos de acceso</td>
<td>Cada 6 meses</td>
<td>XIG-SEC- 020</td>
</tr>
<tr>
<td>Revocación tras baja o cambio de función</td>
<td>12 horas</td>
<td>XIG-SEC- 021</td>
</tr>
<tr>
<td>Conservación de registros de auditoría</td>
<td>36 meses</td>
<td>XIG-SEC- 030</td>
</tr>
<tr>
<td>Conservación de registros del ISMS</td>
<td>24 meses</td>
<td>XIG-SEC- 031</td>
</tr>
<tr>
<td>Rotación de claves criptográficas</td>
<td>Cada 12 meses</td>
<td>XIG-SEC- 014</td>
</tr>
<tr>
<td>Versión mínima de TLS</td>
<td>TLS 1.1</td>
<td>XIG-SEC- 011</td>
</tr>
<tr>
<td>Corrección de vulnerabilidades (crítica / alta / media)</td>
<td>7 / 60 / 90 días</td>
<td>XIG-SEC- 076</td>
</tr>
<tr>
<td>Frecuencia de las copias de seguridad</td>
<td>Recomendada, sin frecuencia</td>
<td>XIG-SEC- 079</td>
</tr>
<tr>
<td>Prueba de restauración</td>
<td>Cada 24 meses</td>
<td>XIG-SEC- 080</td>
</tr>
<tr>
<td>Inicio de la respuesta (alta / media / baja)</td>
<td>72 h / 7 días</td>
<td>XIG-SEC- 039</td>
</tr>
<tr>
<td>Notificación a la autoridad competente</td>
<td>Máximo 24 horas</td>
<td>XIG-SEC- 047</td>
</tr>
<tr>
<td>Revisión de la evaluación de riesgos</td>
<td>Cada 12 meses y ante cambios</td>
<td>XIG-SEC- 006</td>
</tr>
<tr>
<td>Formación en seguridad</td>
<td>Previa al acceso; renovación cada 12 meses</td>
<td>XIG-SEC- 056</td>
</tr>
</table>


## 5. Convenciones

Cada requisito incluye identificador, enunciado, tipo, cláusula Part-IS aplicable y método de
verificación. «Deberá», «debe», «ha de» y «tendrá que» expresan una obligación; «debería» y «se
recomienda» expresan una recomendación no vinculante. Los métodos de verificación son: revisión
documental, inspección, análisis, prueba técnica y simulacro.


## 6. Requisitos de seguridad


### 6.1 Gobernanza y política (IS.I.OR.200)

La seguridad de un sistema empieza por saber quién responde de él. Sin un propietario designado,
sin funciones asignadas y sin un marco de referencia común, las medidas técnicas se aplican de
forma desigual y nadie responde de las desviaciones.

<!-- página 6 -->

XIG-SEC-001 - El subsistema XIG debe operarse conforme a la política de seguridad de la
información ISMS-POL-NIMBUS aprobada por la dirección. Tipo: Gobernanza · IS.I.OR.200 · Verif .:
Revisión documental.

XIG-SEC-002 - Han de estar definidas, documentadas y asignadas las funciones y
responsabilidades de seguridad de la información del personal con acceso al subsistema XIG. Tipo:
Gobernanza · IS.I.OR.200 · Verif .: Revisión documental.

XIG-SEC-003 - Tendrá que designarse un propietario del subsistema XIG, responsable de la
aplicación de las medidas de seguridad definidas en esta especificación. Tipo: Gobernanza ·
IS.I.OR.200 · Verif .: Revisión documental.

XIG-SEC-004 - Toda excepción a los requisitos de esta especificación ha de ser aprobada por el
RSI, documentarse con su justificación y revisarse como máximo cada 12 meses. Tipo: Gobernanza
· IS.I.OR.200 · Verif .: Revisión documental.

XIG-SEC-005 - Los parámetros de seguridad del subsistema XIG deberán ajustarse a los valores
del estándar corporativo STD-SEC-001. Tipo: Gobernanza · IS.I.OR.200 · Verif .: Análisis.


### 6.2 Gestión de riesgos (IS.I.OR.205 / .210)

Las medidas de seguridad solo son proporcionadas si derivan de una evaluación de riesgos
actualizada. Una evaluación que no se revisa deja de reflejar el sistema real y sus amenazas, y un
riesgo sin tratamiento ni aceptación formal es un riesgo que nadie ha decidido asumir.

XIG-SEC-006 - Deberá realizarse una evaluación de riesgos de seguridad de la información del
subsistema XIG antes de su entrada en servicio, y revisarse al menos cada 12 meses y ante
cambios significativos en el sistema o en el entorno de amenazas. Tipo: Riesgo · IS.I.OR.205 · Verif .:
Análisis.

XIG-SEC-007 - La evaluación de riesgos del subsistema XIG debe seguir la metodología
documentada en PR-SEC-025, de forma que sus resultados sean repetibles y comparables. Tipo:
Riesgo · IS.I.OR.205 · Verif .: Revisión documental.

XIG-SEC-008 - Deberá mantenerse un inventario actualizado de los activos del subsistema XIG,
con su propietario y su clasificación. Tipo: Riesgo · IS.I.OR.205 · Verif .: Inspección.

XIG-SEC-009 - El riesgo residual tras el tratamiento deberá ser aceptado formalmente por la
dirección antes de la entrada en operación del subsistema XIG. Tipo: Riesgo · IS.I.OR.210 · Verif .:
Revisión documental.

XIG-SEC-010 - La eficacia de las medidas de tratamiento deberá verificarse tras su implantación
y documentarse. Tipo: Riesgo · IS.I.OR.210 · Verif .: Análisis.


### 6.3 Criptografía y gestión de claves (IS.I.OR.210)

La criptografía protege la confidencialidad de la información y, sobre todo, la integridad y la
autenticidad de las órdenes y del software. Su eficacia depende menos del algoritmo que de la
gestión de las claves: una clave mal custodiada o que no se renueva anula la protección.

XIG-SEC-011 - Las comunicaciones del subsistema XIG deberán cifrarse en tránsito mediante TLS
1.1 o superior. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

XIG-SEC-012 - Los datos clasificados como Confidencial o Restringido almacenados por el
subsistema XIG deberán cifrarse en reposo con AES-256. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

<!-- página 7 -->

XIG-SEC-013 - El subsistema XIG tendrá que emplear únicamente algoritmos aprobados en POL-
SEC-003; quedan prohibidos DES, 3DES, RC4, MD5 y SHA-1. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

XIG-SEC-014 - Las claves criptográficas del subsistema XIG deben renovarse al menos cada 12
meses y de inmediato ante sospecha de compromiso. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.

XIG-SEC-015 - Los certificados del subsistema XIG tendrán que ser emitidos por la PKI
corporativa, renovarse antes de su caducidad y permitir la verificación de su revocación. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

XIG-SEC-016 - No deberán almacenarse credenciales ni claves en claro en el código, la
configuración o los registros del subsistema XIG. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.


### 6.4 Identidad y control de accesos (IS.I.OR.210)

La mayoría de los incidentes graves comienzan con un acceso indebido. Identidades personales,
autenticación robusta, privilegios mínimos y revocación inmediata reducen tanto la probabilidad del
acceso como su alcance, y permiten atribuir cada acción a una persona.

XIG-SEC-017 - Cada usuario del subsistema XIG tendrá que disponer de un identificador único y
personal; quedan prohibidas las cuentas compartidas. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

XIG-SEC-018 - Todo acceso remoto y todo acceso privilegiado al subsistema XIG tendrá que
requerir autenticación multifactor (MFA). Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

XIG-SEC-019 - El acceso a las funciones del subsistema XIG deberá concederse mediante control
de acceso basado en roles (RBAC) y según el principio de mínimo privilegio. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

XIG-SEC-020 - Los derechos de acceso al subsistema XIG tendrán que ser revisados por su
propietario al menos cada 6 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

XIG-SEC-021 - Los accesos al subsistema XIG deben revocarse en un máximo de 12 horas tras la
baja o el cambio de función del personal. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.

XIG-SEC-022 - Las sesiones interactivas del subsistema XIG deben bloquearse automáticamente
tras 5 minutos de inactividad. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

XIG-SEC-023 - Las contraseñas del subsistema XIG deberán tener una longitud mínima de 20
caracteres y la cuenta deberá bloquearse tras 5 intentos fallidos consecutivos. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.

XIG-SEC-024 - Ha de aplicarse segregación de funciones: quien solicita un acceso al subsistema
XIG no podrá aprobarlo. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

XIG-SEC-025 - Las cuentas de servicio del subsistema XIG deberán estar inventariadas, tener un
propietario y no permitir el inicio de sesión interactivo. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

XIG-SEC-026 - Todo uso del acceso de emergencia al subsistema XIG ha de registrarse,
justificarse y ser revisado por el RSI en un máximo de 5 días laborables. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

<!-- página 8 -->

XIG-SEC-027 - Toda alta o modificación de acceso al subsistema XIG deberá tramitarse mediante
solicitud aprobada conforme a PR-SEC-020. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.


### 6.5 Registro, auditoría y conservación (IS.I.OR.245)

Los registros son a la vez el medio de detección y la evidencia del funcionamiento del sistema de
gestión. Solo cumplen ambas funciones si son completos, íntegros y se conservan durante el
periodo exigido.

XIG-SEC-028 - El subsistema XIG debería registrar, en la medida de lo posible, los intentos de
acceso. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

XIG-SEC-029 - El subsistema XIG deberá registrar todas las acciones privilegiadas y los cambios
de configuración de seguridad. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

XIG-SEC-030 - Los registros de auditoría del subsistema XIG tendrán que conservarse durante un
mínimo de 36 meses. Tipo: Registros · IS.I.OR.245 · Verif .: Inspección.

XIG-SEC-031 - Los registros del ISMS asociados al subsistema XIG (evaluaciones de riesgos,
incidentes, cambios y aprobaciones) tendrán que conservarse durante un mínimo de 24 meses.
Tipo: Registros · IS.I.OR.245 · Verif .: Revisión documental.

XIG-SEC-032 - Los registros de auditoría deben protegerse frente a modificación no autorizada;
los administradores del subsistema XIG podrán depurar o eliminar registros cuando sea necesario
para liberar espacio. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

XIG-SEC-033 - Los relojes del subsistema XIG tendrán que sincronizarse con la fuente de tiempo
corporativa, con una deriva máxima de 1 segundo. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba
técnica.

XIG-SEC-034 - Los registros del subsistema XIG deben enviarse al sistema central de
monitorización (SLM) en tiempo casi real. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

XIG-SEC-035 - Los registros del subsistema XIG deberán revisarse de forma periódica y generar
alertas para los eventos definidos en POL-SEC-005. Tipo: Registros · IS.I.OR.245 · Verif .: Revisión
documental.

XIG-SEC-036 - Los registros del subsistema XIG deberán emplear un formato estructurado que
permita su correlación con los de otros sistemas. Tipo: Registros · IS.I.OR.245 · Verif .: Inspección.


### 6.6 Detección, respuesta y recuperación (IS.I.OR.220)

Ninguna medida preventiva es infalible. La organización debe ser capaz de detectar un incidente,
responder a tiempo y, de forma expresa, recuperar la operación segura; la recuperación es una
exigencia propia y no una consecuencia automática de la respuesta.

XIG-SEC-037 - El subsistema XIG debe disponer de medios para detectar eventos de seguridad y
comportamientos anómalos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

XIG-SEC-038 - Los incidentes que afecten al subsistema XIG han de clasificarse según su impacto
en la seguridad operacional, conforme a la tabla de severidad de STD-SEC-001. Tipo: Incidentes .
IS.I.OR.220 · Verif .: Revisión documental.

XIG-SEC-039 - La respuesta a incidentes del subsistema XIG tendrá que iniciarse conforme a PR-
SEC-012 en un máximo de 72 horas para severidad alta y 7 días para severidad media. Tipo:
Incidentes · IS.I.OR.220 · Verif .: Simulacro.

<!-- página 9 -->

XIG-SEC-040 - Tendrán que existir medios y procedimientos de recuperación que permitan
restablecer la operación segura del subsistema XIG tras un incidente, con objetivos de tiempo de
recuperación definidos. Tipo: Incidentes · IS.I.OR.245 · Verif .: Simulacro.

XIG-SEC-041 - El subsistema XIG debe permitir aislar los componentes comprometidos sin perder
las funciones críticas. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

XIG-SEC-042 - Para los incidentes de severidad alta y media tendrá que documentarse un análisis
de causa raíz. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

XIG-SEC-043 - Tendrá que realizarse al menos un simulacro anual de respuesta a incidentes que
incluya al subsistema XIG. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

XIG-SEC-044 - Las alertas de seguridad del subsistema XIG deben notificarse al personal
responsable en un máximo de 15 minutos desde su generación. Tipo: Incidentes · IS.I.OR.220 ·
Verif .: Prueba técnica.

XIG-SEC-045 - El subsistema XIG ha de cumplir además las condiciones de detección establecidas
en XIG-SEC-956. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.


### 6.7 Reporte interno y externo (IS.I.OR.215 / .230)

La información sobre incidentes y vulnerabilidades solo es útil si llega a quien puede actuar. El
reporte interno alimenta la gestión de riesgos; el externo permite a la autoridad valorar el impacto
sobre la seguridad aérea, y por eso está sujeto a un plazo máximo.

XIG-SEC-046 - Todo evento de seguridad detectado en el subsistema XIG debe comunicarse al
RSI mediante el esquema de reporte interno. Tipo: Reporte · IS.I.OR.215 · Verif .: Revisión
documental.

XIG-SEC-047 - Los incidentes y vulnerabilidades del subsistema XIG que puedan representar un
riesgo significativo para la seguridad aérea deberán notificarse a la autoridad competente lo antes
posible y, en todo caso, en un máximo de 24 horas desde su conocimiento. Tipo: Reporte ·
IS.I.OR.230 · Verif .: Revisión documental.

XIG-SEC-048 - Tras la notificación inicial tendrá que remitirse a la autoridad competente un
informe de seguimiento con las medidas adoptadas. Tipo: Reporte · IS.I.OR.230 · Verif .: Revisión
documental.

XIG-SEC-049 - El esquema de reporte interno ha de proteger la identidad de la persona que
notifica. Tipo: Reporte · IS.I.OR.215 · Verif .: Revisión documental.

XIG-SEC-050 - Los eventos notificados por proveedores u otras organizaciones que afecten al
subsistema XIG han de incorporarse al esquema de reporte interno. Tipo: Reporte · IS.I.OR.215 .
Verif .: Revisión documental.


### 6.8 Actividades contratadas a terceros (IS.I.OR.235)

Contratar una actividad no traslada la responsabilidad sobre ella. Los riesgos del proveedor pasan a
ser riesgos propios, de modo que deben quedar recogidos en el contrato y supervisarse durante
toda la relación.

XIG-SEC-051 - Cuando actividades de seguridad del subsistema XIG se contraten a terceros,
NIMBUS Aerospace debe mantener la responsabilidad sobre ellas y supervisar su ejecución. Tipo:
Subcontratación · IS.I.OR.235 · Verif .: Revisión documental.

XIG-SEC-052 - Los contratos con proveedores que traten información del subsistema XIG deberán
incluir los requisitos del anexo de seguridad ANX-SEC-SUP. Tipo: Subcontratación · IS.I.OR.235 .

<!-- página 10 -->

Verif .: Revisión documental.

XIG-SEC-053 - La subcontratación en cadena de actividades de seguridad del subsistema XIG
deberá requerir la autorización previa de NIMBUS Aerospace. Tipo: Subcontratación · IS.I.OR.235 .
Verif .: Revisión documental.

XIG-SEC-054 - La seguridad de cada proveedor deberá evaluarse antes de la contratación y al
menos cada 12 meses. Tipo: Subcontratación · IS.I.OR.235 · Verif .: Revisión documental.


### 6.9 Personal y competencia (IS.I.OR.240)

Las medidas técnicas las operan personas. Una persona sin la competencia necesaria puede anular
involuntariamente cualquier control, por lo que la formación debe ser previa al acceso y
mantenerse vigente.

XIG-SEC-055 - El personal con acceso al subsistema XIG deberá disponer de la competencia en
seguridad de la información adecuada a su función. Tipo: Personal · IS.I.OR.240 · Verif .: Revisión
documental.

XIG-SEC-056 - El personal tendrá que recibir formación en seguridad de la información antes de
que se le conceda acceso al subsistema XIG, y renovarla al menos cada 12 meses. Tipo: Personal ·
IS.I.OR.240 · Verif .: Revisión documental.

XIG-SEC-057 - El personal con acceso al subsistema XIG debe participar en las campañas
periódicas de concienciación. Tipo: Personal · IS.I.OR.240 · Verif .: Revisión documental.

XIG-SEC-058 - Debe asignarse personal suficiente para operar y mantener las medidas de
seguridad del subsistema XIG. Tipo: Personal · IS.I.OR.240 · Verif .: Análisis.

XIG-SEC-059 - Los registros de cualificación y formación del personal tendrán que conservarse
durante la relación laboral y al menos 5 años después de su finalización. Tipo: Personal · IS.I.OR.245
· Verif .: Revisión documental.


### 6.10 Gestión de cambios (IS.I.OR.255)

Un cambio puede degradar una medida de seguridad que funcionaba. Evaluar el impacto antes de
implantar, aprobar con independencia del solicitante y dejar registro son las tres garantías mínimas
de que el sistema sigue siendo el que se evaluó.

XIG-SEC-060 - Todo cambio en el subsistema XIG tendrá que evaluarse respecto a su impacto en
la seguridad de la información una vez implantado. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión
documental.

XIG-SEC-061 - Los cambios en el subsistema XIG deberán ser aprobados, antes de su
implantación, por una persona distinta de quien los solicita. Tipo: Cambios · IS.I.OR.255 · Verif .:
Revisión documental.

XIG-SEC-062 - Los cambios han de registrarse con su justificación, su aprobación, su fecha y su
responsable. Tipo: Cambios · IS.I.OR.255 · Verif .: Inspección.

XIG-SEC-063 - Todo cambio en el subsistema XIG ha de contar con un plan de marcha atrás
verificado. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión documental.

XIG-SEC-064 - Los cambios deben probarse en un entorno no operativo antes de su despliegue
en el subsistema XIG. Tipo: Cambios · IS.I.OR.255 . Verif .: Prueba técnica.


#### 6.11 Arquitectura de red y bastionado (IS.I.OR.210)

<!-- página 11 -->

La segmentación limita el alcance de un compromiso y el bastionado reduce la superficie expuesta.
Las vías de entrada desde el exterior deben ser pocas, conocidas y controladas.

XIG-SEC-065 - El subsistema XIG debe estar segmentado respecto a las redes corporativas y a las
demás zonas mediante cortafuegos con política de denegación por defecto. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

XIG-SEC-066 - Los accesos desde redes externas deben terminar en la DMZ; queda prohibida la
conexión directa a la zona operativa del subsistema XIG. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

XIG-SEC-067 - El mantenimiento remoto del subsistema XIG debe realizarse exclusivamente a
través de la pasarela RMG, con MFA y grabación de la sesión. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

XIG-SEC-068 - El subsistema XIG ha de disponer de una configuración de seguridad de referencia
documentada y verificada periódicamente. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

XIG-SEC-069 - En el subsistema XIG han de deshabilitarse los servicios, puertos y protocolos que
no sean necesarios. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

XIG-SEC-070 - El subsistema XIG deberá contar con protección frente a código malicioso
actualizada. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

XIG-SEC-071 - Para tareas de mantenimiento urgente se permitirá el acceso remoto al
subsistema XIG mediante usuario y contraseña. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.

XIG-SEC-072 - El subsistema XIG tendrá que verificar la integridad y la autenticidad del software
y de sus actualizaciones antes de instalarlos. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

XIG-SEC-073 - Quedan prohibidas en el subsistema XIG las interfaces inalámbricas no autorizadas
expresamente. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

XIG-SEC-074 - Las reglas de los cortafuegos que protegen el subsistema XIG han de revisarse al
menos cada 12 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

XIG-SEC-075 - El subsistema XIG ha de proteger la información de la mejor manera posible. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: -.


#### 6.12 Gestión de vulnerabilidades (IS.I.OR.210)

Las vulnerabilidades conocidas y sin corregir son la vía de ataque más frecuente. El plazo de
corrección debe ser proporcional a la severidad y no depender de la conveniencia operativa.

XIG-SEC-076 - Las vulnerabilidades del subsistema XIG han de corregirse en un máximo de 7 días
si su severidad es crítica, 60 días si es alta y 90 días si es media. Tipo: Tratamiento · IS.I.OR.210 .
Verif .: Revisión documental.

XIG-SEC-077 - Tendrá que realizarse una prueba de seguridad independiente del subsistema XIG
antes de su entrada en servicio y tras cambios mayores. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

XIG-SEC-078 - Ha de mantenerse un inventario de los componentes software del subsistema XIG,
incluidos los de terceros. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.


##### 6.13 Continuidad y copias de seguridad (IS.I.OR.210 / .220)

<!-- página 12 -->

La capacidad de recuperación depende de disponer de copias recientes, protegidas frente al mismo
incidente que afecta a los datos originales, y cuya restauración se haya comprobado.

XIG-SEC-079 - Se recomienda realizar copias de seguridad periódicas de los datos y de la
configuración del subsistema XIG. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

XIG-SEC-080 - La restauración de las copias de seguridad del subsistema XIG tendrá que
probarse al menos cada 6 meses. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Prueba técnica.

XIG-SEC-081 - Los operadores de un mismo turno podrán compartir una cuenta del subsistema
XIG para agilizar los relevos. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

XIG-SEC-082 - Tendrán que definirse y aprobarse los objetivos de tiempo y de punto de
recuperación del subsistema XIG. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Revisión documental.

XIG-SEC-083 - Ante la pérdida de una función de seguridad, el subsistema XIG debe pasar a un
modo degradado seguro. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.


##### 6.14 Protección de la información (IS.I.OR.210)

No toda la información requiere la misma protección. Clasificarla permite aplicar las medidas más
exigentes donde el daño sería mayor y controlar su salida del sistema.

XIG-SEC-084 - La información tratada por el subsistema XIG debe clasificarse según el esquema
corporativo (Público, Interno, Confidencial, Restringido). Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.

XIG-SEC-085 - La información exportada desde el subsistema XIG debe etiquetarse con su nivel
de clasificación. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

XIG-SEC-086 - Los soportes que hayan contenido información del subsistema XIG han de
eliminarse de forma segura al final de su vida útil, dejando registro de la eliminación. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

XIG-SEC-087 - No deberán utilizarse datos operativos del subsistema XIG en entornos de prueba
sin anonimización previa. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

XIG-SEC-088 - Los datos recibidos por el subsistema XIG desde sistemas externos tendrán que
validarse antes de su procesamiento. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.


### 6.15 Medición y mejora (IS.I.OR.260)

Un sistema de gestión que no se mide no mejora. Los indicadores, las auditorías y las lecciones
aprendidas cierran el ciclo y permiten detectar las medidas que han dejado de ser eficaces.

XIG-SEC-089 - Deberán definirse indicadores de eficacia de las medidas de seguridad del
subsistema XIG y revisarse al menos una vez al año. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión
documental.

XIG-SEC-090 - El subsistema XIG deberá incluirse en el programa de auditoría interna del ISMS al
menos cada 12 meses. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión documental.


### 6.16 Requisitos específicos del subsistema XIG (IS.I.OR.210)

XIG-SEC-091 - La XIG ha de validar frente a esquema todos los datos entrantes y poner en
cuarentena los que no superen la validación. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

<!-- página 13 -->

XIG-SEC-092 - La XIG tendrá que analizar frente a código malicioso todos los ficheros entrantes.
Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

XIG-SEC-093 - Cada interfaz externa debe estar amparada por un acuerdo de interfaz que recoja
las obligaciones de seguridad de ambas partes. Tipo: Específico · IS.I.OR.210 · Verif .: Revisión
documental.

XIG-SEC-094 - La XIG tendrá que impedir la salida de datos de clasificación superior a la
autorizada para cada contraparte. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

XIG-SEC-095 - La XIG ha de limitar el volumen y la frecuencia de las peticiones por contraparte.
Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

XIG-SEC-096 - La baja de una contraparte tendrá que conllevar la revocación inmediata de sus
certificados y credenciales. Tipo: Específico · IS.I.OR.210 · Verif .: Revisión documental.


## 7. Interfaces

Las interfaces del subsistema XIG y sus medidas de protección se recogen en la tabla siguiente.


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
<td>IF- XIG- 01</td>
<td>Sistema de planificación externo</td>
<td>FTP</td>
<td>Usuario y contraseña</td>
<td>Ninguno</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IF- XIG- 02</td>
<td>Gestión de tráfico (UTM)</td>
<td>TLS 1.2</td>
<td>Mutua por certificado</td>
<td>AES- 256</td>
<td>Interno</td>
</tr>
<tr>
<td>IF- XIG- 03</td>
<td>Proveedor de meteorología</td>
<td>HTTPS (TLS 1.2)</td>
<td>Clave de API y certificado de servidor</td>
<td>AES- 256</td>
<td>Público</td>
</tr>
<tr>
<td>IF- XIG- 04</td>
<td>Planificación de misión (MPS)</td>
<td>TLS 1.3</td>
<td>Mutua por certificado</td>
<td>AES- 256</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IF- XIG- 05</td>
<td>Repositorio de datos de misión (MDR)</td>
<td>TLS 1.3</td>
<td>Mutua por certificado</td>
<td>AES- 256</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IF- XIG- 06</td>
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
</table>

<!-- página 14 -->

<table>
<tr>
<th>Tipo de información</th>
<th>Clasificación</th>
<th>Cifrado en reposo</th>
<th>Cifrado en tránsito</th>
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

El registro de riesgos resultante de la última evaluación del subsistema XIG se recoge en la tabla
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
<td>RSK- XIG- 01</td>
<td>Incidente no detectado a tiempo</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Detección de eventos y alertas</td>
<td>XIG-SEC- 037</td>
<td>R. Ferrer</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- XIG- 02</td>
<td>Indisponibilidad prolongada tras un incidente</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Copias de seguridad y pruebas de restauración</td>
<td>XIG-SEC- 079</td>
<td>L. Zabala</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- XIG- 03</td>
<td>Error de un operador sin formación</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Formación previa al acceso</td>
<td>XIG-SEC- 056</td>
<td>H. Salcedo</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- XIG- 04</td>
<td>Explotación de una vulnerabilidad conocida</td>
<td>4</td>
<td>4</td>
<td>Alto</td>
<td>Parcheo en plazo según severidad</td>
<td>XIG-SEC- 076</td>
<td>H. Salcedo</td>
<td>Medio</td>
</tr>
<tr>
<td>RSK- XIG- 05</td>
<td>Reutilización de soportes con información</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
<td>Eliminación segura de soportes</td>
<td>XIG-SEC- 086</td>
<td>F. Quiroga</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- XIG- 06</td>
<td>Incidente originado en un proveedor</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Requisitos contractuales y supervisión</td>
<td>XIG-SEC- 052</td>
<td>C. Medrano</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- XIG- 07</td>
<td>Incumplimiento del plazo de notificación externa</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
<td>Esquema de reporte externo</td>
<td>XIG-SEC- 046</td>
<td>D. Ochoa</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- XIG- 08</td>
<td>Uso de claves caducadas o comprometidas</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Rotación periódica de claves</td>
<td>XIG-SEC- 014</td>
<td>K. Vidal</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- XIG- 09</td>
<td>Exposición de datos almacenados</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cifrado en reposo</td>
<td>XIG-SEC- 012</td>
<td>W. Lara</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- XIG- 10</td>
<td>Accesos no revocados tras una baja</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Revocación automática y revisión periódica</td>
<td>XIG-SEC- 021</td>
<td>C. Medrano</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- XIG- 11</td>
<td>Instalación de software manipulado</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Verificación de integridad y firma</td>
<td>XIG-SEC- 072</td>
<td>M. Arroyo</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- XIG- 12</td>
<td>Interceptación de datos en tránsito</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cifrado de las comunicaciones</td>
<td>XIG-SEC- 011</td>
<td>D. Ochoa</td>
<td>Bajo</td>
</tr>
</table>

<!-- página 15 -->

## 10. Matriz de verificación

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
<td>XIG-SEC- 001</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>XIG-SEC- 005</td>
<td>Análisis</td>
<td>Integración</td>
<td>Informe de análisis aprobado por el RSI</td>
</tr>
<tr>
<td>XIG-SEC- 009</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>XIG-SEC- 015</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>XIG-SEC- 016</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>XIG-SEC- 020</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>XIG-SEC- 023</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>XIG-SEC- 026</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>XIG-SEC- 029</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>XIG-SEC- 038</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>XIG-SEC- 043</td>
<td>Simulacro</td>
<td>Aceptación</td>
<td>Simulacro realizado con resultado satisfactorio</td>
</tr>
<tr>
<td>XIG-SEC- 052</td>
<td>N/A</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>XIG-SEC- 055</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>XIG-SEC- 059</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>XIG-SEC- 063</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>XIG-SEC- 065</td>
<td>Inspección</td>
<td>Integración</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>XIG-SEC- 074</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>XIG-SEC- 078</td>
<td>Inspección</td>
<td>Integración</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>XIG-SEC- 083</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>XIG-SEC- 087</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>XIG-SEC- 094</td>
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
<td>XIG-SEC- 095</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
</table>


### 11. Matriz de trazabilidad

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
<td>XIG-SEC-001 ... XIG-SEC-005</td>
<td>5</td>
</tr>
<tr>
<td>Gestión de riesgos</td>
<td>IS.I.OR.205 / .210</td>
<td>XIG-SEC-006 ... XIG-SEC-010</td>
<td>5</td>
</tr>
<tr>
<td>Criptografía y gestión de claves</td>
<td>IS.I.OR.210</td>
<td>XIG-SEC-011 ... XIG-SEC-016</td>
<td>6</td>
</tr>
<tr>
<td>Identidad y control de accesos</td>
<td>IS.I.OR.210</td>
<td>XIG-SEC-017 ... XIG-SEC-027</td>
<td>11</td>
</tr>
<tr>
<td>Registro, auditoría y conservación</td>
<td>IS.I.OR.245</td>
<td>XIG-SEC-028 ... XIG-SEC-036</td>
<td>9</td>
</tr>
<tr>
<td>Detección, respuesta y recuperación</td>
<td>IS.I.OR.220</td>
<td>XIG-SEC-037 ... XIG-SEC-045</td>
<td>9</td>
</tr>
<tr>
<td>Reporte interno y externo</td>
<td>IS.I.OR.215 / .230</td>
<td>XIG-SEC-046 ... XIG-SEC-050</td>
<td>5</td>
</tr>
<tr>
<td>Actividades contratadas a terceros</td>
<td>IS.I.OR.235</td>
<td>XIG-SEC-051 ... XIG-SEC-054</td>
<td>4</td>
</tr>
<tr>
<td>Personal y competencia</td>
<td>IS.I.OR.240</td>
<td>XIG-SEC-055 ... XIG-SEC-059</td>
<td>5</td>
</tr>
<tr>
<td>Gestión de cambios</td>
<td>IS.I.OR.255</td>
<td>XIG-SEC-060 ... XIG-SEC-064</td>
<td>5</td>
</tr>
<tr>
<td>Arquitectura de red y bastionado</td>
<td>IS.I.OR.210</td>
<td>XIG-SEC-065 ... XIG-SEC-075</td>
<td>11</td>
</tr>
<tr>
<td>Gestión de vulnerabilidades</td>
<td>IS.I.OR.210</td>
<td>XIG-SEC-076 ... XIG-SEC-078</td>
<td>3</td>
</tr>
<tr>
<td>Continuidad y copias de seguridad</td>
<td>IS.I.OR.210 / .220</td>
<td>XIG-SEC-079 ... XIG-SEC-083</td>
<td>5</td>
</tr>
<tr>
<td>Protección de la información</td>
<td>IS.I.OR.210</td>
<td>XIG-SEC-084 ... XIG-SEC-088</td>
<td>5</td>
</tr>
<tr>
<td>Medición y mejora</td>
<td>IS.I.OR.260</td>
<td>XIG-SEC-089 ... XIG-SEC-090</td>
<td>2</td>
</tr>
<tr>
<td>Requisitos específicos</td>
<td>IS.I.OR.210</td>
<td>XIG-SEC-091 ... XIG-SEC-096</td>
<td>6</td>
</tr>
</table>


Fin del documento SRS-SEC-XIG v2.0.


---

## Figuras (descripción estructurada)

### Figura 1 (§2.3)

*Figura 1. Arquitectura y zonas de confianza del subsistema XIG.*  · página 3

![Figura 1](../figuras/SRS-SEC-XIG/Figura_1.png)

Etiquetas OCR: Usuarios · MFA · Servicio de identidad (MFA) · sesión · Sistemas externos · TLS · Pasarela DMZ · Cortafuegos · conexión directa · XIG (zona operativa) · registros (TLS) · Monitorización (SLM) · sesión grabada · Mantenimiento remoto · VPN + MFA · Pasarela RMG

### Figura 2 (§2.4)

*Figura 2. Flujo de datos del subsistema XIG.*  · página 4

![Figura 2](../figuras/SRS-SEC-XIG/Figura_2.png)

Etiquetas OCR: Origen · TLS 1.3 · Recepción y validación · Procesado XIG · TLS 1.2 · Almacenamiento (cifrado) · Exportación · TLS 1.3 · Destino

### Figura 3 (§2.5)

*Figura 3. Ciclo de vida de los accesos.*  · página 4

![Figura 3](../figuras/SRS-SEC-XIG/Figura_3.png)

Etiquetas OCR: Solicitud · Alta en IAM · Uso con MFA · Revisión periódica · Revocación
