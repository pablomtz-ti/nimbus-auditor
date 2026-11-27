---
doc_code: SRS-SEC-C2L
title: Especificación de Requisitos de Seguridad Subsistema C2L — Enlace de Mando
  y Control
subtitle: ''
version: '2.0'
tipo_documento: Especificación de requisitos de seguridad (SRS)
family: 01_especificaciones
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: C2L
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-05-05'
cutoff_date: null
n_pages: 16
is_scanned: false
file_name: Doc_006_SRS-SEC-C2L_especificacion_de_requisitos_de_seguridad_SINTETICO.pdf
sha256: 881f10c8cd317459fe504609952c2cab628624b72a787aecee00354fc8ae6773
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 99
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
- ACT-C2L-01
- ACT-C2L-02
- ACT-C2L-03
- ACT-C2L-04
- ACT-C2L-05
- ANX-SEC-SUP
- ISMS-POL-NIMBUS
- POL-SEC
- POL-SEC-003
- POL-SEC-005
- PR-SEC-012
- PR-SEC-020
- PR-SEC-025
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 1486
  cambiados: 5
  sin_palabras: 30
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- A. Ibarra
- D. Ochoa
- E. Pascual
- G. Rivas
- I. Tejada
- M. Arroyo
- P. Domingo
- R. Ferrer
- T. Herrero
- W. Lara
- X. Montiel
- Y. Navarro
---

<!-- página 1 -->

# Especificación de Requisitos de Seguridad Subsistema C2L - Enlace de Mando y Control


<table>
<tr>
<td>Documento</td>
<td>SRS-SEC-C2L</td>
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
<td>2025-10-19</td>
<td>R. Ferrer</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-01-21</td>
<td>X. Montiel</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2026-04-29</td>
<td>X. Montiel</td>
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
<td>X. Montiel</td>
<td>2026-04-29</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-05-02</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-05-05</td>
</tr>
</table>


## 1. Introducción


### 1.1 Propósito

Este documento define los requisitos de seguridad de la información aplicables al subsistema C2L
(Enlace de Mando y Control) del segmento terrestre NIMBUS-GCS. Los requisitos se derivan de la
política ISMS-POL-NIMBUS, del estándar corporativo STD-SEC-001 y del marco Part-IS, y constituyen
la base para el diseño, la implementación y la verificación de los controles de seguridad del
subsistema.

El documento se dirige a los equipos de diseño, integración, verificación y seguridad, a los
proveedores que participan en el desarrollo y el mantenimiento del subsistema y, en el marco de
las actividades de supervisión, a la autoridad competente.


### 1.2 Alcance

El alcance comprende los componentes del subsistema C2L enumerados en el apartado 2.2, sus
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
<td>C2L</td>
<td>Enlace de Mando y Control</td>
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

Los objetivos de seguridad del subsistema C2L son preservar la confidencialidad de la información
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


### 2. Descripción del subsistema


#### 2.1 Función y contexto operativo

El subsistema C2L proporciona el enlace bidireccional entre la estación de control terrestre y la
aeronave. Transporta las órdenes de mando en sentido ascendente y la telemetría de estado en
sentido descendente, sobre un enlace de radiofrecuencia principal y un enlace satelital de respaldo.

Por su función, el C2L es el activo de mayor criticidad del segmento terrestre: la pérdida de
integridad de una orden o la suplantación del enlace tienen impacto directo en la seguridad
operacional. El subsistema incluye los módems, el controlador de enlace, el módulo criptográfico y
el gestor de conmutación entre enlaces.

El C2L opera con ancho de banda limitado y latencia variable, lo que condiciona los mecanismos
criptográficos y de autenticación que pueden emplearse en el canal.

El presente capítulo es descriptivo y no establece requisitos verificables.


#### 2.2 Activos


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
<td>ACT-C2L-01</td>
<td>Controlador de enlace</td>
<td>D. Ochoa</td>
<td>Restringido</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-C2L-02</td>
<td>Módulo criptográfico del enlace</td>
<td>R. Ferrer</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-C2L-03</td>
<td>Módems RF y satelital</td>
<td>P. Domingo</td>
<td>Confidencial</td>
<td>Media</td>
</tr>
<tr>
<td>ACT-C2L-04</td>
<td>Claves de sesión y de larga duración</td>
<td>I. Tejada</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-C2L-05</td>
<td>Configuración de frecuencias</td>
<td>X. Montiel</td>
<td>Interno</td>
<td>Media</td>
</tr>
</table>


#### 2.3 Arquitectura y zonas de confianza

La arquitectura lógica del subsistema C2L y sus zonas de confianza se muestran en la figura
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

Cortafuegos

Sistemas
externos

TLS

conexión directa

C2L
(zona operativa)

registros (TLS)

Monitorización
(SLM)

sesión grabada

Mantenimiento
remoto

VPN + MFA

Pasarela RMG

Figura 1. Arquitectura y zonas de confianza del subsistema C2L.

</figure>


#### 2.4 Flujo de datos

El flujo de la información tratada por el subsistema C2L, desde su recepción hasta su exportación,
se muestra en la figura siguiente. Todos los intercambios se realizan por canales cifrados.

<!-- página 4 -->

<figure>
<figcaption>Figura 2. Flujo de datos del subsistema C2L.</figcaption>

Origen

TLS 1.3

Recepción y
validación

Procesado
C2L

TLS 1.2

Almacenamiento
(cifrado)

Exportación

TLS 1.3

Destino

</figure>


