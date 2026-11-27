---
doc_code: SRS-SEC-SUS
title: Especificación de Requisitos de Seguridad Subsistema SUS — Servicio de Actualización
  de Software
subtitle: ''
version: '2.0'
tipo_documento: Especificación de requisitos de seguridad (SRS)
family: 01_especificaciones
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: SUS
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-04-10'
cutoff_date: null
n_pages: 16
is_scanned: false
file_name: Doc_015_SRS-SEC-SUS_especificacion_de_requisitos_de_seguridad_SINTETICO.pdf
sha256: efa3060c648db3463cddaace211e567ba3c6d93182618ed2ce55e2d6e65357ef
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
- ACT-SUS-01
- ACT-SUS-02
- ACT-SUS-03
- ACT-SUS-04
- ACT-SUS-05
- ANX-SEC-SUP
- ISMS-POL-NIMBUS
- POL-SEC-003
- POL-SEC-005
- PR-SEC-012
- PR-SEC-020
- PR-SEC-024
- PR-SEC-025
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 1435
  cambiados: 10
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
- G. Rivas
- J. Uriarte
- K. Vidal
- L. Zabala
- M. Arroyo
- O. Cifuentes
- R. Ferrer
- S. Gallardo
- X. Montiel
- Z. Olmedo
---

<!-- página 1 -->

# Especificación de Requisitos de Seguridad Subsistema SUS - Servicio de Actualización de Software


<table>
<tr>
<td>Documento</td>
<td>SRS-SEC-SUS</td>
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
<td>2025-09-14</td>
<td>G. Rivas</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-12-27</td>
<td>S. Gallardo</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2026-04-04</td>
<td>L. Zabala</td>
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
<td>L. Zabala</td>
<td>2026-04-04</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-04-07</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-04-10</td>
</tr>
</table>


## 1. Introducción


### 1.1 Propósito

Este documento define los requisitos de seguridad de la información aplicables al subsistema SUS
(Servicio de Actualización de Software) del segmento terrestre NIMBUS-GCS. Los requisitos se
derivan de la política ISMS-POL-NIMBUS, del estándar corporativo STD-SEC-001 y del marco Part-IS,
y constituyen la base para el diseño, la implementación y la verificación de los controles de
seguridad del subsistema.

El documento se dirige a los equipos de diseño, integración, verificación y seguridad, a los
proveedores que participan en el desarrollo y el mantenimiento del subsistema y, en el marco de
las actividades de supervisión, a la autoridad competente.


### 1.2 Alcance

El alcance comprende los componentes del subsistema SUS enumerados en el apartado 2.2, sus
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
<td>SUS</td>
<td>Servicio de Actualización de Software</td>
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

Los objetivos de seguridad del subsistema SUS son preservar la confidencialidad de la información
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

El subsistema SUS distribuye las actualizaciones de software y de configuración a los subsistemas
del segmento terrestre y prepara los paquetes destinados a la aeronave.

La cadena de actualización es un vector de ataque de alto impacto: un paquete manipulado se
instalaría con los máximos privilegios. Los objetivos prioritarios son la autenticidad de los paquetes,
el control de su aprobación y la capacidad de marcha atrás.

El subsistema incluye el repositorio de paquetes, el servicio de firma, el orquestador de despliegues
y el entorno de preproducción.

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
<td>ACT-SUS-01</td>
<td>Repositorio de paquetes</td>
<td>O. Cifuentes</td>
<td>Restringido</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-SUS-02</td>
<td>Servicio y claves de firma</td>
<td>B. Lozano</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-SUS-03</td>
<td>Orquestador de despliegues</td>
<td>C. Medrano</td>
<td>Confidencial</td>
<td>Media</td>
</tr>
<tr>
<td>ACT-SUS-04</td>
<td>Entorno de preproducción</td>
<td>X. Montiel</td>
<td>Confidencial</td>
<td>Alta</td>
</tr>
<tr>
<td>ACT-SUS-05</td>
<td>Inventario de versiones</td>
<td>S. Gallardo</td>
<td>Interno</td>
<td>Media</td>
</tr>
</table>


#### 2.3 Arquitectura y zonas de confianza

La arquitectura lógica del subsistema SUS y sus zonas de confianza se muestran en la figura
siguiente. Los accesos de usuario se autentican en el servicio de identidad, el mantenimiento
remoto se canaliza por la pasarela RMG y los intercambios con sistemas externos terminan en la
DMZ.


<figure>
<figcaption>Figura 1. Arquitectura y zonas de confianza del subsistema SUS.</figcaption>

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

SUS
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


#### 2.4 Flujo de datos

El flujo de la información tratada por el subsistema SUS, desde su recepción hasta su exportación,
se muestra en la figura siguiente. Todos los intercambios se realizan por canales cifrados.

<!-- página 4 -->

<figure>
<figcaption>Figura 2. Flujo de datos del subsistema SUS.</figcaption>

Origen

TLS 1.3

Recepción y
validación

