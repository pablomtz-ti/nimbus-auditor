---
doc_code: SRS-SEC-IAM
title: Especificación de Requisitos de Seguridad Subsistema IAM — Servicio de Identidad
  y Accesos
subtitle: ''
version: '3.0'
tipo_documento: Especificación de requisitos de seguridad (SRS)
family: 01_especificaciones
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: IAM
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-04-26'
cutoff_date: null
n_pages: 16
is_scanned: false
file_name: Doc_013_SRS-SEC-IAM_especificacion_de_requisitos_de_seguridad_SINTETICO.pdf
sha256: f4c584487df93222692acd2523763f589b041e9dc909ad055dfc53a31471b5fa
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 93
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
- ACT-IAM-01
- ACT-IAM-02
- ACT-IAM-03
- ACT-IAM-04
- ACT-IAM-05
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
  reemplazados: 1431
  cambiados: 16
  sin_palabras: 31
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- A. Ibarra
- B. Lozano
- E. Pascual
- F. Quiroga
- J. Uriarte
- K. Vidal
- L. Zabala
- M. Arroyo
- O. Cifuentes
- Q. Echeverría
- R. Ferrer
- U. Iglesias
- X. Montiel
- Y. Navarro
---

<!-- página 1 -->

# Especificación de Requisitos de Seguridad Subsistema IAM - Servicio de Identidad y Accesos


<table>
<tr>
<td>Documento</td>
<td>SRS-SEC-IAM</td>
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


# Historial de revisiones


<table>
<tr>
<th>Versión</th>
<th>Fecha</th>
<th>Autor</th>
<th>Cambios</th>
</tr>
<tr>
<td>0.9</td>
<td>2025-06-29</td>
<td>Q. Echeverría</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-10-05</td>
<td>K. Vidal</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2026-01-12</td>
<td>F. Quiroga</td>
<td>Revisión tras auditoría interna</td>
</tr>
<tr>
<td>3.0</td>
<td>2026-04-20</td>
<td>L. Zabala</td>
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
<td>L. Zabala</td>
<td>2026-04-20</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-04-23</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-04-26</td>
</tr>
</table>


# 1. Introducción


## 1.1 Propósito

Este documento define los requisitos de seguridad de la información aplicables al subsistema IAM
(Servicio de Identidad y Accesos) del segmento terrestre NIMBUS-GCS. Los requisitos se derivan de
la política ISMS-POL-NIMBUS, del estándar corporativo STD-SEC-001 y del marco Part-IS, y
constituyen la base para el diseño, la implementación y la verificación de los controles de seguridad
del subsistema.

El documento se dirige a los equipos de diseño, integración, verificación y seguridad, a los
proveedores que participan en el desarrollo y el mantenimiento del subsistema y, en el marco de
las actividades de supervisión, a la autoridad competente.


## 1.2 Alcance

<!-- página 2 -->

El alcance comprende los componentes del subsistema IAM enumerados en el apartado 2.2, sus
interfaces con los demás subsistemas del segmento terrestre y con sistemas de otras
organizaciones, y los accesos del personal de operación, administración y mantenimiento. Quedan
fuera del alcance el segmento aéreo, cubierto por una especificación independiente, y las redes
corporativas de propósito general, salvo en sus puntos de interconexión.


## 1.3 Definiciones y acrónimos


<table>
<caption>Tabla 1. Definiciones y acrónimos.</caption>
<tr>
<th>Término</th>
<th>Definición</th>
</tr>
<tr>
<td>IAM</td>
<td>Servicio de Identidad y Accesos</td>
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


## 1.4 Documentos de referencia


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


## 1.5 Objetivos de seguridad

Los objetivos de seguridad del subsistema IAM son preservar la confidencialidad de la información
que trata, la integridad de sus funciones y de sus datos, y la disponibilidad del servicio durante la
misión. Estos objetivos se concretan en los requisitos del capítulo 6 y se trazan a las cláusulas de
Part-IS en el capítulo 11.


## 1.6 Supuestos y restricciones

· El subsistema opera en instalaciones con control de acceso físico.

<!-- página 3 -->

· El personal ha superado los controles de habilitación aplicables a su función.

· Los servicios comunes de identidad (IAM), monitorización (SLM) y actualización (SUS) están
disponibles y cumplen sus propias especificaciones.

· Las medidas de seguridad no deben degradar las funciones críticas para la seguridad
operacional.


# 2. Descripción del subsistema


## 2.1 Función y contexto operativo

El subsistema IAM proporciona la identidad digital, la autenticación y la autorización al resto de
subsistemas del segmento terrestre. Gestiona el ciclo de vida de las cuentas, los roles, los factores
de autenticación y las cuentas de servicio.

Un compromiso del IAM equivale al compromiso de todos los sistemas que confían en él. Sus
objetivos de seguridad prioritarios son la integridad del directorio, la robustez de la autenticación y
la trazabilidad de los cambios de privilegios.

El subsistema incluye el directorio, el proveedor de identidad, el servicio de MFA y el flujo de
aprovisionamiento de accesos.

El presente capítulo es descriptivo y no establece requisitos verificables.


## 2.2 Activos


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
<td>ACT-IAM-01</td>
<td>Directorio de identidades</td>
<td>F. Quiroga</td>
<td>Restringido</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-IAM-02</td>
<td>Proveedor de identidad</td>
<td>Y. Navarro</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-IAM-03</td>
<td>Servicio de MFA</td>
<td>Y. Navarro</td>
<td>Confidencial</td>
<td>Media</td>
</tr>
<tr>
<td>ACT-IAM-04</td>
<td>Definición de roles</td>
<td>J. Uriarte</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-IAM-05</td>
<td>Cuentas de servicio</td>
<td>B. Lozano</td>
<td>Interno</td>
<td>Media</td>
</tr>
</table>


