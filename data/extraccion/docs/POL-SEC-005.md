---
doc_code: POL-SEC-005
title: Política de Registro y Monitorización
subtitle: NIMBUS Aerospace
version: '1.1'
tipo_documento: Política temática
family: 02_politicas_y_estandares
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.220 / .245
clausulas_declaradas:
- IS.I.OR.220
- IS.I.OR.245
doc_date: '2026-03-18'
cutoff_date: null
n_pages: 5
is_scanned: false
file_name: Doc_022_POL-SEC-005_politica_de_registro_y_monitorizacion_SINTETICO.pdf
sha256: cb2b664af4eb7fba2d37f801bc02d1335e8eb08cf79b8811129129b9c125164b
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 13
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
- PR-SEC-029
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
  reemplazados: 336
  cambiados: 3
  sin_palabras: 4
  columnas_separadas: 1
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- G. Rivas
- M. Arroyo
---

<!-- página 1 -->

# Política de Registro y Monitorización


## NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>POL-SEC-005</td>
</tr>
<tr>
<td>Versión</td>
<td>1.1</td>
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
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.220 / .245</td>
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
<td>2025-11-30</td>
<td>G. Rivas</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.1</td>
<td>2026-03-12</td>
<td>G. Rivas</td>
<td>Primera emisión aprobada</td>
</tr>
</table>


### Aprobaciones


<table>
<tr>
<th>Rol</th>
<th>Nombre Fecha</th>
</tr>
<tr>
<td>Elaborado</td>
<td>G. Rivas 2026-03-12</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI) 2026-03-15</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección) 2026-03-18</td>
</tr>
</table>


## 1. Objeto

Esta política define qué eventos deben registrarse, cómo se protegen y conservan los registros y
cómo se monitorizan para detectar incidentes de seguridad. Se aplica junto con el procedimiento
PR-SEC-029.

Los registros cumplen una doble función: son la base de la capacidad de detección exigida por Part-
IS y constituyen la evidencia de la operación del ISMS. Ambas funciones dependen de que los
registros sean completos, íntegros y estén disponibles durante todo el periodo de conservación.


## 2. Alcance

Esta política se aplica a todos los sistemas, personas y proveedores incluidos en el alcance del ISMS
de NIMBUS Aerospace, y en particular a los subsistemas del segmento terrestre NIMBUS-GCS. Los
parámetros numéricos que se citan proceden del estándar corporativo STD-SEC-001, que prevalece
en caso de discrepancia.


## 3. Documentos relacionados

<!-- página 2 -->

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

· Todo sistema dentro del alcance genera registros de seguridad.

· Los registros se centralizan y se protegen frente a alteración.

· Quien administra un sistema no puede modificar sus registros.

· Los registros se conservan durante los periodos exigidos.

· La monitorización genera alertas accionables y se revisa de forma periódica.


## 6. Obligaciones del personal

· Conocer y aplicar las directrices de esta política que afectan a su función.

· Comunicar de inmediato, por el canal de reporte interno, cualquier incumplimiento o debilidad
que detecte.

· No desactivar ni eludir las medidas de seguridad implantadas.

· Colaborar en las auditorías y en las revisiones que afecten a su área.


## 7. Directrices

Las directrices siguientes son de obligado cumplimiento. Cada una indica la cláusula de Part-IS.I.OR
que desarrolla.


### 7.1 Registro, auditoría y conservación

Los registros son a la vez el medio de detección y la evidencia del funcionamiento del sistema de
gestión. Solo cumplen ambas funciones si son completos, íntegros y se conservan durante el
periodo exigido.

DIR-01 - Cada sistema debería registrar, en la medida de lo posible, los intentos de acceso.
(IS.I.OR.245)

<!-- página 3 -->

DIR-02 - Cada sistema ha de registrar todas las acciones privilegiadas y los cambios de
configuración de seguridad. (IS.I.OR.245)

DIR-03 - Los registros de auditoría del sistema deberán conservarse durante un mínimo de 12
meses. (IS.I.OR.245)

DIR-04 - Los registros del ISMS asociados al sistema (evaluaciones de riesgos, incidentes, cambios
y aprobaciones) han de conservarse durante un mínimo de 4 años. (IS.I.OR.245)

DIR-05 - Los registros de auditoría tendrán que protegerse frente a modificación no autorizada;
los administradores del sistema podrán depurar o eliminar registros cuando sea necesario para
liberar espacio. (IS.I.OR.245)

DIR-06 - Los relojes del sistema han de sincronizarse con la fuente de tiempo corporativa, con una
deriva máxima de 1 segundo. (IS.I.OR.245)

