---
doc_code: MAN-ISMS-001
title: Manual de Gestión de Seguridad de la Información
subtitle: NIMBUS Aerospace
version: '2.1'
tipo_documento: Manual del ISMS (ISMM)
family: 02_politicas_y_estandares
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.250
clausulas_declaradas:
- IS.I.OR.250
doc_date: '2026-02-28'
cutoff_date: null
n_pages: 5
is_scanned: false
file_name: Doc_018_MAN-ISMS-001_manual_de_gestion_de_seguridad_de_la_informacion_SINTETICO.pdf
sha256: de5448a35a274390cad1a190b2938d84e4f3fb8d3d9beb630f144f514dcdd5cf
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
- Tabla 4
figuras:
- Figura 1
- Figura 2
- Figura 3
docs_referenciados:
- ANX-SEC-SUP
- ISMS-POL-NIMBUS
- POL-SEC-002
- POL-SEC-004
- PR-SEC
- PR-SEC-012
- PR-SEC-021
- PR-SEC-025
- PR-SEC-027
- PR-SEC-028
- SRS-SEC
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
  reemplazados: 364
  cambiados: 4
  sin_palabras: 15
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- K. Vidal
- L. Zabala
- M. Arroyo
- R. Ferrer
---

<!-- página 1 -->

# Manual de Gestión de Seguridad de la Información


## NIMBUS Aerospace


<table>
<tr>
<td>Documento</td>
<td>MAN-ISMS-001</td>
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
<td>Manual del ISMS (ISMM)</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.250</td>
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
<td>2025-08-12</td>
<td>R. Ferrer</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2025-11-09</td>
<td>L. Zabala</td>
<td>Primera emisión aprobada</td>
</tr>
<tr>
<td>2.1</td>
<td>2026-02-22</td>
<td>K. Vidal</td>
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
<td>K. Vidal</td>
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


## 1. Introducción

Este manual describe el sistema de gestión de seguridad de la información (ISMS) de NIMBUS
Aerospace: su alcance, su organización, sus procesos y la forma en que la organización da
cumplimiento a cada uno de los requisitos de Part-IS.I.OR. Es el documento de referencia para el
personal, para los proveedores y para la autoridad competente.

El manual no sustituye a las políticas ni a los procedimientos, a los que remite. Los parámetros
numéricos se fijan en el estándar STD-SEC-001.


## 2. Control del manual

La edición inicial del manual fue aprobada por la dirección y se remitió una copia a la autoridad
competente. El manual se mantiene actualizado para reflejar en todo momento el ISMS implantado.

<!-- página 2 -->

Las modificaciones posteriores del manual son aprobadas por el RSI y se distribuyen internamente;
no se considera necesario remitirlas a la autoridad competente.


## 3. Alcance del ISMS

El ISMS cubre las actividades de operación de sistemas no tripulados de NIMBUS Aerospace y los
sistemas de información que las soportan, cuyo compromiso podría afectar a la seguridad
operacional.


<table>
<caption>Tabla 1. Sistemas incluidos en el alcance.</caption>
<tr>
<th>Código</th>
<th>Sistema</th>
<th>Especificación</th>
</tr>
<tr>
<td>C2L</td>
<td>Enlace de mando y control</td>
<td>SRS-SEC-C2L</td>
</tr>
<tr>
<td>MPS</td>
<td>Planificación de misión</td>
<td>SRS-SEC-MPS</td>
</tr>
<tr>
<td>MDR</td>
<td>Repositorio de datos de misión</td>
<td>SRS-SEC-MDR</td>
</tr>
<tr>
<td>OPC</td>
<td>Consolas de operador</td>
<td>SRS-SEC-OPC</td>
</tr>
<tr>
<td>RMG</td>
<td>Pasarela de mantenimiento remoto</td>
<td>SRS-SEC-RMG</td>
</tr>
<tr>
<td>TLM</td>
<td>Procesado de telemetría</td>
<td>SRS-SEC-TLM</td>
</tr>
<tr>
<td>XIG</td>
<td>Pasarela de interfaces externas</td>
<td>SRS-SEC-XIG</td>
</tr>
<tr>
<td>IAM</td>
<td>Identidad y accesos</td>
<td>SRS-SEC-IAM</td>
</tr>
<tr>
<td>SLM</td>
<td>Registro y monitorización</td>
<td>SRS-SEC-SLM</td>
</tr>
<tr>
<td>SUS</td>
<td>Actualización de software</td>
<td>SRS-SEC-SUS</td>
</tr>
</table>