## 2.3 Arquitectura y zonas de confianza

La arquitectura lógica del subsistema IAM y sus zonas de confianza se muestran en la figura
siguiente. Los accesos de usuario se autentican en el servicio de identidad, el mantenimiento
remoto se canaliza por la pasarela RMG y los intercambios con sistemas externos terminan en la
DMZ.


<figure>

Usuarios

MFA

Servicio de identidad
(MFA)

sesión

TLS

Pasarela DMZ

Cortafuegos

Sistemas
externos

conexión directa

IAM
(zona operativa)

registros (TLS)

Monitorización
(SLM)

sesión grabada

Mantenimiento
remoto

VPN + MFA

Pasarela RMG

Figura 1. Arquitectura y zonas de confianza del subsistema IAM.

</figure>


## 2.4 Flujo de datos

El flujo de la información tratada por el subsistema IAM, desde su recepción hasta su exportación,
se muestra en la figura siguiente. Todos los intercambios se realizan por canales cifrados.

<!-- página 4 -->

<figure>
<figcaption>Figura 2. Flujo de datos del subsistema IAM.</figcaption>

Origen

TLS 1.3

Recepción y
validación

Procesado
IAM

TLS 1.2

Almacenamiento
(cifrado)

Exportación

FTP (sin cifrar)

Destino

</figure>


## 2.5 Ciclo de vida de los accesos

El ciclo de vida de los accesos, desde la solicitud aprobada por el propietario hasta la revocación, se
muestra en la figura siguiente.


<figure>
<figcaption>Figura 3. Ciclo de vida de los accesos.</figcaption>

Solicitud

Aprobación del
propietario

Alta en IAM

Uso con MFA

Revisión
periódica

Revocación

</figure>


# 3. Modelo de amenazas

El modelo de amenazas identifica las amenazas consideradas en la evaluación de riesgos del
subsistema IAM y el requisito principal que las mitiga.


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
<td>IAM-SEC-022</td>
</tr>
<tr>
<td>AMN- 02</td>
<td>Acceso no autorizado</td>
<td>Acceso remoto o cuentas sin revocar</td>
<td>IAM-SEC-025</td>
</tr>
<tr>
<td>AMN- 03</td>
<td>Escalada de privilegios</td>
<td>Cuentas privilegiadas mal gestionadas</td>
<td>IAM-SEC-023</td>
</tr>
<tr>
<td>AMN- 04</td>
<td>Interceptación de comunicaciones</td>
<td>Canales sin cifrar o con cifrado débil</td>
<td>IAM-SEC-014</td>
</tr>
<tr>
<td>AMN- 05</td>
<td>Manipulación de software</td>
<td>Cadena de suministro o actualización</td>
<td>IAM-SEC-065</td>
</tr>
<tr>
<td>AMN- 06</td>
<td>Código malicioso</td>
<td>Soportes extraíbles o ficheros entrantes</td>
<td>IAM-SEC-062</td>
</tr>
<tr>
<td>AMN- 07</td>
<td>Fuga de información</td>
<td>Exportaciones o interfaces externas</td>
<td>IAM-SEC-077</td>
</tr>
<tr>
<td>AMN- 08</td>
<td>Alteración de registros</td>
<td>Acceso privilegiado al almacenamiento de logs</td>
<td>IAM-SEC-034</td>
</tr>
<tr>
<td>AMN- 09</td>
<td>Explotación de vulnerabilidades</td>
<td>Componentes sin parchear</td>
<td>IAM-SEC-068</td>
</tr>
<tr>
<td>AMN- 10</td>
<td>Denegación de servicio</td>
<td>Saturación de interfaces o de red</td>
<td>IAM-SEC-059</td>
</tr>
<tr>
<td>AMN- 11</td>
<td>Compromiso de un proveedor</td>
<td>Accesos o software de terceros</td>
<td>IAM-SEC-049</td>
</tr>
<tr>
<td>AMN- 12</td>
<td>Pérdida de datos</td>
<td>Fallo de almacenamiento o borrado accidental</td>
<td>IAM-SEC-074</td>
</tr>
<tr>
<td>AMN- 13</td>
<td>Cambio no autorizado</td>
<td>Modificación sin evaluación ni aprobación</td>
<td>IAM-SEC-054</td>
</tr>
</table>


# 4. Parámetros de seguridad aplicables

<!-- página 5 -->

La tabla siguiente resume los parámetros de seguridad del subsistema IAM. En caso de discrepancia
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
<td>IAM-SEC-026</td>
</tr>
<tr>
<td>Revisión de derechos de acceso</td>
<td>Cada 12 meses</td>
<td>IAM-SEC-024</td>
</tr>
<tr>
<td>Revocación tras baja o cambio de función</td>
<td>48 horas</td>
<td>IAM-SEC-025</td>
</tr>
<tr>
<td>Conservación de registros de auditoría</td>
<td>6 meses</td>
<td>IAM-SEC-032</td>
</tr>
<tr>
<td>Conservación de registros del ISMS</td>
<td>5 años</td>
<td>IAM-SEC-033</td>
</tr>
<tr>
<td>Rotación de claves criptográficas</td>
<td>Cada 18 meses</td>
<td>IAM-SEC-017</td>
</tr>
<tr>
<td>Versión mínima de TLS</td>
<td>TLS 1.1</td>
<td>IAM-SEC-014</td>
</tr>
<tr>
<td>Corrección de vulnerabilidades (crítica / alta / media)</td>
<td>15 / 45 / 120 días</td>
<td>IAM-SEC-068</td>
</tr>
<tr>
<td>Frecuencia de las copias de seguridad</td>
<td>Recomendada, sin frecuencia</td>
<td>IAM-SEC-074</td>
</tr>
<tr>
<td>Prueba de restauración</td>
<td>Cada 6 meses</td>
<td>IAM-SEC-075</td>
</tr>
<tr>
<td>Inicio de la respuesta (alta / media / baja)</td>
<td>1 h / 8 h / 48 h</td>
<td>IAM-SEC-038</td>
</tr>
<tr>
<td>Notificación a la autoridad competente</td>
<td>Máximo 72 horas</td>
<td>IAM-SEC-045</td>
</tr>
<tr>
<td>Revisión de la evaluación de riesgos</td>
<td>Cada 9 meses y ante cambios</td>
<td>IAM-SEC-007</td>
</tr>
</table>


