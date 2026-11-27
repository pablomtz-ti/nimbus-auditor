---
doc_code: PR-SEC-020
title: Procedimiento de Gestión de Accesos NIMBUS Aerospace
subtitle: ''
version: '1.0'
tipo_documento: Procedimiento
family: 03_procedimientos
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.210 / .240
clausulas_declaradas:
- IS.I.OR.210
- IS.I.OR.240
doc_date: '2026-04-04'
cutoff_date: null
n_pages: 8
is_scanned: false
file_name: Doc_024_PR-SEC-020_procedimiento_de_gestion_de_accesos_SINTETICO.pdf
sha256: e94bb327ac7c3ed45071c6ab7bae94d1b4d3c8e27219c50a3a104f551bf310f8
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
- POL-SEC-002
- PR-SEC
- PR-SEC-012
- PR-SEC-021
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
  reemplazados: 670
  cambiados: 3
  sin_palabras: 7
  columnas_separadas: 1
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- M. Arroyo
- O. Cifuentes
- R. Ferrer
---

<!-- página 1 -->

# Procedimiento de Gestión de Accesos NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>PR-SEC-020</td>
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
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.210 / .240</td>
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
<td>2025-12-19</td>
<td>O. Cifuentes</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-03-29</td>
<td>R. Ferrer</td>
<td>Primera emisión aprobada</td>
</tr>
</table>


## Aprobaciones


<table>
<tr>
<th>Rol</th>
<th>Nombre Fecha</th>
</tr>
<tr>
<td>Elaborado</td>
<td>R. Ferrer 2026-03-29</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI) 2026-04-01</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección) 2026-04-04</td>
</tr>
</table>


## 1. Objeto

Este procedimiento define cómo se solicitan, aprueban, conceden, revisan y revocan los accesos a
los sistemas incluidos en el alcance del ISMS. Desarrolla la política POL-SEC-002.

Su finalidad es que todo acceso responda a una necesidad justificada, haya sido aprobado por una
persona distinta de quien lo solicita, corresponda a personal formado y se retire en cuanto deja de
ser necesario.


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
<td>Part-IS.I.OR.210 / .240</td>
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
<td>Solicitante</td>
<td>solicitud de acceso</td>
</tr>
<tr>
<td>Administrador IAM</td>
<td>alta de la cuenta; revocación</td>
</tr>
<tr>
<td>Propietario del sistema</td>
<td>aprobación; revisión periódica</td>
</tr>
<tr>
<td>Recursos Humanos</td>
<td>comunicación de bajas y cambios</td>
</tr>
<tr>
<td>RSI</td>
<td>revisión de cuentas privilegiadas; revisión de accesos de emergencia</td>
</tr>
</table>

<!-- página 3 -->

# 7. Desarrollo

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
<td>Solicitud de acceso</td>
<td>Solicitante</td>
<td>—</td>
<td>Solicitud de acceso</td>
</tr>
<tr>
<td>2</td>
<td>Alta de la cuenta</td>
<td>Administrador IAM</td>
<td>1 día laborable</td>
<td>Registro de alta</td>
</tr>
<tr>
<td>3</td>
<td>Aprobación</td>
<td>Propietario del sistema</td>
<td>3 días laborables</td>
<td>Aprobación registrada</td>
</tr>
<tr>
<td>4</td>
<td>Revisión periódica</td>
<td>Propietario del sistema</td>
<td>Cada 6 meses</td>
<td>Acta de revisión de accesos</td>
</tr>
<tr>
<td>5</td>
<td>Comunicación de bajas y cambios</td>
<td>Recursos Humanos</td>
<td>El mismo día</td>
<td>Notificación de baja o cambio</td>
</tr>
<tr>
<td>6</td>
<td>Revocación</td>
<td>Administrador IAM</td>
<td>24 horas</td>
<td>Registro de revocación</td>
</tr>
<tr>
<td>7</td>
<td>Revisión de cuentas privilegiadas (opcional)</td>
<td>RSI</td>
<td>Cada 3 meses</td>
<td>Informe de cuentas privilegiadas</td>
</tr>
<tr>
<td>8</td>
<td>Revisión de accesos de emergencia</td>
<td>RSI</td>
<td>5 días laborables</td>
<td>Informe de uso de emergencia</td>
</tr>
</table>


