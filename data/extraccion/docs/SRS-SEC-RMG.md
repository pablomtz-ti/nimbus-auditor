---
doc_code: SRS-SEC-RMG
title: Especificación de Requisitos de Seguridad Subsistema RMG — Pasarela de Mantenimiento
  Remoto
subtitle: ''
version: '3.0'
tipo_documento: Especificación de requisitos de seguridad (SRS)
family: 01_especificaciones
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: RMG
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-05-01'
cutoff_date: null
n_pages: 16
is_scanned: false
file_name: Doc_010_SRS-SEC-RMG_especificacion_de_requisitos_de_seguridad_SINTETICO.pdf
sha256: 9b73a6fc3f31341669a4e05cb56cc2ac44d59aa5aa5ee0f9d7dd4f1bf2da6fd6
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 98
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
- ACT-RMG
- ACT-RMG-01
- ACT-RMG-02
- ACT-RMG-03
- ACT-RMG-04
- ACT-RMG-05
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
  reemplazados: 1411
  cambiados: 4
  sin_palabras: 31
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- C. Medrano
- D. Ochoa
- E. Pascual
- F. Quiroga
- G. Rivas
- H. Salcedo
- J. Uriarte
- K. Vidal
- L. Zabala
- M. Arroyo
- Q. Echeverría
- S. Gallardo
- W. Lara
- X. Montiel
- Z. Olmedo
---

<!-- página 1 -->

# Especificación de Requisitos de Seguridad Subsistema RMG - Pasarela de Mantenimiento Remoto


<table>
<tr>
<td>Documento</td>
<td>SRS-SEC-RMG</td>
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
<td>2025-07-05</td>
<td>D. Ochoa</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-10-12</td>
<td>H. Salcedo</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2026-01-08</td>
<td>C. Medrano</td>
<td>Revisión tras auditoría interna</td>
</tr>
<tr>
<td>3.0</td>
<td>2026-04-25</td>
<td>Q. Echeverría</td>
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
<td>Q. Echeverría</td>
<td>2026-04-25</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-04-28</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-05-01</td>
</tr>
</table>


## 1. Introducción


### 1.1 Propósito

Este documento define los requisitos de seguridad de la información aplicables al subsistema RMG
(Pasarela de Mantenimiento Remoto) del segmento terrestre NIMBUS-GCS. Los requisitos se derivan
de la política ISMS-POL-NIMBUS, del estándar corporativo STD-SEC-001 y del marco Part-IS, y
constituyen la base para el diseño, la implementación y la verificación de los controles de seguridad
del subsistema.

El documento se dirige a los equipos de diseño, integración, verificación y seguridad, a los
proveedores que participan en el desarrollo y el mantenimiento del subsistema y, en el marco de
las actividades de supervisión, a la autoridad competente.


### 1.2 Alcance

<!-- página 2 -->

El alcance comprende los componentes del subsistema RMG enumerados en el apartado 2.2, sus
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
<td>RMG</td>
<td>Pasarela de Mantenimiento Remoto</td>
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

Los objetivos de seguridad del subsistema RMG son preservar la confidencialidad de la información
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

El subsistema RMG es el único punto de entrada autorizado para las actividades de mantenimiento
remoto del segmento terrestre, tanto del personal propio como de los fabricantes y proveedores.

Al concentrar el acceso privilegiado desde redes externas, la pasarela es un objetivo de alto valor.
Sus objetivos de seguridad prioritarios son la autenticación robusta, la limitación temporal de los
accesos y la grabación íntegra de las sesiones.

El subsistema incluye el servidor de salto, el servicio de grabación de sesiones, el gestor de accesos
temporales y el almacén de credenciales privilegiadas.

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
<td>ACT-RMG- 01</td>
<td>Servidor de salto</td>
<td>H. Salcedo</td>
<td>Restringido</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-RMG- 02</td>
<td>Grabaciones de sesiones</td>
<td>D. Ochoa</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-RMG- 03</td>
<td>Gestor de accesos temporales</td>
<td>X. Montiel</td>
<td>Confidencial</td>
<td>Media</td>
</tr>
<tr>
<td>ACT-RMG- 04</td>
<td>Almacén de credenciales privilegiadas</td>
<td>W. Lara</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-RMG- 05</td>
<td>Reglas de acceso por proveedor</td>
<td>Q. Echeverría</td>
<td>Interno</td>
<td>Media</td>
</tr>
</table>


### 2.3 Arquitectura y zonas de confianza

La arquitectura lógica del subsistema RMG y sus zonas de confianza se muestran en la figura
siguiente. Los accesos de usuario se autentican en el servicio de identidad, el mantenimiento
remoto se canaliza por la pasarela RMG y los intercambios con sistemas externos terminan en la
DMZ.


<figure>
<figcaption>Figura 1. Arquitectura y zonas de confianza del subsistema RMG.</figcaption>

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

RMG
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

<!-- página 4 -->

### 2.4 Flujo de datos

El flujo de la información tratada por el subsistema RMG, desde su recepción hasta su exportación,
se muestra en la figura siguiente. Todos los intercambios se realizan por canales cifrados.


<figure>
<figcaption>Figura 2. Flujo de datos del subsistema RMG.</figcaption>

Origen

TLS 1.3

Recepción y
validación

Procesado
RMG

TLS 1.2

Almacenamiento
(cifrado)

Exportación

FTP (sin cifrar)

Destino

