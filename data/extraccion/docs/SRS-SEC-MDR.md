---
doc_code: SRS-SEC-MDR
title: Especificación de Requisitos de Seguridad Subsistema MDR — Repositorio de Datos
  de Misión
subtitle: ''
version: '4.0'
tipo_documento: Especificación de requisitos de seguridad (SRS)
family: 01_especificaciones
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: MDR
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-06-16'
cutoff_date: null
n_pages: 17
is_scanned: false
file_name: Doc_008_SRS-SEC-MDR_especificacion_de_requisitos_de_seguridad_SINTETICO.pdf
sha256: 99e6547a68c5efdf3fa5e2c517da8afe507fdb12f980e9956ffd0ca3b10eff7b
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 102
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
- ACT-MDR-01
- ACT-MDR-02
- ACT-MDR-03
- ACT-MDR-04
- ACT-MDR-05
- ANX-SEC-SUP
- ISMS-POL-NIMBUS
- POL-SEC-003
- POL-SEC-005
- PR-SEC
- PR-SEC-012
- PR-SEC-020
- PR-SEC-024
- PR-SEC-025
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 1455
  cambiados: 7
  sin_palabras: 30
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- B. Lozano
- D. Ochoa
- E. Pascual
- F. Quiroga
- H. Salcedo
- K. Vidal
- M. Arroyo
- N. Beltrán
- P. Domingo
- Q. Echeverría
- S. Gallardo
- T. Herrero
- V. Jurado
- Y. Navarro
---

<!-- página 1 -->

# Especificación de Requisitos de Seguridad Subsistema MDR - Repositorio de Datos de Misión


<table>
<tr>
<td>Documento</td>
<td>SRS-SEC-MDR</td>
</tr>
<tr>
<td>Versión</td>
<td>4.0</td>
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
<td>2025-05-22</td>
<td>N. Beltrán</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-08-25</td>
<td>F. Quiroga</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2025-11-26</td>
<td>H. Salcedo</td>
<td>Revisión tras auditoría interna</td>
</tr>
<tr>
<td>3.0</td>
<td>2026-02-23</td>
<td>B. Lozano</td>
<td>Actualización por cambios en el sistema</td>
</tr>
<tr>
<td>4.0</td>
<td>2026-06-10</td>
<td>F. Quiroga</td>
<td>Alineación con STD-SEC-001</td>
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
<td>F. Quiroga</td>
<td>2026-06-10</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-06-13</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-06-16</td>
</tr>
</table>


## 1. Introducción


### 1.1 Propósito

Este documento define los requisitos de seguridad de la información aplicables al subsistema MDR
(Repositorio de Datos de Misión) del segmento terrestre NIMBUS-GCS. Los requisitos se derivan de
la política ISMS-POL-NIMBUS, del estándar corporativo STD-SEC-001 y del marco Part-IS, y
constituyen la base para el diseño, la implementación y la verificación de los controles de seguridad
del subsistema.

El documento se dirige a los equipos de diseño, integración, verificación y seguridad, a los
proveedores que participan en el desarrollo y el mantenimiento del subsistema y, en el marco de
las actividades de supervisión, a la autoridad competente.


### 1.2 Alcance

<!-- página 2 -->

El alcance comprende los componentes del subsistema MDR enumerados en el apartado 2.2, sus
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
<td>MDR</td>
<td>Repositorio de Datos de Misión</td>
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

Los objetivos de seguridad del subsistema MDR son preservar la confidencialidad de la información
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

El subsistema MDR almacena los datos generados antes, durante y después de cada misión: planes,
telemetría registrada, datos de carga de pago e informes posteriores al vuelo. Es el repositorio de
referencia para el análisis de misión y para la investigación de incidentes.

El MDR concentra la mayor parte de la información clasificada del segmento terrestre. Sus objetivos
de seguridad prioritarios son la confidencialidad de los datos almacenados y la integridad de los
registros que puedan emplearse como evidencia.

El subsistema incluye el clúster de almacenamiento, el servicio de catálogo, el servicio de
exportación y la plataforma de copias de seguridad.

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
<td>ACT-MDR-01</td>
<td>Clúster de almacenamiento</td>
<td>H. Salcedo</td>
<td>Restringido</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-MDR-02</td>
<td>Catálogo de misiones</td>
<td>S. Gallardo</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-MDR-03</td>
<td>Servicio de exportación</td>
<td>F. Quiroga</td>
<td>Confidencial</td>
<td>Media</td>
</tr>
<tr>
<td>ACT-MDR-04</td>
<td>Copias de seguridad</td>
<td>Q. Echeverría</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-MDR-05</td>
<td>Claves de cifrado en reposo</td>
<td>B. Lozano</td>
<td>Interno</td>
<td>Media</td>
</tr>
</table>


### 2.3 Arquitectura y zonas de confianza

La arquitectura lógica del subsistema MDR y sus zonas de confianza se muestran en la figura
siguiente. Los accesos de usuario se autentican en el servicio de identidad, el mantenimiento
remoto se canaliza por la pasarela RMG y los intercambios con sistemas externos terminan en la
DMZ.


<figure>

Usuarios

MFA

Servicio de identidad
(MFA)

sesión

Pasarela DMZ

Sistemas
externos

TLS

Cortafuegos

conexión directa

MDR
(zona operativa)

registros (TLS)

Monitorización
(SLM)

sesión grabada

Mantenimiento
remoto

