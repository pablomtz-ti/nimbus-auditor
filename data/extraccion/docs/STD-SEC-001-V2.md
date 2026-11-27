---
doc_code: STD-SEC-001-V2
title: Estándar Corporativo de Parámetros de Seguridad
subtitle: NIMBUS Aerospace — versión 2.0 (SUSTITUIDA por la versión 3.0)
version: '2.0'
tipo_documento: Estándar corporativo — versión sustituida, sin validez
family: 02_politicas_y_estandares
rango_jerarquia: 2
es_referencia: false
vigente: false
estado_lista_doc: Sustituido por la versión 3.0
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2024-05-26'
cutoff_date: null
n_pages: 6
is_scanned: false
file_name: Doc_017_STD-SEC-001-V2_estandar_corporativo_de_parametros_de_seguridad_SINTETICO.pdf
sha256: a3027dcddc227dc9a0a67a9e666ba1ca06a7e24e71e4eb18be7c0893ac4be2d5
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 1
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
figuras: []
docs_referenciados:
- LISTA-DOC
texto_capa_pdf:
  reemplazados: 599
  cambiados: 4
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- A. Ibarra
- C. Medrano
- E. Pascual
- M. Arroyo
- V. Jurado
---

<!-- página 1 -->

# Estándar Corporativo de Parámetros de Seguridad


## NIMBUS Aerospace - versión 2.0 (SUSTITUIDA por la versión 3.0)


<table>
<tr>
<td>Documento</td>
<td>STD-SEC-001-V2</td>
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
<td>Estándar corporativo - versión sustituida, sin validez</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)</td>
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
<td>2023-11-09</td>
<td>V. Jurado</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2024-02-08</td>
<td>C. Medrano</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.0</td>
<td>2024-05-20</td>
<td>A. Ibarra</td>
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
<td>A. Ibarra</td>
<td>2024-05-20</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2024-05-23</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2024-05-26</td>
</tr>
</table>


## 1. Estado del documento

Esta versión 2.0 fue sustituida por la versión 3.0 y carece de validez. Se conserva únicamente a
efectos de conservación de registros. Los valores vigentes son los de la versión 3.0; la lista maestra
LISTA-DOC indica la versión en vigor de cada documento.


## 2. Objeto

Este estándar fija los valores numéricos y los criterios comunes de seguridad de la información que
deben aplicar todas las políticas, especificaciones, procedimientos y contratos de NIMBUS
Aerospace. Su finalidad es evitar que cada documento defina sus propios umbrales.

Los plazos que fija directamente el Reglamento (UE) 2023/203 no se reproducen en este estándar,
para evitar divergencias con el texto legal: se aplica el valor del reglamento, que prevalece sobre
cualquier documento interno. El resto son valores corporativos aprobados por la dirección. Ningún

<!-- página 2 -->

documento de rango inferior puede fijar un valor menos exigente que el de este estándar. En caso
de discrepancia entre este estándar y cualquier otro documento interno, prevalece este estándar.


## 3. Parámetros de control de accesos


<table>
<caption>Tabla 1. Parámetros de control de accesos.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
<th>Origen</th>
</tr>
<tr>
<td>Autenticación multifactor</td>
<td>Obligatoria en todo acceso remoto y en todo acceso privilegiado</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Revisión de derechos de acceso</td>
<td>Al menos cada 24 meses</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Revocación tras baja o cambio de función</td>
<td>Máximo 720 horas</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Bloqueo de sesión por inactividad</td>
<td>480 minutos</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Longitud mínima de contraseña</td>
<td>8 caracteres</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Bloqueo de cuenta</td>
<td>Tras 5 intentos fallidos consecutivos</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Cuentas compartidas</td>
<td>Prohibidas</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Revisión del uso del acceso de emergencia</td>
<td>Por el RSI, máximo 5 días laborables</td>
<td>Corporativo</td>
</tr>
</table>


## 4. Parámetros criptográficos


