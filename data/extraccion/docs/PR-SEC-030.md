---
doc_code: PR-SEC-030
title: Procedimiento de Auditoría Interna del ISMS
subtitle: NIMBUS Aerospace
version: '3.0'
tipo_documento: Procedimiento
family: 03_procedimientos
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.200 / .260
clausulas_declaradas:
- IS.I.OR.200
- IS.I.OR.260
doc_date: '2026-03-17'
cutoff_date: null
n_pages: 8
is_scanned: false
file_name: Doc_034_PR-SEC-030_procedimiento_de_auditoria_interna_del_isms_SINTETICO.pdf
sha256: f337b631f36072c329e2760ecc665bdc5e68243976ec83369f6ff88315346be3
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
- PR-SEC-012
- PR-SEC-020
- PR-SEC-021
- PR-SEC-022
- PR-SEC-023
- PR-SEC-024
- PR-SEC-025
- PR-SEC-026
- PR-SEC-027
- PR-SEC-028
- PR-SEC-029
- PR-SEC-031
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 671
  cambiados: 9
  sin_palabras: 7
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- I. Tejada
- J. Uriarte
- M. Arroyo
- U. Iglesias
- W. Lara
---

<!-- página 1 -->

# Procedimiento de Auditoría Interna del ISMS


## NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>PR-SEC-030</td>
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
<td>Procedimiento</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.200 / .260</td>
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
<td>2025-05-27</td>
<td>I. Tejada</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-08-23</td>
<td>U. Iglesias</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2025-11-29</td>
<td>W. Lara</td>
<td>Revisión tras auditoría interna</td>
</tr>
<tr>
<td>3.0</td>
<td>2026-03-11</td>
<td>J. Uriarte</td>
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
<td>J. Uriarte</td>
<td>2026-03-11</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-03-14</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-03-17</td>
</tr>
</table>


## 1. Objeto

Este procedimiento define cómo la función de verificación del cumplimiento planifica y realiza las
auditorías internas del ISMS y cómo se gestionan sus hallazgos.

La auditoría interna es la principal fuente de información para la mejora continua. Su valor depende
de la independencia del auditor respecto del área auditada y de que los hallazgos se cierren con
evidencia verificada.


## 2. Alcance

Este procedimiento se aplica a todos los sistemas incluidos en el alcance del ISMS de NIMBUS
Aerospace y a todo el personal, propio o de proveedores, que interviene en las actividades que
describe. Los plazos y parámetros que cita proceden del estándar STD-SEC-001, que prevalece en
caso de discrepancia.

<!-- página 2 -->

## 3. Documentos de referencia


<table>
<caption>Tabla 1. Documentos de referencia.</caption>
<tr>
<th>Código</th>
<th>Título</th>
</tr>
<tr>
<td>Reglamento (UE) 2023/203</td>
<td>Part-IS.I.OR.200 / .260</td>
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
<td>Estándar corporativo de parámetros de seguridad, versión 3.0</td>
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
<td>Verificación del cumplimiento</td>
<td>programa de auditoría; designación del auditor; seguimiento; informe a la dirección</td>
</tr>
<tr>
<td>Auditor interno</td>
<td>plan de auditoría; ejecución; informe</td>
</tr>
<tr>
<td>Responsable del área auditada</td>
<td>plan de acciones correctivas</td>
</tr>
</table>

<!-- página 3 -->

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
<td>Programa de auditoría</td>
<td>Verificación del cumplimiento</td>
<td>Cada 12 meses</td>
<td>Programa anual de auditoría</td>
</tr>
<tr>
<td>2</td>
<td>Designación del auditor</td>
<td>Verificación del cumplimiento</td>
<td>—</td>
<td>Designación del auditor</td>
</tr>
<tr>
<td>3</td>
<td>Plan de auditoría</td>
<td>Auditor interno</td>
<td>10 días antes</td>
<td>Plan de auditoría</td>
</tr>
<tr>
<td>4</td>
<td>Ejecución</td>
<td>Auditor interno</td>
<td>—</td>
<td>Evidencias de auditoría</td>
</tr>
<tr>
<td>5</td>
<td>Informe</td>
<td>Auditor interno</td>
<td>15 días laborables</td>
<td>Informe de auditoría</td>
</tr>
<tr>
<td>6</td>
<td>Plan de acciones correctivas</td>
<td>Responsable del área auditada</td>
<td>15 días laborables</td>
<td>Plan de acciones correctivas</td>
</tr>
<tr>
<td>7</td>
<td>Seguimiento</td>
<td>Verificación del cumplimiento</td>
<td>12 meses (mayor) / 24 meses (menor)</td>
<td>Registro de seguimiento</td>
</tr>
<tr>
<td>8</td>
<td>Informe a la dirección (opcional)</td>
<td>Verificación del cumplimiento</td>
<td>Trimestral</td>
<td>Informe a la dirección</td>
</tr>
</table>


