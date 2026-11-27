---
doc_code: POL-SEC-002
title: Política de Control de Accesos
subtitle: NIMBUS Aerospace
version: '1.0'
tipo_documento: Política temática
family: 02_politicas_y_estandares
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.210 / .240
clausulas_declaradas:
- IS.I.OR.210
- IS.I.OR.240
doc_date: '2026-02-28'
cutoff_date: null
n_pages: 6
is_scanned: false
file_name: Doc_019_POL-SEC-002_politica_de_control_de_accesos_SINTETICO.pdf
sha256: bb53bdad37fcffaac693f016fcd131a376dd67d74a8d0d454e4f43dbf611c4d7
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 19
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
- Tabla 4
- Tabla 5
figuras:
- Figura 1
docs_referenciados:
- ISMS-POL
- ISMS-POL-NIMBUS
- MAN-ISMS-001
- PR-SEC-020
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
  reemplazados: 376
  cambiados: 8
  sin_palabras: 4
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- C. Medrano
- E. Pascual
- M. Arroyo
- X. Montiel
---

<!-- página 1 -->

# Política de Control de Accesos


## NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>POL-SEC-002</td>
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
<td>Política temática</td>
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
<td>2025-11-07</td>
<td>C. Medrano</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-02-22</td>
<td>X. Montiel</td>
<td>Primera emisión aprobada</td>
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
<td>X. Montiel</td>
<td>2026-02-22</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-02-25</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-02-28</td>
</tr>
</table>


## 1. Objeto

Esta política establece los principios y las directrices para la gestión de identidades y de accesos a
los sistemas incluidos en el alcance del ISMS de NIMBUS Aerospace. Desarrolla la política ISMS-POL-
NIMBUS en lo relativo al control de accesos y se aplica junto con el procedimiento PR-SEC-020.

El control de accesos es una de las medidas de tratamiento de riesgos con mayor efecto sobre la
seguridad operacional: un acceso indebido a un sistema de control o de planificación puede
traducirse en una acción insegura sobre la aeronave. Por ello, las directrices de esta política son de
obligado cumplimiento para todo el personal, propio o de terceros.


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

· Mínimo privilegio: cada persona dispone únicamente de los accesos necesarios para su
función.

· Necesidad de conocer: el acceso a la información se concede por necesidad justificada.

· Segregación de funciones: quien solicita un acceso no lo aprueba ni lo ejecuta.

· Trazabilidad: toda acción debe poder atribuirse a una persona identificada.

· Revisión continua: los accesos se revisan de forma periódica y se revocan cuando dejan de
ser necesarios.


## 6. Obligaciones del personal

· Conocer y aplicar las directrices de esta política que afectan a su función.

· Comunicar de inmediato, por el canal de reporte interno, cualquier incumplimiento o debilidad
que detecte.

· No desactivar ni eludir las medidas de seguridad implantadas.

· Colaborar en las auditorías y en las revisiones que afecten a su área.


## 7. Directrices

Las directrices siguientes son de obligado cumplimiento. Cada una indica la cláusula de Part-IS.I.OR
que desarrolla.


### 7.1 Identidad y control de accesos

La mayoría de los incidentes graves comienzan con un acceso indebido. Identidades personales,
autenticación robusta, privilegios mínimos y revocación inmediata reducen tanto la probabilidad del
acceso como su alcance, y permiten atribuir cada acción a una persona.

<!-- página 3 -->

DIR-01 - Cada usuario del sistema debe disponer de un identificador único y personal; quedan
prohibidas las cuentas compartidas. (IS.I.OR.210)

DIR-02 - Todo acceso remoto y todo acceso privilegiado al sistema tendrá que requerir
autenticación multifactor (MFA). (IS.I.OR.210)

DIR-03 - El acceso a las funciones del sistema debe concederse mediante control de acceso
basado en roles (RBAC) y según el principio de mínimo privilegio. (IS.I.OR.225)

DIR-04 - Los derechos de acceso al sistema deben ser revisados por su propietario al menos cada
12 meses. (IS.I.OR.210)

DIR-05 - Los accesos al sistema deben revocarse en un máximo de 24 horas tras la baja o el
cambio de función del personal. (IS.I.OR.210)

DIR-06 - Las sesiones interactivas del sistema deberán bloquearse automáticamente tras 2 horas
de inactividad. (IS.I.OR.210)

DIR-07 - Las contraseñas del sistema tendrán que tener una longitud mínima de 14 caracteres y
la cuenta tendrá que bloquearse tras 5 intentos fallidos consecutivos. (IS.I.OR.210)

DIR-08 - Las cuentas privilegiadas del sistema tendrán que ser nominativas, estar separadas de
las cuentas de uso ordinario y su uso tendrá que quedar registrado. (IS.I.OR.210)

DIR-09 - Deberá aplicarse segregación de funciones: quien solicita un acceso al sistema no podrá
aprobarlo. (IS.I.OR.210)

DIR-10 - Las cuentas de servicio del sistema deberán estar inventariadas, tener un propietario y
no permitir el inicio de sesión interactivo. (IS.I.OR.210)

DIR-11 - Los accesos de terceros al sistema deben estar limitados en el tiempo, ser aprobados por
el propietario y estar supervisados. (IS.I.OR.210)

DIR-12 - Todo uso del acceso de emergencia al sistema deberá registrarse, justificarse y ser
revisado por el RSI en un máximo de 5 días laborables. (IS.I.OR.210)

DIR-13 - Toda alta o modificación de acceso al sistema tendrá que tramitarse mediante solicitud
aprobada conforme a PR-SEC-020. (IS.I.OR.210)


### 7.2 Arquitectura de red y bastionado

La segmentación limita el alcance de un compromiso y el bastionado reduce la superficie expuesta.
Las vías de entrada desde el exterior deben ser pocas, conocidas y controladas.

