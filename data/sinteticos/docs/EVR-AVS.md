---
doc_code: EVR-AVS
title: ''
subtitle: ''
version: '1.0'
tipo_documento: Evaluación de riesgos de seguridad de la información
family: 08_evaluaciones_de_riesgos
rango_jerarquia: 5
es_referencia: false
vigente: null
estado_lista_doc: null
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-04-20'
cutoff_date: null
n_pages: 5
is_scanned: false
file_name: EVR-AVS_prueba_SINTETICO.pdf
sha256: c9d918dfbeb0e91a38d51d3fee9483d679ae59319817b521ba1de100aa755205
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
- Tabla 4
- Tabla 5
figuras: []
docs_referenciados:
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 802
  cambiados: 1
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- M. Sorní
- N. Iturbe
- R. Calvo
- S. Barrios
- T. Galindo
---

<!-- página 1 -->

<table>
<tr>
<td>Documento</td>
<td>EVR-AVS</td>
</tr>
<tr>
<td>Versión</td>
<td>1.0</td>
</tr>
<tr>
<td>Clasificación</td>
<td>UNCLASSIFIED - DOCUMENTO SINTÉTICO DE PRUEBA</td>
</tr>
<tr>
<td>Organización</td>
<td>NIMBUS Aerospace (ficticia) - operador de sistemas aéreos no tripulados de defensa</td>
</tr>
<tr>
<td>Tipo de documento</td>
<td>Evaluación de riesgos de seguridad de la información</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)</td>
</tr>
</table>


# Evaluación de Riesgos de Seguridad Subsistema AVS - Aviónica de Misión

Documento de prueba generado para validar el pipeline. La organización, los sistemas, las personas y los datos
son ficticios. No contiene información real ni clasificada.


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
<td>2026-03-30</td>
<td>T. Galindo</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-04-20</td>
<td>T. Galindo</td>
<td>Edición aprobada</td>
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
<td>T. Galindo</td>
<td>2026-04-14</td>
</tr>
<tr>
<td>Revisado</td>
<td>R. Calvo</td>
<td>2026-04-17</td>
</tr>
<tr>
<td>Aprobado</td>
<td>N. Iturbe</td>
<td>2026-04-20</td>
</tr>
</table>


## 1. Objeto

Este documento recoge la evaluación de riesgos de seguridad de la información del subsistema AVS, realizada
el 2026-04-20. Sustituye a la evaluación anterior, de fecha 2024-09-12.


## 2. Metodología

Cada riesgo se valora por su probabilidad (P) y su impacto (I) en una escala de 1 a 5. El nivel es Alto si PxI ≥ 15,
Medio si PxI ≥ 8 y Bajo en otro caso, conforme a STD-SEC-001. El riesgo residual lo acepta la dirección.


<table>
<caption>Tabla 1. Escalas de valoración.</caption>
<tr>
<th>Valor</th>
<th>Probabilidad</th>
<th>Impacto en la misión</th>
</tr>
<tr>
<td>1</td>
<td>Muy improbable</td>
<td>Sin efecto</td>
</tr>
<tr>
<td>2</td>
<td>Improbable</td>
<td>Degradación leve</td>
</tr>
<tr>
<td>3</td>
<td>Posible</td>
<td>Degradación de la misión</td>
</tr>
<tr>
<td>4</td>
<td>Probable</td>
<td>Pérdida parcial de la misión</td>
</tr>
<tr>
<td>5</td>
<td>Muy probable</td>
<td>Pérdida de la plataforma</td>
</tr>
</table>


## 3. Alcance

Se han considerado los activos del subsistema AVS y sus interfaces con el segmento terrestre y con el centro de
mantenimiento contratado, incluidos los riesgos que este último puede introducir.


## 4. Activos

Tabla 2. Activos evaluados.

<!-- página 2 -->

