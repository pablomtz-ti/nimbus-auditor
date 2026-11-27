---
doc_code: POL-SEC-006
title: Política de Continuidad y Copias de Seguridad
subtitle: NIMBUS Aerospace
version: '2.0'
tipo_documento: Política temática
family: 02_politicas_y_estandares
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.210 / .220
clausulas_declaradas:
- IS.I.OR.210
- IS.I.OR.220
doc_date: '2026-03-16'
cutoff_date: null
n_pages: 5
is_scanned: false
file_name: Doc_023_POL-SEC-006_politica_de_continuidad_y_copias_de_seguridad_SINTETICO.pdf
sha256: a243298e920854380187b6512c859e0f0d86aad80f7a6e16f67fcc57e8e84620
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 11
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
- Tabla 4
- Tabla 5
figuras:
- Figura 1
docs_referenciados:
- ISMS-POL-NIMBUS
- MAN-ISMS-001
- PR-SEC-023
- SRS-SEC-C2L
- SRS-SEC-IAM
- SRS-SEC-MDR
- SRS-SEC-MPS
- SRS-SEC-OPC
- SRS-SEC-RMG
- SRS-SEC-SLM
- SRS-SEC-SUS
- SRS-SEC-TLM
- SRS-SEC-XIG
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 335
  cambiados: 5
  sin_palabras: 4
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- H. Salcedo
- K. Vidal
- M. Arroyo
- R. Ferrer
---

<!-- página 1 -->

# Política de Continuidad y Copias de Seguridad


## NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>POL-SEC-006</td>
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
<td>Política temática</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.210 / .220</td>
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
<td>2025-08-28</td>
<td>H. Salcedo</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-12-03</td>
<td>K. Vidal</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2026-03-10</td>
<td>R. Ferrer</td>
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
<td>R. Ferrer</td>
<td>2026-03-10</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-03-13</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-03-16</td>
</tr>
</table>


## 1. Objeto

Esta política establece las directrices para garantizar la recuperación de los sistemas y de la
información tras un incidente de seguridad. Se aplica junto con el procedimiento PR-SEC-023.

Part-IS exige que la organización sea capaz no solo de detectar y responder a los incidentes, sino
también de recuperarse de ellos. La recuperación depende de disponer de copias de seguridad
válidas, probadas y protegidas frente al mismo incidente que afecta a los datos originales.


## 2. Alcance

Esta política se aplica a todos los sistemas, personas y proveedores incluidos en el alcance del ISMS
de NIMBUS Aerospace, y en particular a los subsistemas del segmento terrestre NIMBUS-GCS. Los
parámetros numéricos que se citan proceden del estándar corporativo STD-SEC-001, que prevalece
en caso de discrepancia.

<!-- página 2 -->

## 3. Documentos relacionados


<table>
<caption>Tabla 1. Documentos relacionados.</caption>
<tr>
<th>Código</th>
<th>Título</th>
</tr>
<tr>
<td>ISMS-POL-NIMBUS</td>
<td>Política del sistema de gestión de seguridad de la información</td>
</tr>
<tr>
<td>MAN-ISMS-001</td>
<td>Manual de gestión de seguridad de la información</td>
</tr>
<tr>
<td>STD-SEC-001</td>
<td>Estándar corporativo de parámetros de seguridad</td>
</tr>
</table>


## 4. Definiciones


<table>
<caption>Tabla 2. Definiciones.</caption>
<tr>
<th>Término</th>
<th>Definición</th>
</tr>
<tr>
<td>Directriz</td>
<td>Regla de obligado cumplimiento identificada como DIR-nn</td>
</tr>
<tr>
<td>Propietario del sistema</td>
<td>Persona responsable de la aplicación de las medidas de seguridad en un sistema</td>
</tr>
<tr>
<td>RSI</td>
<td>Responsable de Seguridad de la Información</td>
</tr>
<tr>
<td>Excepción</td>
<td>Autorización temporal y documentada para no aplicar una directriz</td>
</tr>
<tr>
<td>Sistema</td>
<td>Cualquier sistema de información incluido en el alcance del ISMS</td>
</tr>
</table>


## 5. Principios

· Todo sistema dentro del alcance dispone de copias de seguridad.

· Al menos una copia se conserva fuera de línea o inmutable.

· Una copia que no se ha probado no se considera válida.

· Los objetivos de recuperación se definen y se aprueban.

· La continuidad se ensaya de forma periódica.


## 6. Obligaciones del personal

· Conocer y aplicar las directrices de esta política que afectan a su función.

· Comunicar de inmediato, por el canal de reporte interno, cualquier incumplimiento o debilidad
que detecte.