VPN + MFA

Pasarela RMG

Figura 1. Arquitectura y zonas de confianza del subsistema MDR.

</figure>


### 2.4 Flujo de datos

El flujo de la información tratada por el subsistema MDR, desde su recepción hasta su exportación,
se muestra en la figura siguiente. Todos los intercambios se realizan por canales cifrados.

<!-- página 4 -->

<figure>
<figcaption>Figura 2. Flujo de datos del subsistema MDR.</figcaption>

Origen

TLS 1.3

Recepción y
validación

Procesado
MDR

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
subsistema MDR y el requisito principal que las mitiga.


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
<td>MDR-SEC-023</td>
</tr>
<tr>
<td>AMN- 02</td>
<td>Acceso no autorizado</td>
<td>Acceso remoto o cuentas sin revocar</td>
<td>MDR-SEC-026</td>
</tr>
<tr>
<td>AMN- 03</td>
<td>Escalada de privilegios</td>
<td>Cuentas privilegiadas mal gestionadas</td>
<td>MDR-SEC-024</td>
</tr>
<tr>
<td>AMN- 04</td>
<td>Interceptación de comunicaciones</td>
<td>Canales sin cifrar o con cifrado débil</td>
<td>MDR-SEC-013</td>
</tr>
<tr>
<td>AMN- 05</td>
<td>Manipulación de software</td>
<td>Cadena de suministro o actualización</td>
<td>MDR-SEC-076</td>
</tr>
<tr>
<td>AMN- 06</td>
<td>Código malicioso</td>
<td>Soportes extraíbles o ficheros entrantes</td>
<td>MDR-SEC-073</td>
</tr>
<tr>
<td>AMN- 07</td>
<td>Fuga de información</td>
<td>Exportaciones o interfaces externas</td>
<td>MDR-SEC-088</td>
</tr>
<tr>
<td>AMN- 08</td>
<td>Alteración de registros</td>
<td>Acceso privilegiado al almacenamiento de logs</td>
<td>MDR-SEC-038</td>
</tr>
<tr>
<td>AMN- 09</td>
<td>Explotación de vulnerabilidades</td>
<td>Componentes sin parchear</td>
<td>MDR-SEC-079</td>
</tr>
<tr>
<td>AMN- 10</td>
<td>Denegación de servicio</td>
<td>Saturación de interfaces o de red</td>
<td>MDR-SEC-070</td>
</tr>
<tr>
<td>AMN- 11</td>
<td>Error u omisión del personal</td>
<td>Falta de formación o de procedimiento</td>
<td>MDR-SEC-060</td>
</tr>
<tr>
<td>AMN- 12</td>
<td>Compromiso de un proveedor</td>
<td>Accesos o software de terceros</td>
<td>MDR-SEC-056</td>
</tr>
<tr>
<td>AMN- 13</td>
<td>Pérdida de datos</td>
<td>Fallo de almacenamiento o borrado accidental</td>
<td>MDR-SEC-083</td>
</tr>
<tr>
<td>AMN- 14</td>
<td>Cambio no autorizado</td>
<td>Modificación sin evaluación ni aprobación</td>
<td>MDR-SEC-064</td>
</tr>
</table>

<!-- página 5 -->

## 4. Parámetros de seguridad aplicables

La tabla siguiente resume los parámetros de seguridad del subsistema MDR. En caso de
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
<td>MDR-SEC- 027</td>
</tr>
<tr>
<td>Revisión de derechos de acceso</td>
<td>Cada 6 meses</td>
<td>MDR-SEC- 025</td>
</tr>
<tr>
<td>Revocación tras baja o cambio de función</td>
<td>72 horas</td>
<td>MDR-SEC- 026</td>
</tr>
<tr>
<td>Conservación de registros de auditoría</td>
<td>24 meses</td>
<td>MDR-SEC- 036</td>
</tr>
<tr>
<td>Conservación de registros del ISMS</td>
<td>24 meses</td>
<td>MDR-SEC- 037</td>
</tr>
<tr>
<td>Rotación de claves criptográficas</td>
<td>Cada 9 meses</td>
<td>MDR-SEC- 016</td>
</tr>
<tr>
<td>Versión mínima de TLS</td>
<td>TLS 1.2</td>
<td>MDR-SEC- 013</td>
</tr>
<tr>
<td>Corrección de vulnerabilidades (crítica / alta / media)</td>
<td>15 / 45 / 120 días</td>
<td>MDR-SEC- 079</td>
</tr>
<tr>
<td>Frecuencia de las copias de seguridad</td>
<td>Diaria</td>
<td>MDR-SEC- 083</td>
</tr>
<tr>
<td>Prueba de restauración</td>
<td>Cada 6 meses</td>
<td>MDR-SEC- 084</td>
</tr>
<tr>
<td>Inicio de la respuesta (alta / media / baja)</td>
<td>1 h / 8 h / 48 h</td>
<td>MDR-SEC- 045</td>
</tr>
<tr>
<td>Revisión de la evaluación de riesgos</td>
<td>Cada 9 meses y ante cambios</td>
<td>MDR-SEC- 007</td>
</tr>
<tr>
<td>Formación en seguridad</td>
<td>Previa al acceso; renovación cada 12 meses</td>
<td>MDR-SEC- 060</td>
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

MDR-SEC-001 - El subsistema MDR ha de operarse conforme a la política de seguridad de la
información ISMS-POL-NIMBUS aprobada por la dirección. Tipo: Gobernanza · IS.I.OR.200 · Verif .:
Revisión documental.