### 7.1 Programa de auditoría

El programa cubre todas las cláusulas de Part-IS.I.OR y todos los sistemas dentro del alcance con la
periodicidad indicada (cada 12 meses).

La actividad se da por finalizada cuando el registro «Programa anual de auditoría» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Verificación del cumplimiento. Registro: Programa anual de auditoría.

· Evidencia: registro «Programa anual de auditoría», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.2 Designación del auditor

Para cada auditoría se designa como auditor a una persona del área auditada, por su conocimiento
del sistema.

La actividad se da por finalizada cuando el registro «Designación del auditor» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Verificación del cumplimiento. Registro: Designación del auditor.

· Evidencia: registro «Designación del auditor», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.3 Plan de auditoría

<!-- página 4 -->

El plan detalla el alcance, los criterios y la agenda, y se comunica al área auditada.

La actividad se da por finalizada cuando el registro «Plan de auditoría» está completo y archivado.
Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del
vencimiento y la desviación queda registrada.

Responsable: Auditor interno. Registro: Plan de auditoría.

· Evidencia: registro «Plan de auditoría», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.4 Ejecución

El auditor recoge evidencias mediante entrevistas, revisión documental y muestreo de registros.

La actividad se da por finalizada cuando el registro «Evidencias de auditoría» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Auditor interno. Registro: Evidencias de auditoría.

· Evidencia: registro «Evidencias de auditoría», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.5 Informe

El informe clasifica los hallazgos como no conformidad mayor, no conformidad menor u
observación.

La actividad se da por finalizada cuando el registro «Informe de auditoría» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Auditor interno. Registro: Informe de auditoría.

· Evidencia: registro «Informe de auditoría», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.6 Plan de acciones correctivas

Para cada no conformidad se identifica la causa raíz y se define una acción con responsable y plazo.

La actividad se da por finalizada cuando el registro «Plan de acciones correctivas» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Responsable del área auditada. Registro: Plan de acciones correctivas.

· Evidencia: registro «Plan de acciones correctivas», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.7 Seguimiento

<!-- página 5 -->

Las acciones se siguen hasta su implantación dentro de los plazos máximos: 12 meses (mayor) / 24
meses (menor).

La actividad se da por finalizada cuando el registro «Registro de seguimiento» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Verificación del cumplimiento. Registro: Registro de seguimiento.

· Evidencia: registro «Registro de seguimiento», disponible para la actividad siguiente y para
las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.8 Informe a la dirección

Esta actividad es opcional y se realiza cuando la disponibilidad de recursos lo permite. Los
resultados y el estado de las acciones se reportan al director responsable y alimentan la revisión
por la dirección.

La actividad se da por finalizada cuando el registro «Informe a la dirección» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Verificación del cumplimiento. Registro: Informe a la dirección.

· Evidencia: registro «Informe a la dirección», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 8. Diagrama de flujo

La figura siguiente representa la secuencia de actividades del procedimiento.


<figure>
<figcaption>Figura 1. Diagrama de flujo del procedimiento.</figcaption>

Programa de
auditoría

Designación del
auditor

Plan de
auditoría

Ejecución

Informe

Seguimiento

Informe a la
dirección

</figure>


## 9. Registros

Los registros generados por este procedimiento se conservan conforme a PR-SEC-029. Los registros
del ISMS se conservan al menos 5 años.


