---
doc_code: PR-SEC-025
title: Procedimiento de Evaluación y Tratamiento de Riesgos
subtitle: NIMBUS Aerospace
version: '2.0'
tipo_documento: Procedimiento
family: 03_procedimientos
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.205 / .210
clausulas_declaradas:
- IS.I.OR.205
- IS.I.OR.210
doc_date: '2026-06-01'
cutoff_date: null
n_pages: 8
is_scanned: false
file_name: Doc_029_PR-SEC-025_procedimiento_de_evaluacion_y_tratamiento_de_rie_SINTETICO.pdf
sha256: 97cdaabd3ba41955f9e2746dc3e03017a1d095bc80eb21c9b4efdbf72b4ad318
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
- PR-SEC
- PR-SEC-012
- PR-SEC-020
- PR-SEC-021
- PR-SEC-022
- PR-SEC-023
- PR-SEC-024
- PR-SEC-026
- PR-SEC-027
- PR-SEC-028
- PR-SEC-029
- PR-SEC-030
- PR-SEC-031
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 708
  cambiados: 8
  sin_palabras: 9
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- B. Lozano
- E. Pascual
- M. Arroyo
- V. Jurado
- Y. Navarro
---

<!-- página 1 -->

# Procedimiento de Evaluación y Tratamiento de Riesgos


## NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>PR-SEC-025</td>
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
<td>Procedimiento</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.205 / .210</td>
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
<td>2025-11-12</td>
<td>V. Jurado</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-02-10</td>
<td>B. Lozano</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2026-05-26</td>
<td>Y. Navarro</td>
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
<td>Y. Navarro</td>
<td>2026-05-26</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-05-29</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-06-01</td>
</tr>
</table>


## 1. Objeto

Este procedimiento establece la metodología con la que NIMBUS Aerospace identifica, valora y trata
los riesgos de seguridad de la información con impacto potencial en la seguridad operacional.

La metodología es común a todos los sistemas para que los resultados sean comparables. El nivel
de riesgo se calcula como probabilidad (1 a 5) por impacto (1 a 5): un valor igual o superior a 15 es
Alto, entre 8 y 14 es Medio y por debajo de 8 es Bajo.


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
<td>Part-IS.I.OR.205 / .210</td>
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
<td>RSI</td>
<td>definición del alcance; comunicación a otras organizaciones; revisión periódica</td>
</tr>
<tr>
<td>Propietario del sistema</td>
<td>identificación de activos e interfaces; definición del tratamiento; implantación de las medidas</td>
</tr>
<tr>
<td>Analista de riesgos</td>
<td>identificación de amenazas y vulnerabilidades; valoración</td>
</tr>
</table>

<!-- página 3 -->

<table>
<tr>
<th>Rol</th>
<th>Actividades a su cargo</th>
</tr>
<tr>
<td>Dirección</td>
<td>aceptación del riesgo residual</td>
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
<td>Definición del alcance</td>
<td>RSI</td>
<td>—</td>
<td>Alcance de la evaluación</td>
</tr>
<tr>
<td>2</td>
<td>Identificación de activos e interfaces</td>
<td>Propietario del sistema</td>
<td>—</td>
<td>Inventario de activos</td>
</tr>
<tr>
<td>3</td>
<td>Identificación de amenazas y vulnerabilidades (opcional)</td>
<td>Analista de riesgos</td>
<td>—</td>
<td>Catálogo de amenazas</td>
</tr>
<tr>
<td>4</td>
<td>Valoración</td>
<td>Analista de riesgos</td>
<td>—</td>
<td>Registro de riesgos</td>
</tr>
<tr>
<td>5</td>
<td>Definición del tratamiento</td>
<td>Propietario del sistema</td>
<td>30 días para riesgos altos</td>
<td>Plan de tratamiento</td>
</tr>
<tr>
<td>6</td>
<td>Aceptación del riesgo residual</td>
<td>Dirección</td>
<td>Antes de la entrada en operación</td>
<td>Acta de aceptación</td>
</tr>
<tr>
<td>7</td>
<td>Implantación de las medidas</td>
<td>Propietario del sistema</td>
<td>Según el plan</td>
<td>Evidencia de implantación</td>
</tr>
<tr>
<td>8</td>
<td>Comunicación a otras organizaciones</td>
<td>RSI</td>
<td>10 días laborables</td>
<td>Comunicación de riesgos de interfaz</td>
</tr>
<tr>
<td>9</td>
<td>Revisión periódica</td>
<td>RSI</td>
<td>Cada 36 meses</td>
<td>Evaluación revisada</td>
</tr>
</table>