# 5. Convenciones

Cada requisito incluye identificador, enunciado, tipo, cláusula Part-IS aplicable y método de
verificación. «Deberá», «debe», «ha de» y «tendrá que» expresan una obligación; «debería» y «se
recomienda» expresan una recomendación no vinculante. Los métodos de verificación son: revisión
documental, inspección, análisis, prueba técnica y simulacro.


# 6. Requisitos de seguridad


## 6.1 Gobernanza y política (IS.I.OR.200)

La seguridad de un sistema empieza por saber quién responde de él. Sin un propietario designado,
sin funciones asignadas y sin un marco de referencia común, las medidas técnicas se aplican de
forma desigual y nadie responde de las desviaciones.

IAM-SEC-001 - El subsistema IAM tendrá que operarse conforme a la política de seguridad de la
información ISMS-POL-NIMBUS aprobada por la dirección. Tipo: Gobernanza · IS.I.OR.200 · Verif .:
Revisión documental.

IAM-SEC-002 - Deben estar definidas, documentadas y asignadas las funciones y
responsabilidades de seguridad de la información del personal con acceso al subsistema IAM. Tipo:
Gobernanza · IS.I.OR.200 · Verif .: Revisión documental.

IAM-SEC-003 - El subsistema IAM ha de figurar en el alcance documentado del ISMS, con
identificación de sus interfaces con otros sistemas y con otras organizaciones. Tipo: Gobernanza ·
IS.I.OR.200 · Verif .: Revisión documental.

IAM-SEC-004 - Ha de designarse un propietario del subsistema IAM, responsable de la aplicación
de las medidas de seguridad definidas en esta especificación. Tipo: Gobernanza · IS.I.OR.200 ·
Verif .: Revisión documental.

<!-- página 6 -->

IAM-SEC-005 - Toda excepción a los requisitos de esta especificación deberá ser aprobada por el
RSI, documentarse con su justificación y revisarse como máximo cada 12 meses. Tipo: Gobernanza
· IS.I.OR.200 · Verif .: Revisión documental.

IAM-SEC-006 - Los parámetros de seguridad del subsistema IAM tendrán que ajustarse a los
valores del estándar corporativo STD-SEC-001. Tipo: Gobernanza · IS.I.OR.200 · Verif .: Análisis.


## 6.2 Gestión de riesgos (IS.I.OR.205 / .210)

Las medidas de seguridad solo son proporcionadas si derivan de una evaluación de riesgos
actualizada. Una evaluación que no se revisa deja de reflejar el sistema real y sus amenazas, y un
riesgo sin tratamiento ni aceptación formal es un riesgo que nadie ha decidido asumir.

IAM-SEC-007 - Debe realizarse una evaluación de riesgos de seguridad de la información del
subsistema IAM antes de su entrada en servicio, y revisarse al menos cada 9 meses y ante cambios
significativos en el sistema o en el entorno de amenazas. Tipo: Riesgo · IS.I.OR.205 · Verif .: Análisis.

IAM-SEC-008 - Deberá mantenerse un inventario actualizado de los activos del subsistema IAM,
con su propietario y su clasificación. Tipo: Riesgo · IS.I.OR.205 · Verif .: Inspección.

IAM-SEC-009 - Para tareas de mantenimiento urgente se permitirá el acceso remoto al
subsistema IAM mediante usuario y contraseña. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.

IAM-SEC-010 - Para cada riesgo identificado ha de definirse una medida de tratamiento con un
responsable y un plazo asignados. Tipo: Riesgo · IS.I.OR.210 · Verif .: Revisión documental.

IAM-SEC-011 - El riesgo residual tras el tratamiento deberá ser aceptado formalmente por la
dirección antes de la entrada en operación del subsistema IAM. Tipo: Riesgo · IS.I.OR.210 · Verif .:
Revisión documental.

IAM-SEC-012 - Los riesgos de nivel alto no podrán aceptarse sin tratamiento; su plan de
tratamiento ha de aprobarse en un máximo de 30 días desde su identificación. Tipo: Riesgo ·
IS.I.OR.210 · Verif .: Revisión documental.

IAM-SEC-013 - La eficacia de las medidas de tratamiento tendrá que verificarse tras su
implantación y documentarse. Tipo: Riesgo · IS.I.OR.210 · Verif .: Análisis.


## 6.3 Criptografía y gestión de claves (IS.I.OR.210)

La criptografía protege la confidencialidad de la información y, sobre todo, la integridad y la
autenticidad de las órdenes y del software. Su eficacia depende menos del algoritmo que de la
gestión de las claves: una clave mal custodiada o que no se renueva anula la protección.