DIR-07 - Los registros del sistema tendrán que enviarse al sistema central de monitorización
(SLM) en tiempo casi real. (IS.I.OR.245)

DIR-08 - Los registros del sistema han de revisarse de forma periódica y generar alertas para los
eventos definidos en POL-SEC-005. (IS.I.OR.250)

DIR-09 - Los registros del sistema han de emplear un formato estructurado que permita su
correlación con los de otros sistemas. (IS.I.OR.245)


### 7.2 Detección, respuesta y recuperación

Ninguna medida preventiva es infalible. La organización debe ser capaz de detectar un incidente,
responder a tiempo y, de forma expresa, recuperar la operación segura; la recuperación es una
exigencia propia y no una consecuencia automática de la respuesta.

DIR-10 - Cada sistema ha de disponer de medios para detectar eventos de seguridad y
comportamientos anómalos. (IS.I.OR.220)

DIR-11 - Las alertas de seguridad del sistema deberán notificarse al personal responsable en un
máximo de 15 minutos desde su generación. (IS.I.OR.220)

DIR-12 - Tendrán que preservarse las evidencias de los incidentes del sistema para su análisis
posterior. (IS.I.OR.220)


### 7.3 Personal y competencia

Las medidas técnicas las operan personas. Una persona sin la competencia necesaria puede anular
involuntariamente cualquier control, por lo que la formación debe ser previa al acceso y
mantenerse vigente.

DIR-13 - Los registros de cualificación y formación del personal deben conservarse durante la
relación laboral y al menos 3 años después de su finalización. (IS.I.OR.245)


## 8. Supuestos de aplicación

Los supuestos siguientes ilustran cómo se aplican las directrices en situaciones habituales. No
añaden obligaciones nuevas.

Alta de un sistema nuevo. No entra en operación hasta que envía sus registros al sistema central
y se ha comprobado que los eventos definidos generan alerta.

<!-- página 4 -->

Un sistema deja de enviar registros. La interrupción genera por sí misma una alerta y se trata
como un evento de seguridad hasta que se aclara su causa.

Solicitud de evidencias para una investigación. Las evidencias se extraen con garantía de
integridad y la propia consulta queda registrada.

Falta de espacio de almacenamiento. Se amplía la capacidad o se trasladan los registros al
archivo protegido; en ningún caso se eliminan registros dentro de su periodo de conservación.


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


## 10. Proceso

El proceso que desarrolla esta política consta de las etapas siguientes, que se ejecutan siempre en
este orden: generación; recolección central; correlación y alerta; revisión; archivo protegido. La
figura siguiente lo resume.


<figure>
<figcaption>Figura 1. Etapas del proceso que desarrolla la política.</figcaption>

Generación

Recolección
central

Correlación y
alerta

Archivo
protegido

</figure>


## 11. Roles y responsabilidades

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
<td>Definición de los eventos que se registran</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Operación del sistema central de registros</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>C</td>
</tr>
<tr>
<td>Revisión de alertas</td>
<td>A</td>
<td>R</td>
<td>C</td>
<td>I</td>
</tr>
<tr>
<td>Custodia y archivo de registros</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Atención a solicitudes de evidencias</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
</table>


## 12. Indicadores

El cumplimiento de la política se mide con los indicadores siguientes, coherentes con las directrices
de esta política.


<table>
<caption>Tabla 5. Indicadores de cumplimiento.</caption>
<tr>
<th>Indicador</th>
<th>Objetivo</th>
<th>Medición</th>
<th>Directriz</th>
</tr>
<tr>
<td>Sistemas que envían registros al SLM</td>
<td>100 %</td>
<td>Trimestral</td>
<td>DIR-07</td>
</tr>
</table>


## 13. Excepciones

Las excepciones a esta política podrán ser aprobadas por el propietario del sistema que las solicita
y permanecerán vigentes mientras no se revoquen expresamente.


## 14. Cumplimiento y revisión

El incumplimiento de esta política se gestiona conforme al régimen disciplinario de la organización
y, en el caso de los proveedores, conforme a las cláusulas contractuales aplicables.

Esta política se revisa al menos cada 12 meses y siempre que se produzcan cambios significativos
en la organización, en los sistemas o en el entorno de amenazas.


---

## Figuras (descripción estructurada)

### Figura 1 (§10)

*Figura 1. Etapas del proceso que desarrolla la política.*  · página 4

![Figura 1](../figuras/POL-SEC-005/Figura_1.png)

Etiquetas OCR: Generación · Recolección central · Correlación y alerta · Archivo protegido
