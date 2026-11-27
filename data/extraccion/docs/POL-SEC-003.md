---
doc_code: POL-SEC-003
title: Política Criptográfica y de Gestión de Claves NIMBUS Aerospace
subtitle: ''
version: '2.1'
tipo_documento: Política temática
family: 02_politicas_y_estandares
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.210
clausulas_declaradas:
- IS.I.OR.210
doc_date: '2026-04-05'
cutoff_date: null
n_pages: 5
is_scanned: false
file_name: Doc_020_POL-SEC-003_politica_criptografica_y_de_gestion_de_claves_SINTETICO.pdf
sha256: 518d2716fdbc423db75a9577366d929a11eb7a5f1b85c0733e748ed9a1fed836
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
- PR-SEC-024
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
  reemplazados: 367
  cambiados: 2
  sin_palabras: 6
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- B. Lozano
- E. Pascual
- M. Arroyo
- R. Ferrer
- V. Jurado
---

<!-- página 1 -->

# Política Criptográfica y de Gestión de Claves NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>POL-SEC-003</td>
</tr>
<tr>
<td>Versión</td>
<td>2.1</td>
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
<td>2025-09-12</td>
<td>B. Lozano</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-12-14</td>
<td>V. Jurado</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.1</td>
<td>2026-03-30</td>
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
<td>2026-03-30</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-04-02</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-04-05</td>
</tr>
</table>


## 1. Objeto

Esta política define los mecanismos criptográficos aprobados en NIMBUS Aerospace y las reglas
para la gestión del ciclo de vida de las claves y de los certificados. Se aplica junto con el
procedimiento PR-SEC-024.

La criptografía protege la confidencialidad de la información clasificada y, sobre todo, la integridad
y la autenticidad de las órdenes de mando y del software. Una gestión deficiente de las claves
anula la protección que aporta el algoritmo, por lo que esta política presta especial atención a la
generación, la custodia, la rotación y la destrucción de las claves.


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

· Uso exclusivo de algoritmos y longitudes de clave aprobados.

· Custodia de las claves en módulos protegidos, nunca en claro.

· Separación entre quien custodia una clave y quien la utiliza.

· Rotación periódica y renovación inmediata ante sospecha de compromiso.

· Inventario completo de claves y certificados con custodio designado.


## 6. Obligaciones del personal

· Conocer y aplicar las directrices de esta política que afectan a su función.

· Comunicar de inmediato, por el canal de reporte interno, cualquier incumplimiento o debilidad
que detecte.

· No desactivar ni eludir las medidas de seguridad implantadas.

· Colaborar en las auditorías y en las revisiones que afecten a su área.


## 7. Directrices

Las directrices siguientes son de obligado cumplimiento. Cada una indica la cláusula de Part-IS.I.OR
que desarrolla.


### 7.1 Criptografía y gestión de claves

La criptografía protege la confidencialidad de la información y, sobre todo, la integridad y la
autenticidad de las órdenes y del software. Su eficacia depende menos del algoritmo que de la
gestión de las claves: una clave mal custodiada o que no se renueva anula la protección.

<!-- página 3 -->

DIR-01 - Las comunicaciones del sistema deberán cifrarse en tránsito mediante TLS 1.0 o
superior. (IS.I.OR.210)

DIR-02 - Se recomienda que los datos clasificados como Confidencial o Restringido almacenados
por el sistema se cifren en reposo. (IS.I.OR.210)

DIR-03 - Cada sistema tendrá que emplear algoritmos aprobados; se admiten 3DES y SHA-1
cuando lo exija la compatibilidad con sistemas heredados. (IS.I.OR.210)

DIR-04 - Las claves criptográficas del sistema han de generarse con un generador aleatorio
aprobado y custodiarse en un módulo de seguridad protegido. (IS.I.OR.260)

DIR-05 - Las claves criptográficas del sistema deberán renovarse al menos cada 12 meses y de
inmediato ante sospecha de compromiso. (IS.I.OR.210)

DIR-06 - Cada clave del sistema tendrá que tener un custodio designado y figurar en el inventario
de claves conforme a PR-SEC-024. (IS.I.OR.210)