### 7.1 Definición del alcance

Se delimitan las actividades, instalaciones, sistemas y datos que se evalúan.

La actividad se da por finalizada cuando el registro «Alcance de la evaluación» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: RSI. Registro: Alcance de la evaluación.

· Evidencia: registro «Alcance de la evaluación», disponible para la actividad siguiente y para
las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.2 Identificación de activos e interfaces

Se inventarían los activos y las interfaces con otras organizaciones que puedan dar lugar a una
exposición mutua a riesgos.

La actividad se da por finalizada cuando el registro «Inventario de activos» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Propietario del sistema. Registro: Inventario de activos.

<!-- página 4 -->

· Evidencia: registro «Inventario de activos», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.3 Identificación de amenazas y vulnerabilidades

Esta actividad es opcional y se realiza cuando la disponibilidad de recursos lo permite. Se
identifican las amenazas y las vulnerabilidades aplicables a cada activo, apoyándose en fuentes
internas y externas.

La actividad se da por finalizada cuando el registro «Catálogo de amenazas» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Analista de riesgos. Registro: Catálogo de amenazas.

· Evidencia: registro «Catálogo de amenazas», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.4 Valoración

Cada riesgo se valora por su probabilidad y su impacto en la seguridad operacional, y se obtiene su
nivel.

La actividad se da por finalizada cuando el registro «Registro de riesgos» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Analista de riesgos. Registro: Registro de riesgos.

· Evidencia: registro «Registro de riesgos», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.5 Definición del tratamiento

Para cada riesgo no aceptable se define una medida, un responsable y un plazo. El plazo para
aprobar el plan es el siguiente: 30 días para riesgos altos.

La actividad se da por finalizada cuando el registro «Plan de tratamiento» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Propietario del sistema. Registro: Plan de tratamiento.

· Evidencia: registro «Plan de tratamiento», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.6 Aceptación del riesgo residual

El riesgo residual debe ser aceptado formalmente por la dirección antes de la entrada en operación.

La actividad se da por finalizada cuando el registro «Acta de aceptación» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

<!-- página 5 -->

Responsable: Dirección. Registro: Acta de aceptación.

· Evidencia: registro «Acta de aceptación», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.7 Implantación de las medidas

Las medidas se implantan en el plazo fijado en el plan de tratamiento.

La actividad se da por finalizada cuando el registro «Evidencia de implantación» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Propietario del sistema. Registro: Evidencia de implantación.

· Evidencia: registro «Evidencia de implantación», disponible para la actividad siguiente y para
las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.8 Comunicación a otras organizaciones

Los riesgos que afectan a una interfaz se comunican a la organización con la que se comparte.

La actividad se da por finalizada cuando el registro «Comunicación de riesgos de interfaz» está
completo y archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo
comunica al RSI antes del vencimiento y la desviación queda registrada.

Responsable: RSI. Registro: Comunicación de riesgos de interfaz.

· Evidencia: registro «Comunicación de riesgos de interfaz», disponible para la actividad
siguiente y para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.9 Revisión periódica

La evaluación se revisa con la periodicidad indicada (cada 36 meses), y siempre que cambien los
sistemas, las interfaces o las amenazas.

La actividad se da por finalizada cuando el registro «Evaluación revisada» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: RSI. Registro: Evaluación revisada.

