---
doc_code: PR-SEC-023
title: Procedimiento de Copias de Seguridad y Recuperación
subtitle: NIMBUS Aerospace
version: '4.0'
tipo_documento: Procedimiento
family: 03_procedimientos
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.220
clausulas_declaradas:
- IS.I.OR.220
doc_date: '2026-04-26'
cutoff_date: null
n_pages: 8
is_scanned: false
file_name: Doc_027_PR-SEC-023_procedimiento_de_copias_de_seguridad_y_recuperac_SINTETICO.pdf
sha256: 0a7e97bcd24dc84168c5485cfc80ad424c50e1316ce9da39ed356533ec0a25b8
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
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
docs_referenciados:
- ISMS-POL-NIMBUS
- LISTA-DOC
- MAN-ISMS-001
- POL-SEC-006
- PR-SEC
- PR-SEC-012
- PR-SEC-020
- PR-SEC-021
- PR-SEC-022
- PR-SEC-024
- PR-SEC-025
- PR-SEC-026
- PR-SEC-027
- PR-SEC-028
- PR-SEC-029
- PR-SEC-030
- PR-SEC-031
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 697
  cambiados: 8
  sin_palabras: 8
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- J. Uriarte
- M. Arroyo
- P. Domingo
- X. Montiel
- Z. Olmedo
---

<!-- página 1 -->

# Procedimiento de Copias de Seguridad y Recuperación


## NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>PR-SEC-023</td>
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
<td>Procedimiento</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.220</td>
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
<td>2025-03-25</td>
<td>J. Uriarte</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-07-02</td>
<td>Z. Olmedo</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2025-10-03</td>
<td>P. Domingo</td>
<td>Revisión tras auditoría interna</td>
</tr>
<tr>
<td>3.0</td>
<td>2026-01-08</td>
<td>Z. Olmedo</td>
<td>Actualización por cambios en el sistema</td>
</tr>
<tr>
<td>4.0</td>
<td>2026-04-20</td>
<td>X. Montiel</td>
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
<td>X. Montiel</td>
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


## 1. Objeto

Este procedimiento define cómo se realizan, protegen y prueban las copias de seguridad, y cómo se
recuperan los sistemas tras un incidente. Desarrolla la política POL-SEC-006.

La capacidad de recuperación exigida por Part-IS solo existe si las copias son recientes, están
protegidas frente al mismo incidente que afecta a los datos originales y se ha comprobado que
pueden restaurarse.


## 2. Alcance

Este procedimiento se aplica a todos los sistemas incluidos en el alcance del ISMS de NIMBUS
Aerospace y a todo el personal, propio o de proveedores, que interviene en las actividades que

<!-- página 2 -->

describe. Los plazos y parámetros que cita proceden del estándar STD-SEC-001, que prevalece en
caso de discrepancia.


## 3. Documentos de referencia


<table>
<caption>Tabla 1. Documentos de referencia.</caption>
<tr>
<th>Código</th>
<th>Título</th>
</tr>
<tr>
<td>Reglamento (UE) 2023/203</td>
<td>Part-IS.I.OR.220</td>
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
<td>Estándar corporativo de parámetros de seguridad, versión 2.0</td>
</tr>
<tr>
<td>LISTA-DOC</td>
<td>Lista maestra de documentos del ISMS</td>
</tr>
<tr>
<td>PR-SEC-029</td>
<td>Procedimiento de control de registros</td>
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
<td>Actividad</td>
<td>Cada uno de los pasos numerados del capítulo de desarrollo</td>
</tr>
<tr>
<td>Plazo</td>
<td>Tiempo máximo para completar una actividad, contado desde el fin de la anterior salvo indicación expresa</td>
</tr>
<tr>
<td>Registro</td>
<td>Evidencia documental de que una actividad se ha realizado</td>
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
<td>Autoridad competente</td>
<td>Autoridad de supervisión designada conforme al Reglamento (UE) 2023/203</td>
</tr>
</table>


## 5. Criterios generales

· Todas las actividades se registran en la herramienta corporativa correspondiente; no se
admiten registros en soportes personales.

· Los plazos son máximos. Cuando un plazo no puede cumplirse, el responsable lo comunica al
RSI antes de su vencimiento.