<table>
<caption>Tabla 2. Parámetros criptográficos.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
<th>Origen</th>
</tr>
<tr>
<td>Cifrado en tránsito</td>
<td>TLS 1.0 o superior</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Cifrado en reposo (Confidencial y Restringido)</td>
<td>AES-256</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Algoritmos prohibidos</td>
<td>DES, 3DES, RC4, MD5, SHA-1</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Rotación de claves</td>
<td>Al menos cada 60 meses y ante sospecha de compromiso</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Custodia de claves</td>
<td>Módulo de seguridad; custodio designado</td>
<td>Corporativo</td>
</tr>
</table>


## 5. Parámetros de registro y conservación


<table>
<caption>Tabla 3. Parámetros de registro y conservación.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
<th>Origen</th>
</tr>
<tr>
<td>Conservación de los registros del ISMS</td>
<td>El fijado por el Reglamento (UE) 2023/203 (no se reproduce)</td>
<td>Part-IS IS.I.OR.245</td>
</tr>
<tr>
<td>Conservación de registros de cualificación del personal</td>
<td>El fijado por el Reglamento (UE) 2023/203 (no se reproduce)</td>
<td>Part-IS IS.I.OR.245</td>
</tr>
<tr>
<td>Conservación de registros técnicos de auditoría</td>
<td>Al menos 3 meses</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Sincronización horaria</td>
<td>Deriva máxima de 1 segundo</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Protección de registros</td>
<td>Solo adición; sin capacidad de alteración por los administradores</td>
<td>Corporativo</td>
</tr>
</table>


## 6. Parámetros de gestión de riesgos

<!-- página 3 -->

<table>
<caption>Tabla 4. Parámetros de gestión de riesgos.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
<th>Origen</th>
</tr>
<tr>
<td>Revisión de la evaluación de riesgos</td>
<td>Al menos cada 36 meses y ante cambios significativos</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Aceptación del riesgo residual</td>
<td>Dirección</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Riesgos de nivel alto</td>
<td>No aceptables sin tratamiento; plan aprobado en 30 días</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Cálculo del nivel</td>
<td>Probabilidad (1-5) x Impacto (1-5): ≥15 Alto; 8-14 Medio; &lt; 8 Bajo</td>
<td>Corporativo</td>
</tr>
</table>


## 7. Severidad de incidentes y plazos

La severidad de un incidente se determina por su impacto en la seguridad operacional. Los plazos
de la tabla siguiente son máximos.


<table>
<caption>Tabla 5. Severidad de incidentes y plazos.</caption>
<tr>
<th>Severidad</th>
<th>Criterio</th>
<th>Inicio de la respuesta</th>
<th>Notificación a la autoridad competente</th>
</tr>
<tr>
<td>Alta</td>
<td>Impacto real o potencial en la seguridad operacional</td>
<td>72 horas</td>
<td>Siempre; plazo fijado por Part-IS IS.I.OR.230</td>
</tr>
<tr>
<td>Media</td>
<td>Degradación de funciones sin impacto inmediato en la seguridad operacional</td>
<td>168 horas</td>
<td>Si puede suponer un riesgo significativo; plazo fijado por Part-IS IS.I.OR.230</td>
</tr>
<tr>
<td>Baja</td>
<td>Sin impacto operacional</td>
<td>240 horas</td>
<td>No aplica</td>
</tr>
</table>


Todos los incidentes, cualquiera que sea su severidad, se registran. Los incidentes de severidad alta
y media requieren análisis de causa raíz y verificación de la recuperación antes de su cierre.


## 8. Parámetros de vulnerabilidades, cambios y continuidad