#### 2.5 Ciclo de vida de los accesos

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
subsistema C2L y el requisito principal que las mitiga.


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
<td>C2L-SEC-022</td>
</tr>
<tr>
<td>AMN- 02</td>
<td>Acceso no autorizado</td>
<td>Acceso remoto o cuentas sin revocar</td>
<td>C2L-SEC-025</td>
</tr>
<tr>
<td>AMN- 03</td>
<td>Escalada de privilegios</td>
<td>Cuentas privilegiadas mal gestionadas</td>
<td>C2L-SEC-023</td>
</tr>
<tr>
<td>AMN- 04</td>
<td>Interceptación de comunicaciones</td>
<td>Canales sin cifrar o con cifrado débil</td>
<td>C2L-SEC-013</td>
</tr>
<tr>
<td>AMN- 05</td>
<td>Manipulación de software</td>
<td>Cadena de suministro o actualización</td>
<td>C2L-SEC-074</td>
</tr>
<tr>
<td>AMN- 06</td>
<td>Código malicioso</td>
<td>Soportes extraíbles o ficheros entrantes</td>
<td>C2L-SEC-070</td>
</tr>
<tr>
<td>AMN- 07</td>
<td>Fuga de información</td>
<td>Exportaciones o interfaces externas</td>
<td>C2L-SEC-085</td>
</tr>
<tr>
<td>AMN- 08</td>
<td>Alteración de registros</td>
<td>Acceso privilegiado al almacenamiento de logs</td>
<td>C2L-SEC-034</td>
</tr>
<tr>
<td>AMN- 09</td>
<td>Explotación de vulnerabilidades</td>
<td>Componentes sin parchear</td>
<td>C2L-SEC-075</td>
</tr>
<tr>
<td>AMN- 10</td>
<td>Denegación de servicio</td>
<td>Saturación de interfaces o de red</td>
<td>C2L-SEC-067</td>
</tr>
<tr>
<td>AMN- 11</td>
<td>Error u omisión del personal</td>
<td>Falta de formación o de procedimiento</td>
<td>C2L-SEC-057</td>
</tr>
<tr>
<td>AMN- 12</td>
<td>Compromiso de un proveedor</td>
<td>Accesos o software de terceros</td>
<td>C2L-SEC-052</td>
</tr>
<tr>
<td>AMN- 13</td>
<td>Pérdida de datos</td>
<td>Fallo de almacenamiento o borrado accidental</td>
<td>C2L-SEC-080</td>
</tr>
<tr>
<td>AMN- 14</td>
<td>Cambio no autorizado</td>
<td>Modificación sin evaluación ni aprobación</td>
<td>C2L-SEC-062</td>
</tr>
</table>

<!-- página 5 -->

## 4. Parámetros de seguridad aplicables

La tabla siguiente resume los parámetros de seguridad del subsistema C2L. En caso de discrepancia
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
<td>2 horas</td>
<td>C2L-SEC- 026</td>
</tr>
<tr>
<td>Revisión de derechos de acceso</td>
<td>Cada 12 meses</td>
<td>C2L-SEC- 024</td>
</tr>
<tr>
<td>Revocación tras baja o cambio de función</td>
<td>72 horas</td>
<td>C2L-SEC- 025</td>
</tr>
<tr>
<td>Conservación de registros de auditoría</td>
<td>3 meses</td>
<td>C2L-SEC- 032</td>
</tr>
<tr>
<td>Conservación de registros del ISMS</td>
<td>5 años</td>
<td>C2L-SEC- 033</td>
</tr>
<tr>
<td>Rotación de claves criptográficas</td>
<td>Cada 12 meses</td>
<td>C2L-SEC- 017</td>
</tr>
<tr>
<td>Versión mínima de TLS</td>
<td>TLS 1.3</td>
<td>C2L-SEC- 013</td>
</tr>
<tr>
<td>Corrección de vulnerabilidades (crítica / alta / media)</td>
<td>30 / 90 / 180 días</td>
<td>C2L-SEC- 075</td>
</tr>
<tr>
<td>Frecuencia de las copias de seguridad</td>
<td>Diaria</td>
<td>C2L-SEC- 080</td>
</tr>
<tr>
<td>Prueba de restauración</td>
<td>Cada 3 meses</td>
<td>C2L-SEC- 081</td>
</tr>
<tr>
<td>Inicio de la respuesta (alta / media / baja)</td>
<td>4 h / 24 h / 72 h</td>
<td>C2L-SEC- 039</td>
</tr>
<tr>
<td>Notificación a la autoridad competente</td>
<td>Máximo 72 horas</td>
<td>C2L-SEC- 047</td>
</tr>
<tr>
<td>Revisión de la evaluación de riesgos</td>
<td>Cada 6 meses y ante cambios</td>
<td>C2L-SEC- 007</td>
</tr>
<tr>
<td>Formación en seguridad</td>
<td>Previa al acceso; renovación cada 12 meses</td>
<td>C2L-SEC- 057</td>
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

C2L-SEC-001 - El subsistema C2L deberá operarse conforme a la política de seguridad de la
información ISMS-POL-NIMBUS aprobada por la dirección. Tipo: Gobernanza · IS.I.OR.200 · Verif .:
Revisión documental.

C2L-SEC-002 - Deben estar definidas, documentadas y asignadas las funciones y
responsabilidades de seguridad de la información del personal con acceso al subsistema C2L. Tipo:
Gobernanza · IS.I.OR.200 · Verif .: Revisión documental.

C2L-SEC-003 - El subsistema C2L tendrá que figurar en el alcance documentado del ISMS, con
identificación de sus interfaces con otros sistemas y con otras organizaciones. Tipo: Gobernanza ·
IS.I.OR.200 · Verif .: Revisión documental.

C2L-SEC-004 - Tendrá que designarse un propietario del subsistema C2L, responsable de la
aplicación de las medidas de seguridad definidas en esta especificación. Tipo: Gobernanza ·
IS.I.OR.200 · Verif .: Revisión documental.

