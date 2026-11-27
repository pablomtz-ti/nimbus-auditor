---
doc_code: SRS-SEC-AVS
title: ''
subtitle: ''
version: '2.0'
tipo_documento: Especiﬁcación de requisitos de seguridad (SRS)
family: 01_especificaciones
rango_jerarquia: 4
es_referencia: false
vigente: null
estado_lista_doc: null
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-03-18'
cutoff_date: null
n_pages: 4
is_scanned: false
file_name: SRS-SEC-AVS_prueba_SINTETICO.pdf
sha256: 50248276eaa752ac41ed21c4fce433b50db5bca0dd99dd9c54c090f4feea63c5
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 30
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
- Tabla 4
- Tabla 5
figuras: []
docs_referenciados:
- ACT-AVS-01
- ACT-AVS-02
- ACT-AVS-03
- ACT-AVS-04
- ACT-AVS-05
- ANX-SEC-SUP
- ISMS-POL-NIMBUS
- PR-SEC-012
- PR-SEC-020
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 380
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
<td>SRS-SEC-AVS</td>
</tr>
<tr>
<td>Versión</td>
<td>2.0</td>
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
<td>Especificación de requisitos de seguridad (SRS)</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)</td>
</tr>
</table>


# Especificación de Requisitos de Seguridad Subsistema AVS - Aviónica de Misión y Enlace Táctico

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
<td>2025-06-02</td>
<td>R. Calvo</td>
<td>Primera edición</td>
</tr>
<tr>
<td>2.0</td>
<td>2026-03-11</td>
<td>R. Calvo</td>
<td>Revisión anual y nuevos requisitos de mantenimiento remoto</td>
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
<td>R. Calvo</td>
<td>2026-03-11</td>
</tr>
<tr>
<td>Revisado</td>
<td>S. Barrios</td>
<td>2026-03-16</td>
</tr>
<tr>
<td>Aprobado</td>
<td>N. Iturbe</td>
<td>2026-03-18</td>
</tr>
</table>


# 1. Introducción


## 1.1 Objeto

Este documento especifica los requisitos de seguridad de la información del subsistema AVS (aviónica de misión
y enlace táctico de datos) de la plataforma no tripulada de NIMBUS Aerospace.


## 1.2 Alcance

El alcance comprende el computador de misión, el terminal del enlace táctico, la consola de mantenimiento y
sus interfaces con el segmento terrestre y con los centros de mantenimiento contratados. Queda fuera el
sistema de control de vuelo, cubierto por una especificación propia.


## 1.3 Documentos de referencia


<table>
<caption>Tabla 1. Documentos de referencia.</caption>
<tr>
<th>Ref.</th>
<th>Código</th>
<th>Título</th>
</tr>
<tr>
<td>[R1]</td>
<td>Reglamento (UE) 2023/203</td>
<td>Part-IS.I.OR - gestión de riesgos de seguridad de la información</td>
</tr>
<tr>
<td>[R2]</td>
<td>STD-SEC-001</td>
<td>Estándar corporativo de parámetros de seguridad</td>
</tr>
<tr>
<td>[R3]</td>
<td>ISMS-POL-NIMBUS</td>
<td>Política de seguridad de la información</td>
</tr>
<tr>
<td>[R4]</td>
<td>PR-SEC-012</td>
<td>Procedimiento de gestión de incidentes</td>
</tr>
<tr>
<td>[R5]</td>
<td>PR-SEC-020</td>
<td>Procedimiento de gestión de accesos</td>
</tr>
<tr>
<td>[R6]</td>
<td>ANX-SEC-SUP</td>
<td>Anexo de seguridad para proveedores</td>
</tr>
</table>


## 2. Descripción del subsistema

<!-- página 2 -->

### 2.1 Función

El subsistema AVS planifica y ejecuta la misión a bordo, distribuye los datos de sensores y mantiene el enlace
táctico cifrado con la estación de control. El capítulo es descriptivo.


### 2.2 Activos