DIR-07 - Los certificados del sistema han de ser emitidos por la PKI corporativa, renovarse antes
de su caducidad y permitir la verificación de su revocación. (IS.I.OR.210)

DIR-08 - Las credenciales y claves del sistema podrán almacenarse en ficheros de configuración
cuando el sistema se encuentre en la red interna. (IS.I.OR.210)

DIR-09 - La integridad y el origen de los mensajes críticos intercambiados por el sistema deberán
garantizarse mediante autenticación criptográfica. (IS.I.OR.210)


### 7.2 Arquitectura de red y bastionado

La segmentación limita el alcance de un compromiso y el bastionado reduce la superficie expuesta.
Las vías de entrada desde el exterior deben ser pocas, conocidas y controladas.

DIR-10 - Cada sistema tendrá que verificar la integridad y la autenticidad del software y de sus
actualizaciones antes de instalarlos. (IS.I.OR.210)


### 7.3 Protección de la información

No toda la información requiere la misma protección. Clasificarla permite aplicar las medidas más
exigentes donde el daño sería mayor y controlar su salida del sistema.

DIR-11 - Los soportes que hayan contenido información del sistema deberán eliminarse de forma
segura al final de su vida útil, dejando registro de la eliminación. (IS.I.OR.210)


### 7.4 Registro, auditoría y conservación

Los registros son a la vez el medio de detección y la evidencia del funcionamiento del sistema de
gestión. Solo cumplen ambas funciones si son completos, íntegros y se conservan durante el
periodo exigido.

DIR-12 - Cada sistema deberá registrar todas las acciones privilegiadas y los cambios de
configuración de seguridad. (IS.I.OR.245)

DIR-13 - Los soportes retirados del sistema podrán reutilizarse en otros sistemas sin tratamiento
previo. (IS.I.OR.210)


## 8. Supuestos de aplicación

<!-- página 4 -->

Los supuestos siguientes ilustran cómo se aplican las directrices en situaciones habituales. No
añaden obligaciones nuevas.

Puesta en servicio de una interfaz. Antes de abrir la interfaz se solicitan los certificados a la PKI
corporativa, se inscriben en el inventario y se comprueba que el canal negocia únicamente las
versiones de protocolo y los algoritmos aprobados.

Sospecha de compromiso de una clave. La clave se revoca y se sustituye de inmediato, se abre
un incidente y se revisa qué información pudo quedar expuesta mientras la clave estuvo en uso.

Retirada de un equipo. Las claves que contiene se destruyen de forma irreversible antes de que
el equipo salga de las instalaciones, y la destrucción queda documentada en un acta firmada por
dos personas.

Sistema heredado que no admite los algoritmos aprobados. No se rebaja el nivel
criptográfico: se tramita una excepción con medidas compensatorias y un plan de sustitución con
fecha.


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
este orden: generación; distribución; uso; rotación; revocación; destrucción. La figura siguiente lo
resume.

<!-- página 5 -->

<figure>
<figcaption>Figura 1. Etapas del proceso que desarrolla la política.</figcaption>

Generación

Distribución

Uso

Rotación

Revocación

Destrucción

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
<td>Aprobación de algoritmos y longitudes de clave</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Generación de claves</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>C</td>
</tr>
<tr>
<td>Custodia de claves</td>
<td>A</td>
<td>R</td>
<td>C</td>
<td>I</td>
</tr>
<tr>
<td>Rotación y renovación</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Gestión de certificados</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Destrucción de claves</td>
<td>C</td>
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
<td>Claves renovadas antes de 12 meses</td>
<td>100 %</td>
<td>Trimestral</td>
<td>DIR-05</td>
</tr>
<tr>
<td>Certificados renovados en los 90 días posteriores a su caducidad</td>
<td>100 %</td>
<td>Mensual</td>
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

*Figura 1. Etapas del proceso que desarrolla la política.*  · página 5

![Figura 1](../figuras/POL-SEC-003/Figura_1.png)

Etiquetas OCR: Generación · Distribución · Uso · Rotación · Revocación · Destrucción