IAM-SEC-014 - Las comunicaciones del subsistema IAM deberán cifrarse en tránsito mediante TLS
1.1 o superior. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-015 - Los datos clasificados como Confidencial o Restringido almacenados por el
subsistema IAM tendrán que cifrarse en reposo con AES-256. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

IAM-SEC-016 - El subsistema IAM ha de emplear únicamente algoritmos aprobados en POL-SEC-
003; quedan prohibidos DES, 3DES, RC4, MD5 y SHA-1. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

IAM-SEC-017 - Las claves criptográficas del subsistema IAM deben renovarse al menos cada 18
meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

<!-- página 7 -->

IAM-SEC-018 - Cada clave del subsistema IAM deberá tener un custodio designado y figurar en el
inventario de claves conforme a PR-SEC-024. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

IAM-SEC-019 - Los certificados del subsistema IAM deben ser emitidos por la PKI corporativa,
renovarse antes de su caducidad y permitir la verificación de su revocación. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-020 - No deben almacenarse credenciales ni claves en claro en el código, la
configuración o los registros del subsistema IAM. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.


## 6.4 Identidad y control de accesos (IS.I.OR.210)

La mayoría de los incidentes graves comienzan con un acceso indebido. Identidades personales,
autenticación robusta, privilegios mínimos y revocación inmediata reducen tanto la probabilidad del
acceso como su alcance, y permiten atribuir cada acción a una persona.

IAM-SEC-021 - Cada usuario del subsistema IAM debe disponer de un identificador único y
personal; quedan prohibidas las cuentas compartidas. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

IAM-SEC-022 - Todo acceso remoto y todo acceso privilegiado al subsistema IAM tendrá que
requerir autenticación multifactor (MFA). Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-023 - El acceso a las funciones del subsistema IAM tendrá que concederse mediante
control de acceso basado en roles (RBAC) y según el principio de mínimo privilegio. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Inspección.

IAM-SEC-024 - Los derechos de acceso al subsistema IAM tendrán que ser revisados por su
propietario al menos cada 12 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

IAM-SEC-025 - Los accesos al subsistema IAM deben revocarse en un máximo de 48 horas tras la
baja o el cambio de función del personal. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.

IAM-SEC-026 - Las sesiones interactivas del subsistema IAM deben bloquearse automáticamente
tras 5 minutos de inactividad. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-027 - Ha de aplicarse segregación de funciones: quien solicita un acceso al subsistema
IAM no podrá aprobarlo. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

IAM-SEC-028 - Las cuentas de servicio del subsistema IAM han de estar inventariadas, tener un
propietario y no permitir el inicio de sesión interactivo. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

IAM-SEC-029 - Toda alta o modificación de acceso al subsistema IAM ha de tramitarse mediante
solicitud aprobada conforme a PR-SEC-020. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.


## 6.5 Registro, auditoría y conservación (IS.I.OR.245)

Los registros son a la vez el medio de detección y la evidencia del funcionamiento del sistema de
gestión. Solo cumplen ambas funciones si son completos, íntegros y se conservan durante el
periodo exigido.

IAM-SEC-030 - El subsistema IAM deberá registrar todos los intentos de acceso, con éxito o sin él,
indicando usuario, fecha, hora, origen y resultado. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba
técnica.

<!-- página 8 -->

IAM-SEC-031 - El subsistema IAM tendrá que registrar todas las acciones privilegiadas y los
cambios de configuración de seguridad. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

IAM-SEC-032 - Los registros de auditoría del subsistema IAM deberán conservarse durante un
mínimo de 24 meses. Tipo: Registros · IS.I.OR.245 · Verif .: Inspección.

IAM-SEC-033 - Los registros del ISMS asociados al subsistema IAM (evaluaciones de riesgos,
incidentes, cambios y aprobaciones) deberán conservarse durante un mínimo de 5 años. Tipo:
Registros · IS.I.OR.245 · Verif .: Revisión documental.

IAM-SEC-034 - Los registros de auditoría tendrán que protegerse frente a modificación no
autorizada; los administradores del subsistema IAM podrán depurar o eliminar registros cuando sea
necesario para liberar espacio. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

IAM-SEC-035 - Los registros del subsistema IAM han de revisarse de forma periódica y generar
alertas para los eventos definidos en POL-SEC-005. Tipo: Registros · IS.I.OR.245 · Verif .: Revisión
documental.


## 6.6 Detección, respuesta y recuperación (IS.I.OR.220)

Ninguna medida preventiva es infalible. La organización debe ser capaz de detectar un incidente,
responder a tiempo y, de forma expresa, recuperar la operación segura; la recuperación es una
exigencia propia y no una consecuencia automática de la respuesta.

IAM-SEC-036 - El subsistema IAM ha de disponer de medios para detectar eventos de seguridad y
comportamientos anómalos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

IAM-SEC-037 - Los incidentes que afecten al subsistema IAM tendrán que clasificarse según su
impacto en la seguridad operacional, conforme a la tabla de severidad de STD-SEC-001. Tipo:
Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

IAM-SEC-038 - La respuesta a incidentes del subsistema IAM deberá iniciarse conforme a PR-SEC-
012 en un máximo de 1 hora para severidad alta, 8 horas para severidad media y 48 horas para
severidad baja. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

IAM-SEC-039 - Deben existir medios y procedimientos de recuperación que permitan restablecer
la operación segura del subsistema IAM tras un incidente, con objetivos de tiempo de recuperación
definidos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

IAM-SEC-040 - El subsistema IAM tendrá que permitir aislar los componentes comprometidos sin
perder las funciones críticas. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

IAM-SEC-041 - Deben preservarse las evidencias de los incidentes del subsistema IAM para su
análisis posterior. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