<table>
<caption>Tabla 2. Inventario de activos del subsistema.</caption>
<tr>
<th>ID</th>
<th>Activo</th>
<th>Propietario</th>
<th>Clasificación</th>
</tr>
<tr>
<td>ACT-AVS-01</td>
<td>Computador de misión</td>
<td>R. Calvo</td>
<td>Restringido</td>
</tr>
<tr>
<td>ACT-AVS-02</td>
<td>Terminal del enlace táctico</td>
<td>R. Calvo</td>
<td>Restringido</td>
</tr>
<tr>
<td>ACT-AVS-03</td>
<td>Consola de mantenimiento</td>
<td>S. Barrios</td>
<td>Interno</td>
</tr>
<tr>
<td>ACT-AVS-04</td>
<td>Planes de misión</td>
<td>N. Iturbe</td>
<td>Restringido</td>
</tr>
<tr>
<td>ACT-AVS-05</td>
<td>Claves del enlace</td>
<td>S. Barrios</td>
<td>Restringido</td>
</tr>
</table>


## 3. Parámetros de seguridad

La tabla resume los parámetros de seguridad aplicables al subsistema y el requisito que los fija.


<table>
<caption>Tabla 3. Parámetros de seguridad del subsistema.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
<th>Requisito</th>
</tr>
<tr>
<td>Bloqueo de cuenta</td>
<td>5 intentos</td>
<td>AVS-SEC-010</td>
</tr>
<tr>
<td>Revisión de derechos de acceso</td>
<td>6 meses</td>
<td>AVS-SEC-008</td>
</tr>
<tr>
<td>Rotación de claves</td>
<td>24 meses</td>
<td>AVS-SEC-017</td>
</tr>
<tr>
<td>Conservación de registros</td>
<td>24 meses</td>
<td>AVS-SEC-020</td>
</tr>
<tr>
<td>Notificación de incidentes del proveedor</td>
<td>24 horas</td>
<td>AVS-SEC-025</td>
</tr>
</table>


## 4. Requisitos de seguridad


### 4.1 Gobernanza y política (IS.I.OR.200)

La seguridad del subsistema solo es efectiva si alguien responde de ella y las medidas parten de un marco
común.

AVS-SEC-001 - El subsistema AVS tendrá que operarse conforme a la política de seguridad de la información
ISMS-POL-NIMBUS aprobada por la dirección. Tipo: Gobernanza · IS.I.OR.200 · Verif .: Revisión documental.

AVS-SEC-002 - Tendrá que designarse un propietario del subsistema AVS, responsable de aplicar las medidas
de seguridad definidas en esta especificación. Tipo: Gobernanza · IS.I.OR.200 · Verif .: Revisión documental.

AVS-SEC-003 - Los parámetros de seguridad del subsistema AVS deben ajustarse a los valores del estándar
corporativo STD-SEC-001 vigente. Tipo: Gobernanza · IS.I.OR.200 · Verif .: Análisis.


### 4.2 Gestión de riesgos (IS.I.OR.205 / .210)

Las medidas solo son proporcionadas si derivan de una evaluación de riesgos actualizada.

AVS-SEC-004 - Deberá realizarse una evaluación de riesgos del subsistema AVS antes de su entrada en
servicio y revisarse al menos cada 12 meses. Tipo: Riesgo · IS.I.OR.205 · Verif .: Análisis.

AVS-SEC-005 - La evaluación de riesgos deberá considerar las interfaces del subsistema AVS con otras
organizaciones, incluidos los centros de mantenimiento contratados. Tipo: Riesgo · IS.I.OR.205 · Verif .: Análisis.

AVS-SEC-006 - Los riesgos de nivel alto no podrán aceptarse sin tratamiento; su plan de tratamiento debe
aprobarse en un máximo de 30 días desde su identificación. Tipo: Riesgo · IS.I.OR.210 · Verif .: Revisión
documental.


### 4.3 Control de accesos (IS.I.OR.210)

El enlace táctico y la aviónica de misión solo deben ser accesibles a personal identificado y autorizado.

<!-- página 3 -->

AVS-SEC-007 - Cada usuario del subsistema AVS dispondrá de un identificador único y personal; no se
permiten cuentas compartidas. Tipo: Acceso · IS.I.OR.210 · Verif .: Inspección.

