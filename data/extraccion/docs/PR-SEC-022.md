---
doc_code: PR-SEC-022
title: Procedimiento de Gestión de Vulnerabilidades y Parches
subtitle: NIMBUS Aerospace
version: '3.0'
tipo_documento: Procedimiento
family: 03_procedimientos
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.210 / .230
clausulas_declaradas:
- IS.I.OR.210
- IS.I.OR.230
doc_date: '2026-02-10'
cutoff_date: null
n_pages: 8
is_scanned: false
file_name: Doc_026_PR-SEC-022_procedimiento_de_gestion_de_vulnerabilidades_y_p_SINTETICO.pdf
sha256: 8f21b26f0479d1b7708edb86c6e44781b6a878c20c46d9f83a6f96b781f8c52b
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
- PR-SEC-023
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
  reemplazados: 717
  cambiados: 2
  sin_palabras: 8
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- A. Ibarra
- E. Pascual
- M. Arroyo
- O. Cifuentes
- X. Montiel
---

<!-- página 1 -->

# Procedimiento de Gestión de Vulnerabilidades y Parches


## NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>PR-SEC-022</td>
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
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.210 / .230</td>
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
<td>2025-04-18</td>
<td>X. Montiel</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-07-23</td>
<td>X. Montiel</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2025-10-30</td>
<td>A. Ibarra</td>
<td>Revisión tras auditoría interna</td>
</tr>
<tr>
<td>3.0</td>
<td>2026-02-04</td>
<td>O. Cifuentes</td>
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
<td>O. Cifuentes</td>
<td>2026-02-04</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-02-07</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-02-10</td>
</tr>
</table>


## 1. Objeto

Este procedimiento define cómo se identifican, valoran, corrigen y verifican las vulnerabilidades de
los sistemas dentro del alcance del ISMS.

Las vulnerabilidades conocidas y no corregidas son la vía de ataque más frecuente. El
procedimiento fija plazos máximos de corrección según la severidad y enlaza con el reporte externo
cuando una vulnerabilidad puede suponer un riesgo significativo para la seguridad aérea.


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
<td>Part-IS.I.OR.210 / .230</td>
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
<td>Analista de vulnerabilidades</td>
<td>seguimiento de avisos; análisis periódico; registro y clasificación; verificación; cierre</td>
</tr>
</table>

<!-- página 3 -->

<table>
<tr>
<th>Rol</th>
<th>Actividades a su cargo</th>
</tr>
<tr>
<td>Propietario del sistema</td>
<td>asignación</td>
</tr>
<tr>
<td>RSI</td>
<td>evaluación del riesgo operacional</td>
</tr>
<tr>
<td>Administrador del sistema</td>
<td>corrección</td>
</tr>
<tr>
<td>El administrador del sistema afectado</td>
<td>medidas compensatorias</td>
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
<td>Seguimiento de avisos</td>
<td>Analista de vulnerabilidades</td>
<td>Diario</td>
<td>Registro de avisos</td>
</tr>
<tr>
<td>2</td>
<td>Análisis periódico</td>
<td>Analista de vulnerabilidades</td>
<td>Cada 3 meses</td>
<td>Informe de análisis</td>
</tr>
<tr>
<td>3</td>
<td>Registro y clasificación</td>
<td>Analista de vulnerabilidades</td>
<td>2 días laborables</td>
<td>Registro de vulnerabilidades</td>
</tr>
<tr>
<td>4</td>
<td>Asignación</td>
<td>Propietario del sistema</td>
<td>1 día laborable</td>
<td>Responsable asignado</td>
</tr>
<tr>
<td>5</td>
<td>Evaluación del riesgo operacional</td>
<td>RSI</td>
<td>2 días laborables</td>
<td>Evaluación de notificabilidad</td>
</tr>
<tr>
<td>6</td>
<td>Corrección</td>
<td>Administrador del sistema</td>
<td>90 / 180 / 365 días (crítica / alta / media)</td>
<td>Registro de parcheo</td>
</tr>
<tr>
<td>7</td>
<td>Medidas compensatorias</td>
<td>El administrador del sistema afectado</td>
<td>Antes de vencer el plazo</td>
<td>Excepción aprobada</td>
</tr>
<tr>
<td>8</td>
<td>Verificación</td>
<td>Analista de vulnerabilidades</td>
<td>5 días laborables</td>
<td>Informe de reanálisis</td>
</tr>
<tr>
<td>9</td>
<td>Cierre</td>
<td>Analista de vulnerabilidades</td>
<td>—</td>
<td>Vulnerabilidad cerrada</td>
</tr>
</table>