<table>
<tr>
<th>ID</th>
<th>Activo</th>
<th>Propietario</th>
<th>Criticidad</th>
</tr>
<tr>
<td>A-01</td>
<td>Computador de misión</td>
<td>R. Calvo</td>
<td>Alta</td>
</tr>
<tr>
<td>A-02</td>
<td>Terminal del enlace táctico</td>
<td>S. Barrios</td>
<td>Alta</td>
</tr>
<tr>
<td>A-03</td>
<td>Planes de misión</td>
<td>N. Iturbe</td>
<td>Alta</td>
</tr>
<tr>
<td>A-04</td>
<td>Claves del enlace</td>
<td>R. Calvo</td>
<td>Alta</td>
</tr>
<tr>
<td>A-05</td>
<td>Interfaz con el centro de mantenimiento</td>
<td>S. Barrios</td>
<td>Media</td>
</tr>
<tr>
<td>A-06</td>
<td>Registros de vuelo y seguridad</td>
<td>N. Iturbe</td>
<td>Media</td>
</tr>
</table>

<!-- página 3 -->

# 5. Registro de riesgos


<table>
<caption>Tabla 3. Registro de riesgos.</caption>
<tr>
<th>ID</th>
<th>Activo</th>
<th>Amenaza</th>
<th>P</th>
<th>I</th>
<th>Nivel</th>
<th>Tratamiento</th>
<th>Responsable</th>
<th>Plazo</th>
<th>Estado</th>
<th>P res.</th>
<th>I res.</th>
<th>Residual</th>
</tr>
<tr>
<td>R-01</td>
<td>Computador de misión</td>
<td>Interceptación del enlace</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Control adicional y revisión semestral</td>
<td>R. Calvo</td>
<td>2026-05-15</td>
<td>Planificado</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-02</td>
<td>Terminal del enlace táctico</td>
<td>Inyección de comandos falsos</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Control adicional y revisión semestral</td>
<td>S. Barrios</td>
<td>2026-05-30</td>
<td>En curso</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-03</td>
<td>Planes de misión</td>
<td>Manipulación del plan de misión</td>
<td>4</td>
<td>5</td>
<td>Alto</td>
<td>Plan de tratamiento aprobado (cifrado, MFA y segmentación)</td>
<td>N. Iturbe</td>
<td>2026-06-14</td>
<td>Planificado</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
</tr>
<tr>
<td>R-04</td>
<td>Claves del enlace</td>
<td>Robo de claves</td>
<td>4</td>
<td>4</td>
<td>Medio</td>
<td>Plan de tratamiento aprobado (cifrado, MFA y segmentación)</td>
<td>T. Galindo</td>
<td>2026-06-29</td>
<td>En curso</td>
<td>3</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-05</td>
<td>Interfaz con el centro de mantenimiento</td>
<td>Acceso remoto no autorizado</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Control adicional y revisión semestral</td>
<td>M. Sorní</td>
<td>2026-07-14</td>
<td>Planificado</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-06</td>
<td>Registros de vuelo y seguridad</td>
<td>Malware en la consola</td>
<td>3</td>
<td>5</td>
<td>Alto</td>
<td>Plan de tratamiento aprobado (cifrado, MFA y segmentación)</td>
<td>R. Calvo</td>
<td>2026-07-29</td>
<td>En curso</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-07</td>
<td>Computador de misión</td>
<td>Borrado de registros</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
<td>Aceptado tras revisión</td>
<td>S. Barrios</td>
<td>2026-08-13</td>
<td>Planificado</td>
<td>1</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-08</td>
<td>Terminal del enlace táctico</td>
<td>Denegación del enlace</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Control adicional y revisión semestral</td>
<td>N. Iturbe</td>
<td>2026-08-28</td>
<td>En curso</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-09</td>
<td>Planes de misión</td>
<td>Suplantación del centro de mantenimiento</td>
<td>2</td>
<td>3</td>
<td>Medio</td>
<td>Aceptado tras revisión</td>
<td>T. Galindo</td>
<td>2026-09-12</td>
<td>Planificado</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-10</td>
<td>Claves del enlace</td>
<td>Error de configuración</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Control adicional y revisión semestral</td>
<td>M. Sorní</td>
<td>2026-09-27</td>
<td>En curso</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
</tr>
</table>

<!-- página 4 -->

