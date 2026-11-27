---
doc_code: EVR-MDR
title: Informe de Evaluación de Riesgos de Seguridad Repositorio de datos de misión
  (MDR)
subtitle: ''
version: '1.0'
tipo_documento: Informe de evaluación de riesgos
family: 08_evaluaciones_de_riesgos
rango_jerarquia: 5
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: MDR
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.205 / .210
clausulas_declaradas:
- IS.I.OR.205
- IS.I.OR.210
doc_date: '2026-06-03'
cutoff_date: null
n_pages: 5
is_scanned: false
file_name: Doc_065_EVR-MDR_informe_de_evaluacion_de_riesgos_de_seguridad_SINTETICO.pdf
sha256: b7d7b0d5dc6a42171f9f052f2dcbbc0389f0337b01f2f3c803f92a1309229d63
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
- PR-SEC-025
texto_capa_pdf:
  reemplazados: 1199
  cambiados: 4
  columnas_separadas: 4
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- B. Lozano
- D. Ochoa
- E. Pascual
- F. Quiroga
- G. Rivas
- H. Salcedo
- I. Tejada
- J. Uriarte
- L. Zabala
- M. Arroyo
- N. Beltrán
- O. Cifuentes
- P. Domingo
- Q. Echeverría
- R. Ferrer
- S. Gallardo
- T. Herrero
- U. Iglesias
- V. Jurado
- W. Lara
- X. Montiel
- Y. Navarro
- Z. Olmedo
---

<!-- página 1 -->

# Informe de Evaluación de Riesgos de Seguridad Repositorio de datos de misión (MDR)


<table>
<tr>
<td>Documento</td>
<td>EVR-MDR</td>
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
<td>Informe de evaluación de riesgos</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.205 / .210</td>
</tr>
</table>


Documento de ejemplo generado para el reto. La organización, los sistemas, las personas y los datos son ficticios. No contiene información real ni clasificada.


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
<td>2026-02-12</td>
<td>I. Tejada</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-05-28</td>
<td>F. Quiroga</td>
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
<td>F. Quiroga</td>
<td>2026-05-28</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-05-31</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-06-03</td>
</tr>
</table>


## 1. Objeto y alcance

Este informe recoge la evaluación de riesgos de seguridad de la información de: Repositorio de datos de misión (MDR). Se ha realizado conforme a PR-SEC-025.

<!-- página 2 -->

Fecha de esta evaluación: 2026-05-28. Fecha de la evaluación anterior: 2025-06-13.


## 2. Metodología

El nivel de riesgo es el producto de la probabilidad (P, de 1 a 5) por el impacto en la seguridad operacional (I, de 1 a 5). Un valor igual o superior a 15 es Alto, entre 8
y 14 es Medio y por debajo de 8 es Bajo. Los riesgos altos no se aceptan sin tratamiento. El riesgo residual se calcula con la probabilidad y el impacto previstos tras el
tratamiento y nunca supera al inherente. El riesgo residual lo acepta la dirección.


<table>
<caption>Tabla 1. Escalas de valoración.</caption>
<tr>
<th>Valor</th>
<th>Probabilidad</th>
<th>Impacto en la seguridad operacional</th>
</tr>
<tr>
<td>1</td>
<td>Muy improbable</td>
<td>Sin efecto</td>
</tr>
<tr>
<td>2</td>
<td>Improbable</td>
<td>Molestia operativa</td>
</tr>
<tr>
<td>3</td>
<td>Posible</td>
<td>Reducción de márgenes</td>
</tr>
<tr>
<td>4</td>
<td>Probable</td>
<td>Reducción significativa de márgenes</td>
</tr>
<tr>
<td>5</td>
<td>Muy probable</td>
<td>Pérdida de control o de separación</td>
</tr>
</table>


## 3. Interfaces con otras organizaciones

En esta evaluación no se han considerado las interfaces con otras organizaciones, por entenderse que sus riesgos corresponden a cada una de ellas.


## 4. Inventario de activos