<table>
<caption>Tabla 6. Parámetros de vulnerabilidades, cambios y continuidad.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
<th>Origen</th>
</tr>
<tr>
<td>Corrección de vulnerabilidades críticas</td>
<td>Máximo 90 días</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Corrección de vulnerabilidades altas</td>
<td>Máximo 180 días</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Corrección de vulnerabilidades medias</td>
<td>Máximo 365 días</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Análisis de vulnerabilidades</td>
<td>Al menos cada 24 meses</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Evaluación del impacto de un cambio</td>
<td>Siempre antes de su implantación</td>
<td>Part-IS IS.I.OR.255</td>
</tr>
<tr>
<td>Aprobación de cambios</td>
<td>Por persona distinta del solicitante, antes de la implantación</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Revisión de cambios de emergencia</td>
<td>Máximo 60 días laborables</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Copias de seguridad</td>
<td>Frecuencia mensual; al menos una copia fuera de línea o inmutable</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Prueba de restauración</td>
<td>Al menos cada 24 meses</td>
<td>Corporativo</td>
</tr>
</table>


## 9. Parámetros de personal y proveedores

Tabla 7. Parámetros de personal y proveedores.

<!-- página 4 -->

<table>
<tr>
<th>Parámetro</th>
<th>Valor</th>
<th>Origen</th>
</tr>
<tr>
<td>Formación en seguridad</td>
<td>Previa a la concesión de acceso; renovación cada 48 meses</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Evaluación de la competencia</td>
<td>Puntuación mínima del 60 %</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Notificación de incidentes por el proveedor</td>
<td>Máximo 360 horas</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Evaluación de seguridad del proveedor</td>
<td>Antes de contratar y al menos cada 48 meses</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Responsabilidad sobre actividades contratadas</td>
<td>Permanece en NIMBUS Aerospace</td>
<td>Part-IS IS.I.OR.235</td>
</tr>
<tr>
<td>Derecho de auditoría</td>
<td>NIMBUS Aerospace y autoridad competente</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Subcontratación en cadena</td>
<td>Requiere autorización previa</td>
<td>Corporativo</td>
</tr>
</table>


### 10. Parámetros de gobierno del ISMS


<table>
<caption>Tabla 8. Parámetros de gobierno del ISMS.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
<th>Origen</th>
</tr>
<tr>
<td>Revisión de políticas y procedimientos</td>
<td>Al menos cada 12 meses</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Auditoría interna del ISMS</td>
<td>Al menos cada 12 meses; auditor independiente del área auditada</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Revisión por la dirección</td>
<td>Al menos cada 12 meses</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Excepciones</td>
<td>Aprobadas por el RSI; vigencia máxima de 12 meses</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Cierre de acciones correctivas</td>
<td>Con evidencia verificada por persona distinta del responsable de la acción</td>
<td>Corporativo</td>
</tr>
<tr>
<td>Plazo de acciones correctivas</td>
<td>Mayor: 30 días; menor: 90 días</td>
<td>Corporativo</td>
</tr>
</table>


### 11. Criterios de control operativo

Los criterios siguientes se aplican a la operación diaria y a los registros que la evidencian. Son de
obligado cumplimiento y se auditan con los valores de este estándar.


#### 11.1 Personal, cuentas y formación

· Toda cuenta pertenece a una persona que figura en el registro maestro de personal; no
existen cuentas compartidas.

· Los accesos se revocan dentro del plazo máximo tras la baja o el cambio de función; ninguna
persona que ha causado baja conserva cuentas activas.

· Las cuentas privilegiadas utilizan autenticación multifactor.

· La formación inicial es anterior a la creación de la cuenta. Con la formación caducada o la
evaluación no superada, el acceso se suspende.

· Toda persona con una cuenta activa tiene formación vigente.


#### 11.2 Vulnerabilidades, cambios y excepciones

· El plazo de corrección de una vulnerabilidad se cuenta desde su detección.

· Toda corrección se implanta mediante un cambio registrado; la fecha de corrección es la de
implantación de ese cambio.

· Una vulnerabilidad solo puede seguir pendiente tras su fecha límite si la ampara una
excepción vigente concedida para el mismo sistema.

· Ninguna vulnerabilidad se cierra sin verificación.

<!-- página 5 -->