C2L-SEC-005 - Toda excepción a los requisitos de esta especificación debe ser aprobada por el
RSI, documentarse con su justificación y revisarse como máximo cada 12 meses. Tipo: Gobernanza
· IS.I.OR.200 · Verif .: Revisión documental.

C2L-SEC-006 - Los parámetros de seguridad del subsistema C2L deberán ajustarse a los valores
del estándar corporativo STD-SEC-001. Tipo: Gobernanza · IS.I.OR.200 · Verif .: Análisis.


### 6.2 Gestión de riesgos (IS.I.OR.205 / .210)

Las medidas de seguridad solo son proporcionadas si derivan de una evaluación de riesgos
actualizada. Una evaluación que no se revisa deja de reflejar el sistema real y sus amenazas, y un
riesgo sin tratamiento ni aceptación formal es un riesgo que nadie ha decidido asumir.

C2L-SEC-007 - Deberá realizarse una evaluación de riesgos de seguridad de la información del
subsistema C2L antes de su entrada en servicio, y revisarse al menos cada 6 meses y ante cambios
significativos en el sistema o en el entorno de amenazas. Tipo: Riesgo · IS.I.OR.205 · Verif .: Análisis.

C2L-SEC-008 - La evaluación de riesgos del subsistema C2L debe seguir la metodología
documentada en PR-SEC-025, de forma que sus resultados sean repetibles y comparables. Tipo:
Riesgo · IS.I.OR.205 · Verif .: Revisión documental.

C2L-SEC-009 - Tendrá que mantenerse un inventario actualizado de los activos del subsistema
C2L, con su propietario y su clasificación. Tipo: Riesgo · IS.I.OR.205 · Verif .: Inspección.

C2L-SEC-010 - La evaluación de riesgos deberá considerar las interfaces del subsistema C2L con
otras organizaciones y los riesgos derivados de ellas. Tipo: Riesgo · IS.I.OR.205 · Verif .: Análisis.

C2L-SEC-011 - El riesgo residual tras el tratamiento ha de ser aceptado formalmente por la
dirección antes de la entrada en operación del subsistema C2L. Tipo: Riesgo · IS.I.OR.210 · Verif .:
Revisión documental.

C2L-SEC-012 - La eficacia de las medidas de tratamiento debe verificarse tras su implantación y
documentarse. Tipo: Riesgo · IS.I.OR.210 · Verif .: Análisis.


### 6.3 Criptografía y gestión de claves (IS.I.OR.210)

La criptografía protege la confidencialidad de la información y, sobre todo, la integridad y la
autenticidad de las órdenes y del software. Su eficacia depende menos del algoritmo que de la
gestión de las claves: una clave mal custodiada o que no se renueva anula la protección.

C2L-SEC-013 - Las comunicaciones del subsistema C2L deberán cifrarse en tránsito mediante TLS
1.3, o un mecanismo de robustez equivalente aprobado en POL-SEC-003. Tipo: Tratamiento ·

<!-- página 7 -->

IS.I.OR.210 · Verif .: Prueba técnica.

C2L-SEC-014 - Los datos clasificados como Confidencial o Restringido almacenados por el
subsistema C2L han de cifrarse en reposo con AES-256. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

C2L-SEC-015 - El subsistema C2L deberá emplear únicamente algoritmos aprobados en POL-SEC-
003; quedan prohibidos DES, 3DES, RC4, MD5 y SHA-1. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

C2L-SEC-016 - Las claves criptográficas del subsistema C2L deberán generarse con un generador
aleatorio aprobado y custodiarse en un módulo de seguridad protegido. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-017 - Las claves criptográficas del subsistema C2L deberán renovarse al menos cada 12
meses y de inmediato ante sospecha de compromiso. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.

C2L-SEC-018 - Los certificados del subsistema C2L deberán ser emitidos por la PKI corporativa,
renovarse antes de su caducidad y permitir la verificación de su revocación. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.

C2L-SEC-019 - No deben almacenarse credenciales ni claves en claro en el código, la
configuración o los registros del subsistema C2L. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-020 - La integridad y el origen de los mensajes críticos intercambiados por el
subsistema C2L deben garantizarse mediante autenticación criptográfica. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.


### 6.4 Identidad y control de accesos (IS.I.OR.210)

La mayoría de los incidentes graves comienzan con un acceso indebido. Identidades personales,
autenticación robusta, privilegios mínimos y revocación inmediata reducen tanto la probabilidad del
acceso como su alcance, y permiten atribuir cada acción a una persona.

C2L-SEC-021 - Cada usuario del subsistema C2L debe disponer de un identificador único y
personal; quedan prohibidas las cuentas compartidas. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

C2L-SEC-022 - Todo acceso remoto y todo acceso privilegiado al subsistema C2L tendrá que
requerir autenticación multifactor (MFA). Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

C2L-SEC-023 - El acceso a las funciones del subsistema C2L ha de concederse mediante control
de acceso basado en roles (RBAC) y según el principio de mínimo privilegio. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-024 - Los derechos de acceso al subsistema C2L deberán ser revisados por su
propietario al menos cada 12 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

C2L-SEC-025 - Los accesos al subsistema C2L tendrán que revocarse en un máximo de 72 horas
tras la baja o el cambio de función del personal. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.

C2L-SEC-026 - Las sesiones interactivas del subsistema C2L deberán bloquearse
automáticamente tras 2 horas de inactividad. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba
técnica.

<!-- página 8 -->

C2L-SEC-027 - Ha de aplicarse segregación de funciones: quien solicita un acceso al subsistema
C2L no podrá aprobarlo. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