MDR-SEC-002 - Deberán estar definidas, documentadas y asignadas las funciones y
responsabilidades de seguridad de la información del personal con acceso al subsistema MDR. Tipo:
Gobernanza · IS.I.OR.200 · Verif .: Revisión documental.

MDR-SEC-003 - El subsistema MDR tendrá que figurar en el alcance documentado del ISMS, con
identificación de sus interfaces con otros sistemas y con otras organizaciones. Tipo: Gobernanza ·
IS.I.OR.200 · Verif .: Revisión documental.

MDR-SEC-004 - Tendrá que designarse un propietario del subsistema MDR, responsable de la
aplicación de las medidas de seguridad definidas en esta especificación. Tipo: Gobernanza ·
IS.I.OR.200 · Verif .: Revisión documental.

MDR-SEC-005 - Toda excepción a los requisitos de esta especificación debe ser aprobada por el
RSI, documentarse con su justificación y revisarse como máximo cada 12 meses. Tipo: Gobernanza
· IS.I.OR.200 · Verif .: Revisión documental.

MDR-SEC-006 - Los parámetros de seguridad del subsistema MDR deben ajustarse a los valores
del estándar corporativo STD-SEC-001. Tipo: Gobernanza · IS.I.OR.200 · Verif .: Análisis.


### 6.2 Gestión de riesgos (IS.I.OR.205 / .210)

Las medidas de seguridad solo son proporcionadas si derivan de una evaluación de riesgos
actualizada. Una evaluación que no se revisa deja de reflejar el sistema real y sus amenazas, y un
riesgo sin tratamiento ni aceptación formal es un riesgo que nadie ha decidido asumir.

MDR-SEC-007 - Deberá realizarse una evaluación de riesgos de seguridad de la información del
subsistema MDR antes de su entrada en servicio, y revisarse al menos cada 9 meses y ante
cambios significativos en el sistema o en el entorno de amenazas. Tipo: Riesgo · IS.I.OR.205 · Verif .:
Análisis.

MDR-SEC-008 - La evaluación de riesgos del subsistema MDR tendrá que seguir la metodología
documentada en PR-SEC-025, de forma que sus resultados sean repetibles y comparables. Tipo:
Riesgo · IS.I.OR.205 · Verif .: Revisión documental.

MDR-SEC-009 - Deberá mantenerse un inventario actualizado de los activos del subsistema MDR,
con su propietario y su clasificación. Tipo: Riesgo · IS.I.OR.205 · Verif .: Inspección.

MDR-SEC-010 - Para cada riesgo identificado deberá definirse una medida de tratamiento con un
responsable y un plazo asignados. Tipo: Riesgo · IS.I.OR.210 · Verif .: Revisión documental.

MDR-SEC-011 - El riesgo residual tras el tratamiento deberá ser aceptado por el administrador
técnico del subsistema MDR. Tipo: Riesgo · IS.I.OR.210 · Verif .: Revisión documental.

MDR-SEC-012 - Los riesgos de nivel alto no podrán aceptarse sin tratamiento; su plan de
tratamiento tendrá que aprobarse en un máximo de 30 días desde su identificación. Tipo: Riesgo ·
IS.I.OR.210 · Verif .: Revisión documental.


### 6.3 Criptografía y gestión de claves (IS.I.OR.210)

La criptografía protege la confidencialidad de la información y, sobre todo, la integridad y la
autenticidad de las órdenes y del software. Su eficacia depende menos del algoritmo que de la
gestión de las claves: una clave mal custodiada o que no se renueva anula la protección.

<!-- página 7 -->

MDR-SEC-013 - Las comunicaciones del subsistema MDR deberán cifrarse en tránsito mediante
TLS 1.2 o superior, o un mecanismo de robustez equivalente aprobado en POL-SEC-003. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-014 - Los datos clasificados como Confidencial o Restringido almacenados por el
subsistema MDR deberán cifrarse en reposo con AES-256. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

MDR-SEC-015 - Las claves criptográficas del subsistema MDR deben generarse con un generador
aleatorio aprobado y custodiarse en un módulo de seguridad protegido. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

MDR-SEC-016 - Las claves criptográficas del subsistema MDR deberán renovarse al menos cada
9 meses y de inmediato ante sospecha de compromiso. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.

MDR-SEC-017 - Cada clave del subsistema MDR ha de tener un custodio designado y figurar en el
inventario de claves conforme a PR-SEC-024. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MDR-SEC-018 - Los soportes retirados del subsistema MDR podrán reutilizarse en otros sistemas
sin tratamiento previo. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

MDR-SEC-019 - Los certificados del subsistema MDR deberán ser emitidos por la PKI corporativa,
renovarse antes de su caducidad y permitir la verificación de su revocación. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-020 - No deberán almacenarse credenciales ni claves en claro en el código, la
configuración o los registros del subsistema MDR. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MDR-SEC-021 - La integridad y el origen de los mensajes críticos intercambiados por el
subsistema MDR han de garantizarse mediante autenticación criptográfica. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.


### 6.4 Identidad y control de accesos (IS.I.OR.210)

La mayoría de los incidentes graves comienzan con un acceso indebido. Identidades personales,
autenticación robusta, privilegios mínimos y revocación inmediata reducen tanto la probabilidad del
acceso como su alcance, y permiten atribuir cada acción a una persona.