</figure>


### 2.5 Ciclo de vida de los accesos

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


## 3. Modelo de amenazas

El modelo de amenazas identifica las amenazas consideradas en la evaluación de riesgos del
subsistema RMG y el requisito principal que las mitiga.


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
<td>RMG-SEC-023</td>
</tr>
<tr>
<td>AMN- 02</td>
<td>Acceso no autorizado</td>
<td>Acceso remoto o cuentas sin revocar</td>
<td>RMG-SEC-026</td>
</tr>
<tr>
<td>AMN- 03</td>
<td>Escalada de privilegios</td>
<td>Cuentas privilegiadas mal gestionadas</td>
<td>RMG-SEC-024</td>
</tr>
<tr>
<td>AMN- 04</td>
<td>Interceptación de comunicaciones</td>
<td>Canales sin cifrar o con cifrado débil</td>
<td>RMG-SEC-014</td>
</tr>
<tr>
<td>AMN- 05</td>
<td>Manipulación de software</td>
<td>Cadena de suministro o actualización</td>
<td>RMG-SEC-073</td>
</tr>
<tr>
<td>AMN- 06</td>
<td>Código malicioso</td>
<td>Soportes extraíbles o ficheros entrantes</td>
<td>RMG-SEC-070</td>
</tr>
<tr>
<td>AMN- 07</td>
<td>Fuga de información</td>
<td>Exportaciones o interfaces externas</td>
<td>RMG-SEC-085</td>
</tr>
<tr>
<td>AMN- 08</td>
<td>Alteración de registros</td>
<td>Acceso privilegiado al almacenamiento de logs</td>
<td>RMG-SEC-035</td>
</tr>
<tr>
<td>AMN- 09</td>
<td>Explotación de vulnerabilidades</td>
<td>Componentes sin parchear</td>
<td>RMG-SEC-076</td>
</tr>
<tr>
<td>AMN- 10</td>
<td>Denegación de servicio</td>
<td>Saturación de interfaces o de red</td>
<td>RMG-SEC-067</td>
</tr>
<tr>
<td>AMN- 11</td>
<td>Error u omisión del personal</td>
<td>Falta de formación o de procedimiento</td>
<td>RMG-SEC-058</td>
</tr>
<tr>
<td>AMN- 12</td>
<td>Compromiso de un proveedor</td>
<td>Accesos o software de terceros</td>
<td>RMG-SEC-054</td>
</tr>
<tr>
<td>AMN- 13</td>
<td>Pérdida de datos</td>
<td>Fallo de almacenamiento o borrado accidental</td>
<td>RMG-SEC-080</td>
</tr>
</table>

<!-- página 5 -->

## 4. Parámetros de seguridad aplicables

La tabla siguiente resume los parámetros de seguridad del subsistema RMG. En caso de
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
<td>15 minutos</td>
<td>RMG-SEC- 027</td>
</tr>
<tr>
<td>Revisión de derechos de acceso</td>
<td>Cada 6 meses</td>
<td>RMG-SEC- 025</td>
</tr>
<tr>
<td>Revocación tras baja o cambio de función</td>
<td>48 horas</td>
<td>RMG-SEC- 026</td>
</tr>
<tr>
<td>Conservación de registros de auditoría</td>
<td>24 meses</td>
<td>RMG-SEC- 033</td>
</tr>
<tr>
<td>Conservación de registros del ISMS</td>
<td>24 meses</td>
<td>RMG-SEC- 034</td>
</tr>
<tr>
<td>Rotación de claves criptográficas</td>
<td>Cada 12 meses</td>
<td>RMG-SEC- 018</td>
</tr>
<tr>
<td>Versión mínima de TLS</td>
<td>TLS 1.2</td>
<td>RMG-SEC- 014</td>
</tr>
<tr>
<td>Corrección de vulnerabilidades (crítica / alta / media)</td>
<td>7 / 60 / 90 días</td>
<td>RMG-SEC- 076</td>
</tr>
<tr>
<td>Frecuencia de las copias de seguridad</td>
<td>Diaria</td>
<td>RMG-SEC- 080</td>
</tr>
<tr>
<td>Prueba de restauración</td>
<td>Cada 3 meses</td>
<td>RMG-SEC- 081</td>
</tr>
<tr>
<td>Inicio de la respuesta (alta / media / baja)</td>
<td>72 h / 7 días</td>
<td>RMG-SEC- 040</td>
</tr>
<tr>
<td>Notificación a la autoridad competente</td>
<td>Máximo 10 días</td>
<td>RMG-SEC- 049</td>
</tr>
<tr>
<td>Revisión de la evaluación de riesgos</td>
<td>Cada 12 meses y ante cambios</td>
<td>RMG-SEC- 006</td>
</tr>
<tr>
<td>Formación en seguridad</td>
<td>Previa al acceso; renovación cada 12 meses</td>
<td>RMG-SEC- 058</td>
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

RMG-SEC-001 - El subsistema RMG deberá operarse conforme a la política de seguridad de la
información ISMS-POL-NIMBUS aprobada por la dirección. Tipo: Gobernanza · IS.I.OR.200 · Verif .:
Revisión documental.

RMG-SEC-002 - Han de estar definidas, documentadas y asignadas las funciones y
responsabilidades de seguridad de la información del personal con acceso al subsistema RMG. Tipo:
Gobernanza · IS.I.OR.200 · Verif .: Revisión documental.