C2L-SEC-028 - Las cuentas de servicio del subsistema C2L deberán estar inventariadas, tener un
propietario y no permitir el inicio de sesión interactivo. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

C2L-SEC-029 - Los accesos de terceros al subsistema C2L deben estar limitados en el tiempo, ser
aprobados por el propietario y estar supervisados. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.

C2L-SEC-030 - Toda alta o modificación de acceso al subsistema C2L tendrá que tramitarse
mediante solicitud aprobada conforme a PR-SEC-020. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.


### 6.5 Registro, auditoría y conservación (IS.I.OR.245)

Los registros son a la vez el medio de detección y la evidencia del funcionamiento del sistema de
gestión. Solo cumplen ambas funciones si son completos, íntegros y se conservan durante el
periodo exigido.

C2L-SEC-031 - El subsistema C2L debería registrar, en la medida de lo posible, los intentos de
acceso. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

C2L-SEC-032 - Los registros de auditoría del subsistema C2L han de conservarse durante un
mínimo de 3 meses. Tipo: Registros · IS.I.OR.245 · Verif .: Inspección.

C2L-SEC-033 - Los registros del ISMS asociados al subsistema C2L (evaluaciones de riesgos,
incidentes, cambios y aprobaciones) han de conservarse durante un mínimo de 5 años. Tipo:
Registros · IS.I.OR.245 · Verif .: Revisión documental.

C2L-SEC-034 - Los registros de auditoría deben protegerse frente a modificación o borrado no
autorizados; los administradores del subsistema C2L no deben tener capacidad de alterarlos. Tipo:
Registros · IS.I.OR.245 · Verif .: Prueba técnica.

C2L-SEC-035 - Los registros del subsistema C2L deberán revisarse de forma periódica y generar
alertas para los eventos definidos en POL-SEC-005. Tipo: Registros · IS.I.OR.245 · Verif .: Revisión
documental.

C2L-SEC-036 - Los registros del subsistema C2L deben emplear un formato estructurado que
permita su correlación con los de otros sistemas. Tipo: Registros · IS.I.OR.245 · Verif .: Inspección.


### 6.6 Detección, respuesta y recuperación (IS.I.OR.220)

Ninguna medida preventiva es infalible. La organización debe ser capaz de detectar un incidente,
responder a tiempo y, de forma expresa, recuperar la operación segura; la recuperación es una
exigencia propia y no una consecuencia automática de la respuesta.

C2L-SEC-037 - El subsistema C2L tendrá que disponer de medios para detectar eventos de
seguridad y comportamientos anómalos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

C2L-SEC-038 - Los incidentes que afecten al subsistema C2L tendrán que clasificarse según su
impacto en la seguridad operacional, conforme a la tabla de severidad de STD-SEC-001. Tipo:
Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

C2L-SEC-039 - La respuesta a incidentes del subsistema C2L tendrá que iniciarse conforme a PR-
SEC-012 en un máximo de 4 horas para severidad alta, 24 horas para severidad media y 72 horas
para severidad baja. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

<!-- página 9 -->

C2L-SEC-040 - Han de existir medios y procedimientos de recuperación que permitan restablecer
la operación segura del subsistema C2L tras un incidente, con objetivos de tiempo de recuperación
definidos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

C2L-SEC-041 - Deben preservarse las evidencias de los incidentes del subsistema C2L para su
análisis posterior. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

C2L-SEC-042 - Para los incidentes de severidad alta y media ha de documentarse un análisis de
causa raíz. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

C2L-SEC-043 - Debe realizarse al menos un simulacro anual de respuesta a incidentes que
incluya al subsistema C2L. Tipo: Incidentes · IS.I.OR.220 . Verif .: Simulacro.

C2L-SEC-044 - Las alertas de seguridad del subsistema C2L deberán notificarse al personal
responsable en un máximo de 15 minutos desde su generación. Tipo: Incidentes · IS.I.OR.220 ·
Verif .: Prueba técnica.

C2L-SEC-045 - El subsistema C2L debe cumplir además las condiciones de detección establecidas
en C2L-SEC-941. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.


### 6.7 Reporte interno y externo (IS.I.OR.215 / .230)

La información sobre incidentes y vulnerabilidades solo es útil si llega a quien puede actuar. El
reporte interno alimenta la gestión de riesgos; el externo permite a la autoridad valorar el impacto
sobre la seguridad aérea, y por eso está sujeto a un plazo máximo.

C2L-SEC-046 - Todo evento de seguridad detectado en el subsistema C2L debe comunicarse al
RSI mediante el esquema de reporte interno. Tipo: Reporte · IS.I.OR.215 · Verif .: Revisión
documental.

C2L-SEC-047 - Los incidentes y vulnerabilidades del subsistema C2L que puedan representar un
riesgo significativo para la seguridad aérea tendrán que notificarse a la autoridad competente lo
antes posible y, en todo caso, en un máximo de 72 horas desde su conocimiento. Tipo: Reporte ·
IS.I.OR.230 · Verif .: Revisión documental.

C2L-SEC-048 - Tras la notificación inicial debe remitirse a la autoridad competente un informe de
seguimiento con las medidas adoptadas. Tipo: Reporte · IS.I.OR.230 · Verif .: Revisión documental.

C2L-SEC-049 - El esquema de reporte interno deberá proteger la identidad de la persona que
notifica. Tipo: Reporte · IS.I.OR.215 · Verif .: Revisión documental.

C2L-SEC-050 - Los eventos notificados por proveedores u otras organizaciones que afecten al
subsistema C2L tendrán que incorporarse al esquema de reporte interno. Tipo: Reporte · IS.I.OR.215
· Verif .: Revisión documental.