<table>
<caption>Tabla 2. Activos evaluados.</caption>
<tr>
<th colspan="2">ID Activo</th>
<th>Propietario Criticidad</th>
</tr>
<tr>
<td>A-01</td>
<td>Base de datos</td>
<td>L. Zabala Media</td>
</tr>
<tr>
<td>A-02</td>
<td>Copias de seguridad</td>
<td>U. Iglesias Alta</td>
</tr>
<tr>
<td>A-03</td>
<td>Servidor principal</td>
<td>X. Montiel Alta</td>
</tr>
<tr>
<td>A-04</td>
<td>Estaciones de trabajo</td>
<td>G. Rivas Media</td>
</tr>
<tr>
<td>A-05</td>
<td>Enlace de comunicaciones</td>
<td>G. Rivas Alta</td>
</tr>
<tr>
<td>A-06</td>
<td>Documentación de diseño</td>
<td>D. Ochoa Media</td>
</tr>
<tr>
<td>A-07</td>
<td>Software de aplicación</td>
<td>S. Gallardo Alta</td>
</tr>
</table>

<!-- página 3 -->

<table>
<tr>
<th>ID</th>
<th>Activo</th>
<th>Propietario Criticidad</th>
</tr>
<tr>
<td>A-08</td>
<td>Registros de auditoría</td>
<td>F. Quiroga Alta</td>
</tr>
<tr>
<td>A-09</td>
<td>Cuentas privilegiadas</td>
<td>T. Herrero Alta</td>
</tr>
<tr>
<td>A-10</td>
<td>Módulo criptográfico</td>
<td>Q. Echeverría Media</td>
</tr>
</table>