· Las situaciones de urgencia no eximen del registro ni de las aprobaciones previstas en este
procedimiento.

· Quien ejecuta una actividad no verifica ni aprueba su propio trabajo.

· Las desviaciones respecto a este procedimiento se tratan como no conformidades del ISMS.


## 6. Roles


<table>
<caption>Tabla 3. Roles que intervienen.</caption>
<tr>
<th>Rol</th>
<th>Actividades a su cargo</th>
</tr>
<tr>
<td>Propietario del sistema</td>
<td>definición de objetivos de recuperación; prueba de restauración</td>
</tr>
</table>

<!-- página 3 -->

<table>
<tr>
<th>Rol</th>
<th>Actividades a su cargo</th>
</tr>
<tr>
<td>Administrador del sistema</td>
<td>copia de seguridad; verificación de la copia; copia fuera de línea; tratamiento de fallos</td>
</tr>
<tr>
<td>Equipo de respuesta</td>
<td>restauración tras un incidente</td>
</tr>
<tr>
<td>RSI</td>
<td>lecciones aprendidas</td>
</tr>
</table>


## 7. Desarrollo

La tabla siguiente resume las actividades del procedimiento, que se ejecutan en el orden indicado.
Cada actividad se describe a continuación de la tabla.


<table>
<caption>Tabla 4. Actividades del procedimiento.</caption>
<tr>
<th>N.º</th>
<th>Actividad</th>
<th>Responsable</th>
<th>Plazo</th>
<th>Registro</th>
</tr>
<tr>
<td>1</td>
<td>Definición de objetivos de recuperación</td>
<td>Propietario del sistema</td>
<td>Anual</td>
<td>Objetivos RTO y RPO aprobados</td>
</tr>
<tr>
<td>2</td>
<td>Copia de seguridad</td>
<td>Administrador del sistema</td>
<td>Diaria</td>
<td>Registro de copia</td>
</tr>
<tr>
<td>3</td>
<td>Verificación de la copia (opcional)</td>
<td>Administrador del sistema</td>
<td>Diaria</td>
<td>Resultado de la verificación</td>
</tr>
<tr>
<td>4</td>
<td>Copia fuera de línea</td>
<td>Administrador del sistema</td>
<td>Semanal</td>
<td>Registro de copia inmutable</td>
</tr>
<tr>
<td>5</td>
<td>Prueba de restauración</td>
<td>Propietario del sistema</td>
<td>Cada 36 meses</td>
<td>Informe de prueba de restauración</td>
</tr>
<tr>
<td>6</td>
<td>Tratamiento de fallos</td>
<td>Administrador del sistema</td>
<td>24 horas</td>
<td>Incidencia y acción correctiva</td>
</tr>
<tr>
<td>7</td>
<td>Restauración tras un incidente</td>
<td>Equipo de respuesta</td>
<td>Según RTO</td>
<td>Informe de recuperación</td>
</tr>
<tr>
<td>8</td>
<td>Lecciones aprendidas</td>
<td>RSI</td>
<td>15 días laborables</td>
<td>Informe de lecciones aprendidas</td>
</tr>
</table>


### 7.1 Definición de objetivos de recuperación

El propietario define los objetivos de tiempo y de punto de recuperación de su sistema, que
aprueba el RSI.

La actividad se da por finalizada cuando el registro «Objetivos RTO y RPO aprobados» está completo
y archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Propietario del sistema. Registro: Objetivos RTO y RPO aprobados.

· Evidencia: registro «Objetivos RTO y RPO aprobados», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.2 Copia de seguridad

Se realiza una copia de los datos y de la configuración con la frecuencia indicada (diaria). La copia
se cifra.

La actividad se da por finalizada cuando el registro «Registro de copia» está completo y archivado.
Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del

<!-- página 4 -->

vencimiento y la desviación queda registrada.

Responsable: Administrador del sistema. Registro: Registro de copia.

· Evidencia: registro «Registro de copia», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.3 Verificación de la copia

Esta actividad es opcional y se realiza cuando la disponibilidad de recursos lo permite. Se
comprueba que cada copia ha finalizado correctamente y que su integridad es válida.