<table>
<tr>
<th>ID</th>
<th>Activo</th>
<th>Amenaza</th>
<th>P</th>
<th>I</th>
<th>Nivel</th>
<th>Tratamiento</th>
<th>Responsable</th>
<th>Plazo</th>
<th>Estado</th>
<th>P res.</th>
<th>I res.</th>
<th>Residual</th>
</tr>
<tr>
<td>R-11</td>
<td>Interfaz con el centro de mantenimiento</td>
<td>Fuga de datos de sensores</td>
<td>1</td>
<td>5</td>
<td>Bajo</td>
<td>Aceptado tras revisión</td>
<td>R. Calvo</td>
<td>2026-10-12</td>
<td>Planificado</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-12</td>
<td>Registros de vuelo y seguridad</td>
<td>Firmware no autorizado</td>
<td>5</td>
<td>4</td>
<td>Alto</td>
<td>Aceptado sin medidas adicionales</td>
<td>S. Barrios</td>
<td>2026-10-27</td>
<td>En curso</td>
<td>5</td>
<td>4</td>
<td>Alto</td>
</tr>
<tr>
<td>R-13</td>
<td>Computador de misión</td>
<td>Pérdida del equipo embarcado</td>
<td>4</td>
<td>4</td>
<td>Alto</td>
<td>Plan de tratamiento aprobado (cifrado, MFA y segmentación)</td>
<td>N. Iturbe</td>
<td>2026-11-11</td>
<td>Planificado</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-14</td>
<td>Terminal del enlace táctico</td>
<td>Abuso de cuenta privilegiada</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
<td>Aceptado tras revisión</td>
<td>T. Galindo</td>
<td>2026-11-26</td>
<td>En curso</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-15</td>
<td>Planes de misión</td>
<td>Fallo de la copia de seguridad</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Control adicional y revisión semestral</td>
<td>M. Sorní</td>
<td>2026-12-11</td>
<td>Planificado</td>
<td>4</td>
<td>4</td>
<td>Alto</td>
</tr>
<tr>
<td>R-16</td>
<td>Claves del enlace</td>
<td>Suplantación de operador</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Control adicional y revisión semestral</td>
<td>R. Calvo</td>
<td>2026-12-26</td>
<td>En curso</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-17</td>
<td>Interfaz con el centro de mantenimiento</td>
<td>Alteración de registros</td>
<td>3</td>
<td>5</td>
<td>Alto</td>
<td>Plan de tratamiento aprobado (cifrado, MFA y segmentación)</td>
<td>S. Barrios</td>
<td>2027-01-10</td>
<td>Planificado</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-18</td>
<td>Banco de pruebas de integración</td>
<td>Acceso físico a la consola</td>
<td>2</td>
<td>2</td>
<td>Bajo</td>
<td>Aceptado tras revisión</td>
<td>N. Iturbe</td>
<td>2027-01-25</td>
<td>En curso</td>
<td>1</td>
<td>1</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-19</td>
<td>Computador de misión</td>
<td>Interferencia en la sincronización horaria</td>
<td>1</td>
<td>2</td>
<td>Bajo</td>
<td>Aceptado tras revisión</td>
<td>T. Galindo</td>
<td>2027-02-09</td>
<td>Planificado</td>
<td>1</td>
<td>1</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-20</td>
<td>Terminal del enlace táctico</td>
<td>Uso de componentes no evaluados</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
<td>Aceptado tras revisión</td>
<td>M. Sorní</td>
<td>2027-02-24</td>
<td>En curso</td>
<td>1</td>
<td>2</td>
<td>Bajo</td>
</tr>
</table>

<!-- página 5 -->

# 6. Resumen


<table>
<caption>Tabla 4. Riesgos por nivel.</caption>
<tr>
<th>Nivel</th>
<th>Número de riesgos</th>
</tr>
<tr>
<td>Alto</td>
<td>3</td>
</tr>
<tr>
<td>Medio</td>
<td>9</td>
</tr>
<tr>
<td>Bajo</td>
<td>8</td>
</tr>
<tr>
<td>Total</td>
<td>20</td>
</tr>
</table>


# 7. Aceptación del riesgo residual


<table>
<caption>Tabla 5. Aceptación del riesgo residual.</caption>
<tr>
<th>Ámbito</th>
<th>Aceptado por</th>
<th>Fecha</th>
</tr>
<tr>
<td>Riesgos residuales de nivel Medio y Bajo</td>
<td>Dirección</td>
<td>2026-04-28</td>
</tr>
<tr>
<td>Riesgos residuales de nivel Alto</td>
<td>No se aceptan: requieren tratamiento adicional</td>
<td>—</td>
</tr>
</table>