· No desactivar ni eludir las medidas de seguridad implantadas.

· Colaborar en las auditorías y en las revisiones que afecten a su área.


## 7. Directrices

Las directrices siguientes son de obligado cumplimiento. Cada una indica la cláusula de Part-IS.I.OR
que desarrolla.


### 7.1 Continuidad y copias de seguridad

La capacidad de recuperación depende de disponer de copias recientes, protegidas frente al mismo
incidente que afecta a los datos originales, y cuya restauración se haya comprobado.

DIR-01 - Deberá realizarse una copia de seguridad mensual de los datos y de la configuración del
sistema. (IS.I.OR.210)

<!-- página 3 -->

DIR-02 - La restauración de las copias de seguridad del sistema tendrá que probarse cuando su
propietario lo estime necesario. (IS.I.OR.220)

DIR-03 - Las copias de seguridad del sistema podrán conservarse en el mismo sistema que los
datos originales. (IS.I.OR.210)

DIR-04 - Han de definirse y aprobarse los objetivos de tiempo y de punto de recuperación del
sistema. (IS.I.OR.250)

DIR-05 - Ante la pérdida de una función de seguridad, el sistema debe pasar a un modo
degradado seguro. (IS.I.OR.210)

DIR-06 - El plan de continuidad que cubre al sistema ha de probarse al menos una vez al año.
(IS.I.OR.220)


### 7.2 Detección, respuesta y recuperación

Ninguna medida preventiva es infalible. La organización debe ser capaz de detectar un incidente,
responder a tiempo y, de forma expresa, recuperar la operación segura; la recuperación es una
exigencia propia y no una consecuencia automática de la respuesta.

DIR-07 - Deberán existir medios y procedimientos de recuperación que permitan restablecer la
operación segura del sistema tras un incidente, con objetivos de tiempo de recuperación definidos.
(IS.I.OR.220)

DIR-08 - Cada sistema ha de permitir aislar los componentes comprometidos sin perder las
funciones críticas. (IS.I.OR.220)

DIR-09 - Debe realizarse al menos un simulacro anual de respuesta a incidentes que incluya al
sistema. (IS.I.OR.220)


### 7.3 Criptografía y gestión de claves

La criptografía protege la confidencialidad de la información y, sobre todo, la integridad y la
autenticidad de las órdenes y del software. Su eficacia depende menos del algoritmo que de la
gestión de las claves: una clave mal custodiada o que no se renueva anula la protección.

DIR-10 - Se recomienda que los datos clasificados como Confidencial o Restringido almacenados
por el sistema se cifren en reposo. (IS.I.OR.210)


### 7.4 Registro, auditoría y conservación

Los registros son a la vez el medio de detección y la evidencia del funcionamiento del sistema de
gestión. Solo cumplen ambas funciones si son completos, íntegros y se conservan durante el
periodo exigido.

DIR-11 - Los registros del ISMS asociados al sistema (evaluaciones de riesgos, incidentes, cambios
y aprobaciones) han de conservarse durante un mínimo de 5 años. (IS.I.OR.245)


## 8. Supuestos de aplicación

Los supuestos siguientes ilustran cómo se aplican las directrices en situaciones habituales. No
añaden obligaciones nuevas.

Fallo de una copia. Se registra, se corrige su causa y la copia se repite; un sistema no puede
acumular copias fallidas sin que se informe al RSI.

<!-- página 4 -->

Incidente con cifrado malicioso de datos. La recuperación se realiza desde una copia anterior
al compromiso y conservada fuera de línea, y antes de volver a operar se verifica que el sistema
restaurado está limpio.

Prueba de restauración que supera el objetivo de tiempo. La prueba se considera no
satisfactoria y da lugar a una acción correctiva, aunque los datos se hayan recuperado.

Sistema nuevo. Sus objetivos de recuperación se definen y aprueban antes de la entrada en
operación, y condicionan el diseño de sus copias.


## 9. Aplicación por subsistema

La política se aplica a todos los subsistemas del segmento terrestre. La tabla siguiente indica, para
cada uno, la especificación que la concreta y los activos a los que debe prestarse más atención.


