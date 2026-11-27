---
doc_code: PR-SEC-021
title: Procedimiento de Gestión de Cambios NIMBUS Aerospace
subtitle: ''
version: '2.0'
tipo_documento: Procedimiento
family: 03_procedimientos
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.255
clausulas_declaradas:
- IS.I.OR.255
doc_date: '2026-02-23'
cutoff_date: null
n_pages: 9
is_scanned: false
file_name: Doc_025_PR-SEC-021_procedimiento_de_gestion_de_cambios_SINTETICO.pdf
sha256: a2acfda9bb2abb6e9daff02f7ec0f68c6e3163bab2ef82f18842631bd3fb78f6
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
- PR-SEC-022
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
  reemplazados: 733
  cambiados: 4
  sin_palabras: 9
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- G. Rivas
- M. Arroyo
- Q. Echeverría
- Z. Olmedo
---

<!-- página 1 -->

# Procedimiento de Gestión de Cambios NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>PR-SEC-021</td>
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
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.255</td>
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
<td>2025-08-02</td>
<td>Q. Echeverría</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-11-09</td>
<td>Z. Olmedo</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2026-02-17</td>
<td>G. Rivas</td>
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
<td>G. Rivas</td>
<td>2026-02-17</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-02-20</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-02-23</td>
</tr>
</table>


## 1. Objeto

Este procedimiento regula la solicitud, evaluación, aprobación, implantación y verificación de los
cambios en los sistemas y en el propio ISMS.

Todo cambio puede degradar una medida de seguridad existente. Por ello ningún cambio se
implanta sin haber evaluado antes su impacto en la seguridad de la información y sin la aprobación
de una persona distinta de quien lo solicita.


## 2. Alcance

Este procedimiento se aplica a todos los sistemas incluidos en el alcance del ISMS de NIMBUS
Aerospace y a todo el personal, propio o de proveedores, que interviene en las actividades que
describe. Los plazos y parámetros que cita proceden del estándar STD-SEC-001, que prevalece en
caso de discrepancia.


## 3. Documentos de referencia

<!-- página 2 -->

<table>
<caption>Tabla 1. Documentos de referencia.</caption>
<tr>
<th>Código</th>
<th>Título</th>
</tr>
<tr>
<td>Reglamento (UE) 2023/203</td>
<td>Part-IS.I.OR.255</td>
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
<td>Solicitante</td>
<td>solicitud de cambio</td>
</tr>
<tr>
<td>Gestor de cambios</td>
<td>clasificación; verificación posterior; cierre</td>
</tr>
<tr>
<td>RSI</td>
<td>evaluación del impacto en la seguridad</td>
</tr>
<tr>
<td>Administrador del sistema</td>
<td>plan de pruebas y de marcha atrás; implantación; pruebas en entorno no operativo</td>
</tr>
<tr>
<td>Comité de cambios</td>
<td>aprobación; revisión de cambios de emergencia</td>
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
<td>Solicitud de cambio</td>
<td>Solicitante</td>
<td>—</td>
<td>Solicitud de cambio (RFC)</td>
</tr>
<tr>
<td>2</td>
<td>Clasificación</td>
<td>Gestor de cambios</td>
<td>2 días laborables</td>
<td>RFC clasificada</td>
</tr>
<tr>
<td>3</td>
<td>Evaluación del impacto en la seguridad</td>
<td>RSI</td>
<td>5 días laborables</td>
<td>Informe de impacto</td>
</tr>
<tr>
<td>4</td>
<td>Plan de pruebas y de marcha atrás (opcional)</td>
<td>Administrador del sistema</td>
<td>—</td>
<td>Plan de pruebas y marcha atrás</td>
</tr>
<tr>
<td>5</td>
<td>Aprobación</td>
<td>Comité de cambios</td>
<td>Siguiente sesión semanal</td>
<td>Acta del comité</td>
</tr>
<tr>
<td>6</td>
<td>Implantación</td>
<td>Administrador del sistema</td>
<td>En la ventana aprobada</td>
<td>Registro de implantación</td>
</tr>
<tr>
<td>7</td>
<td>Pruebas en entorno no operativo</td>
<td>Administrador del sistema</td>
<td>—</td>
<td>Informe de pruebas</td>
</tr>
<tr>
<td>8</td>
<td>Verificación posterior</td>
<td>Gestor de cambios</td>
<td>5 días laborables</td>
<td>Verificación posterior</td>
</tr>
<tr>
<td>9</td>
<td>Revisión de cambios de emergencia</td>
<td>Comité de cambios</td>
<td>30 días</td>
<td>Acta de revisión retrospectiva</td>
</tr>
<tr>
<td>10</td>
<td>Cierre</td>
<td>Gestor de cambios</td>
<td>—</td>
<td>RFC cerrada</td>
</tr>
</table>