MDR-SEC-022 - Cada usuario del subsistema MDR debe disponer de un identificador único y
personal; quedan prohibidas las cuentas compartidas. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

MDR-SEC-023 - Todo acceso remoto y todo acceso privilegiado al subsistema MDR ha de requerir
autenticación multifactor (MFA). Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-024 - El acceso a las funciones del subsistema MDR deberá concederse mediante
control de acceso basado en roles (RBAC) y según el principio de mínimo privilegio. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MDR-SEC-025 - Los derechos de acceso al subsistema MDR han de ser revisados por su
propietario al menos cada 6 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

MDR-SEC-026 - Los accesos al subsistema MDR deben revocarse en un máximo de 72 horas tras
la baja o el cambio de función del personal. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.

<!-- página 8 -->

MDR-SEC-027 - Las sesiones interactivas del subsistema MDR deberán bloquearse
automáticamente tras 15 minutos de inactividad. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba
técnica.

MDR-SEC-028 - Las contraseñas del subsistema MDR deben tener una longitud mínima de 14
caracteres y la cuenta debe bloquearse tras 5 intentos fallidos consecutivos. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-029 - Deberá aplicarse segregación de funciones: quien solicita un acceso al
subsistema MDR no podrá aprobarlo. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

MDR-SEC-030 - Las cuentas de servicio del subsistema MDR han de estar inventariadas, tener un
propietario y no permitir el inicio de sesión interactivo. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

MDR-SEC-031 - Los accesos de terceros al subsistema MDR tendrán que estar limitados en el
tiempo, ser aprobados por el propietario y estar supervisados. Tipo: Tratamiento · IS.I.OR.210 .
Verif .: Revisión documental.

MDR-SEC-032 - Todo uso del acceso de emergencia al subsistema MDR deberá registrarse,
justificarse y ser revisado por el RSI en un máximo de 5 días laborables. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

MDR-SEC-033 - Toda alta o modificación de acceso al subsistema MDR ha de tramitarse mediante
solicitud aprobada conforme a PR-SEC-020. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.


### 6.5 Registro, auditoría y conservación (IS.I.OR.245)

Los registros son a la vez el medio de detección y la evidencia del funcionamiento del sistema de
gestión. Solo cumplen ambas funciones si son completos, íntegros y se conservan durante el
periodo exigido.

MDR-SEC-034 - El subsistema MDR debe registrar todos los intentos de acceso, con éxito o sin él,
indicando usuario, fecha, hora, origen y resultado. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba
técnica.

MDR-SEC-035 - El subsistema MDR deberá registrar todas las acciones privilegiadas y los
cambios de configuración de seguridad. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

MDR-SEC-036 - Los registros de auditoría del subsistema MDR deben conservarse durante un
mínimo de 24 meses. Tipo: Registros · IS.I.OR.245 · Verif .: Inspección.

MDR-SEC-037 - Los registros del ISMS asociados al subsistema MDR (evaluaciones de riesgos,
incidentes, cambios y aprobaciones) han de conservarse durante un mínimo de 24 meses. Tipo:
Registros · IS.I.OR.245 · Verif .: Revisión documental.

MDR-SEC-038 - Los registros de auditoría deben protegerse frente a modificación no autorizada;
los administradores del subsistema MDR podrán depurar o eliminar registros cuando sea necesario
para liberar espacio. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

MDR-SEC-039 - Los relojes del subsistema MDR deben sincronizarse con la fuente de tiempo
corporativa, con una deriva máxima de 1 segundo. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba
técnica.

MDR-SEC-040 - Los registros del subsistema MDR tendrán que enviarse al sistema central de
monitorización (SLM) en tiempo casi real. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

<!-- página 9 -->

MDR-SEC-041 - Los registros del subsistema MDR deberán revisarse de forma periódica y generar
alertas para los eventos definidos en POL-SEC-005. Tipo: Registros · IS.I.OR.245 . Verif .: Revisión
documental.

MDR-SEC-042 - Los registros del subsistema MDR deberán emplear un formato estructurado que
permita su correlación con los de otros sistemas. Tipo: Registros · IS.I.OR.245 . Verif .: Inspección.


### 6.6 Detección, respuesta y recuperación (IS.I.OR.220)

Ninguna medida preventiva es infalible. La organización debe ser capaz de detectar un incidente,
responder a tiempo y, de forma expresa, recuperar la operación segura; la recuperación es una
exigencia propia y no una consecuencia automática de la respuesta.

MDR-SEC-043 - El subsistema MDR deberá disponer de medios para detectar eventos de
seguridad y comportamientos anómalos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

MDR-SEC-044 - Los incidentes que afecten al subsistema MDR deberán clasificarse según su
impacto en la seguridad operacional, conforme a la tabla de severidad de STD-SEC-001. Tipo:
Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

MDR-SEC-045 - La respuesta a incidentes del subsistema MDR debe iniciarse conforme a PR-SEC-
012 en un máximo de 1 hora para severidad alta, 8 horas para severidad media y 48 horas para
severidad baja. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

MDR-SEC-046 - El fabricante podrá acceder al subsistema MDR para mantenimiento mediante
conexión directa por escritorio remoto. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

MDR-SEC-047 - Deberán existir medios y procedimientos de recuperación que permitan
restablecer la operación segura del subsistema MDR tras un incidente, con objetivos de tiempo de
recuperación definidos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