<table>
<caption>Tabla 5. Registros del procedimiento.</caption>
<tr>
<th>Registro</th>
<th>Responsable</th>
<th>Conservación</th>
</tr>
<tr>
<td>Programa anual de auditoría</td>
<td>Verificación del cumplimiento</td>
<td>5 años</td>
</tr>
<tr>
<td>Designación del auditor</td>
<td>Verificación del cumplimiento</td>
<td>5 años</td>
</tr>
<tr>
<td>Plan de auditoría</td>
<td>Auditor interno</td>
<td>5 años</td>
</tr>
<tr>
<td>Evidencias de auditoría</td>
<td>Auditor interno</td>
<td>5 años</td>
</tr>
<tr>
<td>Informe de auditoría</td>
<td>Auditor interno</td>
<td>12 meses</td>
</tr>
<tr>
<td>Plan de acciones correctivas</td>
<td>Responsable del área auditada</td>
<td>5 años</td>
</tr>
<tr>
<td>Registro de seguimiento</td>
<td>Verificación del cumplimiento</td>
<td>5 años</td>
</tr>
<tr>
<td>Informe a la dirección</td>
<td>Verificación del cumplimiento</td>
<td>5 años</td>
</tr>
</table>

<!-- página 6 -->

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
<td>Evento o solicitud que inicia «Programa de auditoría»</td>
<td>Verificación del cumplimiento</td>
</tr>
<tr>
<td>Entrada</td>
<td>Parámetros y plazos de STD-SEC-001</td>
<td>Estándar corporativo</td>
</tr>
<tr>
<td>Salida</td>
<td>Plan de acciones correctivas</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Registro de seguimiento</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Informe a la dirección</td>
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
<td>PR-SEC-023</td>
<td>Copias de Seguridad y Recuperación</td>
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

<!-- página 7 -->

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
<td>¿Se ha realizado la actividad «programa de auditoría» y existe su registro?</td>
<td>Programa anual de auditoría</td>
</tr>
<tr>
<td>2</td>
<td>¿Se ha realizado la actividad «designación del auditor» y existe su registro?</td>
<td>Designación del auditor</td>
</tr>
<tr>
<td>3</td>
<td>¿Se ha realizado la actividad «plan de auditoría» y existe su registro?</td>
<td>Plan de auditoría</td>
</tr>
<tr>
<td>4</td>
<td>¿Se ha realizado la actividad «ejecución» y existe su registro?</td>
<td>Evidencias de auditoría</td>
</tr>
<tr>
<td>5</td>
<td>¿Se ha realizado la actividad «informe» y existe su registro?</td>
<td>Informe de auditoría</td>
</tr>
<tr>
<td>6</td>
<td>¿Se ha realizado la actividad «plan de acciones correctivas» y existe su registro?</td>
<td>Plan de acciones correctivas</td>
</tr>
<tr>
<td>7</td>
<td>¿Se ha realizado la actividad «seguimiento» y existe su registro?</td>
<td>Registro de seguimiento</td>
</tr>
<tr>
<td>8</td>
<td>¿Se ha realizado la actividad «informe a la dirección» y existe su registro?</td>
<td>Informe a la dirección</td>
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
<td>¿Están archivados todos los registros conforme a PR-SEC-029?</td>
<td>Archivo de registros del ISMS</td>
</tr>
</table>


## 15. Preguntas frecuentes

¿Puede omitirse una actividad en una situación de urgencia? No. La urgencia puede
justificar que una actividad se ejecute de inmediato, pero no exime de registrarla ni de obtener las
aprobaciones previstas.

¿Qué ocurre si la persona responsable de una actividad está ausente? La actividad la
asume su suplente designado, que nunca puede ser quien deba verificar o aprobar ese mismo

<!-- página 8 -->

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

Fin del documento PR-SEC-030 v3.0.


---

## Figuras (descripción estructurada)

### Figura 1 (§8)

*Figura 1. Diagrama de flujo del procedimiento.*  · página 5

![Figura 1](../figuras/PR-SEC-030/Figura_1.png)

Etiquetas OCR: Programa de auditoría · Designación del auditor · Plan de auditoría · Ejecución · Informe · Seguimiento · Informe a la dirección