AVS-SEC-008 - Los derechos de acceso al subsistema AVS se revisarán al menos cada 6 meses. Tipo: Acceso
· IS.I.OR.210 · Verif .: Inspección.

AVS-SEC-009 - Todo acceso remoto al subsistema AVS exigirá autenticación multifactor, sin excepciones. Tipo:
Acceso · IS.I.OR.210 · Verif .: Prueba.

AVS-SEC-010 - Las cuentas se bloquearán tras 5 intentos fallidos consecutivos de autenticación. Tipo: Acceso ·
IS.I.OR.210 · Verif .: Prueba.

AVS-SEC-011 - La sesión de los puestos de operación se bloqueará automáticamente tras 30 minutos de
inactividad. Tipo: Acceso · IS.I.OR.210 · Verif .: Prueba.

AVS-SEC-012 - Las contraseñas de los usuarios del subsistema AVS tendrán una longitud mínima de 10
caracteres. Tipo: Acceso · IS.I.OR.210 · Verif .: Prueba.

AVS-SEC-013 - Las cuentas privilegiadas se gestionarán conforme a PR-SEC-020 y se registrará todo su uso.
Tipo: Acceso · IS.I.OR.210 · Verif .: Inspección.

AVS-SEC-014 - Los accesos del personal que cause baja o cambie de función se revocarán en un plazo
máximo de 72 horas. Tipo: Acceso · IS.I.OR.210 · Verif .: Inspección.

AVS-SEC-015 - El uso del acceso de emergencia se revisará en un máximo de 5 días tras su utilización. Tipo:
Acceso · IS.I.OR.210.


### 4.4 Criptografía (IS.I.OR.210)

La confidencialidad del enlace táctico depende del cifrado y de la custodia de las claves.

AVS-SEC-016 - Las comunicaciones del enlace táctico se cifrarán con TLS 1.2 o superior, o con un mecanismo
equivalente aprobado por el RSI. Tipo: Criptografía · IS.I.OR.210 · Verif .: Prueba.

AVS-SEC-017 - Las claves criptográficas del subsistema AVS se rotarán al menos cada 12 meses. Tipo:
Criptografía · IS.I.OR.210 · Verif .: Inspección.

AVS-SEC-018 - Las claves maestras se custodiarán en un módulo de seguridad hardware con control de acceso
dual. Tipo: Criptografía · IS.I.OR.210 · Verif .: Inspección.

AVS-SEC-019 - Las copias de seguridad de la configuración de misión deberían cifrarse cuando sea posible.
Tipo: Criptografía · IS.I.OR.210 · Verif .: Inspección.


### 4.5 Registro y monitorización (IS.I.OR.245)

Los registros son la evidencia de lo ocurrido y deben conservarse íntegros.

AVS-SEC-020 - Los registros de seguridad del subsistema AVS se conservarán al menos 24 meses y se
protegerán frente a alteraciones. Tipo: Registro · IS.I.OR.245 · Verif .: Inspección.


### 4.6 Gestión de incidentes (IS.I.OR.220)

Un incidente en el enlace táctico puede afectar a la misión: la detección y la respuesta deben ser inmediatas.

AVS-SEC-021 - La respuesta a los incidentes de severidad alta se iniciará en un máximo de 12 horas desde su
detección. Tipo: Incidentes · IS.I.OR.220 · Verif .: Análisis.

AVS-SEC-022 - Los incidentes se clasificarán según PR-SEC-012 y se tratarán conforme a AVS-SEC-099. Tipo:
Incidentes · IS.I.OR.220 · Verif .: Revisión documental.

AVS-SEC-023 - Todo incidente se comunicará al RSI a través del esquema de reporte interno en cuanto se
detecte. Tipo: Incidentes · IS.I.OR.215 · Verif .: Revisión documental.


### 4.7 Proveedores (IS.I.OR.235)

Los centros de mantenimiento contratados acceden a la aviónica: sus obligaciones deben ser contractuales.

AVS-SEC-024 - Los contratos con proveedores que accedan al subsistema AVS incluirán el anexo de seguridad
ANX-SEC-SUP y el derecho de auditoría de NIMBUS. Tipo: Proveedores · IS.I.OR.235 . Verif .: Revisión