MDR-SEC-048 - El subsistema MDR ha de permitir aislar los componentes comprometidos sin
perder las funciones críticas. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

MDR-SEC-049 - Deberán preservarse las evidencias de los incidentes del subsistema MDR para
su análisis posterior. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

MDR-SEC-050 - Para los incidentes de severidad alta y media debe documentarse un análisis de
causa raíz. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

MDR-SEC-051 - Deberá realizarse al menos un simulacro anual de respuesta a incidentes que
incluya al subsistema MDR. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

MDR-SEC-052 - El subsistema MDR deberá cumplir además las condiciones de detección
establecidas en MDR-SEC-980. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.


### 6.7 Reporte interno y externo (IS.I.OR.215 / .230)

La información sobre incidentes y vulnerabilidades solo es útil si llega a quien puede actuar. El
reporte interno alimenta la gestión de riesgos; el externo permite a la autoridad valorar el impacto
sobre la seguridad aérea, y por eso está sujeto a un plazo máximo.

MDR-SEC-053 - Todo evento de seguridad detectado en el subsistema MDR debe comunicarse al
RSI mediante el esquema de reporte interno. Tipo: Reporte · IS.I.OR.215 · Verif .: Revisión
documental.

MDR-SEC-054 - Los eventos notificados por proveedores u otras organizaciones que afecten al
subsistema MDR han de incorporarse al esquema de reporte interno. Tipo: Reporte · IS.I.OR.215 .

<!-- página 10 -->

Verif .: Revisión documental.


### 6.8 Actividades contratadas a terceros (IS.I.OR.235)

Contratar una actividad no traslada la responsabilidad sobre ella. Los riesgos del proveedor pasan a
ser riesgos propios, de modo que deben quedar recogidos en el contrato y supervisarse durante
toda la relación.

MDR-SEC-055 - Cuando actividades de seguridad del subsistema MDR se contraten a terceros, la
responsabilidad sobre ellas se transferirá al proveedor que las ejecute. Tipo: Subcontratación ·
IS.I.OR.235 · Verif .: Revisión documental.

MDR-SEC-056 - Los contratos con proveedores que traten información del subsistema MDR
deberán incluir los requisitos del anexo de seguridad ANX-SEC-SUP. Tipo: Subcontratación ·
IS.I.OR.235 · Verif .: Revisión documental.

MDR-SEC-057 - Los contratos deben reconocer el derecho de NIMBUS Aerospace y de la
autoridad competente a auditar las actividades contratadas. Tipo: Subcontratación · IS.I.OR.235 .
Verif .: Revisión documental.

MDR-SEC-058 - La subcontratación en cadena de actividades de seguridad del subsistema MDR
debe requerir la autorización previa de NIMBUS Aerospace. Tipo: Subcontratación · IS.I.OR.235 ·
Verif .: Revisión documental.


### 6.9 Personal y competencia (IS.I.OR.240)

Las medidas técnicas las operan personas. Una persona sin la competencia necesaria puede anular
involuntariamente cualquier control, por lo que la formación debe ser previa al acceso y
mantenerse vigente.

MDR-SEC-059 - El personal con acceso al subsistema MDR tendrá que disponer de la
competencia en seguridad de la información adecuada a su función. Tipo: Personal · IS.I.OR.240 .
Verif .: Revisión documental.

MDR-SEC-060 - El personal ha de recibir formación en seguridad de la información antes de que
se le conceda acceso al subsistema MDR, y renovarla al menos cada 12 meses. Tipo: Personal ·
IS.I.OR.255 · Verif .: Revisión documental.

MDR-SEC-061 - El personal con acceso al subsistema MDR debe participar en las campañas
periódicas de concienciación. Tipo: Personal · IS.I.OR.240 · Verif .: Revisión documental.

MDR-SEC-062 - Deberá asignarse personal suficiente para operar y mantener las medidas de
seguridad del subsistema MDR. Tipo: Personal · IS.I.OR.240 · Verif .: Análisis.

MDR-SEC-063 - Los registros de cualificación y formación del personal tendrán que conservarse
durante la relación laboral y al menos 3 años después de su finalización. Tipo: Personal · IS.I.OR.245
· Verif .: Revisión documental.


### 6.10 Gestión de cambios (IS.I.OR.255)

Un cambio puede degradar una medida de seguridad que funcionaba. Evaluar el impacto antes de
implantar, aprobar con independencia del solicitante y dejar registro son las tres garantías mínimas
de que el sistema sigue siendo el que se evaluó.

MDR-SEC-064 - Todo cambio en el subsistema MDR deberá evaluarse respecto a su impacto en la
seguridad de la información antes de su implantación. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión
documental.

<!-- página 11 -->

MDR-SEC-065 - Los cambios en el subsistema MDR deben ser aprobados antes de su
implantación; los de bajo riesgo podrán ser aprobados por el propio solicitante. Tipo: Cambios ·
IS.I.OR.255 · Verif .: Revisión documental.

MDR-SEC-066 - Los cambios deben registrarse con su justificación, su aprobación, su fecha y su
responsable. Tipo: Cambios · IS.I.OR.255 · Verif .: Inspección.

MDR-SEC-067 - Los cambios de emergencia deben revisarse retrospectivamente en un máximo
de 5 días laborables. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión documental.

MDR-SEC-068 - Todo cambio en el subsistema MDR debe contar con un plan de marcha atrás
verificado. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión documental.