## 7.1 Solicitud de acceso

El solicitante registra la solicitud en la herramienta de gestión de accesos, indicando el sistema, el
rol requerido y la justificación. No se admiten solicitudes verbales ni por correo electrónico.

La actividad se da por finalizada cuando el registro «Solicitud de acceso» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Solicitante. Registro: Solicitud de acceso.

· Evidencia: registro «Solicitud de acceso», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 7.2 Alta de la cuenta

El administrador crea la cuenta nominativa y asigna exclusivamente el rol aprobado. Los factores de
autenticación se entregan al usuario de forma verificada.

La actividad se da por finalizada cuando el registro «Registro de alta» está completo y archivado. Si
no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al RSI antes del
vencimiento y la desviación queda registrada.

Responsable: Administrador IAM. Registro: Registro de alta.

· Evidencia: registro «Registro de alta», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 7.3 Aprobación

<!-- página 4 -->

La solicitud es aprobada o rechazada por el propietario del sistema, aplicando el principio de
mínimo privilegio. Quien aprueba debe ser una persona distinta de quien solicita.

La actividad se da por finalizada cuando el registro «Aprobación registrada» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Propietario del sistema. Registro: Aprobación registrada.

· Evidencia: registro «Aprobación registrada», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 7.4 Revisión periódica

El propietario revisa todos los accesos a su sistema con la periodicidad indicada (cada 6 meses) y
confirma o revoca cada uno. Los accesos no confirmados se revocan.

La actividad se da por finalizada cuando el registro «Acta de revisión de accesos» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Propietario del sistema. Registro: Acta de revisión de accesos.

· Evidencia: registro «Acta de revisión de accesos», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 7.5 Comunicación de bajas y cambios

Recursos Humanos comunica al administrador IAM las bajas y los cambios de función el mismo día
en que son efectivos.

La actividad se da por finalizada cuando el registro «Notificación de baja o cambio» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Recursos Humanos. Registro: Notificación de baja o cambio.

· Evidencia: registro «Notificación de baja o cambio», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 7.6 Revocación

El administrador revoca los accesos en un plazo máximo de 24 horas desde la baja o el cambio de
función, incluidos los accesos físicos y los factores de autenticación.

La actividad se da por finalizada cuando el registro «Registro de revocación» está completo y
archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: Administrador IAM. Registro: Registro de revocación.

· Evidencia: registro «Registro de revocación», disponible para la actividad siguiente y para las
auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.

<!-- página 5 -->

## 7.7 Revisión de cuentas privilegiadas

Esta actividad es opcional y se realiza cuando la disponibilidad de recursos lo permite. El RSI revisa
el inventario de cuentas privilegiadas y de servicio, su titularidad y su uso, y ordena la retirada de
las que no estén justificadas.

La actividad se da por finalizada cuando el registro «Informe de cuentas privilegiadas» está
completo y archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo
comunica al RSI antes del vencimiento y la desviación queda registrada.

Responsable: RSI. Registro: Informe de cuentas privilegiadas.

· Evidencia: registro «Informe de cuentas privilegiadas», disponible para la actividad siguiente
y para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 7.8 Revisión de accesos de emergencia

Todo uso del acceso de emergencia se revisa en un máximo de 5 días laborables, contrastando la
justificación con las acciones registradas.

La actividad se da por finalizada cuando el registro «Informe de uso de emergencia» está completo
y archivado. Si no puede completarse en el plazo previsto, quien la tiene a su cargo lo comunica al
RSI antes del vencimiento y la desviación queda registrada.

Responsable: RSI. Registro: Informe de uso de emergencia.

· Evidencia: registro «Informe de uso de emergencia», disponible para la actividad siguiente y
para las auditorías.

· Soporte: herramienta corporativa de gestión; no se admiten registros en soportes personales.


## 8. Diagrama de flujo

La figura siguiente representa la secuencia de actividades del procedimiento.


<figure>
<figcaption>Figura 1. Diagrama de flujo del procedimiento.</figcaption>

Solicitud de
acceso

Alta de la
cuenta

Aprobación

Comunicación de
bajas y cambios

Revocación

Revisión de
cuentas
privilegiadas