Procesado
SUS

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
subsistema SUS y el requisito principal que las mitiga.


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
<td>SUS-SEC-022</td>
</tr>
<tr>
<td>AMN- 02</td>
<td>Acceso no autorizado</td>
<td>Acceso remoto o cuentas sin revocar</td>
<td>SUS-SEC-025</td>
</tr>
<tr>
<td>AMN- 03</td>
<td>Escalada de privilegios</td>
<td>Cuentas privilegiadas mal gestionadas</td>
<td>SUS-SEC-023</td>
</tr>
<tr>
<td>AMN- 04</td>
<td>Interceptación de comunicaciones</td>
<td>Canales sin cifrar o con cifrado débil</td>
<td>SUS-SEC-012</td>
</tr>
<tr>
<td>AMN- 05</td>
<td>Manipulación de software</td>
<td>Cadena de suministro o actualización</td>
<td>SUS-SEC-070</td>
</tr>
<tr>
<td>AMN- 06</td>
<td>Código malicioso</td>
<td>Soportes extraíbles o ficheros entrantes</td>
<td>SUS-SEC-067</td>
</tr>
<tr>
<td>AMN- 07</td>
<td>Fuga de información</td>
<td>Exportaciones o interfaces externas</td>
<td>SUS-SEC-084</td>
</tr>
<tr>
<td>AMN- 08</td>
<td>Alteración de registros</td>
<td>Acceso privilegiado al almacenamiento de logs</td>
<td>SUS-SEC-035</td>
</tr>
<tr>
<td>AMN- 09</td>
<td>Explotación de vulnerabilidades</td>
<td>Componentes sin parchear</td>
<td>SUS-SEC-076</td>
</tr>
<tr>
<td>AMN- 10</td>
<td>Denegación de servicio</td>
<td>Saturación de interfaces o de red</td>
<td>SUS-SEC-064</td>
</tr>
<tr>
<td>AMN- 11</td>
<td>Error u omisión del personal</td>
<td>Falta de formación o de procedimiento</td>
<td>SUS-SEC-057</td>
</tr>
<tr>
<td>AMN- 12</td>
<td>Compromiso de un proveedor</td>
<td>Accesos o software de terceros</td>
<td>SUS-SEC-051</td>
</tr>
<tr>
<td>AMN- 13</td>
<td>Pérdida de datos</td>
<td>Fallo de almacenamiento o borrado accidental</td>
<td>SUS-SEC-080</td>
</tr>
<tr>
<td>AMN- 14</td>
<td>Cambio no autorizado</td>
<td>Modificación sin evaluación ni aprobación</td>
<td>SUS-SEC-060</td>
</tr>
</table>

<!-- página 5 -->

## 4. Parámetros de seguridad aplicables

La tabla siguiente resume los parámetros de seguridad del subsistema SUS. En caso de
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
<td>60 minutos</td>
<td>SUS-SEC- 026</td>
</tr>
<tr>
<td>Revisión de derechos de acceso</td>
<td>Cada 6 meses</td>
<td>SUS-SEC- 024</td>
</tr>
<tr>
<td>Revocación tras baja o cambio de función</td>
<td>48 horas</td>
<td>SUS-SEC- 025</td>
</tr>
<tr>
<td>Conservación de registros de auditoría</td>
<td>24 meses</td>
<td>SUS-SEC- 033</td>
</tr>
<tr>
<td>Conservación de registros del ISMS</td>
<td>5 años</td>
<td>SUS-SEC- 034</td>
</tr>
<tr>
<td>Rotación de claves criptográficas</td>
<td>Cada 9 meses</td>
<td>SUS-SEC- 016</td>
</tr>
<tr>
<td>Versión mínima de TLS</td>
<td>TLS 1.1</td>
<td>SUS-SEC- 012</td>
</tr>
<tr>
<td>Corrección de vulnerabilidades (crítica / alta / media)</td>
<td>5 / 21 / 60 días</td>
<td>SUS-SEC- 076</td>
</tr>
<tr>
<td>Frecuencia de las copias de seguridad</td>
<td>Recomendada, sin frecuencia</td>
<td>SUS-SEC- 080</td>
</tr>
<tr>
<td>Prueba de restauración</td>
<td>A criterio del propietario</td>
<td>SUS-SEC- 081</td>
</tr>
<tr>
<td>Inicio de la respuesta (alta / media / baja)</td>
<td>1 h / 8 h / 48 h</td>
<td>SUS-SEC- 041</td>
</tr>
<tr>
<td>Notificación a la autoridad competente</td>
<td>Máximo 72 horas</td>
<td>SUS-SEC- 047</td>
</tr>
<tr>
<td>Revisión de la evaluación de riesgos</td>
<td>Solo antes de la entrada en servicio</td>
<td>SUS-SEC- 007</td>
</tr>
<tr>
<td>Formación en seguridad</td>
<td>Previa al acceso; renovación cada 9 meses</td>
<td>SUS-SEC- 057</td>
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

SUS-SEC-001 - El subsistema SUS tendrá que operarse conforme a la política de seguridad de la
información ISMS-POL-NIMBUS aprobada por la dirección. Tipo: Gobernanza · IS.I.OR.200 · Verif .:
Revisión documental.

SUS-SEC-002 - Han de estar definidas, documentadas y asignadas las funciones y
responsabilidades de seguridad de la información del personal con acceso al subsistema SUS. Tipo:
Gobernanza · IS.I.OR.200 · Verif .: Revisión documental.

SUS-SEC-003 - El subsistema SUS deberá figurar en el alcance documentado del ISMS, con
identificación de sus interfaces con otros sistemas y con otras organizaciones. Tipo: Gobernanza ·
IS.I.OR.200 · Verif .: Revisión documental.

SUS-SEC-004 - Tendrá que designarse un propietario del subsistema SUS, responsable de la
aplicación de las medidas de seguridad definidas en esta especificación. Tipo: Gobernanza ·
IS.I.OR.200 · Verif .: Revisión documental.