### 6.8 Actividades contratadas a terceros (IS.I.OR.235)

Contratar una actividad no traslada la responsabilidad sobre ella. Los riesgos del proveedor pasan a
ser riesgos propios, de modo que deben quedar recogidos en el contrato y supervisarse durante
toda la relación.

C2L-SEC-051 - Cuando actividades de seguridad del subsistema C2L se contraten a terceros,
NIMBUS Aerospace deberá mantener la responsabilidad sobre ellas y supervisar su ejecución. Tipo:
Subcontratación · IS.I.OR.235 · Verif .: Revisión documental.

C2L-SEC-052 - Los contratos con proveedores que traten información del subsistema C2L
deberán incluir los requisitos del anexo de seguridad ANX-SEC-SUP. Tipo: Subcontratación ·
IS.I.OR.215 · Verif .: Revisión documental.

<!-- página 10 -->

C2L-SEC-053 - Los proveedores tendrán que notificar a NIMBUS Aerospace los incidentes que
afecten al subsistema C2L en un máximo de 24 horas. Tipo: Subcontratación · IS.I.OR.235 · Verif .:
Revisión documental.

C2L-SEC-054 - La subcontratación en cadena de actividades de seguridad del subsistema C2L
tendrá que requerir la autorización previa de NIMBUS Aerospace. Tipo: Subcontratación · IS.I.OR.235
· Verif .: Revisión documental.

C2L-SEC-055 - La seguridad de cada proveedor debe evaluarse antes de la contratación y al
menos cada 12 meses. Tipo: Subcontratación · IS.I.OR.235 · Verif .: Revisión documental.


### 6.9 Personal y competencia (IS.I.OR.240)

Las medidas técnicas las operan personas. Una persona sin la competencia necesaria puede anular
involuntariamente cualquier control, por lo que la formación debe ser previa al acceso y
mantenerse vigente.

C2L-SEC-056 - El personal con acceso al subsistema C2L tendrá que disponer de la competencia
en seguridad de la información adecuada a su función. Tipo: Personal · IS.I.OR.240 · Verif .: Revisión
documental.

C2L-SEC-057 - El personal ha de recibir formación en seguridad de la información antes de que se
le conceda acceso al subsistema C2L, y renovarla al menos cada 12 meses. Tipo: Personal ·
IS.I.OR.240 · Verif .: Revisión documental.

C2L-SEC-058 - El personal con acceso al subsistema C2L tendrá que participar en las campañas
periódicas de concienciación. Tipo: Personal · IS.I.OR.240 · Verif .: Revisión documental.

C2L-SEC-059 - Ha de asignarse personal suficiente para operar y mantener las medidas de
seguridad del subsistema C2L. Tipo: Personal · IS.I.OR.240 · Verif .: Análisis.

C2L-SEC-060 - Los registros de cualificación y formación del personal deberán conservarse
durante la relación laboral y al menos 3 años después de su finalización. Tipo: Personal · IS.I.OR.245
· Verif .: Revisión documental.

C2L-SEC-061 - Los operadores de un mismo turno podrán compartir una cuenta del subsistema
C2L para agilizar los relevos. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.


### 6.10 Gestión de cambios (IS.I.OR.255)

Un cambio puede degradar una medida de seguridad que funcionaba. Evaluar el impacto antes de
implantar, aprobar con independencia del solicitante y dejar registro son las tres garantías mínimas
de que el sistema sigue siendo el que se evaluó.

C2L-SEC-062 - Todo cambio en el subsistema C2L tendrá que evaluarse respecto a su impacto en
la seguridad de la información una vez implantado. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión
documental.

C2L-SEC-063 - Los cambios en el subsistema C2L han de ser aprobados, antes de su
implantación, por una persona distinta de quien los solicita. Tipo: Cambios · IS.I.OR.255 · Verif .:
Revisión documental.

C2L-SEC-064 - Los cambios han de registrarse con su justificación, su aprobación, su fecha y su
responsable. Tipo: Cambios · IS.I.OR.255 · Verif .: Inspección.

C2L-SEC-065 - Los cambios de emergencia tendrán que revisarse retrospectivamente en un
máximo de 2 días laborables. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión documental.

<!-- página 11 -->

C2L-SEC-066 - Los cambios han de probarse en un entorno no operativo antes de su despliegue
en el subsistema C2L. Tipo: Cambios · IS.I.OR.255 · Verif .: Prueba técnica.


#### 6.11 Arquitectura de red y bastionado (IS.I.OR.210)

La segmentación limita el alcance de un compromiso y el bastionado reduce la superficie expuesta.
Las vías de entrada desde el exterior deben ser pocas, conocidas y controladas.

C2L-SEC-067 - Se recomienda que el subsistema C2L esté segmentado respecto a las redes
corporativas. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-068 - Los accesos desde redes externas tendrán que terminar en la DMZ; queda
prohibida la conexión directa a la zona operativa del subsistema C2L. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-069 - El mantenimiento remoto del subsistema C2L debe realizarse exclusivamente a
través de la pasarela RMG, con MFA y grabación de la sesión. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

C2L-SEC-070 - El subsistema C2L ha de disponer de una configuración de seguridad de referencia
documentada y verificada periódicamente. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-071 - En el subsistema C2L deberán deshabilitarse los servicios, puertos y protocolos
que no sean necesarios. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-072 - El subsistema C2L deberá contar con protección frente a código malicioso
actualizada. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

C2L-SEC-073 - Los soportes extraíbles tendrán que estar bloqueados por defecto en el
subsistema C2L. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

C2L-SEC-074 - El subsistema C2L debe verificar la integridad y la autenticidad del software y de
sus actualizaciones antes de instalarlos. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.