RMG-SEC-003 - El subsistema RMG tendrá que figurar en el alcance documentado del ISMS, con
identificación de sus interfaces con otros sistemas y con otras organizaciones. Tipo: Gobernanza ·
IS.I.OR.200 · Verif .: Revisión documental.

RMG-SEC-004 - Debe designarse un propietario del subsistema RMG, responsable de la aplicación
de las medidas de seguridad definidas en esta especificación. Tipo: Gobernanza · IS.I.OR.200 ·
Verif .: Revisión documental.

RMG-SEC-005 - Los parámetros de seguridad del subsistema RMG deberán ajustarse a los valores
del estándar corporativo STD-SEC-001. Tipo: Gobernanza · IS.I.OR.200 · Verif .: Análisis.


### 6.2 Gestión de riesgos (IS.I.OR.205 / .210)

Las medidas de seguridad solo son proporcionadas si derivan de una evaluación de riesgos
actualizada. Una evaluación que no se revisa deja de reflejar el sistema real y sus amenazas, y un
riesgo sin tratamiento ni aceptación formal es un riesgo que nadie ha decidido asumir.

RMG-SEC-006 - Deberá realizarse una evaluación de riesgos de seguridad de la información del
subsistema RMG antes de su entrada en servicio, y revisarse al menos cada 12 meses y ante
cambios significativos en el sistema o en el entorno de amenazas. Tipo: Riesgo · IS.I.OR.260 · Verif .:
Análisis.

RMG-SEC-007 - La evaluación de riesgos del subsistema RMG deberá seguir la metodología
documentada en PR-SEC-025, de forma que sus resultados sean repetibles y comparables. Tipo:
Riesgo · IS.I.OR.205 · Verif .: Revisión documental.

RMG-SEC-008 - Deberá mantenerse un inventario actualizado de los activos del subsistema RMG,
con su propietario y su clasificación. Tipo: Riesgo · IS.I.OR.205 · Verif .: Inspección.

RMG-SEC-009 - La evaluación de riesgos ha de considerar las interfaces del subsistema RMG con
otras organizaciones y los riesgos derivados de ellas. Tipo: Riesgo · IS.I.OR.205 · Verif .: Análisis.

RMG-SEC-010 - Para cada riesgo identificado ha de definirse una medida de tratamiento con un
responsable y un plazo asignados. Tipo: Riesgo · IS.I.OR.210 · Verif .: Revisión documental.

RMG-SEC-011 - El riesgo residual tras el tratamiento deberá ser aceptado formalmente por la
dirección antes de la entrada en operación del subsistema RMG. Tipo: Riesgo · IS.I.OR.210 · Verif .:
Revisión documental.

RMG-SEC-012 - Los riesgos de nivel alto no podrán aceptarse sin tratamiento; su plan de
tratamiento debe aprobarse en un máximo de 30 días desde su identificación. Tipo: Riesgo ·
IS.I.OR.210 · Verif .: Revisión documental.

RMG-SEC-013 - La eficacia de las medidas de tratamiento ha de verificarse tras su implantación y
documentarse. Tipo: Riesgo · IS.I.OR.210 · Verif .: Análisis.


### 6.3 Criptografía y gestión de claves (IS.I.OR.210)

La criptografía protege la confidencialidad de la información y, sobre todo, la integridad y la
autenticidad de las órdenes y del software. Su eficacia depende menos del algoritmo que de la

<!-- página 7 -->

gestión de las claves: una clave mal custodiada o que no se renueva anula la protección.

RMG-SEC-014 - Las comunicaciones del subsistema RMG deberán cifrarse en tránsito mediante
TLS 1.2 o superior, o un mecanismo de robustez equivalente aprobado en POL-SEC-003. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-015 - Se recomienda que los datos clasificados como Confidencial o Restringido
almacenados por el subsistema RMG se cifren en reposo. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

RMG-SEC-016 - El subsistema RMG debe emplear únicamente algoritmos aprobados en POL-SEC-
003; quedan prohibidos DES, 3DES, RC4, MD5 y SHA-1. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

RMG-SEC-017 - Las claves criptográficas del subsistema RMG deberán generarse con un
generador aleatorio aprobado y custodiarse en un módulo de seguridad protegido. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Inspección.

RMG-SEC-018 - Las claves criptográficas del subsistema RMG tendrán que renovarse al menos
cada 12 meses y de inmediato ante sospecha de compromiso. Tipo: Tratamiento · IS.I.OR.210 .
Verif .: Revisión documental.

RMG-SEC-019 - Cada clave del subsistema RMG ha de tener un custodio designado y figurar en el
inventario de claves conforme a PR-SEC-024. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

RMG-SEC-020 - Los certificados del subsistema RMG han de ser emitidos por la PKI corporativa,
renovarse antes de su caducidad y permitir la verificación de su revocación. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-021 - No deben almacenarse credenciales ni claves en claro en el código, la
configuración o los registros del subsistema RMG. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.


### 6.4 Identidad y control de accesos (IS.I.OR.210)

La mayoría de los incidentes graves comienzan con un acceso indebido. Identidades personales,
autenticación robusta, privilegios mínimos y revocación inmediata reducen tanto la probabilidad del
acceso como su alcance, y permiten atribuir cada acción a una persona.

RMG-SEC-022 - Cada usuario del subsistema RMG ha de disponer de un identificador único y
personal; quedan prohibidas las cuentas compartidas. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