<table>
<caption>Tabla 2. Interfaces con otras organizaciones.</caption>
<tr>
<th>Organización</th>
<th>Interfaz</th>
<th>Riesgo compartido</th>
<th>Acuerdo</th>
</tr>
<tr>
<td>Proveedor de mantenimiento de software</td>
<td>Pasarela RMG</td>
<td>Acceso privilegiado remoto</td>
<td>Contrato con ANX- SEC-SUP</td>
</tr>
<tr>
<td>Proveedor de comunicaciones satelitales</td>
<td>Enlace SATCOM del C2L</td>
<td>Disponibilidad e integridad del enlace</td>
<td>Contrato con ANX- SEC-SUP</td>
</tr>
<tr>
<td>Gestor de tráfico no tripulado</td>
<td>Pasarela XIG</td>
<td>Integridad de las restricciones de espacio aéreo</td>
<td>Acuerdo de interfaz</td>
</tr>
<tr>
<td>Cliente de la misión</td>
<td>Pasarela XIG</td>
<td>Confidencialidad de los datos de misión</td>
<td>Sin acuerdo formalizado</td>
</tr>
</table>


## 4. Organización y responsabilidades (IS.I.OR.200 / .240)

La dirección, en la persona del director responsable, tiene la autoridad para asegurar que las
actividades exigidas por Part-IS pueden financiarse y ejecutarse, y responde del ISMS ante la
autoridad competente. El director responsable designa al Responsable de Seguridad de la
Información (RSI), que gestiona el ISMS y le reporta directamente.

La función de verificación del cumplimiento supervisa de forma independiente la conformidad de la
organización con Part-IS y la adecuación de los procedimientos. Esta función es desempeñada por el
propio RSI, que audita anualmente las áreas a su cargo y reporta sus resultados al director
responsable.

<!-- página 3 -->

<figure>
<figcaption>Figura 1. Organización del ISMS.</figcaption>

Director
responsable

RSI

Verificación del
cumplimiento

Propietarios
de sistemas

Equipo de
respuesta

</figure>


La organización asigna personal suficiente y competente para las actividades del ISMS. La
competencia se adquiere y se mantiene mediante el plan de formación (PR-SEC-028); nadie accede
a un sistema dentro del alcance sin haber completado la formación correspondiente a su función.


## 5. Evaluación de riesgos (IS.I.OR.205)

La organización identifica los elementos que pueden estar expuestos a riesgos de seguridad de la
información -actividades, instalaciones, recursos, equipos, sistemas y datos- y las interfaces con
otras organizaciones que puedan dar lugar a una exposición mutua. Para cada elemento se evalúan
las amenazas, la probabilidad y el impacto sobre la seguridad operacional, conforme a PR-SEC-025.

La evaluación se revisa al menos cada 12 meses y siempre que cambien los elementos evaluados,
las interfaces o el conocimiento sobre las amenazas.


## 6. Tratamiento de riesgos (IS.I.OR.210)

Para los riesgos no aceptables se definen medidas de tratamiento que reducen la probabilidad o el
impacto. Cada medida tiene un responsable y un plazo, y su eficacia se verifica tras la
implantación.

El riesgo residual es aceptado por el propietario de cada sistema, que informa posteriormente a la
dirección.


## 7. Esquema de reporte interno (IS.I.OR.215)

Cualquier persona puede comunicar un evento de seguridad a través del canal de reporte interno,
que protege su identidad. Los eventos notificados por proveedores y por otras organizaciones se
incorporan al mismo esquema.

Los eventos se trasladan al RSI únicamente cuando el responsable del área afectada considera que
son relevantes; el resto se archiva en el área sin más trámite.

<!-- página 4 -->

## 8. Detección, respuesta y recuperación (IS.I.OR.220)

La detección se apoya en el sistema central de monitorización (SLM), que correlaciona los registros
de todos los subsistemas. Cuando un evento se clasifica como incidente se activa el procedimiento
PR-SEC-012: contención, erradicación y recuperación de la operación segura, con verificación de la
recuperación antes del cierre.

Los plazos máximos de inicio de la respuesta son 4 horas para severidad alta, 24 horas para
severidad media y 72 horas para severidad baja.


<figure>
<figcaption>Figura 2. Proceso de gestión de incidentes.</figcaption>

Detección

Clasificación

Contención

Erradicación

Recuperación

Cierre y
lecciones

</figure>


## 9. Respuesta a hallazgos de la autoridad (IS.I.OR.225)

Los hallazgos notificados por la autoridad competente se registran y se asignan al RSI. Se atienden
en función de la carga de trabajo del área afectada, sin que sea necesario elaborar un plan
específico cuando la corrección es evidente.


## 10. Esquema de reporte externo (IS.I.OR.230)

Los incidentes y las vulnerabilidades que pueden representar un riesgo significativo para la
seguridad aérea se notifican a la autoridad competente y, cuando procede, al titular de la
aprobación de diseño del sistema afectado.

La notificación se remite en un plazo máximo de 30 días desde el cierre del incidente, acompañada
del informe de causa raíz.


### 11. Actividades contratadas (IS.I.OR.235)

Cuando la organización contrata a terceros actividades de gestión de la seguridad de la
información, sigue siendo responsable de su conformidad con Part-IS y las supervisa conforme a
POL-SEC-004 y PR-SEC-027. Los contratos incluyen el anexo ANX-SEC-SUP y reconocen el acceso de
la autoridad competente a la organización contratada.