#### 6.12 Gestión de vulnerabilidades (IS.I.OR.210)

Las vulnerabilidades conocidas y sin corregir son la vía de ataque más frecuente. El plazo de
corrección debe ser proporcional a la severidad y no depender de la conveniencia operativa.

C2L-SEC-075 - Las vulnerabilidades del subsistema C2L deberán corregirse en un máximo de 5
días si su severidad es crítica, 21 días si es alta y 60 días si es media. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

C2L-SEC-076 - Los sistemas externos podrán conectarse directamente a la zona operativa del
subsistema C2L cuando los requisitos de latencia lo aconsejen. Tipo: Tratamiento · IS.I.OR.210 .
Verif .: Revisión documental.

C2L-SEC-077 - Ha de realizarse una prueba de seguridad independiente del subsistema C2L
antes de su entrada en servicio y tras cambios mayores. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

C2L-SEC-078 - Deberá mantenerse un inventario de los componentes software del subsistema
C2L, incluidos los de terceros. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-079 - Los componentes del subsistema C2L sin soporte del fabricante han de contar con
un plan de sustitución o con medidas compensatorias aprobadas por el RSI. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

<!-- página 12 -->

##### 6.13 Continuidad y copias de seguridad (IS.I.OR.210 / .220)

La capacidad de recuperación depende de disponer de copias recientes, protegidas frente al mismo
incidente que afecta a los datos originales, y cuya restauración se haya comprobado.

C2L-SEC-080 - Debe realizarse una copia de seguridad diaria de los datos y de la configuración
del subsistema C2L. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-081 - La restauración de las copias de seguridad del subsistema C2L deberá probarse al
menos cada 3 meses. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Prueba técnica.

C2L-SEC-082 - Ante la pérdida de una función de seguridad, el subsistema C2L deberá pasar a un
modo degradado seguro. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

C2L-SEC-083 - El plan de continuidad que cubre al subsistema C2L tendrá que probarse al menos
una vez al año. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Simulacro.

C2L-SEC-084 - El subsistema C2L tendrá que proteger la información de la mejor manera posible.
Tipo: Tratamiento · IS.I.OR.210 · Verif .: -.


### 6.14 Protección de la información (IS.I.OR.210)

No toda la información requiere la misma protección. Clasificarla permite aplicar las medidas más
exigentes donde el daño sería mayor y controlar su salida del sistema.

C2L-SEC-085 - La información tratada por el subsistema C2L ha de clasificarse según el esquema
corporativo (Público, Interno, Confidencial, Restringido). Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.

C2L-SEC-086 - La información exportada desde el subsistema C2L tendrá que etiquetarse con su
nivel de clasificación. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-087 - El acceso a los datos del subsistema C2L tendrá que limitarse según la necesidad
de conocer. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-088 - Las exportaciones de datos desde el subsistema C2L han de estar autorizadas y
quedar registradas. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

C2L-SEC-089 - Los soportes que hayan contenido información del subsistema C2L deberán
eliminarse de forma segura al final de su vida útil, dejando registro de la eliminación. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

C2L-SEC-090 - No deberán utilizarse datos operativos del subsistema C2L en entornos de prueba
sin anonimización previa. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

C2L-SEC-091 - Los datos recibidos por el subsistema C2L desde sistemas externos deben
validarse antes de su procesamiento. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.


### 6.15 Medición y mejora (IS.I.OR.260)

Un sistema de gestión que no se mide no mejora. Los indicadores, las auditorías y las lecciones
aprendidas cierran el ciclo y permiten detectar las medidas que han dejado de ser eficaces.

C2L-SEC-092 - Han de definirse indicadores de eficacia de las medidas de seguridad del
subsistema C2L y revisarse al menos una vez al año. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión
documental.

<!-- página 13 -->

C2L-SEC-093 - El subsistema C2L ha de incluirse en el programa de auditoría interna del ISMS al
menos cada 9 meses. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión documental.


### 6.16 Requisitos específicos del subsistema C2L (IS.I.OR.210)

C2L-SEC-094 - El C2L debe autenticar criptográficamente cada orden de mando antes de
transmitirla a la aeronave. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

C2L-SEC-095 - El C2L debe detectar interferencias e intentos de suplantación del enlace y alertar
al operador en un máximo de 5 segundos. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

C2L-SEC-096 - El C2L ha de conmutar al enlace de respaldo sin pérdida de la autenticación de la
sesión. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

C2L-SEC-097 - El C2L debe rechazar las órdenes repetidas o fuera de secuencia. Tipo: Específico ·
IS.I.OR.210 · Verif .: Prueba técnica.

C2L-SEC-098 - Ante la pérdida de ambos enlaces, el C2L ha de notificar al operador y activar el
procedimiento de contingencia definido. Tipo: Específico · IS.I.OR.210 · Verif .: Simulacro.

C2L-SEC-099 - Las frecuencias y los parámetros del enlace tendrán que tratarse como
información de nivel Restringido. Tipo: Específico · IS.I.OR.210 · Verif .: Revisión documental.


## 7. Interfaces