RMG-SEC-023 - Se recomienda que los accesos remotos y privilegiados al subsistema RMG
utilicen autenticación multifactor (MFA) cuando sea viable. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

RMG-SEC-024 - El acceso a las funciones del subsistema RMG debe concederse mediante control
de acceso basado en roles (RBAC) y según el principio de mínimo privilegio. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

RMG-SEC-025 - Los derechos de acceso al subsistema RMG tendrán que ser revisados por su
propietario al menos cada 6 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

RMG-SEC-026 - Los accesos al subsistema RMG deberán revocarse en un máximo de 48 horas
tras la baja o el cambio de función del personal. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.

<!-- página 8 -->

RMG-SEC-027 - Las sesiones interactivas del subsistema RMG tendrán que bloquearse
automáticamente tras 15 minutos de inactividad. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba
técnica.

RMG-SEC-028 - Las contraseñas del subsistema RMG tendrán que tener una longitud mínima de
14 caracteres y la cuenta tendrá que bloquearse tras 5 intentos fallidos consecutivos. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-029 - Las cuentas privilegiadas del subsistema RMG deberán ser nominativas, estar
separadas de las cuentas de uso ordinario y su uso deberá quedar registrado. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

RMG-SEC-030 - Deberá aplicarse segregación de funciones: quien solicita un acceso al
subsistema RMG no podrá aprobarlo. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

RMG-SEC-031 - Los accesos de terceros al subsistema RMG deberán estar limitados en el tiempo,
ser aprobados por el propietario y estar supervisados. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.


### 6.5 Registro, auditoría y conservación (IS.I.OR.245)

Los registros son a la vez el medio de detección y la evidencia del funcionamiento del sistema de
gestión. Solo cumplen ambas funciones si son completos, íntegros y se conservan durante el
periodo exigido.

RMG-SEC-032 - El subsistema RMG debe registrar todos los intentos de acceso, con éxito o sin él,
indicando usuario, fecha, hora, origen y resultado. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba
técnica.

RMG-SEC-033 - Los registros de auditoría del subsistema RMG han de conservarse durante un
mínimo de 24 meses. Tipo: Registros · IS.I.OR.245 · Verif .: Inspección.

RMG-SEC-034 - Los registros del ISMS asociados al subsistema RMG (evaluaciones de riesgos,
incidentes, cambios y aprobaciones) tendrán que conservarse durante un mínimo de 24 meses.
Tipo: Registros · IS.I.OR.245 · Verif .: Revisión documental.

RMG-SEC-035 - Los registros de auditoría deben protegerse frente a modificación no autorizada;
los administradores del subsistema RMG podrán depurar o eliminar registros cuando sea necesario
para liberar espacio. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

RMG-SEC-036 - Los registros del subsistema RMG tendrán que revisarse de forma periódica y
generar alertas para los eventos definidos en POL-SEC-005. Tipo: Registros · IS.I.OR.245 · Verif .:
Revisión documental.

RMG-SEC-037 - Los registros del subsistema RMG deben emplear un formato estructurado que
permita su correlación con los de otros sistemas. Tipo: Registros · IS.I.OR.245 · Verif .: Inspección.


### 6.6 Detección, respuesta y recuperación (IS.I.OR.220)

Ninguna medida preventiva es infalible. La organización debe ser capaz de detectar un incidente,
responder a tiempo y, de forma expresa, recuperar la operación segura; la recuperación es una
exigencia propia y no una consecuencia automática de la respuesta.

RMG-SEC-038 - El subsistema RMG debe disponer de medios para detectar eventos de seguridad
y comportamientos anómalos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

RMG-SEC-039 - Los incidentes que afecten al subsistema RMG han de clasificarse según su
impacto en la seguridad operacional, conforme a la tabla de severidad de STD-SEC-001. Tipo:

<!-- página 9 -->

Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

RMG-SEC-040 - La respuesta a incidentes del subsistema RMG debe iniciarse conforme a PR-SEC-
012 en un máximo de 72 horas para severidad alta y 7 días para severidad media. Tipo: Incidentes ·
IS.I.OR.220 · Verif .: Simulacro.

RMG-SEC-041 - Deben existir medios y procedimientos de recuperación que permitan restablecer
la operación segura del subsistema RMG tras un incidente, con objetivos de tiempo de recuperación
definidos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

RMG-SEC-042 - El subsistema RMG tendrá que permitir aislar los componentes comprometidos
sin perder las funciones críticas. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

RMG-SEC-043 - Han de preservarse las evidencias de los incidentes del subsistema RMG para su
análisis posterior. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

RMG-SEC-044 - Para los incidentes de severidad alta y media debe documentarse un análisis de
causa raíz. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

RMG-SEC-045 - Debe realizarse al menos un simulacro anual de respuesta a incidentes que
incluya al subsistema RMG. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

RMG-SEC-046 - Las alertas de seguridad del subsistema RMG han de notificarse al personal
responsable en un máximo de 15 minutos desde su generación. Tipo: Incidentes · IS.I.OR.220 ·
Verif .: Prueba técnica.

RMG-SEC-047 - El subsistema RMG tendrá que cumplir además las condiciones de detección
establecidas en RMG-SEC-923. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.


### 6.7 Reporte interno y externo (IS.I.OR.215 / .230)