### 7.1 Solicitud de cambio

El solicitante registra la solicitud con la descripción del cambio, su justificación y los sistemas
afectados.

La actividad se da por finalizada cuando el registro «Solicitud de cambio (RFC)» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Solicitante. Registro: Solicitud de cambio (RFC).

· Evidencia: registro «Solicitud de cambio (RFC)», disponible para la actividad siguiente y para
las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.2 Clasificación

El gestor de cambios clasifica el cambio como normal, mayor o de emergencia, y determina si
afecta al ISMS.

La actividad se da por finalizada cuando el registro «RFC clasificada» está completo y archivado. Si
no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del
vencimiento y la desviación queda registrada.

Responsable: Gestor de cambios. Registro: RFC clasificada.

· Evidencia: registro «RFC clasificada», disponible para la actividad siguiente y para las
auditorías.

<!-- página 4 -->

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.3 Evaluación del impacto en la seguridad

El RSI evalúa el impacto del cambio sobre las medidas de seguridad y sobre la evaluación de
riesgos. La evaluación es siempre previa a la implantación.

La actividad se da por finalizada cuando el registro «Informe de impacto» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: RSI. Registro: Informe de impacto.

· Evidencia: registro «Informe de impacto», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.4 Plan de pruebas y de marcha atrás

Esta actividad es opcional y se realiza cuando la disponibilidad de recursos lo permite. Se define
cómo se probará el cambio y cómo se volverá al estado anterior si falla.

La actividad se da por finalizada cuando el registro «Plan de pruebas y marcha atrás» está completo
y archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Administrador del sistema. Registro: Plan de pruebas y marcha atrás.

· Evidencia: registro «Plan de pruebas y marcha atrás», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.5 Aprobación

El cambio es aprobado por el comité de cambios a la vista del informe de impacto. Ningún miembro
puede aprobar un cambio que haya solicitado.

La actividad se da por finalizada cuando el registro «Acta del comité» está completo y archivado. Si
no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del
vencimiento y la desviación queda registrada.

Responsable: Comité de cambios. Registro: Acta del comité.

· Evidencia: registro «Acta del comité», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.6 Implantación

El cambio se despliega en la ventana aprobada, a través del servicio de actualización cuando se
trata de software.

La actividad se da por finalizada cuando el registro «Registro de implantación» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Administrador del sistema. Registro: Registro de implantación.

<!-- página 5 -->

· Evidencia: registro «Registro de implantación», disponible para la actividad siguiente y para
las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.7 Pruebas en entorno no operativo

El cambio se prueba en preproducción conforme al plan. Solo los cambios con pruebas satisfactorias
pasan a implantación.

La actividad se da por finalizada cuando el registro «Informe de pruebas» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Administrador del sistema. Registro: Informe de pruebas.

· Evidencia: registro «Informe de pruebas», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.8 Verificación posterior

Se comprueba que el cambio ha producido el resultado esperado y que las medidas de seguridad
siguen operativas.

La actividad se da por finalizada cuando el registro «Verificación posterior» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Gestor de cambios. Registro: Verificación posterior.

· Evidencia: registro «Verificación posterior», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.9 Revisión de cambios de emergencia

Los cambios de emergencia se registran siempre y se revisan retrospectivamente en un máximo de
5 días laborables.

La actividad se da por finalizada cuando el registro «Acta de revisión retrospectiva» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Comité de cambios. Registro: Acta de revisión retrospectiva.

· Evidencia: registro «Acta de revisión retrospectiva», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.10 Cierre

El cambio se cierra con todas sus evidencias y se actualiza la documentación afectada.

La actividad se da por finalizada cuando el registro «RFC cerrada» está completo y archivado. Si no
puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del
vencimiento y la desviación queda registrada.

Responsable: Gestor de cambios. Registro: RFC cerrada.

<!-- página 6 -->

· Evidencia: registro «RFC cerrada», disponible para la actividad siguiente y para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 8. Diagrama de flujo

La figura siguiente representa la secuencia de actividades del procedimiento.


<figure>
<figcaption>Figura 1. Diagrama de flujo del procedimiento.</figcaption>

Solicitud de
cambio

Clasificación

Plan de pruebas
y de marcha
atrás

Aprobación

Implantación

Pruebas en
entorno no
operativo

Verificación
posterior