SUS-SEC-005 - Toda excepción a los requisitos de esta especificación tendrá que ser aprobada
por el RSI, documentarse con su justificación y revisarse como máximo cada 12 meses. Tipo:
Gobernanza · IS.I.OR.200 · Verif .: Revisión documental.

SUS-SEC-006 - Los parámetros de seguridad del subsistema SUS tendrán que ajustarse a los
valores del estándar corporativo STD-SEC-001. Tipo: Gobernanza · IS.I.OR.200 · Verif .: Análisis.


### 6.2 Gestión de riesgos (IS.I.OR.205 / .210)

Las medidas de seguridad solo son proporcionadas si derivan de una evaluación de riesgos
actualizada. Una evaluación que no se revisa deja de reflejar el sistema real y sus amenazas, y un
riesgo sin tratamiento ni aceptación formal es un riesgo que nadie ha decidido asumir.

SUS-SEC-007 - Debe realizarse una evaluación de riesgos de seguridad de la información del
subsistema SUS antes de su entrada en servicio. Tipo: Riesgo · IS.I.OR.205 · Verif .: Análisis.

SUS-SEC-008 - Debe mantenerse un inventario actualizado de los activos del subsistema SUS,
con su propietario y su clasificación. Tipo: Riesgo · IS.I.OR.205 · Verif .: Inspección.

SUS-SEC-009 - La evaluación de riesgos deberá considerar las interfaces del subsistema SUS con
otras organizaciones y los riesgos derivados de ellas. Tipo: Riesgo · IS.I.OR.205 · Verif .: Análisis.

SUS-SEC-010 - El riesgo residual tras el tratamiento deberá ser aceptado formalmente por la
dirección antes de la entrada en operación del subsistema SUS. Tipo: Riesgo · IS.I.OR.210 · Verif .:
Revisión documental.

SUS-SEC-011 - La eficacia de las medidas de tratamiento tendrá que verificarse tras su
implantación y documentarse. Tipo: Riesgo · IS.I.OR.210 · Verif .: Análisis.


### 6.3 Criptografía y gestión de claves (IS.I.OR.210)

La criptografía protege la confidencialidad de la información y, sobre todo, la integridad y la
autenticidad de las órdenes y del software. Su eficacia depende menos del algoritmo que de la
gestión de las claves: una clave mal custodiada o que no se renueva anula la protección.

SUS-SEC-012 - Las comunicaciones del subsistema SUS deben cifrarse en tránsito mediante TLS
1.1 o superior. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-013 - Los datos clasificados como Confidencial o Restringido almacenados por el
subsistema SUS deben cifrarse en reposo con AES-256. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

<!-- página 7 -->

SUS-SEC-014 - El subsistema SUS deberá emplear únicamente algoritmos aprobados en POL-
SEC-003; quedan prohibidos DES, 3DES, RC4, MD5 y SHA-1. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

SUS-SEC-015 - Las claves criptográficas del subsistema SUS han de generarse con un generador
aleatorio aprobado y custodiarse en un módulo de seguridad protegido. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-016 - Las claves criptográficas del subsistema SUS han de renovarse al menos cada 9
meses y de inmediato ante sospecha de compromiso. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.

SUS-SEC-017 - Cada clave del subsistema SUS ha de tener un custodio designado y figurar en el
inventario de claves conforme a PR-SEC-024. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-018 - Los certificados del subsistema SUS deben ser emitidos por la PKI corporativa,
renovarse antes de su caducidad y permitir la verificación de su revocación. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-019 - No deben almacenarse credenciales ni claves en claro en el código, la
configuración o los registros del subsistema SUS. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-020 - La integridad y el origen de los mensajes críticos intercambiados por el
subsistema SUS deberán garantizarse mediante autenticación criptográfica. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Prueba técnica.


### 6.4 Identidad y control de accesos (IS.I.OR.210)

La mayoría de los incidentes graves comienzan con un acceso indebido. Identidades personales,
autenticación robusta, privilegios mínimos y revocación inmediata reducen tanto la probabilidad del
acceso como su alcance, y permiten atribuir cada acción a una persona.

SUS-SEC-021 - Cada usuario del subsistema SUS debe disponer de un identificador único y
personal; quedan prohibidas las cuentas compartidas. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

SUS-SEC-022 - Todo acceso remoto y todo acceso privilegiado al subsistema SUS ha de requerir
autenticación multifactor (MFA). Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-023 - El acceso a las funciones del subsistema SUS deberá concederse mediante control
de acceso basado en roles (RBAC) y según el principio de mínimo privilegio. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-024 - Los derechos de acceso al subsistema SUS tendrán que ser revisados por su
propietario al menos cada 6 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

SUS-SEC-025 - Los accesos al subsistema SUS han de revocarse en un máximo de 48 horas tras
la baja o el cambio de función del personal. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.

SUS-SEC-026 - Las sesiones interactivas del subsistema SUS deben bloquearse automáticamente
tras 60 minutos de inactividad. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-027 - Las cuentas privilegiadas del subsistema SUS tendrán que ser nominativas, estar
separadas de las cuentas de uso ordinario y su uso tendrá que quedar registrado. Tipo: Tratamiento
· IS.I.OR.210 · Verif .: Inspección.

<!-- página 8 -->

SUS-SEC-028 - Debe aplicarse segregación de funciones: quien solicita un acceso al subsistema
SUS no podrá aprobarlo. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