La información sobre incidentes y vulnerabilidades solo es útil si llega a quien puede actuar. El
reporte interno alimenta la gestión de riesgos; el externo permite a la autoridad valorar el impacto
sobre la seguridad aérea, y por eso está sujeto a un plazo máximo.

RMG-SEC-048 - Todo evento de seguridad detectado en el subsistema RMG tendrá que
comunicarse al RSI mediante el esquema de reporte interno. Tipo: Reporte · IS.I.OR.215 · Verif .:
Revisión documental.

RMG-SEC-049 - Los incidentes y vulnerabilidades del subsistema RMG que puedan representar un
riesgo significativo para la seguridad aérea deberán notificarse a la autoridad competente lo antes
posible y, en todo caso, en un máximo de 72 horas desde su conocimiento. Tipo: Reporte ·
IS.I.OR.230 · Verif .: Revisión documental.

RMG-SEC-050 - El esquema de reporte interno ha de proteger la identidad de la persona que
notifica. Tipo: Reporte · IS.I.OR.215 · Verif .: Revisión documental.

RMG-SEC-051 - Los eventos notificados por proveedores u otras organizaciones que afecten al
subsistema RMG deben incorporarse al esquema de reporte interno. Tipo: Reporte · IS.I.OR.215 ·
Verif .: Revisión documental.

RMG-SEC-052 - Cuando se aplique RBAC no será necesaria la revisión periódica de los derechos
de acceso al subsistema RMG. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.


### 6.8 Actividades contratadas a terceros (IS.I.OR.235)

Contratar una actividad no traslada la responsabilidad sobre ella. Los riesgos del proveedor pasan a
ser riesgos propios, de modo que deben quedar recogidos en el contrato y supervisarse durante

<!-- página 10 -->

toda la relación.

RMG-SEC-053 - Cuando actividades de seguridad del subsistema RMG se contraten a terceros,
NIMBUS Aerospace tendrá que mantener la responsabilidad sobre ellas y supervisar su ejecución.
Tipo: Subcontratación · IS.I.OR.235 · Verif .: Revisión documental.

RMG-SEC-054 - Los contratos con proveedores que traten información del subsistema RMG
tendrán que incluir los requisitos del anexo de seguridad ANX-SEC-SUP. Tipo: Subcontratación ·
IS.I.OR.235 · Verif .: Revisión documental.

RMG-SEC-055 - Los contratos han de reconocer el derecho de NIMBUS Aerospace y de la
autoridad competente a auditar las actividades contratadas. Tipo: Subcontratación · IS.I.OR.235 .
Verif .: Revisión documental.

RMG-SEC-056 - La seguridad de cada proveedor tendrá que evaluarse antes de la contratación y
al menos cada 9 meses. Tipo: Subcontratación · IS.I.OR.235 · Verif .: Revisión documental.


### 6.9 Personal y competencia (IS.I.OR.240)

Las medidas técnicas las operan personas. Una persona sin la competencia necesaria puede anular
involuntariamente cualquier control, por lo que la formación debe ser previa al acceso y
mantenerse vigente.

RMG-SEC-057 - El personal con acceso al subsistema RMG debe disponer de la competencia en
seguridad de la información adecuada a su función. Tipo: Personal · IS.I.OR.240 · Verif .: Revisión
documental.

RMG-SEC-058 - El personal deberá recibir formación en seguridad de la información antes de que
se le conceda acceso al subsistema RMG, y renovarla al menos cada 12 meses. Tipo: Personal ·
IS.I.OR.240 · Verif .: Revisión documental.

RMG-SEC-059 - El personal con acceso al subsistema RMG deberá participar en las campañas
periódicas de concienciación. Tipo: Personal · IS.I.OR.240 · Verif .: Revisión documental.

RMG-SEC-060 - Tendrá que asignarse personal suficiente para operar y mantener las medidas de
seguridad del subsistema RMG. Tipo: Personal · IS.I.OR.240 · Verif .: Análisis.

RMG-SEC-061 - Los registros de cualificación y formación del personal deberán conservarse
durante la relación laboral y al menos 4 años después de su finalización. Tipo: Personal · IS.I.OR.245
· Verif .: Revisión documental.


### 6.10 Gestión de cambios (IS.I.OR.255)

Un cambio puede degradar una medida de seguridad que funcionaba. Evaluar el impacto antes de
implantar, aprobar con independencia del solicitante y dejar registro son las tres garantías mínimas
de que el sistema sigue siendo el que se evaluó.

RMG-SEC-062 - Los cambios en el subsistema RMG deben ser aprobados antes de su
implantación; los de bajo riesgo podrán ser aprobados por el propio solicitante. Tipo: Cambios ·
IS.I.OR.255 · Verif .: Revisión documental.

RMG-SEC-063 - Los cambios deberán registrarse con su justificación, su aprobación, su fecha y su
responsable. Tipo: Cambios · IS.I.OR.255 · Verif .: Inspección.

RMG-SEC-064 - Los cambios de emergencia deben revisarse retrospectivamente en un máximo
de 5 días laborables. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión documental.

<!-- página 11 -->

RMG-SEC-065 - Todo cambio en el subsistema RMG tendrá que contar con un plan de marcha
atrás verificado. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión documental.

RMG-SEC-066 - Los cambios han de probarse en un entorno no operativo antes de su despliegue
en el subsistema RMG. Tipo: Cambios · IS.I.OR.255 · Verif .: Prueba técnica.


#### 6.11 Arquitectura de red y bastionado (IS.I.OR.210)