### 7.1 Seguimiento de avisos

Se revisan a diario los avisos de fabricantes, autoridades y fuentes de inteligencia aplicables a los
componentes inventariados.

La actividad se da por finalizada cuando el registro «Registro de avisos» está completo y archivado.
Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del
vencimiento y la desviación queda registrada.

Responsable: Analista de vulnerabilidades. Registro: Registro de avisos.

· Evidencia: registro «Registro de avisos», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.2 Análisis periódico

Se ejecuta un análisis de vulnerabilidades de todos los sistemas con la periodicidad indicada (cada
3 meses).

<!-- página 4 -->

La actividad se da por finalizada cuando el registro «Informe de análisis» está completo y archivado.
Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del
vencimiento y la desviación queda registrada.

Responsable: Analista de vulnerabilidades. Registro: Informe de análisis.

· Evidencia: registro «Informe de análisis», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.3 Registro y clasificación

Cada vulnerabilidad se registra con su severidad (crítica, alta, media o baja) y los sistemas
afectados.

La actividad se da por finalizada cuando el registro «Registro de vulnerabilidades» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Analista de vulnerabilidades. Registro: Registro de vulnerabilidades.

· Evidencia: registro «Registro de vulnerabilidades», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.4 Asignación

El propietario asigna un responsable de la corrección y una fecha límite conforme a los plazos del
estándar.

La actividad se da por finalizada cuando el registro «Responsable asignado» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Propietario del sistema. Registro: Responsable asignado.

· Evidencia: registro «Responsable asignado», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.5 Evaluación del riesgo operacional

El RSI valora si la vulnerabilidad puede representar un riesgo significativo para la seguridad aérea;
en ese caso activa el reporte externo conforme a PR-SEC-026.

La actividad se da por finalizada cuando el registro «Evaluación de notificabilidad» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: RSI. Registro: Evaluación de notificabilidad.

· Evidencia: registro «Evaluación de notificabilidad», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 7.6 Corrección

<!-- página 5 -->

La vulnerabilidad se corrige, mediante un cambio aprobado, dentro del plazo máximo según su
severidad: 90 / 180 / 365 días (crítica / alta / media).

La actividad se da por finalizada cuando el registro «Registro de parcheo» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Administrador del sistema. Registro: Registro de parcheo.

· Evidencia: registro «Registro de parcheo», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 7.7 Medidas compensatorias

Si la corrección no es posible en plazo, las medidas compensatorias y la excepción deben ser
aprobadas por el administrador del sistema afectado antes del vencimiento.

La actividad se da por finalizada cuando el registro «Excepción aprobada» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: El administrador del sistema afectado. Registro: Excepción aprobada.

· Evidencia: registro «Excepción aprobada», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 7.8 Verificación

Se repite el análisis para confirmar que la vulnerabilidad ha quedado corregida.

La actividad se da por finalizada cuando el registro «Informe de reanálisis» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Analista de vulnerabilidades. Registro: Informe de reanálisis.

· Evidencia: registro «Informe de reanálisis», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.9 Cierre

La vulnerabilidad se cierra solo con la verificación satisfactoria.

La actividad se da por finalizada cuando el registro «Vulnerabilidad cerrada» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Analista de vulnerabilidades. Registro: Vulnerabilidad cerrada.

· Evidencia: registro «Vulnerabilidad cerrada», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 8. Diagrama de flujo

<!-- página 6 -->

La figura siguiente representa la secuencia de actividades del procedimiento.


<figure>
<figcaption>Figura 1. Diagrama de flujo del procedimiento.</figcaption>