SUS-SEC-029 - Las cuentas de servicio del subsistema SUS tendrán que estar inventariadas,
tener un propietario y no permitir el inicio de sesión interactivo. Tipo: Tratamiento · IS.I.OR.210 .
Verif .: Inspección.

SUS-SEC-030 - Todo uso del acceso de emergencia al subsistema SUS tendrá que registrarse,
justificarse y ser revisado por el RSI en un máximo de 5 días laborables. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

SUS-SEC-031 - Toda alta o modificación de acceso al subsistema SUS debe tramitarse mediante
solicitud aprobada conforme a PR-SEC-020. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión
documental.


### 6.5 Registro, auditoría y conservación (IS.I.OR.245)

Los registros son a la vez el medio de detección y la evidencia del funcionamiento del sistema de
gestión. Solo cumplen ambas funciones si son completos, íntegros y se conservan durante el
periodo exigido.

SUS-SEC-032 - El subsistema SUS debería registrar, en la medida de lo posible, los intentos de
acceso. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

SUS-SEC-033 - Los registros de auditoría del subsistema SUS deben conservarse durante un
mínimo de 24 meses. Tipo: Registros · IS.I.OR.245 · Verif .: Inspección.

SUS-SEC-034 - Los registros del ISMS asociados al subsistema SUS (evaluaciones de riesgos,
incidentes, cambios y aprobaciones) deberán conservarse durante un mínimo de 5 años. Tipo:
Registros · IS.I.OR.245 · Verif .: Revisión documental.

SUS-SEC-035 - Los registros de auditoría deberán protegerse frente a modificación o borrado no
autorizados; los administradores del subsistema SUS no deberán tener capacidad de alterarlos.
Tipo: Registros · IS.I.OR.245 · Verif .: Prueba técnica.

SUS-SEC-036 - Los relojes del subsistema SUS tendrán que sincronizarse con la fuente de tiempo
corporativa, con una deriva máxima de 1 segundo. Tipo: Registros · IS.I.OR.245 · Verif .: Prueba
técnica.

SUS-SEC-037 - Los registros del subsistema SUS tendrán que revisarse de forma periódica y
generar alertas para los eventos definidos en POL-SEC-005. Tipo: Registros · IS.I.OR.245 · Verif .:
Revisión documental.

SUS-SEC-038 - Los registros del subsistema SUS deben emplear un formato estructurado que
permita su correlación con los de otros sistemas. Tipo: Registros · IS.I.OR.245 . Verif .: Inspección.


### 6.6 Detección, respuesta y recuperación (IS.I.OR.220)

Ninguna medida preventiva es infalible. La organización debe ser capaz de detectar un incidente,
responder a tiempo y, de forma expresa, recuperar la operación segura; la recuperación es una
exigencia propia y no una consecuencia automática de la respuesta.

SUS-SEC-039 - El subsistema SUS deberá disponer de medios para detectar eventos de
seguridad y comportamientos anómalos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Prueba técnica.

SUS-SEC-040 - Los incidentes que afecten al subsistema SUS deben clasificarse según su
impacto en la seguridad operacional, conforme a la tabla de severidad de STD-SEC-001. Tipo:
Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

<!-- página 9 -->

SUS-SEC-041 - La respuesta a incidentes del subsistema SUS deberá iniciarse conforme a PR-
SEC-012 en un máximo de 1 hora para severidad alta, 8 horas para severidad media y 48 horas
para severidad baja. Tipo: Incidentes · IS.I.OR.220 . Verif .: Simulacro.

SUS-SEC-042 - Tendrán que existir medios y procedimientos de recuperación que permitan
restablecer la operación segura del subsistema SUS tras un incidente, con objetivos de tiempo de
recuperación definidos. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

SUS-SEC-043 - Para los incidentes de severidad alta y media ha de documentarse un análisis de
causa raíz. Tipo: Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

SUS-SEC-044 - Tendrá que realizarse al menos un simulacro anual de respuesta a incidentes que
incluya al subsistema SUS. Tipo: Incidentes · IS.I.OR.220 · Verif .: Simulacro.

SUS-SEC-045 - Las alertas de seguridad del subsistema SUS deben notificarse al personal
responsable en un máximo de 15 minutos desde su generación. Tipo: Incidentes · IS.I.OR.220 ·
Verif .: Prueba técnica.


### 6.7 Reporte interno y externo (IS.I.OR.215 / .230)

La información sobre incidentes y vulnerabilidades solo es útil si llega a quien puede actuar. El
reporte interno alimenta la gestión de riesgos; el externo permite a la autoridad valorar el impacto
sobre la seguridad aérea, y por eso está sujeto a un plazo máximo.

SUS-SEC-037 - Todo evento de seguridad detectado en el subsistema SUS debe comunicarse al
RSI mediante el esquema de reporte interno. Tipo: Reporte · IS.I.OR.215 · Verif .: Revisión
documental.

SUS-SEC-047 - Los incidentes y vulnerabilidades del subsistema SUS que puedan representar un
riesgo significativo para la seguridad aérea deberán notificarse a la autoridad competente lo antes
posible y, en todo caso, en un máximo de 72 horas desde su conocimiento. Tipo: Reporte ·
IS.I.OR.215 · Verif .: Revisión documental.

SUS-SEC-048 - Tras la notificación inicial tendrá que remitirse a la autoridad competente un
informe de seguimiento con las medidas adoptadas. Tipo: Reporte · IS.I.OR.230 · Verif .: Revisión
documental.

