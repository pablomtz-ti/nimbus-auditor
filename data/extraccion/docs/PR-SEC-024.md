---
doc_code: PR-SEC-024
title: Procedimiento de Gestión de Claves Criptográficas
subtitle: NIMBUS Aerospace
version: '1.0'
tipo_documento: Procedimiento
family: 03_procedimientos
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.210
clausulas_declaradas:
- IS.I.OR.210
doc_date: '2026-04-08'
cutoff_date: null
n_pages: 8
is_scanned: false
file_name: Doc_028_PR-SEC-024_procedimiento_de_gestion_de_claves_criptografica_SINTETICO.pdf
sha256: 0527eafb4afdad460ed371e8708b0241b12a3b845114ab0d4de6b403bbec0510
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
- POL-SEC-003
- PR-SEC
- PR-SEC-012
- PR-SEC-020
- PR-SEC-021
- PR-SEC-022
- PR-SEC-023
- PR-SEC-025
- PR-SEC-026
- PR-SEC-027
- PR-SEC-028
- PR-SEC-029
- PR-SEC-030
- PR-SEC-031
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 704
  cambiados: 3
  sin_palabras: 8
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- D. Ochoa
- E. Pascual
- L. Zabala
- M. Arroyo
---

<!-- página 1 -->

# Procedimiento de Gestión de Claves Criptográficas


## NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>PR-SEC-024</td>
</tr>
<tr>
<td>Versión</td>
<td>1.0</td>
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
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.210</td>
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
<td>2025-12-23</td>
<td>L. Zabala</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-04-02</td>
<td>D. Ochoa</td>
<td>Primera emisión aprobada</td>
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
<td>D. Ochoa</td>
<td>2026-04-02</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-04-05</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-04-08</td>
</tr>
</table>


## 1. Objeto

Este procedimiento regula el ciclo de vida de las claves criptográficas y de los certificados:
generación, inventario, distribución, uso, rotación, revocación y destrucción. Desarrolla la política
POL-SEC-003.

El procedimiento se apoya en dos principios: ninguna clave existe en claro fuera de un módulo de
seguridad, y quien custodia una clave no es quien la utiliza.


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
<td>Part-IS.I.OR.210</td>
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
<td>Propietario del sistema</td>
<td>solicitud de clave</td>
</tr>
<tr>
<td>El administrador del sistema que la utilizará</td>
<td>generación</td>
</tr>
<tr>
<td>Custodio de claves</td>
<td>distribución; rotación; renovación por compromiso; revocación de certificados; destrucción</td>
</tr>
<tr>
<td>Administrador del sistema</td>
<td>uso y custodia</td>
</tr>
</table>

<!-- página 3 -->

<table>
<tr>
<th>Rol</th>
<th>Actividades a su cargo</th>
</tr>
<tr>
<td>RSI</td>
<td>auditoría del inventario</td>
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
<td>Solicitud de clave</td>
<td>Propietario del sistema</td>
<td>—</td>
<td>Solicitud de clave</td>
</tr>
<tr>
<td>2</td>
<td>Generación</td>
<td>El administrador del sistema que la utilizará</td>
<td>—</td>
<td>Acta de generación</td>
</tr>
<tr>
<td>3</td>
<td>Distribución</td>
<td>Custodio de claves</td>
<td>—</td>
<td>Acta de entrega</td>
</tr>
<tr>
<td>4</td>
<td>Uso y custodia</td>
<td>Administrador del sistema</td>
<td>—</td>
<td>Registro de uso</td>
</tr>
<tr>
<td>5</td>
<td>Rotación</td>
<td>Custodio de claves</td>
<td>Cada 12 meses</td>
<td>Acta de rotación</td>
</tr>
<tr>
<td>6</td>
<td>Renovación por compromiso</td>
<td>Custodio de claves</td>
<td>30 días</td>
<td>Acta de revocación</td>
</tr>
<tr>
<td>7</td>
<td>Revocación de certificados</td>
<td>Custodio de claves</td>
<td>24 horas</td>
<td>Lista de revocación actualizada</td>
</tr>
<tr>
<td>8</td>
<td>Destrucción</td>
<td>Custodio de claves</td>
<td>—</td>
<td>Acta de destrucción</td>
</tr>
<tr>
<td>9</td>
<td>Auditoría del inventario (opcional)</td>
<td>RSI</td>
<td>Cada 12 meses</td>
<td>Informe de auditoría del inventario</td>
</tr>
</table>


### 7.1 Solicitud de clave

El propietario solicita la clave indicando su uso, el algoritmo y la longitud conforme a POL-SEC-003.

La actividad se da por finalizada cuando el registro «Solicitud de clave» está completo y archivado.
Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del
vencimiento y la desviación queda registrada.

Responsable: Propietario del sistema. Registro: Solicitud de clave.

· Evidencia: registro «Solicitud de clave», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.2 Generación

La clave es generada por el administrador del sistema que la utilizará dentro del módulo de
seguridad, con la presencia de dos personas. Quien genera y custodia la clave no puede ser quien
la utiliza.

La actividad se da por finalizada cuando el registro «Acta de generación» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: El administrador del sistema que la utilizará. Registro: Acta de generación.

<!-- página 4 -->

· Evidencia: registro «Acta de generación», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.3 Distribución

La clave se distribuye por un canal protegido y nunca en claro.

La actividad se da por finalizada cuando el registro «Acta de entrega» está completo y archivado. Si
no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del
vencimiento y la desviación queda registrada.

Responsable: Custodio de claves. Registro: Acta de entrega.

· Evidencia: registro «Acta de entrega», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.4 Uso y custodia