Revisión de
cambios de
emergencia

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
<td>Solicitud de cambio (RFC)</td>
<td>Solicitante</td>
<td>5 años</td>
</tr>
<tr>
<td>RFC clasificada</td>
<td>Gestor de cambios</td>
<td>5 años</td>
</tr>
<tr>
<td>Informe de impacto</td>
<td>RSI</td>
<td>5 años</td>
</tr>
<tr>
<td>Plan de pruebas y marcha atrás</td>
<td>Administrador del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Acta del comité</td>
<td>Comité de cambios</td>
<td>5 años</td>
</tr>
<tr>
<td>Registro de implantación</td>
<td>Administrador del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Informe de pruebas</td>
<td>Administrador del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Verificación posterior</td>
<td>Gestor de cambios</td>
<td>5 años</td>
</tr>
<tr>
<td>Acta de revisión retrospectiva</td>
<td>Comité de cambios</td>
<td>5 años</td>
</tr>
<tr>
<td>RFC cerrada</td>
<td>Gestor de cambios</td>
<td>5 años</td>
</tr>
</table>


# 10. Entradas y salidas


<table>
<caption>Tabla 6. Entradas y salidas del procedimiento.</caption>
<tr>
<th>Tipo</th>
<th>Elemento</th>
<th>Origen o destino</th>
</tr>
<tr>
<td>Entrada</td>
<td>Evento o solicitud que inicia «Solicitud de cambio»</td>
<td>Solicitante</td>
</tr>
<tr>
<td>Entrada</td>
<td>Parámetros y plazos de STD-SEC-001</td>
<td>Estándar corporativo</td>
</tr>
<tr>
<td>Salida</td>
<td>Verificación posterior</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Acta de revisión retrospectiva</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>RFC cerrada</td>
<td>Archivo de registros del ISMS</td>
</tr>
</table>


# 11. Indicadores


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
</table>

<!-- página 7 -->

<table>
<tr>
<th>Indicador</th>
<th>Objetivo</th>
<th>Medición</th>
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


# 12. Relación con otros procedimientos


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


# 14. Lista de comprobación para auditoría

<!-- página 8 -->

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
<td>¿Se ha realizado la actividad «solicitud de cambio» y existe su registro?</td>
<td>Solicitud de cambio (RFC)</td>
</tr>
<tr>
<td>2</td>
<td>¿Se ha realizado la actividad «clasificación» y existe su registro?</td>
<td>RFC clasificada</td>
</tr>
<tr>
<td>3</td>
<td>¿Se ha realizado la actividad «evaluación del impacto en la seguridad» y existe su registro?</td>
<td>Informe de impacto</td>
</tr>
<tr>
<td>4</td>
<td>¿Se ha realizado la actividad «plan de pruebas y de marcha atrás» y existe su registro?</td>
<td>Plan de pruebas y marcha atrás</td>
</tr>
<tr>
<td>5</td>
<td>¿Se ha realizado la actividad «aprobación» y existe su registro?</td>
<td>Acta del comité</td>
</tr>
<tr>
<td>6</td>
<td>¿Se ha realizado la actividad «implantación» y existe su registro?</td>
<td>Registro de implantación</td>
</tr>
<tr>
<td>7</td>
<td>¿Se ha realizado la actividad «pruebas en entorno no operativo» y existe su registro?</td>
<td>Informe de pruebas</td>
</tr>
<tr>
<td>8</td>
<td>¿Se ha realizado la actividad «verificación posterior» y existe su registro?</td>
<td>Verificación posterior</td>
</tr>
<tr>
<td>9</td>
<td>¿Se ha realizado la actividad «revisión de cambios de emergencia» y existe su registro?</td>
<td>Acta de revisión retrospectiva</td>
</tr>
<tr>
<td>10</td>
<td>¿Se ha realizado la actividad «cierre» y existe su registro?</td>
<td>RFC cerrada</td>
</tr>
<tr>
<td>11</td>
<td>¿Constan la fecha y la hora de cada actividad, de modo que puedan comprobarse los plazos?</td>
<td>Marcas de tiempo del registro</td>
</tr>
<tr>
<td>12</td>
<td>¿Se han comunicado al RSI las desviaciones de plazo antes de su vencimiento?</td>
<td>Registro de desviaciones</td>
</tr>
<tr>
<td>13</td>
<td>¿Están archivados todos los registros conforme a PR-SEC-029?</td>
<td>Archivo de registros del ISMS</td>
</tr>
</table>


# 15. Preguntas frecuentes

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


# 16. Revisión del procedimiento

<!-- página 9 -->

Este procedimiento se revisa al menos cada 12 meses y siempre que cambien los sistemas, la
organización o los requisitos aplicables. Las modificaciones se gestionan conforme a PR-SEC-021.

Fin del documento PR-SEC-021 v2.0.


---

## Figuras (descripción estructurada)

### Figura 1 (§8)

*Figura 1. Diagrama de flujo del procedimiento.*  · página 6

![Figura 1](../figuras/PR-SEC-021/Figura_1.png)

Etiquetas OCR: Solicitud de cambio · Clasificación · Plan de pruebas y de marcha atrás · Aprobación · Implantación · Pruebas en entorno no operativo · Verificación posterior · Revisión de cambios de emergencia · Cierre