Seguimiento de
avisos

Análisis
periódico

Registro y
clasificación

Asignación

Evaluación del
riesgo
operacional

Corrección

Medidas
compensatorias

Cierre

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
<td>Registro de avisos</td>
<td>Analista de vulnerabilidades</td>
<td>5 años</td>
</tr>
<tr>
<td>Informe de análisis</td>
<td>Analista de vulnerabilidades</td>
<td>5 años</td>
</tr>
<tr>
<td>Registro de vulnerabilidades</td>
<td>Analista de vulnerabilidades</td>
<td>3 meses</td>
</tr>
<tr>
<td>Responsable asignado</td>
<td>Propietario del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Evaluación de notificabilidad</td>
<td>RSI</td>
<td>5 años</td>
</tr>
<tr>
<td>Registro de parcheo</td>
<td>Administrador del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Excepción aprobada</td>
<td>El administrador del sistema afectado</td>
<td>5 años</td>
</tr>
<tr>
<td>Informe de reanálisis</td>
<td>Analista de vulnerabilidades</td>
<td>5 años</td>
</tr>
<tr>
<td>Vulnerabilidad cerrada</td>
<td>Analista de vulnerabilidades</td>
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
<td>Evento o solicitud que inicia «Seguimiento de avisos»</td>
<td>Analista de vulnerabilidades</td>
</tr>
<tr>
<td>Entrada</td>
<td>Parámetros y plazos de STD-SEC-001</td>
<td>Estándar corporativo</td>
</tr>
<tr>
<td>Salida</td>
<td>Excepción aprobada</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Informe de reanálisis</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Vulnerabilidad cerrada</td>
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

Tabla 8. Relación con otros procedimientos.

<!-- página 7 -->

<table>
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
<td>¿Se ha realizado la actividad «seguimiento de avisos» y existe su registro?</td>
<td>Registro de avisos</td>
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
<td>2</td>
<td>¿Se ha realizado la actividad «análisis periódico» y existe su registro?</td>
<td>Informe de análisis</td>
</tr>
<tr>
<td>3</td>
<td>¿Se ha realizado la actividad «registro y clasificación» y existe su registro?</td>
<td>Registro de vulnerabilidades</td>
</tr>
<tr>
<td>4</td>
<td>¿Se ha realizado la actividad «asignación» y existe su registro?</td>
<td>Responsable asignado</td>
</tr>
<tr>
<td>5</td>
<td>¿Se ha realizado la actividad «evaluación del riesgo operacional» y existe su registro?</td>
<td>Evaluación de notificabilidad</td>
</tr>
<tr>
<td>6</td>
<td>¿Se ha realizado la actividad «corrección» y existe su registro?</td>
<td>Registro de parcheo</td>
</tr>
<tr>
<td>7</td>
<td>¿Se ha realizado la actividad «medidas compensatorias» y existe su registro?</td>
<td>Excepción aprobada</td>
</tr>
<tr>
<td>8</td>
<td>¿Se ha realizado la actividad «verificación» y existe su registro?</td>
<td>Informe de reanálisis</td>
</tr>
<tr>
<td>9</td>
<td>¿Se ha realizado la actividad «cierre» y existe su registro?</td>
<td>Vulnerabilidad cerrada</td>
</tr>
<tr>
<td>10</td>
<td>¿Constan la fecha y la hora de cada actividad, de modo que puedan comprobarse los plazos?</td>
<td>Marcas de tiempo del registro</td>
</tr>
<tr>
<td>11</td>
<td>¿Se han comunicado al RSI las desviaciones de plazo antes de su vencimiento?</td>
<td>Registro de desviaciones</td>
</tr>
<tr>
<td>12</td>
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

*Figura 1. Diagrama de flujo del procedimiento.*  · página 6

![Figura 1](../figuras/PR-SEC-022/Figura_1.png)

Etiquetas OCR: Seguimiento de avisos · Análisis periódico · Registro y clasificación · Asignación · Evaluación del riesgo operacional · Corrección · Medidas compensatorias · Cierre