DIR-14 - El mantenimiento remoto del sistema debe realizarse exclusivamente a través de la
pasarela RMG, con MFA y grabación de la sesión. (IS.I.OR.210)


### 7.3 Registro, auditoría y conservación

Los registros son a la vez el medio de detección y la evidencia del funcionamiento del sistema de
gestión. Solo cumplen ambas funciones si son completos, íntegros y se conservan durante el
periodo exigido.

DIR-15 - Cada sistema debería registrar, en la medida de lo posible, los intentos de acceso.
(IS.I.OR.245)

DIR-16 - Cada sistema debe registrar todas las acciones privilegiadas y los cambios de
configuración de seguridad. (IS.I.OR.245)

<!-- página 4 -->

### 7.4 Personal y competencia

Las medidas técnicas las operan personas. Una persona sin la competencia necesaria puede anular
involuntariamente cualquier control, por lo que la formación debe ser previa al acceso y
mantenerse vigente.

DIR-17 - El personal deberá recibir formación en seguridad de la información dentro de los 12
meses siguientes a la concesión de acceso al sistema. (IS.I.OR.240)


### 7.5 Protección de la información

No toda la información requiere la misma protección. Clasificarla permite aplicar las medidas más
exigentes donde el daño sería mayor y controlar su salida del sistema.

DIR-18 - El acceso a los datos del sistema debe limitarse según la necesidad de conocer.
(IS.I.OR.210)

DIR-19 - Para tareas de mantenimiento urgente se permitirá el acceso remoto al sistema
mediante usuario y contraseña. (IS.I.OR.210)


## 8. Supuestos de aplicación

Los supuestos siguientes ilustran cómo se aplican las directrices en situaciones habituales. No
añaden obligaciones nuevas.

Incorporación de una persona. Antes de crear ninguna cuenta se comprueba que la persona ha
completado la formación de su rol. La solicitud la aprueba el propietario del sistema, que no puede
ser quien la presenta, y la cuenta se crea con el rol mínimo necesario.

Cambio de función. El cambio se trata como una baja del rol anterior seguida de un alta en el
nuevo: los accesos anteriores se retiran dentro del plazo de revocación y los nuevos siguen el
circuito ordinario de solicitud y aprobación.

Acceso de un proveedor. El acceso se concede por una ventana de tiempo determinada, a través
de la pasarela de mantenimiento y con autenticación multifactor. Al cerrarse la ventana el acceso
caduca sin intervención manual.

Uso del acceso de emergencia. Se utiliza solo cuando no hay otra vía para restablecer una
función crítica. Su uso queda registrado y el RSI lo revisa después, contrastando la justificación con
las acciones realizadas.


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
<td>Controlador de enlace; Módulo criptográfico del enlace; Modems RF y satelital</td>
</tr>
<tr>
<td>MPS - Sistema de Planificación de Misión</td>
<td>SRS-SEC-MPS</td>
<td>Planes de misión aprobados; Servidor de validación de planes; Bases de datos cartográficas</td>
</tr>
</table>

<!-- página 5 -->

<table>
<tr>
<th>Subsistema</th>
<th>Especificación</th>
<th>Activos de mayor relevancia</th>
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
este orden: solicitud; aprobación del propietario; alta en IAM; revisión periódica; revocación. La
figura siguiente lo resume.


<figure>
<figcaption>Figura 1. Etapas del proceso que desarrolla la política.</figcaption>

Solicitud

Aprobación del
propietario

Alta en IAM

Revocación

</figure>


## 11. Roles y responsabilidades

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
<td>Aprobación de solicitudes de acceso</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Alta y modificación de cuentas</td>
<td>I</td>
<td>I</td>
<td>R</td>
<td>C</td>
</tr>
<tr>
<td>Revisión periódica de accesos</td>
<td>A</td>
<td>R</td>
<td>C</td>
<td>I</td>
</tr>
<tr>
<td>Revocación por baja o cambio de función</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Gestión de cuentas privilegiadas</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Autorización de accesos de terceros</td>
<td>C</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
</table>


## 12. Indicadores

El cumplimiento de la política se mide con los indicadores siguientes, coherentes con las directrices
de esta política.

<!-- página 6 -->

<table>
<caption>Tabla 5. Indicadores de cumplimiento.</caption>
<tr>
<th>Indicador</th>
<th>Objetivo</th>
<th>Medición</th>
<th>Directriz</th>
</tr>
<tr>
<td>Accesos remotos y privilegiados con MFA</td>
<td>100 %</td>
<td>Trimestral</td>
<td>DIR-02</td>
</tr>
<tr>
<td>Bajas revocadas en menos de 15 días</td>
<td>100 %</td>
<td>Trimestral</td>
<td>DIR-05</td>
</tr>
</table>


## 13. Excepciones

Toda excepción a esta política deberá ser solicitada por el propietario del sistema, aprobada por el
RSI y documentada con su justificación y sus medidas compensatorias. Las excepciones tienen una
vigencia máxima de 12 meses y se registran en el registro de excepciones.


## 14. Cumplimiento y revisión

El incumplimiento de esta política se gestiona conforme al régimen disciplinario de la organización
y, en el caso de los proveedores, conforme a las cláusulas contractuales aplicables.

Esta política se revisa al menos cada 12 meses y siempre que se produzcan cambios significativos
en la organización, en los sistemas o en el entorno de amenazas.


---

## Figuras (descripción estructurada)

### Figura 1 (§10)

*Figura 1. Etapas del proceso que desarrolla la política.*  · página 5

![Figura 1](../figuras/POL-SEC-002/Figura_1.png)

Etiquetas OCR: Solicitud · Aprobación del propietario · Alta en IAM · Revocación