## 5. Registro de riesgos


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
<td>Estaciones de trabajo</td>
<td>Código malicioso</td>
<td>5</td>
<td>4</td>
<td>Alto</td>
<td>Segmentación de red</td>
<td>F. Quiroga</td>
<td>2026-07-27</td>
<td>Planificado</td>
<td>3</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-02</td>
<td>Sistema de climatización de sala</td>
<td>Pérdida de datos</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
<td>Copias y prueba de restauración</td>
<td>G. Rivas</td>
<td>2026-07-18</td>
<td>Planificado</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-03</td>
<td>Estaciones de trabajo</td>
<td>Código malicioso</td>
<td>4</td>
<td>3</td>
<td>Medio</td>
<td>Segmentación de red</td>
<td>Z. Olmedo</td>
<td>2026-08-01</td>
<td>Planificado</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-04</td>
<td>Software de aplicación</td>
<td>Fallo de un proveedor</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cláusulas contractuales y auditoría</td>
<td>L. Zabala</td>
<td>2026-06-21</td>
<td>Planificado</td>
<td>1</td>
<td>5</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-05</td>
<td>Copias de seguridad</td>
<td>Código malicioso</td>
<td>3</td>
<td>5</td>
<td>Alto</td>
<td>Segmentación de red</td>
<td>W. Lara</td>
<td>2026-08-06</td>
<td>Planificado</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-06</td>
<td>Servidor principal</td>
<td>Código malicioso</td>
<td>3</td>
<td>4</td>
<td>Medio</td>
<td>Segmentación de red</td>
<td>V. Jurado</td>
<td>2026-09-30</td>
<td>Planificado</td>
<td>2</td>
<td>4</td>
<td>Medio</td>
</tr>
<tr>
<td>R-07</td>
<td>Documentación de diseño</td>
<td>Pérdida de datos</td>
<td>4</td>
<td>5</td>
<td>Medio</td>
<td>Copias y prueba de restauración</td>
<td>L. Zabala</td>
<td>2026-10-13</td>
<td>Planificado</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-08</td>
<td>Estaciones de trabajo</td>
<td>Error humano</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Formación</td>
<td>J. Uriarte</td>
<td>2026-10-25</td>
<td>En curso</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-09</td>
<td>Base de datos</td>
<td>Error humano</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
<td>Formación</td>
<td>M. Arroyo</td>
<td>2026-09-20</td>
<td>Planificado</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-10</td>
<td>Copias de seguridad</td>
<td>Fallo de un proveedor</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
<td>Cláusulas contractuales y auditoría</td>
<td>B. Lozano</td>
<td>2025-09-21</td>
<td>Planificado</td>
<td>1</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-11</td>
<td>Servidor principal</td>
<td>Denegación de servicio</td>
<td>4</td>
<td>4</td>
<td>Alto</td>
<td>Redundancia</td>
<td>N. Beltrán</td>
<td>2026-07-03</td>
<td>Planificado</td>
<td>2</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-12</td>
<td>Registros de auditoría</td>
<td>Pérdida de datos</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Copias y prueba de restauración</td>
<td>L. Zabala</td>
<td>2026-08-09</td>
<td>Planificado</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-13</td>
<td>Copias de seguridad</td>
<td>Error humano</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
<td>Formación</td>
<td>I. Tejada</td>
<td>2026-09-07</td>
<td>En curso</td>
<td>1</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-14</td>
<td>Enlace de comunicaciones</td>
<td>Suplantación</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
<td>Autenticación mutua</td>
<td>F. Quiroga</td>
<td>2026-08-29</td>
<td>Planificado</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-15</td>
<td>Módulo criptográfico</td>
<td>Interceptación</td>
<td>4</td>
<td>4</td>
<td>Alto</td>
<td>Cifrado</td>
<td>S. Gallardo</td>
<td>2026-06-19</td>
<td>En curso</td>
<td>2</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-16</td>
<td>Documentación de diseño</td>
<td>Pérdida de datos</td>
<td>5</td>
<td>5</td>
<td>Alto</td>
<td>Copias y prueba de restauración</td>
<td>H. Salcedo</td>
<td>2026-08-20</td>
<td>Planificado</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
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
<td>R-17</td>
<td>Software de aplicación</td>
<td>Código malicioso</td>
<td>3</td>
<td>2</td>
<td>Bajo</td>
<td>Segmentación de red</td>
<td>O. Cifuentes</td>
<td>2026-09-03</td>
<td>Planificado</td>
<td>1</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-18</td>
<td>Enlace de comunicaciones</td>
<td>Fallo de un proveedor</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Cláusulas contractuales y auditoría</td>
<td>B. Lozano</td>
<td>2026-10-03</td>
<td>Planificado</td>
<td>1</td>
<td>5</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-19</td>
<td>Enlace de comunicaciones</td>
<td>Interceptación</td>
<td>5</td>
<td>5</td>
<td>Alto</td>
<td>Cifrado</td>
<td>L. Zabala</td>
<td>2026-10-12</td>
<td>Planificado</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
</tr>
<tr>
<td>R-20</td>
<td>Servidor principal</td>
<td>Denegación de servicio</td>
<td>2</td>
<td>5</td>
<td>Medio</td>
<td>Redundancia</td>
<td>U. Iglesias</td>
<td>2026-06-25</td>
<td>En curso</td>
<td>1</td>
<td>5</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-21</td>
<td>Enlace de comunicaciones</td>
<td>Interceptación</td>
<td>4</td>
<td>4</td>
<td>Alto</td>
<td>Cifrado</td>
<td>D. Ochoa</td>
<td>2026-09-16</td>
<td>Planificado</td>
<td>2</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-22</td>
<td>Estaciones de trabajo</td>
<td>Error humano</td>
<td>4</td>
<td>5</td>
<td>Alto</td>
<td>Formación</td>
<td>R. Ferrer</td>
<td>2026-09-10</td>
<td>En curso</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-23</td>
<td>Documentación de diseño</td>
<td>Acceso no autorizado</td>
<td>3</td>
<td>2</td>
<td>Bajo</td>
<td>MFA y revisión de accesos</td>
<td>L. Zabala</td>
<td>2026-07-23</td>
<td>Planificado</td>
<td>2</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-24</td>
<td>Base de datos</td>
<td>Explotación de vulnerabilidad</td>
<td>2</td>
<td>3</td>
<td>Bajo</td>
<td>Parcheo en plazo</td>
<td>D. Ochoa</td>
<td>2026-07-14</td>
<td>Planificado</td>
<td>1</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-25</td>
<td>Estaciones de trabajo</td>
<td>Error humano</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
<td>Formación</td>
<td>Y. Navarro</td>
<td>2026-10-07</td>
<td>En curso</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-26</td>
<td>Enlace de comunicaciones</td>
<td>Interceptación</td>
<td>3</td>
<td>5</td>
<td>Alto</td>
<td>Cifrado</td>
<td>I. Tejada</td>
<td>2026-08-11</td>
<td>En curso</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-27</td>
<td>Copias de seguridad</td>
<td>Fallo de un proveedor</td>
<td>1</td>
<td>2</td>
<td>Bajo</td>
<td>Cláusulas contractuales y auditoría</td>
<td>W. Lara</td>
<td>2026-08-21</td>
<td>Planificado</td>
<td>1</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-28</td>
<td>Registros de auditoría</td>
<td>Acceso no autorizado</td>
<td>4</td>
<td>2</td>
<td>Medio</td>
<td>MFA y revisión de accesos</td>
<td>X. Montiel</td>
<td>2026-10-13</td>
<td>Planificado</td>
<td>3</td>
<td>2</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-29</td>
<td>Copias de seguridad</td>
<td>Código malicioso</td>
<td>1</td>
<td>2</td>
<td>Bajo</td>
<td>Segmentación de red</td>
<td>J. Uriarte</td>
<td>2026-07-19</td>
<td>Planificado</td>
<td>4</td>
<td>5</td>
<td>Alto</td>
</tr>
<tr>
<td>R-30</td>
<td>Estaciones de trabajo</td>
<td>Código malicioso</td>
<td>3</td>
<td>5</td>
<td>Alto</td>
<td>Segmentación de red</td>
<td>S. Gallardo</td>
<td>2026-10-21</td>
<td>En curso</td>
<td>1</td>
<td>3</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-31</td>
<td>Servidor principal</td>
<td>Código malicioso</td>
<td>5</td>
<td>5</td>
<td>Alto</td>
<td>Segmentación de red</td>
<td>P. Domingo</td>
<td>2026-10-07</td>
<td>Planificado</td>
<td>3</td>
<td>3</td>
<td>Medio</td>
</tr>
<tr>
<td>R-32</td>
<td>Servidor principal</td>
<td>Denegación de servicio</td>
<td>3</td>
<td>2</td>
<td>Bajo</td>
<td>Redundancia</td>
<td>Q. Echeverría</td>
<td>2026-08-30</td>
<td>Planificado</td>
<td>1</td>
<td>1</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-33</td>
<td>Enlace de comunicaciones</td>
<td>Suplantación</td>
<td>2</td>
<td>5</td>
<td>Bajo</td>
<td>Autenticación mutua</td>
<td>F. Quiroga</td>
<td>2026-07-30</td>
<td>Planificado</td>
<td>1</td>
<td>4</td>
<td>Bajo</td>
</tr>
<tr>
<td>R-34</td>
<td>Estaciones de trabajo</td>
<td>Código malicioso</td>
<td>4</td>
<td>4</td>
<td>Alto</td>
<td>Segmentación de red</td>
<td>Z. Olmedo</td>
<td>2026-10-06</td>
<td>En curso</td>
<td>2</td>
<td>2</td>
<td>Bajo</td>
</tr>
</table>


## 6. Distribución de los riesgos

Tabla 4. Riesgos por nivel.

<!-- página 5 -->

<table>
<tr>
<td colspan="2">Nivel Número de riesgos</td>
</tr>
<tr>
<td>Alto</td>
<td>9</td>
</tr>
<tr>
<td>Medio</td>
<td>11</td>
</tr>
<tr>
<td>Bajo</td>
<td>14</td>
</tr>
<tr>
<td>Total</td>
<td>34</td>
</tr>
</table>


## 7. Aceptación del riesgo residual


<table>
<caption>Tabla 5. Aceptación del riesgo residual.</caption>
<tr>
<th>Ámbito</th>
<th>Aceptado por</th>
<th>Fecha</th>
</tr>
<tr>
<td>Riesgos residuales de nivel Medio y Bajo</td>
<td>Propietario del sistema</td>
<td>2026-06-07</td>
</tr>
<tr>
<td>Riesgos residuales de nivel Alto</td>
<td>No se aceptan: requieren tratamiento adicional</td>
<td>—</td>
</tr>
</table>


Fin del documento EVR-MDR v1.0.