La actividad se da por finalizada cuando el registro «Resultado de la verificación» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Administrador del sistema. Registro: Resultado de la verificación.

· Evidencia: registro «Resultado de la verificación», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.4 Copia fuera de línea

Al menos una copia se traslada a un soporte fuera de línea o inmutable, separado del sistema
original.

La actividad se da por finalizada cuando el registro «Registro de copia inmutable» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Administrador del sistema. Registro: Registro de copia inmutable.

· Evidencia: registro «Registro de copia inmutable», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.5 Prueba de restauración

Se restaura una copia completa en un entorno de prueba con la periodicidad indicada (cada 36
meses) y se mide el tiempo real de recuperación.

La actividad se da por finalizada cuando el registro «Informe de prueba de restauración» está
completo y archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo
comunica al RSI antes del vencimiento y la desviación queda registrada.

Responsable: Propietario del sistema. Registro: Informe de prueba de restauración.

· Evidencia: registro «Informe de prueba de restauración», disponible para la actividad
siguiente y para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.6 Tratamiento de fallos

Toda copia o prueba fallida se registra y se corrige en un máximo de 24 horas; la copia se repite.

<!-- página 5 -->

La actividad se da por finalizada cuando el registro «Incidencia y acción correctiva» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Administrador del sistema. Registro: Incidencia y acción correctiva.

· Evidencia: registro «Incidencia y acción correctiva», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.7 Restauración tras un incidente

Tras un incidente, el equipo de respuesta restaura el sistema desde una copia anterior al
compromiso.

La actividad se da por finalizada cuando el registro «Informe de recuperación» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Equipo de respuesta. Registro: Informe de recuperación.

· Evidencia: registro «Informe de recuperación», disponible para la actividad siguiente y para
las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.8 Lecciones aprendidas

Las desviaciones respecto a los objetivos de recuperación se analizan y se trasladan a la mejora
continua.

La actividad se da por finalizada cuando el registro «Informe de lecciones aprendidas» está
completo y archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo
comunica al RSI antes del vencimiento y la desviación queda registrada.

Responsable: RSI. Registro: Informe de lecciones aprendidas.

· Evidencia: registro «Informe de lecciones aprendidas», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 8. Diagrama de flujo

La figura siguiente representa la secuencia de actividades del procedimiento.


<figure>
<figcaption>Figura 1. Diagrama de flujo del procedimiento.</figcaption>

Definición de
objetivos de
recuperación

Copia de
seguridad

Verificación de
la copia

Copia fuera de
línea

Prueba de
restauración

Tratamiento de
fallos

Restauración
tras un
incidente

Lecciones
aprendidas

</figure>


## 9. Registros

Los registros generados por este procedimiento se conservan conforme a PR-SEC-029. Los registros
del ISMS se conservan al menos 5 años.

Tabla 5. Registros del procedimiento.

<!-- página 6 -->

<table>
<tr>
<th>Registro</th>
<th>Responsable</th>
<th>Conservación</th>
</tr>
<tr>
<td>Objetivos RTO y RPO aprobados</td>
<td>Propietario del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Registro de copia</td>
<td>Administrador del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Resultado de la verificación</td>
<td>Administrador del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Registro de copia inmutable</td>
<td>Administrador del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Informe de prueba de restauración</td>
<td>Propietario del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Incidencia y acción correctiva</td>
<td>Administrador del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Informe de recuperación</td>
<td>Equipo de respuesta</td>
<td>5 años</td>
</tr>
<tr>
<td>Informe de lecciones aprendidas</td>
<td>RSI</td>
<td>5 años</td>
</tr>
</table>


## 10. Entradas y salidas


<table>
<caption>Tabla 6. Entradas y salidas del procedimiento.</caption>
<tr>
<th>Tipo</th>
<th>Elemento</th>
<th>Origen o destino</th>
</tr>
<tr>
<td>Entrada</td>
<td>Evento o solicitud que inicia «Definición de objetivos de recuperación»</td>
<td>Propietario del sistema</td>
</tr>
<tr>
<td>Entrada</td>
<td>Parámetros y plazos de STD-SEC-001</td>
<td>Estándar corporativo</td>
</tr>
<tr>
<td>Salida</td>
<td>Incidencia y acción correctiva</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Informe de recuperación</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Informe de lecciones aprendidas</td>
<td>Archivo de registros del ISMS</td>
</tr>
</table>