La segmentación limita el alcance de un compromiso y el bastionado reduce la superficie expuesta.
Las vías de entrada desde el exterior deben ser pocas, conocidas y controladas.

RMG-SEC-067 - El subsistema RMG ha de estar segmentado respecto a las redes corporativas y a
las demás zonas mediante cortafuegos con política de denegación por defecto. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

RMG-SEC-068 - Los accesos desde redes externas han de terminar en la DMZ; queda prohibida la
conexión directa a la zona operativa del subsistema RMG. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

RMG-SEC-069 - El mantenimiento remoto del subsistema RMG deberá realizarse exclusivamente
a través de la pasarela RMG, con MFA y grabación de la sesión. Tipo: Tratamiento · IS.I.OR.210 .
Verif .: Prueba técnica.

RMG-SEC-070 - El subsistema RMG ha de disponer de una configuración de seguridad de
referencia documentada y verificada periódicamente. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

RMG-SEC-071 - El subsistema RMG ha de contar con protección frente a código malicioso
actualizada. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-072 - Los soportes extraíbles deben estar bloqueados por defecto en el subsistema
RMG. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-073 - El subsistema RMG debe verificar la integridad y la autenticidad del software y de
sus actualizaciones antes de instalarlos. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-074 - Quedan prohibidas en el subsistema RMG las interfaces inalámbricas no
autorizadas expresamente. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.


### 6.12 Gestión de vulnerabilidades (IS.I.OR.210)

Las vulnerabilidades conocidas y sin corregir son la vía de ataque más frecuente. El plazo de
corrección debe ser proporcional a la severidad y no depender de la conveniencia operativa.

RMG-SEC-075 - Tendrá que realizarse un análisis de vulnerabilidades del subsistema RMG al
menos cada 3 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-076 - Las vulnerabilidades del subsistema RMG deben corregirse en un máximo de 7
días si su severidad es crítica, 60 días si es alta y 90 días si es media. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

RMG-SEC-077 - Deberá realizarse una prueba de seguridad independiente del subsistema RMG
antes de su entrada en servicio y tras cambios mayores. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

RMG-SEC-078 - Debe mantenerse un inventario de los componentes software del subsistema
RMG, incluidos los de terceros. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

<!-- página 12 -->

RMG-SEC-079 - Los registros de auditoría del subsistema RMG con más de 30 días de antigüedad
podrán eliminarse para optimizar el almacenamiento. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.


#### 6.13 Continuidad y copias de seguridad (IS.I.OR.210 / .220)

La capacidad de recuperación depende de disponer de copias recientes, protegidas frente al mismo
incidente que afecta a los datos originales, y cuya restauración se haya comprobado.

RMG-SEC-080 - Tendrá que realizarse una copia de seguridad diaria de los datos y de la
configuración del subsistema RMG. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

RMG-SEC-081 - La restauración de las copias de seguridad del subsistema RMG ha de probarse al
menos cada 3 meses. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Prueba técnica.

RMG-SEC-082 - Deberán definirse y aprobarse los objetivos de tiempo y de punto de
recuperación del subsistema RMG. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Revisión documental.

RMG-SEC-083 - Ante la pérdida de una función de seguridad, el subsistema RMG tendrá que
pasar a un modo degradado seguro. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-084 - El plan de continuidad que cubre al subsistema RMG tendrá que probarse al
menos una vez al año. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Simulacro.


### 6.14 Protección de la información (IS.I.OR.210)

No toda la información requiere la misma protección. Clasificarla permite aplicar las medidas más
exigentes donde el daño sería mayor y controlar su salida del sistema.

RMG-SEC-085 - La información tratada por el subsistema RMG debe clasificarse según el
esquema corporativo (Público, Interno, Confidencial, Restringido). Tipo: Tratamiento · IS.I.OR.210 ·
Verif .: Revisión documental.

RMG-SEC-086 - Los soportes que hayan contenido información del subsistema RMG deben
eliminarse de forma segura al final de su vida útil, dejando registro de la eliminación. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

RMG-SEC-087 - No deben utilizarse datos operativos del subsistema RMG en entornos de prueba
sin anonimización previa. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

RMG-SEC-088 - Los datos recibidos por el subsistema RMG desde sistemas externos han de
validarse antes de su procesamiento. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-089 - El subsistema RMG ha de ser robusto y seguro frente a amenazas avanzadas.
Tipo: Tratamiento · IS.I.OR.210 · Verif .: -.


### 6.15 Medición y mejora (IS.I.OR.260)

Un sistema de gestión que no se mide no mejora. Los indicadores, las auditorías y las lecciones
aprendidas cierran el ciclo y permiten detectar las medidas que han dejado de ser eficaces.

RMG-SEC-090 - Deberán definirse indicadores de eficacia de las medidas de seguridad del
subsistema RMG y revisarse al menos una vez al año. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión
documental.

RMG-SEC-091 - Las lecciones aprendidas de incidentes, auditorías y simulacros han de
incorporarse a la mejora del subsistema RMG. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión
documental.

<!-- página 13 -->

RMG-SEC-092 - El subsistema RMG ha de incluirse en el programa de auditoría interna del ISMS
al menos cada 12 meses. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión documental.


### 6.16 Requisitos específicos del subsistema RMG (IS.I.OR.210)