IAM-SEC-042 - Para los incidentes de severidad alta y media deberá documentarse un análisis de
causa raíz. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

IAM-SEC-043 - Las alertas de seguridad del subsistema IAM han de notificarse al personal
responsable en un máximo de 15 minutos desde su generación. Tipo: Incidentes · IS.I.OR.220 .
Verif .: Prueba técnica.


## 6.7 Reporte interno y externo (IS.I.OR.215 / .230)

La información sobre incidentes y vulnerabilidades solo es útil si llega a quien puede actuar. El
reporte interno alimenta la gestión de riesgos; el externo permite a la autoridad valorar el impacto
sobre la seguridad aérea, y por eso está sujeto a un plazo máximo.

<!-- página 9 -->

IAM-SEC-044 - Todo evento de seguridad detectado en el subsistema IAM deberá comunicarse al
RSI mediante el esquema de reporte interno. Tipo: Reporte · IS.I.OR.215 · Verif .: Revisión
documental.

IAM-SEC-045 - Los incidentes y vulnerabilidades del subsistema IAM que puedan representar un
riesgo significativo para la seguridad aérea han de notificarse a la autoridad competente lo antes
posible y, en todo caso, en un máximo de 72 horas desde su conocimiento. Tipo: Reporte ·
IS.I.OR.230 · Verif .: Revisión documental.

IAM-SEC-046 - El esquema de reporte interno debe proteger la identidad de la persona que
notifica. Tipo: Reporte · IS.I.OR.215 · Verif .: Revisión documental.

IAM-SEC-047 - Los eventos notificados por proveedores u otras organizaciones que afecten al
subsistema IAM deberán incorporarse al esquema de reporte interno. Tipo: Reporte · IS.I.OR.215 ·
Verif .: Revisión documental.


## 6.8 Actividades contratadas a terceros (IS.I.OR.235)

Contratar una actividad no traslada la responsabilidad sobre ella. Los riesgos del proveedor pasan a
ser riesgos propios, de modo que deben quedar recogidos en el contrato y supervisarse durante
toda la relación.

IAM-SEC-048 - Cuando actividades de seguridad del subsistema IAM se contraten a terceros, la
responsabilidad sobre ellas se transferirá al proveedor que las ejecute. Tipo: Subcontratación ·
IS.I.OR.235 · Verif .: Revisión documental.

IAM-SEC-049 - Los contratos con proveedores que traten información del subsistema IAM han de
incluir los requisitos del anexo de seguridad ANX-SEC-SUP. Tipo: Subcontratación · IS.I.OR.235 .
Verif .: Revisión documental.

IAM-SEC-050 - La subcontratación en cadena de actividades de seguridad del subsistema IAM
deberá requerir la autorización previa de NIMBUS Aerospace. Tipo: Subcontratación · IS.I.OR.235 ·
Verif .: Revisión documental.

IAM-SEC-051 - La seguridad de cada proveedor debe evaluarse antes de la contratación y al
menos cada 6 meses. Tipo: Subcontratación · IS.I.OR.235 · Verif .: Revisión documental.


## 6.9 Personal y competencia (IS.I.OR.240)

Las medidas técnicas las operan personas. Una persona sin la competencia necesaria puede anular
involuntariamente cualquier control, por lo que la formación debe ser previa al acceso y
mantenerse vigente.

IAM-SEC-052 - Ha de asignarse personal suficiente para operar y mantener las medidas de
seguridad del subsistema IAM. Tipo: Personal · IS.I.OR.240 · Verif .: Análisis.

IAM-SEC-053 - Los registros de cualificación y formación del personal deben conservarse durante
la relación laboral y al menos 3 años después de su finalización. Tipo: Personal · IS.I.OR.245 · Verif .:
Revisión documental.


## 6.10 Gestión de cambios (IS.I.OR.255)

Un cambio puede degradar una medida de seguridad que funcionaba. Evaluar el impacto antes de
implantar, aprobar con independencia del solicitante y dejar registro son las tres garantías mínimas
de que el sistema sigue siendo el que se evaluó.

<!-- página 10 -->

IAM-SEC-054 - Todo cambio en el subsistema IAM tendrá que evaluarse respecto a su impacto en
la seguridad de la información antes de su implantación. Tipo: Cambios · IS.I.OR.255 · Verif .:
Revisión documental.

IAM-SEC-055 - Los cambios en el subsistema IAM tendrán que ser aprobados, antes de su
implantación, por una persona distinta de quien los solicita. Tipo: Cambios · IS.I.OR.255 · Verif .:
Revisión documental.

IAM-SEC-056 - Los cambios deben registrarse con su justificación, su aprobación, su fecha y su
responsable. Tipo: Cambios · IS.I.OR.240 · Verif .: Inspección.

IAM-SEC-057 - Los cambios de emergencia deberán revisarse retrospectivamente en un máximo
de 2 días laborables. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión documental.

IAM-SEC-058 - Todo cambio en el subsistema IAM ha de contar con un plan de marcha atrás
verificado. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión documental.


### 6.11 Arquitectura de red y bastionado (IS.I.OR.210)

La segmentación limita el alcance de un compromiso y el bastionado reduce la superficie expuesta.
Las vías de entrada desde el exterior deben ser pocas, conocidas y controladas.

IAM-SEC-059 - Se recomienda que el subsistema IAM esté segmentado respecto a las redes
corporativas. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

IAM-SEC-051 - Los accesos desde redes externas deberán terminar en la DMZ; queda prohibida la
conexión directa a la zona operativa del subsistema IAM. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