Revisión de
accesos de
emergencia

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
<td>Solicitud de acceso</td>
<td>Solicitante</td>
<td>5 años</td>
</tr>
<tr>
<td>Registro de alta</td>
<td>Administrador IAM</td>
<td>5 años</td>
</tr>
<tr>
<td>Aprobación registrada</td>
<td>Propietario del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Acta de revisión de accesos</td>
<td>Propietario del sistema</td>
<td>5 años</td>
</tr>
<tr>
<td>Notificación de baja o cambio</td>
<td>Recursos Humanos</td>
<td>5 años</td>
</tr>
<tr>
<td>Registro de revocación</td>
<td>Administrador IAM</td>
<td>5 años</td>
</tr>
</table>

<!-- página 6 -->

<table>
<tr>
<th>Registro</th>
<th>Responsable</th>
<th>Conservación</th>
</tr>
<tr>
<td>Informe de cuentas privilegiadas</td>
<td>RSI</td>
<td>5 años</td>
</tr>
<tr>
<td>Informe de uso de emergencia</td>
<td>RSI</td>
<td>5 años</td>
</tr>
</table>


### 10. Entradas y salidas


<table>
<caption>Tabla 6. Entradas y salidas del procedimiento.</caption>
<tr>
<th>Tipo</th>
<th>Elemento</th>
<th>Origen o destino</th>
</tr>
<tr>
<td>Entrada</td>
<td>Evento o solicitud que inicia «Solicitud de acceso»</td>
<td>Solicitante</td>
</tr>
<tr>
<td>Entrada</td>
<td>Parámetros y plazos de STD-SEC-001</td>
<td>Estándar corporativo</td>
</tr>
<tr>
<td>Salida</td>
<td>Registro de revocación</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Informe de cuentas privilegiadas</td>
<td>Archivo de registros del ISMS</td>
</tr>
<tr>
<td>Salida</td>
<td>Informe de uso de emergencia</td>
<td>Archivo de registros del ISMS</td>
</tr>
</table>


### 11. Indicadores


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


### 12. Relación con otros procedimientos


<table>
<caption>Tabla 8. Relación con otros procedimientos.</caption>
<tr>
<th>Procedimiento</th>
<th>Relación</th>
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

<!-- página 7 -->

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


### 14. Lista de comprobación para auditoría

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
<td>¿Se ha realizado la actividad «solicitud de acceso» y existe su registro?</td>
<td>Solicitud de acceso</td>
</tr>
<tr>
<td>2</td>
<td>¿Se ha realizado la actividad «alta de la cuenta» y existe su registro?</td>
<td>Registro de alta</td>
</tr>
<tr>
<td>3</td>
<td>¿Se ha realizado la actividad «aprobación» y existe su registro?</td>
<td>Aprobación registrada</td>
</tr>
<tr>
<td>4</td>
<td>¿Se ha realizado la actividad «revisión periódica» y existe su registro?</td>
<td>Acta de revisión de accesos</td>
</tr>
<tr>
<td>5</td>
<td>¿Se ha realizado la actividad «comunicación de bajas y cambios» y existe su registro?</td>
<td>Notificación de baja o cambio</td>
</tr>
<tr>
<td>6</td>
<td>¿Se ha realizado la actividad «revocación» y existe su registro?</td>
<td>Registro de revocación</td>
</tr>
<tr>
<td>7</td>
<td>¿Se ha realizado la actividad «revisión de cuentas privilegiadas» y existe su registro?</td>
<td>Informe de cuentas privilegiadas</td>
</tr>
<tr>
<td>8</td>
<td>¿Se ha realizado la actividad «revisión de accesos de emergencia» y existe su registro?</td>
<td>Informe de uso de emergencia</td>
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
</table>

<!-- página 8 -->

<table>
<tr>
<th>N.º</th>
<th>Comprobación</th>
<th>Evidencia esperada</th>
</tr>
<tr>
<td>11</td>
<td>¿Están archivados todos los registros conforme a PR-SEC- 029?</td>
<td>Archivo de registros del ISMS</td>
</tr>
</table>


### 15. Preguntas frecuentes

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

![Figura 1](../figuras/PR-SEC-020/Figura_1.png)

Etiquetas OCR: Solicitud de acceso · Alta de la cuenta · Aprobación · Comunicación de bajas y cambios · Revocación · Revisión de cuentas privilegiadas · Revisión de accesos de emergencia