MDR-SEC-069 - Los cambios tendrán que probarse en un entorno no operativo antes de su
despliegue en el subsistema MDR. Tipo: Cambios · IS.I.OR.255 · Verif .: Prueba técnica.


#### 6.11 Arquitectura de red y bastionado (IS.I.OR.210)

La segmentación limita el alcance de un compromiso y el bastionado reduce la superficie expuesta.
Las vías de entrada desde el exterior deben ser pocas, conocidas y controladas.

MDR-SEC-070 - Se recomienda que el subsistema MDR esté segmentado respecto a las redes
corporativas. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MDR-SEC-071 - Los accesos desde redes externas deberán terminar en la DMZ; queda prohibida
la conexión directa a la zona operativa del subsistema MDR. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

MDR-SEC-072 - El mantenimiento remoto del subsistema MDR debe realizarse exclusivamente a
través de la pasarela RMG, con MFA y grabación de la sesión. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

MDR-SEC-073 - El subsistema MDR deberá disponer de una configuración de seguridad de
referencia documentada y verificada periódicamente. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

MDR-SEC-074 - El subsistema MDR debe contar con protección frente a código malicioso
actualizada. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-075 - Los soportes extraíbles tendrán que estar bloqueados por defecto en el
subsistema MDR. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-076 - El subsistema MDR debería verificar, cuando sea posible, la integridad del
software y de sus actualizaciones antes de instalarlos. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

MDR-SEC-077 - Las reglas de los cortafuegos que protegen el subsistema MDR deberán revisarse
al menos cada 12 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.


### 6.12 Gestión de vulnerabilidades (IS.I.OR.210)

Las vulnerabilidades conocidas y sin corregir son la vía de ataque más frecuente. El plazo de
corrección debe ser proporcional a la severidad y no depender de la conveniencia operativa.

MDR-SEC-078 - Ha de realizarse un análisis de vulnerabilidades del subsistema MDR al menos
cada 3 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

<!-- página 12 -->

MDR-SEC-079 - Las vulnerabilidades del subsistema MDR han de corregirse en un máximo de 15
días si su severidad es crítica, 45 días si es alta y 120 días si es media. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

MDR-SEC-080 - Ha de realizarse una prueba de seguridad independiente del subsistema MDR
antes de su entrada en servicio y tras cambios mayores. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

MDR-SEC-081 - Tendrá que mantenerse un inventario de los componentes software del
subsistema MDR, incluidos los de terceros. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MDR-SEC-082 - Ha de realizarse un seguimiento de los avisos de seguridad de fabricantes y
autoridades aplicables al subsistema MDR. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.


#### 6.13 Continuidad y copias de seguridad (IS.I.OR.210 / .220)

La capacidad de recuperación depende de disponer de copias recientes, protegidas frente al mismo
incidente que afecta a los datos originales, y cuya restauración se haya comprobado.

MDR-SEC-083 - Tendrá que realizarse una copia de seguridad diaria de los datos y de la
configuración del subsistema MDR. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MDR-SEC-084 - La restauración de las copias de seguridad del subsistema MDR debe probarse al
menos cada 6 meses. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Prueba técnica.

MDR-SEC-085 - Al menos una copia de seguridad del subsistema MDR debe conservarse fuera de
línea o en soporte inmutable. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MDR-SEC-086 - Tendrán que definirse y aprobarse los objetivos de tiempo y de punto de
recuperación del subsistema MDR. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Revisión documental.

MDR-SEC-087 - El plan de continuidad que cubre al subsistema MDR ha de probarse al menos
una vez al año. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Simulacro.


### 6.14 Protección de la información (IS.I.OR.210)

No toda la información requiere la misma protección. Clasificarla permite aplicar las medidas más
exigentes donde el daño sería mayor y controlar su salida del sistema.

MDR-SEC-088 - La información tratada por el subsistema MDR deberá clasificarse según el
esquema corporativo (Público, Interno, Confidencial, Restringido). Tipo: Tratamiento · IS.I.OR.210 ·
Verif .: Revisión documental.

MDR-SEC-089 - El acceso a los datos del subsistema MDR tendrá que limitarse según la
necesidad de conocer. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

MDR-SEC-090 - Las exportaciones de datos desde el subsistema MDR deben estar autorizadas y
quedar registradas. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-091 - Los soportes que hayan contenido información del subsistema MDR han de
eliminarse de forma segura al final de su vida útil, dejando registro de la eliminación. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

MDR-SEC-092 - No deben utilizarse datos operativos del subsistema MDR en entornos de prueba
sin anonimización previa. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

<!-- página 13 -->

MDR-SEC-093 - Los datos recibidos por el subsistema MDR desde sistemas externos tendrán que
validarse antes de su procesamiento. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-094 - El subsistema MDR tendrá que ofrecer un nivel de seguridad adecuado en todo
momento. Tipo: Tratamiento · IS.I.OR.210 · Verif .: -.


### 6.15 Medición y mejora (IS.I.OR.260)

Un sistema de gestión que no se mide no mejora. Los indicadores, las auditorías y las lecciones
aprendidas cierran el ciclo y permiten detectar las medidas que han dejado de ser eficaces.

MDR-SEC-095 - Han de definirse indicadores de eficacia de las medidas de seguridad del
subsistema MDR y revisarse al menos una vez al año. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión
documental.

MDR-SEC-096 - El subsistema MDR ha de incluirse en el programa de auditoría interna del ISMS
al menos cada 12 meses. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión documental.