<table>
<caption>Tabla 3. Aplicación por subsistema.</caption>
<tr>
<th>Subsistema</th>
<th>Especificación</th>
<th>Activos de mayor relevancia</th>
</tr>
<tr>
<td>C2L - Enlace de Mando y Control</td>
<td>SRS-SEC-C2L</td>
<td>Controlador de enlace; Módulo criptográfico del enlace; Módems RF y satelital</td>
</tr>
<tr>
<td>MPS - Sistema de Planificación de Misión</td>
<td>SRS-SEC-MPS</td>
<td>Planes de misión aprobados; Servidor de validación de planes; Bases de datos cartográficas</td>
</tr>
<tr>
<td>MDR - Repositorio de Datos de Misión</td>
<td>SRS-SEC-MDR</td>
<td>Clúster de almacenamiento; Catálogo de misiones; Servicio de exportación</td>
</tr>
<tr>
<td>OPC - Consolas de Operador</td>
<td>SRS-SEC-OPC</td>
<td>Estaciones de trabajo de operador; Servidor de sesiones; Dispositivos de autenticación</td>
</tr>
<tr>
<td>RMG - Pasarela de Mantenimiento Remoto</td>
<td>SRS-SEC-RMG</td>
<td>Servidor de salto; Grabaciones de sesiones; Gestor de accesos temporales</td>
</tr>
<tr>
<td>TLM - Procesado de Telemetría</td>
<td>SRS-SEC-TLM</td>
<td>Decodificadores de telemetría; Motor de procesado; Bus de distribución</td>
</tr>
<tr>
<td>XIG - Pasarela de Interfaces Externas</td>
<td>SRS-SEC-XIG</td>
<td>Proxy de interfaces; Motor de validación de esquemas; Zona de cuarentena</td>
</tr>
<tr>
<td>IAM - Servicio de Identidad y Accesos</td>
<td>SRS-SEC-IAM</td>
<td>Directorio de identidades; Proveedor de identidad; Servicio de MFA</td>
</tr>
<tr>
<td>SLM - Registro y Monitorización de Seguridad</td>
<td>SRS-SEC-SLM</td>
<td>Recolectores de registros; Almacén de registros; Motor de correlación</td>
</tr>
<tr>
<td>SUS - Servicio de Actualización de Software</td>
<td>SRS-SEC-SUS</td>
<td>Repositorio de paquetes; Servicio y claves de firma; Orquestador de despliegues</td>
</tr>
</table>


### 10. Proceso

El proceso que desarrolla esta política consta de las etapas siguientes, que se ejecutan siempre en
este orden: copia de seguridad; copia fuera de línea; prueba de restauración; registro del resultado.
La figura siguiente lo resume.


<figure>
<figcaption>Figura 1. Etapas del proceso que desarrolla la política.</figcaption>

Copia de
seguridad

Copia fuera de
línea

Prueba de
restauración

Registro del
resultado

</figure>


### 11. Roles y responsabilidades

<!-- página 5 -->

Las responsabilidades se asignan según la matriz RACI siguiente (R = ejecuta, A = aprueba y rinde
cuentas, C = consultado, I = informado). Cada actividad tiene exactamente un rol A.


<table>
<caption>Tabla 4. Matriz RACI.</caption>
<tr>
<th>Actividad</th>
<th>Dirección</th>
<th>RSI</th>
<th>Propietario del sistema</th>
<th>Personal</th>
</tr>
<tr>
<td>Definición de objetivos de recuperación</td>
<td>I</td>
<td>I</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Ejecución de las copias de seguridad</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>C</td>
</tr>
<tr>
<td>Prueba de restauración</td>
<td>A</td>
<td>R</td>
<td>C</td>
<td>I</td>
</tr>
<tr>
<td>Custodia de las copias fuera de línea</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Ensayo del plan de continuidad</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
</table>


### 12. Indicadores

El cumplimiento de la política se mide con los indicadores siguientes, coherentes con las directrices
de esta política.

Tabla 5. Indicadores de cumplimiento.

Indicador

Objetivo

Medición

Directriz


### 13. Excepciones

Toda excepción a esta política deberá ser solicitada por el propietario del sistema, aprobada por el
RSI y documentada con su justificación y sus medidas compensatorias. Las excepciones tienen una
vigencia máxima de 12 meses y se registran en el registro de excepciones.


### 14. Cumplimiento y revisión

El incumplimiento de esta política se gestiona conforme al régimen disciplinario de la organización
y, en el caso de los proveedores, conforme a las cláusulas contractuales aplicables.

Esta política se revisa al menos cada 12 meses y siempre que se produzcan cambios significativos
en la organización, en los sistemas o en el entorno de amenazas.


---

## Figuras (descripción estructurada)

### Figura 1 (§10)

*Figura 1. Etapas del proceso que desarrolla la política.*  · página 4

![Figura 1](../figuras/POL-SEC-006/Figura_1.png)

Etiquetas OCR: Copia de seguridad · Copia fuera de línea · Prueba de restauración · Registro del resultado