· Todo cambio se prueba en un entorno no operativo antes de implantarse.

· Las excepciones las aprueba el RSI, nunca el solicitante; requieren una medida compensatoria
y no pueden figurar como activas una vez vencidas.


#### 11.3 Incidentes y notificaciones

· Todo incidente notificable tiene una notificación registrada; el plazo se cuenta desde la
detección del incidente.

· Toda notificación va seguida de un informe de seguimiento y corresponde a un incidente
registrado.

· Cada incidente, cambio, vulnerabilidad y clave tiene un identificador único.


#### 11.4 Copias de seguridad y claves

· Una prueba de restauración es satisfactoria solo si el tiempo real de recuperación no supera
el objetivo (RTO).

· Toda prueba o copia fallida tiene una acción correctiva y se corrige en un máximo de 72
horas; la copia se repite.

· Cada sistema dispone de una copia fuera de línea o inmutable con una antigüedad máxima
de 30 días.

· La fecha límite de rotación de una clave es la de su generación más el periodo de rotación;
ninguna clave activa la supera.

· Cada clave tiene un custodio designado, distinto de quien la utiliza, que es personal en activo.

· Las claves retiradas tienen acta de destrucción.


### 12. Clasificación de la información


<table>
<caption>Tabla 9. Esquema de clasificación.</caption>
<tr>
<th>Nivel</th>
<th>Descripción</th>
<th>Cifrado en reposo</th>
<th>Cifrado en tránsito</th>
</tr>
<tr>
<td>Público</td>
<td>Información publicable</td>
<td>No requerido</td>
<td>No requerido</td>
</tr>
<tr>
<td>Interno</td>
<td>Uso interno de la organización</td>
<td>No requerido</td>
<td>Sí</td>
</tr>
<tr>
<td>Confidencial</td>
<td>Su divulgación causaría un perjuicio a la organización o a la misión</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>Restringido</td>
<td>Su divulgación o alteración afectaría a la seguridad operacional</td>
<td>Sí</td>
<td>Sí</td>
</tr>
</table>


### 13. Correspondencia con Part-IS


<table>
<caption>Tabla 10. Cláusulas de Part-IS.I.OR.</caption>
<tr>
<th>Cláusula</th>
<th>Título</th>
</tr>
<tr>
<td>IS.I.OR.200</td>
<td>Sistema de gestión de seguridad de la información (ISMS)</td>
</tr>
<tr>
<td>IS.I.OR.205</td>
<td>Evaluación de riesgos</td>
</tr>
<tr>
<td>IS.I.OR.210</td>
<td>Tratamiento de riesgos</td>
</tr>
<tr>
<td>IS.I.OR.215</td>
<td>Esquema de reporte interno</td>
</tr>
<tr>
<td>IS.I.OR.220</td>
<td>Incidentes: detección, respuesta y recuperación</td>
</tr>
<tr>
<td>IS.I.OR.225</td>
<td>Respuesta a hallazgos de la autoridad competente</td>
</tr>
<tr>
<td>IS.I.OR.230</td>
<td>Esquema de reporte externo</td>
</tr>
</table>

<!-- página 6 -->

STD-SEC-001-V2 v2.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>Cláusula</th>
<th>Título</th>
</tr>
<tr>
<td>IS.I.OR.235</td>
<td>Contratación de actividades de gestión de seguridad</td>
</tr>
<tr>
<td>IS.I.OR.240</td>
<td>Requisitos de personal</td>
</tr>
<tr>
<td>IS.I.OR.245</td>
<td>Conservación de registros</td>
</tr>
<tr>
<td>IS.I.OR.250</td>
<td>Manual de gestión de seguridad de la información</td>
</tr>
<tr>
<td>IS.I.OR.255</td>
<td>Cambios en el ISMS</td>
</tr>
<tr>
<td>IS.I.OR.260</td>
<td>Mejora continua</td>
</tr>
</table>


Fin del documento STD-SEC-001-V2 v2.0.