· Evidencia: registro «Evaluación revisada», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 8. Diagrama de flujo

La figura siguiente representa la secuencia de actividades del procedimiento.


<figure>
<figcaption>Figura 1. Diagrama de flujo del procedimiento.</figcaption>

Definición del
alcance

Identificación
de activos e
interfaces

Identificación
de amenazas y
vulnerabilidades

Valoración

Definición del
tratamiento

Aceptación del
riesgo residual

Implantación de
las medidas

Comunicación a
otras
organizaciones

Revisión
periódica

</figure>

<!-- página 6 -->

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
<td>Alcance de la evaluación</td>
<td>RSI</td>
<td>5 años</td>
</tr>
<tr>
<td>Inventario de activos</td>
<td>Propietario del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Catálogo de amenazas</td>
<td>Analista de riesgos</td>
<td>5 años</td>
</tr>
<tr>
<td>Registro de riesgos</td>
<td>Analista de riesgos</td>
<td>24 meses</td>
</tr>
<tr>
<td>Plan de tratamiento</td>
<td>Propietario del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Acta de aceptación</td>
<td>Dirección</td>
<td>5 años</td>
</tr>
<tr>
<td>Evidencia de implantación</td>
<td>Propietario del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Comunicación de riesgos de interfaz</td>
<td>RSI</td>
<td>5 años</td>
</tr>
<tr>
<td>Evaluación revisada</td>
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
<td>Evento o solicitud que inicia «Definición del alcance»</td>
<td>RSI</td>
</tr>
<tr>
<td>Entrada</td>
<td>Parámetros y plazos de STD-SEC-001</td>
<td>Estándar corporativo</td>
</tr>
<tr>
<td>Salida</td>
<td>Evidencia de implantación</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Comunicación de riesgos de interfaz</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Evaluación revisada</td>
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
</table>

<!-- página 7 -->

<table>
<tr>
<th>Procedimiento</th>
<th>Relación</th>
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


## 13. Formulario de registro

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
<td>¿Se ha realizado la actividad «definición del alcance» y existe su registro?</td>
<td>Alcance de la evaluación</td>
</tr>
<tr>
<td>2</td>
<td>¿Se ha realizado la actividad «identificación de activos e interfaces» y existe su registro?</td>
<td>Inventario de activos</td>
</tr>
<tr>
<td>3</td>
<td>¿Se ha realizado la actividad «identificación de amenazas y vulnerabilidades» y existe su registro?</td>
<td>Catálogo de amenazas</td>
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
<td>4</td>
<td>¿Se ha realizado la actividad «valoración» y existe su registro?</td>
<td>Registro de riesgos</td>
</tr>
<tr>
<td>5</td>
<td>¿Se ha realizado la actividad «definición del tratamiento» y existe su registro?</td>
<td>Plan de tratamiento</td>
</tr>
<tr>
<td>6</td>
<td>¿Se ha realizado la actividad «aceptación del riesgo residual» y existe su registro?</td>
<td>Acta de aceptación</td>
</tr>
<tr>
<td>7</td>
<td>¿Se ha realizado la actividad «implantación de las medidas» y existe su registro?</td>
<td>Evidencia de implantación</td>
</tr>
<tr>
<td>8</td>
<td>¿Se ha realizado la actividad «comunicación a otras organizaciones» y existe su registro?</td>
<td>Comunicación de riesgos de interfaz</td>
</tr>
<tr>
<td>9</td>
<td>¿Se ha realizado la actividad «revisión periódica» y existe su registro?</td>
<td>Evaluación revisada</td>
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

![Figura 1](../figuras/PR-SEC-025/Figura_1.png)

Etiquetas OCR: Definición del alcance · Identificación de activos e interfaces · Identificación de amenazas y vulnerabilidades · Valoración · Definición del tratamiento · Aceptación del riesgo residual · Implantación de las medidas · Comunicación a otras organizaciones · Revisión periódica