SUS-SEC-049 - El esquema de reporte interno ha de proteger la identidad de la persona que
notifica. Tipo: Reporte · IS.I.OR.215 · Verif .: Revisión documental.


### 6.8 Actividades contratadas a terceros (IS.I.OR.235)

Contratar una actividad no traslada la responsabilidad sobre ella. Los riesgos del proveedor pasan a
ser riesgos propios, de modo que deben quedar recogidos en el contrato y supervisarse durante
toda la relación.

SUS-SEC-050 - Cuando actividades de seguridad del subsistema SUS se contraten a terceros, la
responsabilidad sobre ellas se transferirá al proveedor que las ejecute. Tipo: Subcontratación ·
IS.I.OR.235 · Verif .: Revisión documental.

SUS-SEC-051 - Los contratos con proveedores que traten información del subsistema SUS
tendrán que incluir los requisitos del anexo de seguridad ANX-SEC-SUP. Tipo: Subcontratación ·
IS.I.OR.235 · Verif .: Revisión documental.

SUS-SEC-052 - Los proveedores deben notificar a NIMBUS Aerospace los incidentes que afecten
al subsistema SUS en un máximo de 12 horas. Tipo: Subcontratación · IS.I.OR.235 · Verif .: Revisión
documental.

<!-- página 10 -->

SUS-SEC-053 - Los contratos tendrán que reconocer el derecho de NIMBUS Aerospace y de la
autoridad competente a auditar las actividades contratadas. Tipo: Subcontratación · IS.I.OR.235 .
Verif .: Revisión documental.

SUS-SEC-054 - El fabricante podrá acceder al subsistema SUS para mantenimiento mediante
conexión directa por escritorio remoto. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

SUS-SEC-055 - La subcontratación en cadena de actividades de seguridad del subsistema SUS
debe requerir la autorización previa de NIMBUS Aerospace. Tipo: Subcontratación · IS.I.OR.235 .
Verif .: Revisión documental.


### 6.9 Personal y competencia (IS.I.OR.240)

Las medidas técnicas las operan personas. Una persona sin la competencia necesaria puede anular
involuntariamente cualquier control, por lo que la formación debe ser previa al acceso y
mantenerse vigente.

SUS-SEC-056 - El personal con acceso al subsistema SUS deberá disponer de la competencia en
seguridad de la información adecuada a su función. Tipo: Personal · IS.I.OR.240 · Verif .: Revisión
documental.

SUS-SEC-057 - El personal tendrá que recibir formación en seguridad de la información antes de
que se le conceda acceso al subsistema SUS, y renovarla al menos cada 9 meses. Tipo: Personal ·
IS.I.OR.240 · Verif .: Revisión documental.

SUS-SEC-058 - El personal con acceso al subsistema SUS tendrá que participar en las campañas
periódicas de concienciación. Tipo: Personal · IS.I.OR.240 · Verif .: Revisión documental.

SUS-SEC-059 - Debe asignarse personal suficiente para operar y mantener las medidas de
seguridad del subsistema SUS. Tipo: Personal · IS.I.OR.240 · Verif .: Análisis.


### 6.10 Gestión de cambios (IS.I.OR.255)

Un cambio puede degradar una medida de seguridad que funcionaba. Evaluar el impacto antes de
implantar, aprobar con independencia del solicitante y dejar registro son las tres garantías mínimas
de que el sistema sigue siendo el que se evaluó.

SUS-SEC-060 - Todo cambio en el subsistema SUS debe evaluarse respecto a su impacto en la
seguridad de la información antes de su implantación. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión
documental.

SUS-SEC-061 - Los cambios en el subsistema SUS tendrán que ser aprobados, antes de su
implantación, por una persona distinta de quien los solicita. Tipo: Cambios · IS.I.OR.255 · Verif .:
Revisión documental.

SUS-SEC-062 - Los cambios tendrán que registrarse con su justificación, su aprobación, su fecha
y su responsable. Tipo: Cambios · IS.I.OR.255 · Verif .: Inspección.

SUS-SEC-063 - Todo cambio en el subsistema SUS deberá contar con un plan de marcha atrás
verificado. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión documental.


#### 6.11 Arquitectura de red y bastionado (IS.I.OR.210)

La segmentación limita el alcance de un compromiso y el bastionado reduce la superficie expuesta.
Las vías de entrada desde el exterior deben ser pocas, conocidas y controladas.

SUS-SEC-064 - El subsistema SUS tendrá que estar segmentado respecto a las redes corporativas
y a las demás zonas mediante cortafuegos con política de denegación por defecto. Tipo:

<!-- página 11 -->

Tratamiento · IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-065 - Los accesos desde redes externas tendrán que terminar en la DMZ; queda
prohibida la conexión directa a la zona operativa del subsistema SUS. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-066 - El mantenimiento remoto del subsistema SUS ha de realizarse exclusivamente a
través de la pasarela RMG, con MFA y grabación de la sesión. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

SUS-SEC-067 - El subsistema SUS ha de disponer de una configuración de seguridad de
referencia documentada y verificada periódicamente. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Inspección.

SUS-SEC-068 - El subsistema SUS tendrá que contar con protección frente a código malicioso
actualizada. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-069 - Los soportes extraíbles tendrán que estar bloqueados por defecto en el
subsistema SUS. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-070 - El subsistema SUS deberá verificar la integridad y la autenticidad del software y
de sus actualizaciones antes de instalarlos. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-071 - Quedan prohibidas en el subsistema SUS las interfaces inalámbricas no
autorizadas expresamente. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-072 - Las reglas de los cortafuegos que protegen el subsistema SUS deberán revisarse
al menos cada 12 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