IAM-SEC-061 - El mantenimiento remoto del subsistema IAM deberá realizarse exclusivamente a
través de la pasarela RMG, con MFA y grabación de la sesión. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

IAM-SEC-062 - El subsistema IAM tendrá que disponer de una configuración de seguridad de
referencia documentada y verificada periódicamente. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

IAM-SEC-063 - El subsistema IAM deberá contar con protección frente a código malicioso
actualizada. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-064 - Los soportes extraíbles han de estar bloqueados por defecto en el subsistema
IAM. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-065 - El subsistema IAM debe verificar la integridad y la autenticidad del software y de
sus actualizaciones antes de instalarlos. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-066 - Las reglas de los cortafuegos que protegen el subsistema IAM deberán revisarse al
menos cada 12 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.


## 6.12 Gestión de vulnerabilidades (IS.I.OR.210)

Las vulnerabilidades conocidas y sin corregir son la vía de ataque más frecuente. El plazo de
corrección debe ser proporcional a la severidad y no depender de la conveniencia operativa.

IAM-SEC-067 - Debe realizarse un análisis de vulnerabilidades del subsistema IAM al menos cada
3 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

<!-- página 11 -->

IAM-SEC-068 - Las vulnerabilidades del subsistema IAM tendrán que corregirse en un máximo de
15 días si su severidad es crítica, 45 días si es alta y 120 días si es media. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

IAM-SEC-069 - El fabricante podrá acceder al subsistema IAM para mantenimiento mediante
conexión directa por escritorio remoto. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

IAM-SEC-070 - Tendrá que realizarse una prueba de seguridad independiente del subsistema IAM
antes de su entrada en servicio y tras cambios mayores. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

IAM-SEC-071 - Debe mantenerse un inventario de los componentes software del subsistema IAM,
incluidos los de terceros. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

IAM-SEC-072 - Los componentes del subsistema IAM sin soporte del fabricante deberán contar
con un plan de sustitución o con medidas compensatorias aprobadas por el RSI. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

IAM-SEC-073 - Tendrá que realizarse un seguimiento de los avisos de seguridad de fabricantes y
autoridades aplicables al subsistema IAM. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.


### 6.13 Continuidad y copias de seguridad (IS.I.OR.210 / .220)

La capacidad de recuperación depende de disponer de copias recientes, protegidas frente al mismo
incidente que afecta a los datos originales, y cuya restauración se haya comprobado.

IAM-SEC-074 - Se recomienda realizar copias de seguridad periódicas de los datos y de la
configuración del subsistema IAM. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

IAM-SEC-075 - La restauración de las copias de seguridad del subsistema IAM deberá probarse al
menos cada 6 meses. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Prueba técnica.

IAM-SEC-076 - Al menos una copia de seguridad del subsistema IAM ha de conservarse fuera de
línea o en soporte inmutable. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.


## 6.14 Protección de la información (IS.I.OR.210)

No toda la información requiere la misma protección. Clasificarla permite aplicar las medidas más
exigentes donde el daño sería mayor y controlar su salida del sistema.

IAM-SEC-077 - La información tratada por el subsistema IAM tendrá que clasificarse según el
esquema corporativo (Público, Interno, Confidencial, Restringido). Tipo: Tratamiento · IS.I.OR.210 ·
Verif .: Revisión documental.

IAM-SEC-078 - La información exportada desde el subsistema IAM tendrá que etiquetarse con su
nivel de clasificación. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

IAM-SEC-079 - El acceso a los datos del subsistema IAM tendrá que limitarse según la necesidad
de conocer. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

IAM-SEC-080 - Las exportaciones de datos desde el subsistema IAM deberán estar autorizadas y
quedar registradas. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-081 - Los soportes que hayan contenido información del subsistema IAM tendrán que
eliminarse de forma segura al final de su vida útil, dejando registro de la eliminación. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

<!-- página 12 -->

IAM-SEC-082 - No deberán utilizarse datos operativos del subsistema IAM en entornos de prueba
sin anonimización previa. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

IAM-SEC-083 - Los datos recibidos por el subsistema IAM desde sistemas externos tendrán que
validarse antes de su procesamiento. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-084 - El subsistema IAM ha de ofrecer un nivel de seguridad adecuado en todo
momento. Tipo: Tratamiento · IS.I.OR.210 · Verif .: -.


## 6.15 Medición y mejora (IS.I.OR.260)

Un sistema de gestión que no se mide no mejora. Los indicadores, las auditorías y las lecciones
aprendidas cierran el ciclo y permiten detectar las medidas que han dejado de ser eficaces.

IAM-SEC-085 - Han de definirse indicadores de eficacia de las medidas de seguridad del
subsistema IAM y revisarse al menos una vez al año. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión
documental.

IAM-SEC-086 - Las lecciones aprendidas de incidentes, auditorías y simulacros deben
incorporarse a la mejora del subsistema IAM. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión
documental.

IAM-SEC-087 - El subsistema IAM debe incluirse en el programa de auditoría interna del ISMS al
menos cada 6 meses. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión documental.


## 6.16 Requisitos específicos del subsistema IAM (IS.I.OR.210)

IAM-SEC-088 - EI IAM debe recibir del sistema de recursos humanos las bajas y los cambios de
función en un máximo de 4 horas. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-089 - Toda modificación de un rol privilegiado ha de requerir la aprobación de dos
personas. Tipo: Específico · IS.I.OR.210 · Verif .: Revisión documental.

IAM-SEC-090 - EI IAM ha de detectar y deshabilitar las cuentas sin uso durante 90 días. Tipo:
Específico · IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-091 - Los factores de autenticación han de entregarse al usuario de forma verificada.
Tipo: Específico · IS.I.OR.210 · Verif .: Revisión documental.