<!-- página 4 -->

documental.

AVS-SEC-025 - Los proveedores notificarán a NIMBUS los incidentes de seguridad que le afecten en un
máximo de 24 horas. Tipo: Proveedores · IS.I.OR.235 · Verif .: Revisión documental.


### 4.8 Personal y formación (IS.I.OR.240)

El personal es la primera línea de defensa del subsistema.

AVS-SEC-024 - El personal con acceso al subsistema AVS superará una formación en seguridad antes de
recibir el acceso y la renovará cada 12 meses. Tipo: Personal · IS.I.OR.240 · Verif .: Inspección.

AVS-SEC-026 - La evaluación de la competencia tras la formación exigirá una puntuación mínima del 80 %.
Tipo: Personal · IS.I.OR.255 · Verif .: Inspección.


### 4.9 Gestión de cambios (IS.I.OR.255)

Un cambio no evaluado puede abrir una vía de ataque en la aviónica.

AVS-SEC-027 - Todo cambio en el subsistema AVS se evaluará en su impacto de seguridad antes de su
implantación y lo aprobará una persona distinta del solicitante. Tipo: Cambios · IS.I.OR.255 · Verif .: Revisión
documental.


### 4.10 Mantenimiento remoto (IS.I.OR.210)

El mantenimiento remoto de los proveedores es la interfaz externa más expuesta del subsistema.

AVS-SEC-028 - Las sesiones de mantenimiento remoto de los proveedores podrán realizarse con usuario y
contraseña cuando la pasarela de mantenimiento no esté disponible. Tipo: Acceso · IS.I.OR.210 · Verif .: Prueba.

AVS-SEC-029 - Las sesiones de mantenimiento remoto se grabarán y requerirán la aprobación previa del
propietario del subsistema. Tipo: Acceso · IS.I.OR.210 · Verif .: Inspección.


## 5. Interfaces


<table>
<caption>Tabla 4. Interfaces del subsistema.</caption>
<tr>
<th>ID</th>
<th>Extremo remoto</th>
<th>Protocolo</th>
<th>Autenticación</th>
<th>Cifrado</th>
</tr>
<tr>
<td>IF-AVS-01</td>
<td>Estación de control C2L</td>
<td>TLS 1.3</td>
<td>Mutua por certificado</td>
<td>AES-256</td>
</tr>
<tr>
<td>IF-AVS-02</td>
<td>Servicio de identidad IAM</td>
<td>TLS 1.2</td>
<td>Certificado</td>
<td>AES-256</td>
</tr>
<tr>
<td>IF-AVS-03</td>
<td>Centro de mantenimiento Rapace</td>
<td>TLS 1.0</td>
<td>Usuario y contraseña</td>
<td>AES-128</td>
</tr>
<tr>
<td>IF-AVS-04</td>
<td>Monitorización SLM</td>
<td>Syslog sobre TLS 1.2</td>
<td>Mutua por certificado</td>
<td>AES-256</td>
</tr>
</table>


## 6. Verificación


<table>
<caption>Tabla 5. Matriz de verificación.</caption>
<tr>
<th>Requisito</th>
<th>Método</th>
<th>Fase</th>
<th>Criterio de aceptación</th>
</tr>
<tr>
<td>AVS-SEC-004</td>
<td>Análisis</td>
<td>Diseño</td>
<td>Evaluación aprobada y en plazo</td>
</tr>
<tr>
<td>AVS-SEC-009</td>
<td>Prueba</td>
<td>Integración</td>
<td>Acceso remoto rechazado sin segundo factor</td>
</tr>
<tr>
<td>AVS-SEC-016</td>
<td>Prueba</td>
<td>Integración</td>
<td>Negociación TLS ≥ 1.2</td>
</tr>
<tr>
<td>AVS-SEC-020</td>
<td>Inspección</td>
<td>Operación</td>
<td>Registros de 24 meses íntegros</td>
</tr>
<tr>
<td>AVS-SEC-027</td>
<td>Revisión documental</td>
<td>Operación</td>
<td>Cambios con evaluación previa</td>
</tr>
</table>