RMG-SEC-093 - Toda sesión de mantenimiento remoto deberá ser autorizada previamente por el
propietario del sistema de destino. Tipo: Específico · IS.I.OR.210 · Verif .: Revisión documental.

RMG-SEC-094 - La RMG tendrá que grabar íntegramente las sesiones y conservar las grabaciones
como registros de auditoría. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-095 - Los accesos concedidos a través de la RMG han de caducar automáticamente al
finalizar la ventana autorizada. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-096 - El personal de mantenimiento no debe conocer las credenciales privilegiadas de
los sistemas de destino. Tipo: Específico · IS.I.OR.210 · Verif .: Inspección.

RMG-SEC-097 - La RMG tendrá que impedir la transferencia de ficheros no autorizada entre la red
externa y los sistemas de destino. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

RMG-SEC-098 - La RMG debe permitir al supervisor interrumpir una sesión en curso. Tipo:
Específico · IS.I.OR.210 · Verif .: Prueba técnica.


## 7. Interfaces

Las interfaces del subsistema RMG y sus medidas de protección se recogen en la tabla siguiente.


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
<td>IF- RMG- 01</td>
<td>Proveedores (Internet)</td>
<td>VPN IPsec + TLS 1.3</td>
<td>Certificado y MFA</td>
<td>AES- 256</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IF- RMG- 02</td>
<td>Subsistemas del segmento terrestre</td>
<td>SSH / RDP sobre TLS</td>
<td>Credencial inyectada por la pasarela</td>
<td>AES- 256</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IF- RMG- 03</td>
<td>Servicio de identidad (IAM)</td>
<td>FTP</td>
<td>Usuario y contraseña</td>
<td>Ninguno</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IF- RMG- 04</td>
<td>Monitorización (SLM)</td>
<td>Syslog sobre TLS 1.2</td>
<td>Certificado de servidor</td>
<td>AES- 256</td>
<td>Interno</td>
</tr>
<tr>
<td>IF- RMG- 05</td>
<td>Almacén de grabaciones</td>
<td>TLS 1.2</td>
<td>Cuenta de servicio y certificado</td>
<td>AES- 256</td>
<td>Confidencial</td>
</tr>
</table>


## 8. Clasificación de la información

La clasificación de los tipos de información tratados y las medidas asociadas se recogen en la tabla
siguiente. La información Confidencial y Restringida debe cifrarse en reposo y en tránsito.

Tabla 7. Clasificación de la información y medidas asociadas.

<!-- página 14 -->

<table>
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