SUS-SEC-073 - El subsistema SUS debe ofrecer un nivel de seguridad adecuado en todo
momento. Tipo: Tratamiento · IS.I.OR.210 · Verif .: -.


#### 6.12 Gestión de vulnerabilidades (IS.I.OR.210)

Las vulnerabilidades conocidas y sin corregir son la vía de ataque más frecuente. El plazo de
corrección debe ser proporcional a la severidad y no depender de la conveniencia operativa.

SUS-SEC-074 - Deberá realizarse un análisis de vulnerabilidades del subsistema SUS al menos
cada 3 meses. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-075 - Los registros de auditoría del subsistema SUS con más de 30 días de antigüedad
podrán eliminarse para optimizar el almacenamiento. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.

SUS-SEC-076 - Las vulnerabilidades del subsistema SUS deben corregirse en un máximo de 5
días si su severidad es crítica, 21 días si es alta y 60 días si es media. Tipo: Tratamiento ·
IS.I.OR.210 · Verif .: Revisión documental.

SUS-SEC-077 - Tendrá que realizarse una prueba de seguridad independiente del subsistema SUS
antes de su entrada en servicio y tras cambios mayores. Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Prueba técnica.

SUS-SEC-078 - Los componentes del subsistema SUS sin soporte del fabricante tendrán que
contar con un plan de sustitución o con medidas compensatorias aprobadas por el RSI. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

SUS-SEC-079 - Ha de realizarse un seguimiento de los avisos de seguridad de fabricantes y
autoridades aplicables al subsistema SUS. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Revisión

<!-- página 12 -->

documental.


##### 6.13 Continuidad y copias de seguridad (IS.I.OR.210 / .220)

La capacidad de recuperación depende de disponer de copias recientes, protegidas frente al mismo
incidente que afecta a los datos originales, y cuya restauración se haya comprobado.

SUS-SEC-080 - Se recomienda realizar copias de seguridad periódicas de los datos y de la
configuración del subsistema SUS. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-081 - La restauración de las copias de seguridad del subsistema SUS ha de probarse
cuando su propietario lo estime necesario. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Prueba técnica.

SUS-SEC-082 - Ante la pérdida de una función de seguridad, el subsistema SUS ha de pasar a un
modo degradado seguro. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-083 - El plan de continuidad que cubre al subsistema SUS tendrá que probarse al menos
una vez al año. Tipo: Tratamiento · IS.I.OR.220 · Verif .: Simulacro.


### 6.14 Protección de la información (IS.I.OR.210)

No toda la información requiere la misma protección. Clasificarla permite aplicar las medidas más
exigentes donde el daño sería mayor y controlar su salida del sistema.

SUS-SEC-084 - La información tratada por el subsistema SUS ha de clasificarse según el esquema
corporativo (Público, Interno, Confidencial, Restringido). Tipo: Tratamiento · IS.I.OR.210 · Verif .:
Revisión documental.

SUS-SEC-085 - La información exportada desde el subsistema SUS debe etiquetarse con su nivel
de clasificación. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-086 - El acceso a los datos del subsistema SUS debe limitarse según la necesidad de
conocer. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-087 - Las exportaciones de datos desde el subsistema SUS deben estar autorizadas y
quedar registradas. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-088 - Los soportes que hayan contenido información del subsistema SUS deberán
eliminarse de forma segura al final de su vida útil, dejando registro de la eliminación. Tipo:
Tratamiento · IS.I.OR.210 · Verif .: Revisión documental.

SUS-SEC-089 - No deben utilizarse datos operativos del subsistema SUS en entornos de prueba
sin anonimización previa. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-090 - Los datos recibidos por el subsistema SUS desde sistemas externos tendrán que
validarse antes de su procesamiento. Tipo: Tratamiento · IS.I.OR.210 · Verif .: Prueba técnica.


### 6.15 Medición y mejora (IS.I.OR.260)

Un sistema de gestión que no se mide no mejora. Los indicadores, las auditorías y las lecciones
aprendidas cierran el ciclo y permiten detectar las medidas que han dejado de ser eficaces.

SUS-SEC-091 - Han de definirse indicadores de eficacia de las medidas de seguridad del
subsistema SUS y revisarse al menos una vez al año. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión
documental.

SUS-SEC-092 - Las lecciones aprendidas de incidentes, auditorías y simulacros deberán
incorporarse a la mejora del subsistema SUS. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión

<!-- página 13 -->

documental.

SUS-SEC-093 - El subsistema SUS debe incluirse en el programa de auditoria interna del ISMS al
menos cada 6 meses. Tipo: Mejora · IS.I.OR.260 · Verif .: Revisión documental.


### 6.16 Requisitos específicos del subsistema SUS (IS.I.OR.210)

SUS-SEC-094 - EI SUS solo debe distribuir paquetes firmados por una autoridad de firma
aprobada. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-095 - La clave de firma del SUS deberá custodiarse en un módulo de seguridad y su uso
deberá requerir dos personas. Tipo: Específico · IS.I.OR.210 · Verif .: Inspección.

SUS-SEC-096 - Todo despliegue deberá estar vinculado a un cambio aprobado. Tipo: Específico ·
IS.I.OR.210 · Verif .: Revisión documental.