Las interfaces del subsistema C2L y sus medidas de protección se recogen en la tabla siguiente.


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
<td rowspan="3">Aeronave (enlace RF)</td>
<td>Propietario sobre</td>
<td>Mutua por certificado</td>
<td>AES-</td>
<td>Restringido</td>
</tr>
<tr>
<td>C2L-</td>
<td>RF</td>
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
</tr>
<tr>
<td>IF-</td>
<td rowspan="3">Aeronave (enlace SATCOM)</td>
<td rowspan="3">IP sobre SATCOM</td>
<td rowspan="3">Mutua por certificado</td>
<td>AES-</td>
<td rowspan="2">Restringido</td>
</tr>
<tr>
<td>C2L-</td>
<td>256</td>
</tr>
<tr>
<td>02</td>
<td></td>
<td></td>
</tr>
<tr>
<td>IF-</td>
<td rowspan="2">Consolas de operador (OPC)</td>
<td>TLS 1.3</td>
<td rowspan="3">Mutua por certificado</td>
<td>AES-</td>
<td rowspan="2">Confidencial</td>
</tr>
<tr>
<td>C2L-</td>
<td></td>
<td>256</td>
</tr>
<tr>
<td>03</td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>IF-</td>
<td rowspan="3">Procesado de telemetría (TLM)</td>
<td rowspan="3">TLS 1.3</td>
<td rowspan="3">Mutua por certificado</td>
<td>AES-</td>
<td rowspan="3">Confidencial</td>
</tr>
<tr>
<td>C2L-</td>
<td>256</td>
</tr>
<tr>
<td>04</td>
<td></td>
</tr>
<tr>
<td>IF-</td>
<td rowspan="3">Monitorización (SLM)</td>
<td>Syslog sobre TLS</td>
<td>Certificado de</td>
<td>AES-</td>
<td>Interno</td>
</tr>
<tr>
<td>C2L-</td>
<td>1.2</td>
<td>servidor</td>
<td>256</td>
<td></td>
</tr>
<tr>
<td>05</td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>IF-</td>
<td rowspan="3">Servicio de actualización (SUS)</td>
<td rowspan="3">TLS 1.3</td>
<td rowspan="3">Mutua por certificado</td>
<td>AES-</td>
<td rowspan="3">Confidencial</td>
</tr>
<tr>
<td>C2L-</td>
<td>256</td>
</tr>
<tr>
<td>06</td>
<td></td>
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