## 11. Indicadores


<table>
<caption>Tabla 7. Indicadores del procedimiento.</caption>
<tr>
<th>Indicador</th>
<th>Objetivo</th>
<th>Medición</th>
</tr>
<tr>
<td>Actividades ejecutadas dentro de plazo</td>
<td>≥ 95 %</td>
<td>Trimestral</td>
</tr>
<tr>
<td>Registros completos y archivados</td>
<td>100 %</td>
<td>Semestral</td>
</tr>
<tr>
<td>Desviaciones detectadas en auditoría interna</td>
<td>0 no conformidades mayores</td>
<td>Anual</td>
</tr>
</table>


## 12. Relación con otros procedimientos


<table>
<caption>Tabla 8. Relación con otros procedimientos.</caption>
<tr>
<th>Procedimiento</th>
<th>Relación</th>
</tr>
<tr>
<td>PR-SEC-020</td>
<td>Gestión de Accesos</td>
</tr>
<tr>
<td>PR-SEC-021</td>
<td>Gestión de Cambios</td>
</tr>
<tr>
<td>PR-SEC-022</td>
<td>Gestión de Vulnerabilidades y Parches</td>
</tr>
<tr>
<td>PR-SEC-024</td>
<td>Gestión de Claves Criptográficas</td>
</tr>
<tr>
<td>PR-SEC-025</td>
<td>Evaluación y Tratamiento de Riesgos</td>
</tr>
<tr>
<td>PR-SEC-026</td>
<td>Reporte Externo a la Autoridad Competente</td>
</tr>
<tr>
<td>PR-SEC-027</td>
<td>Supervisión de Proveedores</td>
</tr>
<tr>
<td>PR-SEC-028</td>
<td>Formación y Concienciación</td>
</tr>
<tr>
<td>PR-SEC-029</td>
<td>Control de Registros</td>
</tr>
</table>

<!-- página 7 -->

<table>
<tr>
<th>Procedimiento</th>
<th>Relación</th>
</tr>
<tr>
<td>PR-SEC-030</td>
<td>Auditoría Interna del ISMS</td>
</tr>
<tr>
<td>PR-SEC-031</td>
<td>Respuesta a Hallazgos de la Autoridad Competente</td>
</tr>
<tr>
<td>PR-SEC-012</td>
<td>Respuesta a incidentes</td>
</tr>
</table>


Cuando la ejecución de este procedimiento revela un evento de seguridad, se comunica por el
esquema de reporte interno; cuando exige modificar un sistema, la modificación se tramita como
un cambio; y todos los registros que genera se conservan conforme al procedimiento de control de
registros.


### 13. Formulario de registro

Cada ejecución del procedimiento se documenta con los campos mínimos de la tabla siguiente.


<table>
<caption>Tabla 9. Campos mínimos del registro.</caption>
<tr>
<th>Campo</th>
<th>Descripción</th>
<th>Obligatorio</th>
</tr>
<tr>
<td>Identificador</td>
<td>Código único de la ejecución</td>
<td>Sí</td>
</tr>
<tr>
<td>Fecha y hora de inicio</td>
<td>Momento en que se inicia la primera actividad</td>
<td>Sí</td>
</tr>
<tr>
<td>Sistema afectado</td>
<td>Sistema o sistemas dentro del alcance</td>
<td>Sí</td>
</tr>
<tr>
<td>Responsable de cada actividad</td>
<td>Persona que la ejecuta</td>
<td>Sí</td>
</tr>
<tr>
<td>Fecha y hora de cada actividad</td>
<td>Permite comprobar el cumplimiento de los plazos</td>
<td>Sí</td>
</tr>
<tr>
<td>Evidencias</td>
<td>Referencia a los registros generados</td>
<td>Sí</td>
</tr>
<tr>
<td>Desviaciones</td>
<td>Plazos superados y su justificación</td>
<td>Cuando existan</td>
</tr>
<tr>
<td>Fecha de cierre</td>
<td>Momento en que finaliza la última actividad</td>
<td>Sí</td>
</tr>
</table>