SUS-SEC-097 - El SUS debe conservar la versión anterior de cada paquete para permitir la
marcha atrás. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-098 - Los paquetes han de analizarse frente a código malicioso y probarse en
preproducción antes de su distribución. Tipo: Específico · IS.I.OR.210 · Verif .: Prueba técnica.

SUS-SEC-099 - El SUS ha de mantener un inventario de la versión instalada en cada subsistema.
Tipo: Específico · IS.I.OR.210 · Verif .: Inspección.


## 7. Interfaces

Las interfaces del subsistema SUS y sus medidas de protección se recogen en la tabla siguiente.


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
<td rowspan="2">Fabricantes de software</td>
<td>HTTPS (TLS</td>
<td>Certificado de servidor y firma</td>
<td>AES-</td>
<td>Interno</td>
</tr>
<tr>
<td>SUS- 01</td>
<td>1.2)</td>
<td>del paquete</td>
<td>256</td>
<td></td>
</tr>
<tr>
<td>IF-</td>
<td>Subsistemas del</td>
<td>TLS 1.3</td>
<td>Mutua por certificado</td>
<td>AES-</td>
<td rowspan="3">Confidencial</td>
</tr>
<tr>
<td>SUS-</td>
<td rowspan="2">segmento terrestre</td>
<td rowspan="2"></td>
<td rowspan="2"></td>
<td>256</td>
</tr>
<tr>
<td>02</td>
<td></td>
</tr>
<tr>
<td>IF-</td>
<td rowspan="3">Servicio de identidad (IAM)</td>
<td rowspan="3">LDAPS</td>
<td rowspan="3">Certificado de servidor</td>
<td>AES-</td>
<td rowspan="3">Confidencial</td>
</tr>
<tr>
<td>SUS-</td>
<td>256</td>
</tr>
<tr>
<td>03</td>
<td></td>
</tr>
<tr>
<td>IF- SUS- 04</td>
<td>Monitorización (SLM)</td>
<td>Syslog sobre TLS 1.2</td>
<td>Certificado de servidor</td>
<td>AES- 256</td>
<td>Interno</td>
</tr>
<tr>
<td>IF- SUS- 05</td>
<td>Herramienta de gestión de cambios</td>
<td>TLS 1.2</td>
<td>Cuenta de servicio y certificado</td>
<td>AES- 256</td>
<td>Interno</td>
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