El registro de riesgos resultante de la última evaluación del subsistema C2L se recoge en la tabla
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
<td>RSK- C2L- 01</td>
<td>Indisponibilidad prolongada tras un incidente</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Copias de seguridad y pruebas de restauración</td>
<td>C2L-SEC- 080</td>
<td>D. Ochoa</td>
<td>Alto</td>
</tr>
<tr>
<td>RSK- C2L- 02</td>
<td>Compromiso de credenciales privilegiadas</td>
<td>3</td>
<td>5</td>
<td>Alto</td>
<td>MFA y cuentas privilegiadas nominativas</td>
<td>C2L-SEC- 022</td>
<td>G. Rivas</td>
<td>Medio</td>
</tr>
<tr>
<td>RSK- C2L- 03</td>
<td>Uso de claves caducadas o comprometidas</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Rotación periódica de claves</td>
<td>C2L-SEC- 017</td>
<td>I. Tejada</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- C2L- 04</td>
<td>Incumplimiento del plazo de notificación externa</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
<td>Esquema de reporte externo</td>
<td>C2L-SEC- 046</td>
<td>Y. Navarro</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- C2L- 05</td>
<td>Cambio que degrada una medida de seguridad</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Evaluación de impacto previa al cambio</td>
<td>C2L-SEC- 062</td>
<td>X. Montiel</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- C2L- 06</td>
<td>Pérdida de registros de auditoría</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Protección y centralización de registros</td>
<td>C2L-SEC- 034</td>
<td>T. Herrero</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- C2L- 07</td>
<td>Movimiento lateral desde la red corporativa</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Segmentación y denegación por defecto</td>
<td>C2L-SEC- 067</td>
<td>G. Rivas</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- C2L- 08</td>
<td>Explotación de una vulnerabilidad conocida</td>
<td>4</td>
<td>4</td>
<td>Alto</td>
<td>Parcheo en plazo según severidad</td>
<td>C2L-SEC- 075</td>
<td>A. Ibarra</td>
<td>Medio</td>
</tr>
<tr>
<td>RSK- C2L- 09</td>
<td>Instalación de software manipulado</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Verificación de integridad y firma</td>
<td>C2L-SEC- 074</td>
<td>W. Lara</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- C2L- 10</td>
<td>Interceptación de datos en tránsito</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cifrado de las comunicaciones</td>
<td>C2L-SEC- 013</td>
<td>X. Montiel</td>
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
<td>RSK-</td>
<td>Error de un operador</td>
<td>3</td>
<td>3</td>
<td rowspan="2">Medio</td>
<td>Formación previa al</td>
<td>C2L-SEC-</td>
<td>Y. Navarro</td>
<td>Bajo</td>
</tr>
<tr>
<td>C2L-</td>
<td>sin formación</td>
<td></td>
<td></td>
<td>acceso</td>
<td>057</td>
<td></td>
<td></td>
</tr>
<tr>
<td>11</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
</tr>
<tr>
<td>RSK-</td>
<td>Reutilización de</td>
<td>1</td>
<td>4</td>
<td rowspan="3">Bajo</td>
<td>Eliminación segura</td>
<td>C2L-SEC-</td>
<td>I. Tejada</td>
<td>Bajo</td>
</tr>
<tr>
<td>C2L-</td>
<td>soportes con</td>
<td></td>
<td rowspan="2"></td>
<td rowspan="2">de soportes</td>
<td>089</td>
<td rowspan="2"></td>
<td></td>
</tr>
<tr>
<td>12</td>
<td>información</td>
<td></td>
<td></td>
<td></td>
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
<td>C2L-SEC- 001</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>C2L-SEC- 004</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>C2L-SEC- 005</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>C2L-SEC- 007</td>
<td>Análisis</td>
<td>Aceptación</td>
<td>Informe de análisis aprobado por el RSI</td>
</tr>
<tr>
<td>C2L-SEC- 008</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>C2L-SEC- 010</td>
<td>Análisis</td>
<td>Integración</td>
<td>Informe de análisis aprobado por el RSI</td>
</tr>
<tr>
<td>C2L-SEC- 036</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>C2L-SEC- 043</td>
<td>Simulacro</td>
<td>Aceptación</td>
<td>Simulacro realizado con resultado satisfactorio</td>
</tr>
<tr>
<td>C2L-SEC- 044</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>C2L-SEC- 046</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>C2L-SEC- 047</td>
<td>Revisión documental</td>
<td>Diseño</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>C2L-SEC- 060</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>C2L-SEC- 066</td>
<td>Prueba técnica</td>
<td>Integración</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>C2L-SEC- 071</td>
<td>Inspección</td>
<td>Integración</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>C2L-SEC- 073</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>C2L-SEC- 079</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>C2L-SEC- 080</td>
<td>Inspección</td>
<td>Integración</td>
<td>Configuración conforme a la referencia</td>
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
<td>C2L-SEC- 086</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>C2L-SEC- 088</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>C2L-SEC- 090</td>
<td>Inspección</td>
<td>Diseño</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>C2L-SEC- 093</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>C2L-SEC- 095</td>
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
<td>C2L-SEC-001 ... C2L-SEC-006</td>
<td>6</td>
</tr>
<tr>
<td>Gestión de riesgos</td>
<td>IS.I.OR.205 / .210</td>
<td>C2L-SEC-007 ... C2L-SEC-012</td>
<td>6</td>
</tr>
<tr>
<td>Criptografía y gestión de claves</td>
<td>IS.I.OR.210</td>
<td>C2L-SEC-013 ... C2L-SEC-020</td>
<td>8</td>
</tr>
<tr>
<td>Identidad y control de accesos</td>
<td>IS.I.OR.210</td>
<td>C2L-SEC-021 ... C2L-SEC-030</td>
<td>10</td>
</tr>
<tr>
<td>Registro, auditoría y conservación</td>
<td>IS.I.OR.245</td>
<td>C2L-SEC-031 ... C2L-SEC-036</td>
<td>6</td>
</tr>
<tr>
<td>Detección, respuesta y recuperación</td>
<td>IS.I.OR.220</td>
<td>C2L-SEC-037 ... C2L-SEC-045</td>
<td>9</td>
</tr>
<tr>
<td>Reporte interno y externo</td>
<td>IS.I.OR.215 / .230</td>
<td>C2L-SEC-046 ... C2L-SEC-050</td>
<td>5</td>
</tr>
<tr>
<td>Actividades contratadas a terceros</td>
<td>IS.I.OR.235</td>
<td>C2L-SEC-051 ... C2L-SEC-055</td>
<td>5</td>
</tr>
<tr>
<td>Personal y competencia</td>
<td>IS.I.OR.240</td>
<td>C2L-SEC-056 ... C2L-SEC-061</td>
<td>6</td>
</tr>
<tr>
<td>Gestión de cambios</td>
<td>IS.I.OR.255</td>
<td>C2L-SEC-062 ... C2L-SEC-066</td>
<td>5</td>
</tr>
<tr>
<td>Arquitectura de red y bastionado</td>
<td>IS.I.OR.210</td>
<td>C2L-SEC-067 ... C2L-SEC-074</td>
<td>8</td>
</tr>
<tr>
<td>Gestión de vulnerabilidades</td>
<td>IS.I.OR.210</td>
<td>C2L-SEC-075 ... C2L-SEC-079</td>
<td>5</td>
</tr>
<tr>
<td>Continuidad y copias de seguridad</td>
<td>IS.I.OR.210 / .220</td>
<td>C2L-SEC-080 ... C2L-SEC-084</td>
<td>5</td>
</tr>
<tr>
<td>Protección de la información</td>
<td>IS.I.OR.210</td>
<td>C2L-SEC-085 ... C2L-SEC-091</td>
<td>7</td>
</tr>
<tr>
<td>Medición y mejora</td>
<td>IS.I.OR.260</td>
<td>C2L-SEC-092 ... C2L-SEC-093</td>
<td>2</td>
</tr>
<tr>
<td>Requisitos específicos</td>
<td>IS.I.OR.210</td>
<td>C2L-SEC-094 ... C2L-SEC-099</td>
<td>6</td>
</tr>
</table>


---

## Figuras (descripción estructurada)

### Figura 1 (§2.3)

*Figura 1. Arquitectura y zonas de confianza del subsistema C2L.*  · página 3

![Figura 1](../figuras/SRS-SEC-C2L/Figura_1.png)

Etiquetas OCR: Usuarios · MFA · Servicio de identidad (MFA) · sesión · Pasarela DMZ · Cortafuegos · Sistemas externos · TLS · conexión directa · C2L (zona operativa) · registros (TLS) · Monitorización (SLM) · sesión grabada · Mantenimiento remoto · VPN + MFA · Pasarela RMG

### Figura 2 (§2.4)

*Figura 2. Flujo de datos del subsistema C2L.*  · página 4

![Figura 2](../figuras/SRS-SEC-C2L/Figura_2.png)

Etiquetas OCR: Origen · TLS 1.3 · Recepción y validación · Procesado C2L · TLS 1.2 · Almacenamiento (cifrado) · Exportación · TLS 1.3 · Destino

### Figura 3 (§2.5)

*Figura 3. Ciclo de vida de los accesos.*  · página 4

![Figura 3](../figuras/SRS-SEC-C2L/Figura_3.png)

Etiquetas OCR: Solicitud · Alta en IAM · Uso con MFA · Revisión periódica · Revocación