### 12. Conservación de registros (IS.I.OR.245)

Los registros del ISMS se conservan durante al menos 5 años, protegidos frente a daño, alteración y
sustracción, de forma que se garanticen su integridad, su autenticidad y el acceso autorizado. Los
periodos por tipo de registro se recogen en la tabla siguiente.


<table>
<caption>Tabla 3. Periodos de conservación de registros.</caption>
<tr>
<th>Tipo de registro</th>
<th>Periodo</th>
<th>Responsable</th>
</tr>
<tr>
<td>Aprobaciones y evaluaciones de riesgos</td>
<td>5 años</td>
<td>RSI</td>
</tr>
<tr>
<td>Contratos de actividades contratadas</td>
<td>5 años desde su finalización</td>
<td>Compras</td>
</tr>
<tr>
<td>Registros de incidentes y vulnerabilidades</td>
<td>12 meses</td>
<td>RSI</td>
</tr>
<tr>
<td>Registros de cambios del ISMS</td>
<td>5 años</td>
<td>Propietarios de sistemas</td>
</tr>
<tr>
<td>Informes de auditoría y de revisión por la dirección</td>
<td>5 años</td>
<td>Verificación del cumplimiento</td>
</tr>
</table>

<!-- página 5 -->

<table>
<tr>
<th>Tipo de registro</th>
<th>Periodo</th>
<th>Responsable</th>
</tr>
<tr>
<td>Cualificación y formación del personal</td>
<td>Se destruyen al causar baja</td>
<td>Recursos Humanos</td>
</tr>
<tr>
<td>Registros técnicos de auditoría</td>
<td>24 meses</td>
<td>Operación del SLM</td>
</tr>
</table>


#### 13. Cambios en el ISMS (IS.I.OR.255)

Los cambios en el ISMS se gestionan conforme a PR-SEC-021. Todo cambio se evalúa respecto a su
impacto en la seguridad antes de implantarse. Los cambios cubiertos por el procedimiento
aprobado por la autoridad competente se le notifican; los no cubiertos requieren su aprobación
previa.


## 14. Mejora continua (IS.I.OR.260)

La organización evalúa la eficacia y la madurez del ISMS mediante indicadores, auditorías internas y
la revisión por la dirección, y adopta acciones de mejora cuando detecta deficiencias. El ciclo de
mejora -planificar, hacer, verificar y actuar- se muestra en la figura siguiente.


<figure>
<figcaption>Figura 3. Ciclo de mejora del ISMS.</figcaption>

Planificar

Hacer

Verificar

siguiente ciclo

</figure>


## 15. Jerarquía documental


<table>
<caption>Tabla 4. Jerarquía documental del ISMS.</caption>
<tr>
<th>Nivel</th>
<th>Documento</th>
<th>Aprueba</th>
<th>Revisión</th>
</tr>
<tr>
<td>1</td>
<td>ISMS-POL-NIMBUS - Política del ISMS</td>
<td>Dirección</td>
<td>12 meses</td>
</tr>
<tr>
<td>1</td>
<td>MAN-ISMS-001 - Manual del ISMS</td>
<td>Dirección</td>
<td>12 meses</td>
</tr>
<tr>
<td>2</td>
<td>STD-SEC-001 - Estándar de parámetros</td>
<td>Dirección</td>
<td>12 meses</td>
</tr>
<tr>
<td>2</td>
<td>POL-SEC-002 a 006 - Políticas temáticas</td>
<td>RSI</td>
<td>60 meses</td>
</tr>
<tr>
<td>3</td>
<td>PR-SEC-0xx - Procedimientos</td>
<td>RSI</td>
<td>12 meses</td>
</tr>
<tr>
<td>4</td>
<td>SRS-SEC-xxx - Especificaciones</td>
<td>RSI</td>
<td>12 meses</td>
</tr>
</table>


Fin del documento MAN-ISMS-001 v2.1.


---

## Figuras (descripción estructurada)

### Figura 1 (§4)

*Figura 1. Organización del ISMS.*  · página 3

![Figura 1](../figuras/MAN-ISMS-001/Figura_1.png)

Etiquetas OCR: Director responsable · RSI · Verificación del cumplimiento · Propietarios de sistemas · Equipo de respuesta

### Figura 2 (§8)

*Figura 2. Proceso de gestión de incidentes.*  · página 4

![Figura 2](../figuras/MAN-ISMS-001/Figura_2.png)

Etiquetas OCR: Detección · Clasificación · Contención · Erradicación · Recuperación · Cierre y lecciones

### Figura 3 (§14)

*Figura 3. Ciclo de mejora del ISMS.*  · página 5

![Figura 3](../figuras/MAN-ISMS-001/Figura_3.png)

Etiquetas OCR: Planificar · Hacer · Verificar · siguiente ciclo