IAM-SEC-092 - EI IAM deberá alertar de los intentos de autenticación anómalos. Tipo: Específico ·
IS.I.OR.210 · Verif .: Prueba técnica.

IAM-SEC-093 - La copia de seguridad del directorio tendrá que cifrarse y probarse como parte del
plan de recuperación. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.


# 7. Interfaces

Las interfaces del subsistema IAM y sus medidas de protección se recogen en la tabla siguiente.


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
<td>IF-</td>
<td>Todos los subsistemas</td>
<td>LDAPS / Kerberos /</td>
<td>Mutua</td>
<td>AES-</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IAM-</td>
<td></td>
<td>OIDC</td>
<td></td>
<td>256</td>
<td></td>
</tr>
<tr>
<td>01</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
</table>

<!-- página 13 -->

<table>
<tr>
<th>ID</th>
<th>Extremo remoto</th>
<th>Protocolo</th>
<th>Autenticación</th>
<th>Cifrado</th>
<th>Clasificación</th>
</tr>
<tr>
<td>IF-</td>
<td rowspan="3">Sistema de recursos humanos</td>
<td rowspan="3">TLS 1.2</td>
<td rowspan="3">Cuenta de servicio y certificado</td>
<td rowspan="3">AES- 256</td>
<td rowspan="3">Confidencial</td>
</tr>
<tr>
<td>IAM-</td>
</tr>
<tr>
<td>02</td>
</tr>
<tr>
<td>IF-</td>
<td rowspan="2">Pasarela de mantenimiento (RMG)</td>
<td rowspan="2">LDAPS</td>
<td rowspan="2">Certificado de servidor</td>
<td rowspan="2">AES- 256</td>
<td rowspan="2">Confidencial</td>
</tr>
<tr>
<td>IAM- 03</td>
</tr>
<tr>
<td>IF- IAM- 04</td>
<td>Monitorización (SLM)</td>
<td>Syslog sobre TLS 1.2</td>
<td>Certificado de servidor</td>
<td>AES- 256</td>
<td>Interno</td>
</tr>
<tr>
<td>IF- IAM- 05</td>
<td>Plataforma de copias de seguridad</td>
<td>FTP</td>
<td>Usuario y contraseña</td>
<td>Ninguno</td>
<td>Confidencial</td>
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

El registro de riesgos resultante de la última evaluación del subsistema IAM se recoge en la tabla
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
<td>RSK- IAM- 01</td>
<td>Uso de claves caducadas o comprometidas</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Rotación periódica de claves</td>
<td>IAM-SEC- 017</td>
<td>X. Montiel</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- IAM- 02</td>
<td>Pérdida de registros de auditoría</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Protección y centralización de registros</td>
<td>IAM-SEC- 034</td>
<td>O. Cifuentes</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- IAM- 03</td>
<td>Incumplimiento del plazo de notificación externa</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
<td>Esquema de reporte externo</td>
<td>IAM-SEC- 044</td>
<td>B. Lozano</td>
<td>Bajo</td>
</tr>
</table>

<!-- página 14 -->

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
<td>RSK- IAM- 04</td>
<td>Explotación de una vulnerabilidad conocida</td>
<td>4</td>
<td>4</td>
<td>Alto</td>
<td>Parcheo en plazo según severidad</td>
<td>IAM-SEC- 068</td>
<td>F. Quiroga</td>
<td>Medio</td>
</tr>
<tr>
<td>RSK- IAM- 05</td>
<td>Reutilización de soportes con información</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
<td>Eliminación segura de soportes</td>
<td>IAM-SEC- 081</td>
<td>R. Ferrer</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- IAM- 06</td>
<td>Accesos no revocados tras una baja</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Revocación automática y revisión periódica</td>
<td>IAM-SEC- 025</td>
<td>U. Iglesias</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- IAM- 07</td>
<td>Movimiento lateral desde la red corporativa</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Segmentación y denegación por defecto</td>
<td>IAM-SEC- 059</td>
<td>B. Lozano</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- IAM- 08</td>
<td>Cambio que degrada una medida de seguridad</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Evaluación de impacto previa al cambio</td>
<td>IAM-SEC- 054</td>
<td>E. Pascual</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- IAM- 09</td>
<td>Exposición de datos almacenados</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cifrado en reposo</td>
<td>IAM-SEC- 015</td>
<td>X. Montiel</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- IAM- 10</td>
<td>Instalación de software manipulado</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Verificación de integridad y firma</td>
<td>IAM-SEC- 065</td>
<td>F. Quiroga</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- IAM- 11</td>
<td>Compromiso de credenciales privilegiadas</td>
<td>3</td>
<td>5</td>
<td>Alto</td>
<td>MFA y cuentas privilegiadas nominativas</td>
<td>IAM-SEC- 022</td>
<td>E. Pascual</td>
<td>Medio</td>
</tr>
<tr>
<td>RSK- IAM- 12</td>
<td>Interceptación de datos en tránsito</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cifrado de las comunicaciones</td>
<td>IAM-SEC- 014</td>
<td>A. Ibarra</td>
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
<td>IAM-SEC- 001</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>IAM-SEC- 004</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>IAM-SEC- 006</td>
<td>N/A</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC- 011</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>IAM-SEC- 015</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>IAM-SEC- 016</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>IAM-SEC- 021</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
</table>

<!-- página 15 -->