El sistema utiliza la clave sin que el administrador pueda extraerla. Todo uso de claves de firma
queda registrado.

La actividad se da por finalizada cuando el registro «Registro de uso» está completo y archivado. Si
no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del
vencimiento y la desviación queda registrada.

Responsable: Administrador del sistema. Registro: Registro de uso.

· Evidencia: registro «Registro de uso», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.5 Rotación

Cada clave se renueva antes de alcanzar su fecha límite (cada 12 meses).

La actividad se da por finalizada cuando el registro «Acta de rotación» está completo y archivado. Si
no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del
vencimiento y la desviación queda registrada.

Responsable: Custodio de claves. Registro: Acta de rotación.

· Evidencia: registro «Acta de rotación», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.6 Renovación por compromiso

Ante sospecha de compromiso la clave se revoca y se renueva en un máximo de 24 horas, y se
abre un incidente.

La actividad se da por finalizada cuando el registro «Acta de revocación» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Custodio de claves. Registro: Acta de revocación.

<!-- página 5 -->

· Evidencia: registro «Acta de revocación», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.7 Revocación de certificados

Los certificados asociados a una clave revocada o a una entidad dada de baja se revocan en un
máximo de 24 horas.

La actividad se da por finalizada cuando el registro «Lista de revocación actualizada» está completo
y archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Custodio de claves. Registro: Lista de revocación actualizada.

· Evidencia: registro «Lista de revocación actualizada», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


### 7.8 Destrucción

Las claves retiradas se destruyen de forma irreversible, con la presencia de dos personas.

La actividad se da por finalizada cuando el registro «Acta de destrucción» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Custodio de claves. Registro: Acta de destrucción.

· Evidencia: registro «Acta de destrucción», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


#### 7.9 Auditoría del inventario

Esta actividad es opcional y se realiza cuando la disponibilidad de recursos lo permite. El RSI
contrasta el inventario con las claves realmente existentes y con sus fechas de rotación.

La actividad se da por finalizada cuando el registro «Informe de auditoría del inventario» está
completo y archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo
comunica al RSI antes del vencimiento y la desviación queda registrada.

Responsable: RSI. Registro: Informe de auditoría del inventario.

· Evidencia: registro «Informe de auditoría del inventario», disponible para la actividad
siguiente y para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 8. Diagrama de flujo

La figura siguiente representa la secuencia de actividades del procedimiento.


<figure>
<figcaption>Figura 1. Diagrama de flujo del procedimiento.</figcaption>

Solicitud de
clave

Generación

Distribución

Uso y custodia

Renovación por
compromiso

Revocación de
certificados

Destrucción

Auditoría del
inventario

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
<td>Solicitud de clave</td>
<td>Propietario del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Acta de generación</td>
<td>El administrador del sistema que la utilizará</td>
<td>5 años</td>
</tr>
<tr>
<td>Acta de entrega</td>
<td>Custodio de claves</td>
<td>5 años</td>
</tr>
<tr>
<td>Registro de uso</td>
<td>Administrador del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Acta de rotación</td>
<td>Custodio de claves</td>
<td>5 años</td>
</tr>
<tr>
<td>Acta de revocación</td>
<td>Custodio de claves</td>
<td>5 años</td>
</tr>
<tr>
<td>Lista de revocación actualizada</td>
<td>Custodio de claves</td>
<td>5 años</td>
</tr>
<tr>
<td>Acta de destrucción</td>
<td>Custodio de claves</td>
<td>5 años</td>
</tr>
<tr>
<td>Informe de auditoría del inventario</td>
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
<td>Evento o solicitud que inicia «Solicitud de clave»</td>
<td>Propietario del sistema</td>
</tr>
<tr>
<td>Entrada</td>
<td>Parámetros y plazos de STD-SEC-001</td>
<td>Estándar corporativo</td>
</tr>
<tr>
<td>Salida</td>
<td>Lista de revocación actualizada</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Acta de destrucción</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Informe de auditoría del inventario</td>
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
<td>¿Se ha realizado la actividad «solicitud de clave» y existe su registro?</td>
<td>Solicitud de clave</td>
</tr>
<tr>
<td>2</td>
<td>¿Se ha realizado la actividad «generación» y existe su registro?</td>
<td>Acta de generación</td>
</tr>
<tr>
<td>3</td>
<td>¿Se ha realizado la actividad «distribución» y existe su registro?</td>
<td>Acta de entrega</td>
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
<td>¿Se ha realizado la actividad «uso y custodia» y existe su registro?</td>
<td>Registro de uso</td>
</tr>
<tr>
<td>5</td>
<td>¿Se ha realizado la actividad «rotación» y existe su registro?</td>
<td>Acta de rotación</td>
</tr>
<tr>
<td>6</td>
<td>¿Se ha realizado la actividad «renovación por compromiso» y existe su registro?</td>
<td>Acta de revocación</td>
</tr>
<tr>
<td>7</td>
<td>¿Se ha realizado la actividad «revocación de certificados» y existe su registro?</td>
<td>Lista de revocación actualizada</td>
</tr>
<tr>
<td>8</td>
<td>¿Se ha realizado la actividad «destrucción» y existe su registro?</td>
<td>Acta de destrucción</td>
</tr>
<tr>
<td>9</td>
<td>¿Se ha realizado la actividad «auditoría del inventario» y existe su registro?</td>
<td>Informe de auditoría del inventario</td>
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

![Figura 1](../figuras/PR-SEC-024/Figura_1.png)

Etiquetas OCR: Solicitud de clave · Generación · Distribución · Uso y custodia · Renovación por compromiso · Revocación de certificados · Destrucción · Auditoría del inventario