### 6.16 Requisitos específicos del subsistema MDR (IS.I.OR.210)

MDR-SEC-097 - El MDR debe cifrar cada conjunto de datos de misión con una clave específica
gestionada en el módulo de seguridad. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-098 - El MDR debe registrar toda consulta y toda exportación de datos clasificados
como Restringido. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-099 - El MDR debe impedir la modificación de los datos de misión una vez cerrada la
misión. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-100 - Las exportaciones masivas de datos del MDR deberán requerir la aprobación del
propietario de la información. Tipo: Específico · IS.I.OR.210 · Verif .: Revisión documental.

MDR-SEC-101 - EI MDR deberá verificar periódicamente la integridad de los datos almacenados.
Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

MDR-SEC-102 - La eliminación de datos de misión deberá requerir autorización y dejar registro.
Tipo: Específico · IS.I.OR.210 · Verif .: Revisión documental.


## 7. Interfaces

Las interfaces del subsistema MDR y sus medidas de protección se recogen en la tabla siguiente.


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
<td>IF- MDR- 01</td>
<td>Planificación de misión (MPS)</td>
<td>TLS 1.2</td>
<td>Cuenta de servicio y certificado</td>
<td>AES- 256</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IF- MDR- 02</td>
<td>Procesado de telemetría (TLM)</td>
<td>TLS 1.3</td>
<td>Mutua por certificado</td>
<td>AES- 256</td>
<td>Confidencial</td>
</tr>
<tr>
<td>IF- MDR- 03</td>
<td>Pasarela de interfaces externas (XIG)</td>
<td>TLS 1.3</td>
<td>Mutua por certificado</td>
<td>AES- 256</td>
<td>Confidencial</td>
</tr>
</table>

<!-- página 14 -->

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
<td>Plataforma de copias de</td>
<td>TLS 1.2</td>
<td>Cuenta de servicio y</td>
<td>AES-</td>
<td>Confidencial</td>
</tr>
<tr>
<td rowspan="2">MDR- 04</td>
<td rowspan="2">seguridad</td>
<td></td>
<td>certificado</td>
<td>256</td>
<td></td>
</tr>
<tr>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td rowspan="2">IF- MDR- 05</td>
<td rowspan="2">Monitorización (SLM)</td>
<td rowspan="2">Syslog sobre TLS 1.2</td>
<td rowspan="2">Certificado de servidor</td>
<td>AES-</td>
<td rowspan="2">Interno</td>
</tr>
<tr>
<td>256</td>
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
<td>No</td>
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