## 14. Lista de comprobación para auditoría

La auditoría interna comprueba, para una muestra de ejecuciones del procedimiento, los puntos de
la tabla siguiente.


<table>
<caption>Tabla 10. Lista de comprobación.</caption>
<tr>
<th>N.º</th>
<th>Comprobación</th>
<th>Evidencia esperada</th>
</tr>
<tr>
<td>1</td>
<td>¿Se ha realizado la actividad «definición de objetivos de recuperación» y existe su registro?</td>
<td>Objetivos RTO y RPO aprobados</td>
</tr>
<tr>
<td>2</td>
<td>¿Se ha realizado la actividad «copia de seguridad» y existe su registro?</td>
<td>Registro de copia</td>
</tr>
<tr>
<td>3</td>
<td>¿Se ha realizado la actividad «verificación de la copia» y existe su registro?</td>
<td>Resultado de la verificación</td>
</tr>
<tr>
<td>4</td>
<td>¿Se ha realizado la actividad «copia fuera de línea» y existe su registro?</td>
<td>Registro de copia inmutable</td>
</tr>
<tr>
<td>5</td>
<td>¿Se ha realizado la actividad «prueba de restauración» y existe su registro?</td>
<td>Informe de prueba de restauración</td>
</tr>
<tr>
<td>6</td>
<td>¿Se ha realizado la actividad «tratamiento de fallos» y existe su registro?</td>
<td>Incidencia y acción correctiva</td>
</tr>
<tr>
<td>7</td>
<td>¿Se ha realizado la actividad «restauración tras un incidente» y existe su registro?</td>
<td>Informe de recuperación</td>
</tr>
</table>

<!-- página 8 -->

<table>
<tr>
<th>N.º</th>
<th>Comprobación</th>
<th>Evidencia esperada</th>
</tr>
<tr>
<td>8</td>
<td>¿Se ha realizado la actividad «lecciones aprendidas» y existe su registro?</td>
<td>Informe de lecciones aprendidas</td>
</tr>
<tr>
<td>9</td>
<td>¿Constan la fecha y la hora de cada actividad, de modo que puedan comprobarse los plazos?</td>
<td>Marcas de tiempo del registro</td>
</tr>
<tr>
<td>10</td>
<td>¿Se han comunicado al RSI las desviaciones de plazo antes de su vencimiento?</td>
<td>Registro de desviaciones</td>
</tr>
<tr>
<td>11</td>
<td>¿Están archivados todos los registros conforme a PR-SEC- 029?</td>
<td>Archivo de registros del ISMS</td>
</tr>
</table>


## 15. Preguntas frecuentes

¿Puede omitirse una actividad en una situación de urgencia? No. La urgencia puede
justificar que una actividad se ejecute de inmediato, pero no exime de registrarla ni de obtener las
aprobaciones previstas.

¿Qué ocurre si la persona responsable de una actividad está ausente? La actividad la
asume su suplente designado, que nunca puede ser quien deba verificar o aprobar ese mismo
trabajo.

¿Desde cuándo se cuentan los plazos? Desde el fin de la actividad anterior, salvo que la
actividad indique expresamente otro origen.

¿Quién decide ante una discrepancia entre este procedimiento y otro documento?
Prevalece el estándar corporativo vigente; el RSI resuelve las dudas de interpretación y promueve
la corrección del documento que corresponda.

¿Cómo se trata un incumplimiento del procedimiento? Como una no conformidad del ISMS,
con análisis de causa y acción correctiva.


## 16. Revisión del procedimiento

Este procedimiento se revisa al menos cada 12 meses y siempre que cambien los sistemas, la
organización o los requisitos aplicables. Las modificaciones se gestionan conforme a PR-SEC-021.


---

## Figuras (descripción estructurada)

### Figura 1 (§8)

*Figura 1. Diagrama de flujo del procedimiento.*  · página 5

![Figura 1](../figuras/PR-SEC-023/Figura_1.png)

Etiquetas OCR: Definición de objetivos de recuperación · Copia de seguridad · Verificación de la copia · Copia fuera de línea · Prueba de restauración · Tratamiento de fallos · Restauración tras un incidente · Lecciones aprendidas