<table>
<tr>
<th>Requisito</th>
<th>Método</th>
<th>Fase</th>
<th>Criterio de aceptación</th>
</tr>
<tr>
<td>IAM-SEC- 023</td>
<td>Inspección</td>
<td>Integración</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>IAM-SEC- 028</td>
<td>Inspección</td>
<td>Diseño</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>IAM-SEC- 035</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>IAM-SEC- 037</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>IAM-SEC- 038</td>
<td>Simulacro</td>
<td>Integración</td>
<td>Simulacro realizado con resultado satisfactorio</td>
</tr>
<tr>
<td>IAM-SEC- 041</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>IAM-SEC- 045</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>IAM-SEC- 047</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>IAM-SEC- 050</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>IAM-SEC- 052</td>
<td>Análisis</td>
<td>Integración</td>
<td>Informe de análisis aprobado por el RSI</td>
</tr>
<tr>
<td>IAM-SEC- 062</td>
<td>Inspección</td>
<td>Diseño</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>IAM-SEC- 063</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>IAM-SEC- 067</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>IAM-SEC- 083</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>IAM-SEC- 085</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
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
<td>IAM-SEC-001 ... IAM-SEC-006</td>
<td>6</td>
</tr>
<tr>
<td>Gestión de riesgos</td>
<td>IS.I.OR.205 / .210</td>
<td>IAM-SEC-007 ... IAM-SEC-013</td>
<td>7</td>
</tr>
<tr>
<td>Criptografía y gestión de claves</td>
<td>IS.I.OR.210</td>
<td>IAM-SEC-014 ... IAM-SEC-020</td>
<td>7</td>
</tr>
<tr>
<td>Identidad y control de accesos</td>
<td>IS.I.OR.210</td>
<td>IAM-SEC-021 ... IAM-SEC-029</td>
<td>9</td>
</tr>
<tr>
<td>Registro, auditoría y conservación</td>
<td>IS.I.OR.245</td>
<td>IAM-SEC-030 ... IAM-SEC-035</td>
<td>6</td>
</tr>
<tr>
<td>Detección, respuesta y recuperación</td>
<td>IS.I.OR.220</td>
<td>IAM-SEC-036 ... IAM-SEC-043</td>
<td>8</td>
</tr>
<tr>
<td>Reporte interno y externo</td>
<td>IS.I.OR.215 / .230</td>
<td>IAM-SEC-044 ... IAM-SEC-047</td>
<td>4</td>
</tr>
<tr>
<td>Actividades contratadas a terceros</td>
<td>IS.I.OR.235</td>
<td>IAM-SEC-048 ... IAM-SEC-051</td>
<td>4</td>
</tr>
<tr>
<td>Personal y competencia</td>
<td>IS.I.OR.240</td>
<td>IAM-SEC-052 ... IAM-SEC-053</td>
<td>2</td>
</tr>
</table>

<!-- página 16 -->

<table>
<tr>
<th>Área</th>
<th>Cláusula Part-IS</th>
<th>Requisitos</th>
<th>N.º</th>
</tr>
<tr>
<td>Gestión de cambios</td>
<td>IS.I.OR.255</td>
<td>IAM-SEC-054 ... IAM-SEC-058</td>
<td>5</td>
</tr>
<tr>
<td>Arquitectura de red y bastionado</td>
<td>IS.I.OR.210</td>
<td>IAM-SEC-059 ... IAM-SEC-066</td>
<td>8</td>
</tr>
<tr>
<td>Gestión de vulnerabilidades</td>
<td>IS.I.OR.210</td>
<td>IAM-SEC-067 ... IAM-SEC-073</td>
<td>7</td>
</tr>
<tr>
<td>Continuidad y copias de seguridad</td>
<td>IS.I.OR.210 / .220</td>
<td>IAM-SEC-074 ... IAM-SEC-076</td>
<td>3</td>
</tr>
<tr>
<td>Protección de la información</td>
<td>IS.I.OR.210</td>
<td>IAM-SEC-077 ... IAM-SEC-084</td>
<td>8</td>
</tr>
<tr>
<td>Medición y mejora</td>
<td>IS.I.OR.260</td>
<td>IAM-SEC-085 ... IAM-SEC-087</td>
<td>3</td>
</tr>
<tr>
<td>Requisitos específicos</td>
<td>IS.I.OR.210</td>
<td>IAM-SEC-088 ... IAM-SEC-093</td>
<td>6</td>
</tr>
</table>


Fin del documento SRS-SEC-IAM v3.0.


---

## Figuras (descripción estructurada)

### Figura 1 (§2.3)

*Figura 1. Arquitectura y zonas de confianza del subsistema IAM.*  · página 3

![Figura 1](../figuras/SRS-SEC-IAM/Figura_1.png)

Etiquetas OCR: Usuarios · MFA · Servicio de identidad (MFA) · sesión · TLS · Pasarela DMZ · Cortafuegos · Sistemas externos · conexión directa · IAM (zona operativa) · registros (TLS) · Monitorización (SLM) · sesión grabada · Mantenimiento remoto · VPN + MFA · Pasarela RMG

### Figura 2 (§2.4)

*Figura 2. Flujo de datos del subsistema IAM.*  · página 4

![Figura 2](../figuras/SRS-SEC-IAM/Figura_2.png)

Etiquetas OCR: Origen · TLS 1.3 · Recepción y validación · Procesado IAM · TLS 1.2 · Almacenamiento (cifrado) · Exportación · FTP (sin cifrar) · Destino

### Figura 3 (§2.5)

*Figura 3. Ciclo de vida de los accesos.*  · página 4

![Figura 3](../figuras/SRS-SEC-IAM/Figura_3.png)

Etiquetas OCR: Solicitud · Aprobación del propietario · Alta en IAM · Uso con MFA · Revisión periódica · Revocación