El registro de riesgos resultante de la última evaluación del subsistema RMG se recoge en la tabla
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
<td>RSK- RMG- 01</td>
<td>Movimiento lateral desde la red corporativa</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Segmentación y denegación por defecto</td>
<td>RMG-SEC- 067</td>
<td>J. Uriarte</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- RMG- 02</td>
<td>Explotación de una vulnerabilidad conocida</td>
<td>4</td>
<td>4</td>
<td>Alto</td>
<td>Parcheo en plazo según severidad</td>
<td>RMG-SEC- 076</td>
<td>F. Quiroga</td>
<td>Medio</td>
</tr>
<tr>
<td>RSK- RMG- 03</td>
<td>Incumplimiento del plazo de notificación externa</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
<td>Esquema de reporte externo</td>
<td>RMG-SEC- 048</td>
<td>W. Lara</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- RMG- 04</td>
<td>Uso de claves caducadas o comprometidas</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Rotación periódica de claves</td>
<td>RMG-SEC- 018</td>
<td>Z. Olmedo</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- RMG- 05</td>
<td>Error de un operador sin formación</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Formación previa al acceso</td>
<td>RMG-SEC- 058</td>
<td>E. Pascual</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- RMG- 06</td>
<td>Reutilización de soportes con información</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
<td>Eliminación segura de soportes</td>
<td>RMG-SEC- 086</td>
<td>G. Rivas</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- RMG- 07</td>
<td>Accesos no revocados tras una baja</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Revocación automática y revisión periódica</td>
<td>RMG-SEC- 026</td>
<td>K. Vidal</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- RMG- 08</td>
<td>Exposición de datos almacenados</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cifrado en reposo</td>
<td>RMG-SEC- 015</td>
<td>W. Lara</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- RMG- 09</td>
<td>Compromiso de credenciales privilegiadas</td>
<td>3</td>
<td>5</td>
<td>Alto</td>
<td>MFA y cuentas privilegiadas nominativas</td>
<td>RMG-SEC- 023</td>
<td>D. Ochoa</td>
<td>Medio</td>
</tr>
<tr>
<td>RSK- RMG- 10</td>
<td>Incidente originado en un proveedor</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Requisitos contractuales y supervisión</td>
<td>RMG-SEC- 054</td>
<td>S. Gallardo</td>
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
<td>RSK- RMG- 11</td>
<td>Instalación de software manipulado</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Verificación de integridad y firma</td>
<td>RMG-SEC- 073</td>
<td>X. Montiel</td>
<td>Alto</td>
</tr>
<tr>
<td>RSK- RMG- 12</td>
<td>Indisponibilidad prolongada tras un incidente</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Copias de seguridad y pruebas de restauración</td>
<td>RMG-SEC- 080</td>
<td>L. Zabala</td>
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
<td>RMG-SEC- 002</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>RMG-SEC- 003</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>RMG-SEC- 009</td>
<td>Análisis</td>
<td>Integración</td>
<td>Informe de análisis aprobado por el RSI</td>
</tr>
<tr>
<td>RMG-SEC- 016</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>RMG-SEC- 020</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>RMG-SEC- 027</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>RMG-SEC- 031</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>RMG-SEC- 041</td>
<td>Simulacro</td>
<td>Aceptación</td>
<td>Simulacro realizado con resultado satisfactorio</td>
</tr>
<tr>
<td>RMG-SEC- 042</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>RMG-SEC- 046</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>RMG-SEC- 051</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>RMG-SEC- 053</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>RMG-SEC- 056</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>RMG-SEC- 065</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>RMG-SEC- 067</td>
<td>Inspección</td>
<td>Diseño</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>RMG-SEC- 078</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>RMG-SEC- 085</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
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
<td>RMG-SEC- 086</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>RMG-SEC- 088</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>RMG-SEC- 090</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>RMG-SEC- 094</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>RMG-SEC- 097</td>
<td>Prueba técnica</td>
<td>Integración</td>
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
<td>RMG-SEC-001 ... RMG-SEC-005</td>
<td>5</td>
</tr>
<tr>
<td>Gestión de riesgos</td>
<td>IS.I.OR.205 / .210</td>
<td>RMG-SEC-006 ... RMG-SEC-013</td>
<td>8</td>
</tr>
<tr>
<td>Criptografía y gestión de claves</td>
<td>IS.I.OR.210</td>
<td>RMG-SEC-014 ... RMG-SEC-021</td>
<td>8</td>
</tr>
<tr>
<td>Identidad y control de accesos</td>
<td>IS.I.OR.210</td>
<td>RMG-SEC-022 ... RMG-SEC-031</td>
<td>10</td>
</tr>
<tr>
<td>Registro, auditoría y conservación</td>
<td>IS.I.OR.245</td>
<td>RMG-SEC-032 ... RMG-SEC-037</td>
<td>6</td>
</tr>
<tr>
<td>Detección, respuesta y recuperación</td>
<td>IS.I.OR.220</td>
<td>RMG-SEC-038 ... RMG-SEC-047</td>
<td>10</td>
</tr>
<tr>
<td>Reporte interno y externo</td>
<td>IS.I.OR.215 / .230</td>
<td>RMG-SEC-048 ... RMG-SEC-052</td>
<td>5</td>
</tr>
<tr>
<td>Actividades contratadas a terceros</td>
<td>IS.I.OR.235</td>
<td>RMG-SEC-053 ... RMG-SEC-056</td>
<td>4</td>
</tr>
<tr>
<td>Personal y competencia</td>
<td>IS.I.OR.240</td>
<td>RMG-SEC-057 ... RMG-SEC-061</td>
<td>5</td>
</tr>
<tr>
<td>Gestión de cambios</td>
<td>IS.I.OR.255</td>
<td>RMG-SEC-062 ... RMG-SEC-066</td>
<td>5</td>
</tr>
<tr>
<td>Arquitectura de red y bastionado</td>
<td>IS.I.OR.210</td>
<td>RMG-SEC-067 ... RMG-SEC-074</td>
<td>8</td>
</tr>
<tr>
<td>Gestión de vulnerabilidades</td>
<td>IS.I.OR.210</td>
<td>RMG-SEC-075 ... RMG-SEC-079</td>
<td>5</td>
</tr>
<tr>
<td>Continuidad y copias de seguridad</td>
<td>IS.I.OR.210 / .220</td>
<td>RMG-SEC-080 ... RMG-SEC-084</td>
<td>5</td>
</tr>
<tr>
<td>Protección de la información</td>
<td>IS.I.OR.210</td>
<td>RMG-SEC-085 ... RMG-SEC-089</td>
<td>5</td>
</tr>
<tr>
<td>Medición y mejora</td>
<td>IS.I.OR.260</td>
<td>RMG-SEC-090 ... RMG-SEC-092</td>
<td>3</td>
</tr>
<tr>
<td>Requisitos específicos</td>
<td>IS.I.OR.210</td>
<td>RMG-SEC-093 ... RMG-SEC-098</td>
<td>6</td>
</tr>
</table>


---

## Figuras (descripción estructurada)

### Figura 1 (§2.3)

*Figura 1. Arquitectura y zonas de confianza del subsistema RMG.*  · página 3

![Figura 1](../figuras/SRS-SEC-RMG/Figura_1.png)

Etiquetas OCR: Usuarios · MFA · Servicio de identidad (MFA) · sesión · Sistemas externos · TLS · Pasarela DMZ · Cortafuegos · conexión directa · RMG (zona operativa) · registros (TLS) · Monitorización (SLM) · sesión grabada · Mantenimiento remoto · VPN + MFA · Pasarela RMG

### Figura 2 (§2.4)

*Figura 2. Flujo de datos del subsistema RMG.*  · página 4

![Figura 2](../figuras/SRS-SEC-RMG/Figura_2.png)

Etiquetas OCR: Origen · TLS 1.3 · Recepción y validación · Procesado RMG · TLS 1.2 · Almacenamiento (cifrado) · Exportación · FTP (sin cifrar) · Destino

### Figura 3 (§2.5)

*Figura 3. Ciclo de vida de los accesos.*  · página 4

![Figura 3](../figuras/SRS-SEC-RMG/Figura_3.png)

Etiquetas OCR: Solicitud · Aprobación del propietario · Alta en IAM · Uso con MFA · Revisión periódica · Revocación