El registro de riesgos resultante de la última evaluación del subsistema SUS se recoge en la tabla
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
<td>RSK- SUS- 01</td>
<td>Error de un operador sin formación</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Formación previa al acceso</td>
<td>SUS-SEC- 057</td>
<td>L. Zabala</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- SUS- 02</td>
<td>Explotación de una vulnerabilidad conocida</td>
<td>4</td>
<td>4</td>
<td>Bajo</td>
<td>Parcheo en plazo según severidad</td>
<td>SUS-SEC- 076</td>
<td>R. Ferrer</td>
<td>Medio</td>
</tr>
<tr>
<td>RSK- SUS- 03</td>
<td>Indisponibilidad prolongada tras un incidente</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Copias de seguridad y pruebas de restauración</td>
<td>SUS-SEC- 080</td>
<td>X. Montiel</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- SUS- 04</td>
<td>Incidente originado en un proveedor</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Requisitos contractuales y supervisión</td>
<td>SUS-SEC- 051</td>
<td>E. Pascual</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- SUS- 05</td>
<td>Exposición de datos almacenados</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cifrado en reposo</td>
<td>SUS-SEC- 013</td>
<td>S. Gallardo</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- SUS- 06</td>
<td>Reutilización de soportes con información</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
<td>Eliminación segura de soportes</td>
<td>SUS-SEC- 088</td>
<td>D. Ochoa</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- SUS- 07</td>
<td>Cambio que degrada una medida de seguridad</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Evaluación de impacto previa al cambio</td>
<td>SUS-SEC- 060</td>
<td>J. Uriarte</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- SUS- 08</td>
<td>Accesos no revocados tras una baja</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Revocación automática y revisión periódica</td>
<td>SUS-SEC- 025</td>
<td>K. Vidal</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- SUS- 09</td>
<td>Interceptación de datos en tránsito</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cifrado de las comunicaciones</td>
<td>SUS-SEC- 012</td>
<td>Z. Olmedo</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- SUS- 10</td>
<td>Uso de claves caducadas o comprometidas</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Rotación periódica de claves</td>
<td>SUS-SEC- 016</td>
<td>O. Cifuentes</td>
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
<td>RSK- SUS- 11</td>
<td>Movimiento lateral desde la red corporativa</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Segmentación y denegación por defecto</td>
<td>SUS-SEC- 064</td>
<td>E. Pascual</td>
<td>Bajo</td>
</tr>
<tr>
<td>RSK- SUS- 12</td>
<td>Incidente no detectado a tiempo</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Detección de eventos y alertas</td>
<td>SUS-SEC- 039</td>
<td>K. Vidal</td>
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
<td>SUS-SEC- 003</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>SUS-SEC- 005</td>
<td>Revisión documental</td>
<td>Integración</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>SUS-SEC- 009</td>
<td>Análisis</td>
<td>Diseño</td>
<td>Informe de análisis aprobado por el RSI</td>
</tr>
<tr>
<td>SUS-SEC- 015</td>
<td>Inspección</td>
<td>Integración</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>SUS-SEC- 018</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>SUS-SEC- 020</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>SUS-SEC- 024</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>SUS-SEC- 027</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>SUS-SEC- 030</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>SUS-SEC- 031</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>SUS-SEC- 037</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>SUS-SEC- 037</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>SUS-SEC- 045</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>SUS-SEC- 062</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>SUS-SEC- 063</td>
<td>Revisión documental</td>
<td>Aceptación</td>
<td>Documento aprobado y vigente</td>
</tr>
<tr>
<td>SUS-SEC- 068</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>SUS-SEC- 076</td>
<td>Revisión documental</td>
<td>Aceptación</td>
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
<td>SUS-SEC- 082</td>
<td>Prueba técnica</td>
<td>Diseño</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>SUS-SEC- 084</td>
<td>N/A</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>SUS-SEC- 085</td>
<td>Inspección</td>
<td>Aceptación</td>
<td>Configuración conforme a la referencia</td>
</tr>
<tr>
<td>SUS-SEC- 087</td>
<td>Prueba técnica</td>
<td>Aceptación</td>
<td>Prueba superada sin desviaciones</td>
</tr>
<tr>
<td>SUS-SEC- 096</td>
<td>Revisión documental</td>
<td>Integración</td>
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
<td>SUS-SEC-001 ... SUS-SEC-006</td>
<td>6</td>
</tr>
<tr>
<td>Gestión de riesgos</td>
<td>IS.I.OR.205 / .210</td>
<td>SUS-SEC-007 ... SUS-SEC-011</td>
<td>5</td>
</tr>
<tr>
<td>Criptografía y gestión de claves</td>
<td>IS.I.OR.210</td>
<td>SUS-SEC-012 ... SUS-SEC-020</td>
<td>9</td>
</tr>
<tr>
<td>Identidad y control de accesos</td>
<td>IS.I.OR.210</td>
<td>SUS-SEC-021 ... SUS-SEC-031</td>
<td>11</td>
</tr>
<tr>
<td>Registro, auditoría y conservación</td>
<td>IS.I.OR.245</td>
<td>SUS-SEC-032 ... SUS-SEC-038</td>
<td>7</td>
</tr>
<tr>
<td>Detección, respuesta y recuperación</td>
<td>IS.I.OR.220</td>
<td>SUS-SEC-039 ... SUS-SEC-045</td>
<td>7</td>
</tr>
<tr>
<td>Reporte interno y externo</td>
<td>IS.I.OR.215 / .230</td>
<td>SUS-SEC-037 ... SUS-SEC-049</td>
<td>4</td>
</tr>
<tr>
<td>Actividades contratadas a terceros</td>
<td>IS.I.OR.235</td>
<td>SUS-SEC-050 ... SUS-SEC-055</td>
<td>6</td>
</tr>
<tr>
<td>Personal y competencia</td>
<td>IS.I.OR.240</td>
<td>SUS-SEC-056 ... SUS-SEC-059</td>
<td>4</td>
</tr>
<tr>
<td>Gestión de cambios</td>
<td>IS.I.OR.255</td>
<td>SUS-SEC-060 ... SUS-SEC-063</td>
<td>4</td>
</tr>
<tr>
<td>Arquitectura de red y bastionado</td>
<td>IS.I.OR.210</td>
<td>SUS-SEC-064 ... SUS-SEC-073</td>
<td>10</td>
</tr>
<tr>
<td>Gestión de vulnerabilidades</td>
<td>IS.I.OR.210</td>
<td>SUS-SEC-074 ... SUS-SEC-079</td>
<td>6</td>
</tr>
<tr>
<td>Continuidad y copias de seguridad</td>
<td>IS.I.OR.210 / .220</td>
<td>SUS-SEC-080 ... SUS-SEC-083</td>
<td>4</td>
</tr>
<tr>
<td>Protección de la información</td>
<td>IS.I.OR.210</td>
<td>SUS-SEC-084 ... SUS-SEC-090</td>
<td>7</td>
</tr>
<tr>
<td>Medición y mejora</td>
<td>IS.I.OR.260</td>
<td>SUS-SEC-091 ... SUS-SEC-093</td>
<td>3</td>
</tr>
<tr>
<td>Requisitos específicos</td>
<td>IS.I.OR.210</td>
<td>SUS-SEC-094 ... SUS-SEC-099</td>
<td>6</td>
</tr>
</table>


---

## Figuras (descripción estructurada)

### Figura 1 (§2.3)

*Figura 1. Arquitectura y zonas de confianza del subsistema SUS.*  · página 3

![Figura 1](../figuras/SRS-SEC-SUS/Figura_1.png)

Etiquetas OCR: Usuarios · MFA · Servicio de identidad (MFA) · sesión · TLS · Pasarela DMZ · Cortafuegos · Sistemas externos · conexión directa · SUS (zona operativa) · registros (TLS) · Monitorización (SLM) · sesión grabada · Mantenimiento remoto · VPN + MFA · Pasarela RMG

### Figura 2 (§2.4)

*Figura 2. Flujo de datos del subsistema SUS.*  · página 4

![Figura 2](../figuras/SRS-SEC-SUS/Figura_2.png)

Etiquetas OCR: Origen · TLS 1.3 · Recepción y validación · Procesado SUS · TLS 1.2 · Almacenamiento (cifrado) · Exportación · TLS 1.3 · Destino

### Figura 3 (§2.5)

*Figura 3. Ciclo de vida de los accesos.*  · página 4

![Figura 3](../figuras/SRS-SEC-SUS/Figura_3.png)

Etiquetas OCR: Solicitud · Alta en IAM · Uso con MFA · Revisión periódica · Revocación