El registro de riesgos resultante de la última evaluación del subsistema MDR se recoge en la tabla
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
<td>RSK- MDR- 01</td>
<td>Accesos no revocados tras una baja</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Revocación automática y revisión periódica</td>
<td>MDR-SEC- 026</td>
<td>M. Arroyo</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MDR- 02</td>
<td>Compromiso de credenciales privilegiadas</td>
<td>3</td>
<td>5</td>
<td>Bajo</td>
<td>MFA y cuentas privilegiadas nominativas</td>
<td>MDR-SEC- 023</td>
<td>F. Quiroga</td>
<td>Medio</td>
</tr>
<tr>
<td>RSK- MDR- 03</td>
<td>Incidente originado en un proveedor</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Requisitos contractuales y supervisión</td>
<td>MDR-SEC- 056</td>
<td>V. Jurado</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MDR- 04</td>
<td>Cambio que degrada una medida de seguridad</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Evaluación de impacto previa al cambio</td>
<td>MDR-SEC- 064</td>
<td>D. Ochoa</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MDR- 05</td>
<td>Interceptación de datos en tránsito</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cifrado de las comunicaciones</td>
<td>MDR-SEC- 013</td>
<td>P. Domingo</td>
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
<td>RSK- MDR- 06</td>
<td>Incidente no detectado a tiempo</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Detección de eventos y alertas</td>
<td>MDR-SEC- 043</td>
<td>K. Vidal</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MDR- 07</td>
<td>Indisponibilidad prolongada tras un incidente</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Copias de seguridad y pruebas de restauración</td>
<td>MDR-SEC- 083</td>
<td>Y. Navarro</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MDR- 08</td>
<td>Movimiento lateral desde la red corporativa</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Segmentación y denegación por defecto</td>
<td>MDR-SEC- 070</td>
<td>F. Quiroga</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MDR- 09</td>
<td>Instalación de software manipulado</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Verificación de integridad y firma</td>
<td>MDR-SEC- 076</td>
<td>S. Gallardo</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MDR- 10</td>
<td>Pérdida de registros de auditoría</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Protección y centralización de registros</td>
<td>MDR-SEC- 038</td>
<td>T. Herrero</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MDR- 11</td>
<td>Incumplimiento del plazo de notificación externa</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
<td>Esquema de reporte externo</td>
<td>MDR-SEC- 053</td>
<td>M. Arroyo</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- MDR- 12</td>
<td>Error de un operador sin formación</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Formación previa al acceso</td>
<td>MDR-SEC- 060</td>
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
<td>MDR-SEC- 003</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MDR-SEC- 004</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MDR-SEC- 006</td>
<td>Análisis</td>
<td>Integración</td>
<td>Informe de análisis aprobado por el RSI</td>
</tr>
<tr>
<td>MDR-SEC- 010</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MDR-SEC- 014</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MDR-SEC- 020</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>MDR-SEC- 024</td>
<td>Inspección</td>
<td>Diseño</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>MDR-SEC- 030</td>
<td>Inspección</td>
<td>Diseño</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>MDR-SEC- 040</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MDR-SEC- 044</td>
<td>Revisión documental</td>
<td>Diseño</td>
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
<td>MDR-SEC- 063</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MDR-SEC- 068</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MDR-SEC- 069</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MDR-SEC- 073</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>MDR-SEC- 074</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MDR-SEC- 080</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MDR-SEC- 083</td>
<td>N/A</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC- 093</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MDR-SEC- 096</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MDR-SEC- 098</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>MDR-SEC- 100</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>MDR-SEC- 102</td>
<td>Revisión documental</td>
<td>Aceptación</td>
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
<td>MDR-SEC-001 ... MDR-SEC-006</td>
<td>6</td>
</tr>
<tr>
<td>Gestión de riesgos</td>
<td>IS.I.OR.205 / .210</td>
<td>MDR-SEC-007 ... MDR-SEC-012</td>
<td>6</td>
</tr>
<tr>
<td>Criptografía y gestión de claves</td>
<td>IS.I.OR.210</td>
<td>MDR-SEC-013 ... MDR-SEC-021</td>
<td>9</td>
</tr>
<tr>
<td>Identidad y control de accesos</td>
<td>IS.I.OR.210</td>
<td>MDR-SEC-022 ... MDR-SEC-033</td>
<td>12</td>
</tr>
<tr>
<td>Registro, auditoría y conservación</td>
<td>IS.I.OR.245</td>
<td>MDR-SEC-034 ... MDR-SEC-042</td>
<td>9</td>
</tr>
<tr>
<td>Detección, respuesta y recuperación</td>
<td>IS.I.OR.220</td>
<td>MDR-SEC-043 ... MDR-SEC-052</td>
<td>10</td>
</tr>
<tr>
<td>Reporte interno y externo</td>
<td>IS.I.OR.215 / .230</td>
<td>MDR-SEC-053 ... MDR-SEC-054</td>
<td>2</td>
</tr>
<tr>
<td>Actividades contratadas a terceros</td>
<td>IS.I.OR.235</td>
<td>MDR-SEC-055 ... MDR-SEC-058</td>
<td>4</td>
</tr>
<tr>
<td>Personal y competencia</td>
<td>IS.I.OR.240</td>
<td>MDR-SEC-059 ... MDR-SEC-063</td>
<td>5</td>
</tr>
<tr>
<td>Gestión de cambios</td>
<td>IS.I.OR.255</td>
<td>MDR-SEC-064 ... MDR-SEC-069</td>
<td>6</td>
</tr>
<tr>
<td>Arquitectura de red y bastionado</td>
<td>IS.I.OR.210</td>
<td>MDR-SEC-070 ... MDR-SEC-077</td>
<td>8</td>
</tr>
<tr>
<td>Gestión de vulnerabilidades</td>
<td>IS.I.OR.210</td>
<td>MDR-SEC-078 ... MDR-SEC-082</td>
<td>5</td>
</tr>
<tr>
<td>Continuidad y copias de seguridad</td>
<td>IS.I.OR.210 / .220</td>
<td>MDR-SEC-083 ... MDR-SEC-087</td>
<td>5</td>
</tr>
<tr>
<td>Protección de la información</td>
<td>IS.I.OR.210</td>
<td>MDR-SEC-088 ... MDR-SEC-094</td>
<td>7</td>
</tr>
</table>

<!-- página 17 -->

<table>
<tr>
<th>Área</th>
<th>Cláusula Part-IS</th>
<th>Requisitos</th>
<th>N.º</th>
</tr>
<tr>
<td>Medición y mejora</td>
<td>IS.I.OR.260</td>
<td>MDR-SEC-095 ... MDR-SEC-096</td>
<td>2</td>
</tr>
<tr>
<td>Requisitos específicos</td>
<td>IS.I.OR.210</td>
<td>MDR-SEC-097 ... MDR-SEC-102</td>
<td>6</td>
</tr>
</table>


Fin del documento SRS-SEC-MDR v4.0.


---

## Figuras (descripción estructurada)

### Figura 1 (§2.3)

*Figura 1. Arquitectura y zonas de confianza del subsistema MDR.*  · página 3

![Figura 1](../figuras/SRS-SEC-MDR/Figura_1.png)

Etiquetas OCR: Usuarios · MFA · Servicio de identidad (MFA) · sesión · Pasarela DMZ · Sistemas externos · TLS · Cortafuegos · conexión directa · MDR (zona operativa) · registros (TLS) · Monitorización (SLM) · sesión grabada · Mantenimiento remoto · VPN + MFA · Pasarela RMG

### Figura 2 (§2.4)

*Figura 2. Flujo de datos del subsistema MDR.*  · página 4

![Figura 2](../figuras/SRS-SEC-MDR/Figura_2.png)

Etiquetas OCR: Origen · TLS 1.3 · Recepción y validación · Procesado MDR · TLS 1.2 · Almacenamiento (cifrado) · Exportación · TLS 1.3 · Destino

### Figura 3 (§2.5)

*Figura 3. Ciclo de vida de los accesos.*  · página 4

![Figura 3](../figuras/SRS-SEC-MDR/Figura_3.png)

Etiquetas OCR: Solicitud · Alta en IAM · Uso con MFA · Revisión periódica · Revocación
