---
doc_code: IVS-SEC-RMG
title: Informe de Verificación de Seguridad
subtitle: ''
version: '1.0'
tipo_documento: Informe de verificación
family: 06_verificacion
rango_jerarquia: 5
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: RMG
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.210
clausulas_declaradas:
- IS.I.OR.210
doc_date: '2026-05-21'
cutoff_date: null
n_pages: 6
is_scanned: false
file_name: Doc_058_IVS-SEC-RMG_informe_de_verificacion_de_seguridad_SINTETICO.pdf
sha256: d3ca7a630e1d64494c8b734f2430b45d74b48268d9681fcf0c050cd85317fe41
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
- Tabla 4
figuras: []
docs_referenciados:
- SRS-SEC-RMG
texto_capa_pdf:
  reemplazados: 1345
  cambiados: 2
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- A. Ibarra
- D. Ochoa
- E. Pascual
- F. Quiroga
- M. Arroyo
- U. Iglesias
- V. Jurado
---

<!-- página 1 -->

# Informe de Verificación de Seguridad

Subsistema RMG - Pasarela de Mantenimiento Remoto


<table>
<tr>
<td>Documento</td>
<td>IVS-SEC-RMG</td>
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
<td>Informe de verificación</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.210</td>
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
<td>2026-01-29</td>
<td>A. Ibarra</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-05-15</td>
<td>V. Jurado</td>
<td>Primera emisión aprobada</td>
</tr>
</table>


## Aprobaciones


<table>
<tr>
<td>Rol</td>
<td>Nombre</td>
<td>Fecha</td>
</tr>
<tr>
<td>Elaborado</td>
<td>V. Jurado</td>
<td>2026-05-15</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-05-18</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-05-21</td>
</tr>
</table>


## 1. Objeto

Este informe recoge los resultados de la verificación de los requisitos de seguridad del subsistema RMG definidos en SRS-SEC-RMG. Cada requisito se ha verificado
con el método que le asigna la especificación.

<!-- página 2 -->

El plan de verificación se aprobó el 2026-03-06 y la campaña finalizó el 2026-05-05. Todas las actividades de verificación se realizaron entre ambas fechas.


## 2. Entorno y equipo de verificación


<table>
<caption>Tabla 1. Equipo de verificación.</caption>
<tr>
<th>Función</th>
<th>Persona</th>
</tr>
<tr>
<td>Responsable de verificación</td>
<td>F. Quiroga</td>
</tr>
<tr>
<td>Ingeniero de pruebas</td>
<td>U. Iglesias</td>
</tr>
<tr>
<td>Representante de seguridad</td>
<td>M. Arroyo</td>
</tr>
</table>


Las pruebas técnicas se ejecutaron en el entorno de preproducción, con la misma configuración de seguridad de referencia que el entorno operativo. Los simulacros
se realizaron con personal de operación.


## 3. Resumen de resultados


<table>
<caption>Tabla 2. Resumen de resultados.</caption>
<tr>
<td>Resultado</td>
<td>Número de requisitos</td>
</tr>
<tr>
<td>Conforme</td>
<td>93</td>
</tr>
<tr>
<td>No conforme</td>
<td>0</td>
</tr>
<tr>
<td>Total verificados</td>
<td>93</td>
</tr>
</table>


## 4. Resultados por requisito


<table>
<caption>Tabla 3. Resultados de la verificación.</caption>
<tr>
<th>Requisito</th>
<th>Método</th>
<th>Fecha</th>
<th>Resultado</th>
<th>Evidencia</th>
<th>Observaciones</th>
</tr>
<tr>
<td>RMG-SEC-001</td>
<td>Revisión documental</td>
<td>2026-04-13</td>
<td>Conforme</td>
<td>EV-RMG-673</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-002</td>
<td>Revisión documental</td>
<td>2026-03-13</td>
<td>Conforme</td>
<td>EV-RMG-205</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-003</td>
<td>Revisión documental</td>
<td>2026-04-11</td>
<td>Conforme</td>
<td>EV-RMG-338</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-004</td>
<td>Revisión documental</td>
<td>2026-04-04</td>
<td>No conforme</td>
<td>EV-RMG-808</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>RMG-SEC-005</td>
<td>Análisis</td>
<td>2026-04-05</td>
<td>Conforme</td>
<td>EV-RMG-956</td>
<td>—</td>
</tr>
</table>

<!-- página 3 -->

IVS-SEC-RMG v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>Requisito</th>
<th>Método</th>
<th>Fecha</th>
<th>Resultado</th>
<th>Evidencia</th>
<th>Observaciones</th>
</tr>
<tr>
<td>RMG-SEC-006</td>
<td>Análisis</td>
<td>2026-03-20</td>
<td>Conforme</td>
<td>EV-RMG-930</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-007</td>
<td>Revisión documental</td>
<td>2026-04-22</td>
<td>Conforme</td>
<td>EV-RMG-759</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-008</td>
<td>Inspección</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-RMG-253</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-009</td>
<td>Análisis</td>
<td>2026-04-27</td>
<td>Conforme</td>
<td>EV-RMG-899</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-010</td>
<td>Revisión documental</td>
<td>2026-04-26</td>
<td>Conforme</td>
<td>EV-RMG-336</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-011</td>
<td>Revisión documental</td>
<td>2026-03-29</td>
<td>Conforme</td>
<td>EV-RMG-315</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-012</td>
<td>Revisión documental</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-RMG-922</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-013</td>
<td>Análisis</td>
<td>2026-04-28</td>
<td>Conforme</td>
<td>EV-RMG-749</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-014</td>
<td>Prueba técnica</td>
<td>2026-04-18</td>
<td>Conforme</td>
<td>EV-RMG-581</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-015</td>
<td>Prueba técnica</td>
<td>2026-04-26</td>
<td>Conforme</td>
<td>EV-RMG-301</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-016</td>
<td>Inspección</td>
<td>2026-04-27</td>
<td>Conforme</td>
<td>EV-RMG-818</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-017</td>
<td>Inspección</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-RMG-211</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-018</td>
<td>Revisión documental</td>
<td>2026-04-14</td>
<td>No conforme</td>
<td>EV-RMG-812</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>RMG-SEC-019</td>
<td>Inspección</td>
<td>2026-04-28</td>
<td>Conforme</td>
<td>EV-RMG-845</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-020</td>
<td>Prueba técnica</td>
<td>2026-04-23</td>
<td>Conforme</td>
<td>EV-RMG-983</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-021</td>
<td>Inspección</td>
<td>2026-03-22</td>
<td>Conforme</td>
<td>EV-RMG-123</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-022</td>
<td>Inspección</td>
<td>2026-01-30</td>
<td>Conforme</td>
<td>EV-RMG-421</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-023</td>
<td>Prueba técnica</td>
<td>2026-03-25</td>
<td>Conforme</td>
<td>EV-RMG-831</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-024</td>
<td>Inspección</td>
<td>2026-04-28</td>
<td>Conforme</td>
<td>EV-RMG-321</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-025</td>
<td>Revisión documental</td>
<td>2026-04-03</td>
<td>Conforme</td>
<td>EV-RMG-482</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-026</td>
<td>Revisión documental</td>
<td>2026-03-11</td>
<td>Conforme</td>
<td>EV-RMG-238</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-027</td>
<td>Prueba técnica</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-RMG-716</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-028</td>
<td>Prueba técnica</td>
<td>2026-04-26</td>
<td>Conforme</td>
<td>EV-RMG-744</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-029</td>
<td>Inspección</td>
<td>2026-03-15</td>
<td>Conforme</td>
<td>EV-RMG-985</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-030</td>
<td>Revisión documental</td>
<td>2026-03-20</td>
<td>Conforme</td>
<td>EV-RMG-860</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-031</td>
<td>Revisión documental</td>
<td>2026-03-27</td>
<td>Conforme</td>
<td>EV-RMG-454</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-032</td>
<td>Prueba técnica</td>
<td>2026-04-29</td>
<td>Conforme</td>
<td>EV-RMG-738</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-033</td>
<td>Inspección</td>
<td>2026-04-20</td>
<td>Conforme</td>
<td>EV-RMG-479</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-034</td>
<td>Revisión documental</td>
<td>2026-03-20</td>
<td>Conforme</td>
<td>EV-RMG-686</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-035</td>
<td>Prueba técnica</td>
<td>2026-03-27</td>
<td>Conforme</td>
<td>EV-RMG-508</td>
<td>—</td>
</tr>
</table>

<!-- página 4 -->

IVS-SEC-RMG v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>Requisito</th>
<th>Método</th>
<th>Fecha</th>
<th>Resultado</th>
<th>Evidencia</th>
<th>Observaciones</th>
</tr>
<tr>
<td>RMG-SEC-036</td>
<td>Revisión documental</td>
<td>2026-03-31</td>
<td>Conforme</td>
<td>EV-RMG-365</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-037</td>
<td>Inspección</td>
<td>2026-04-10</td>
<td>Conforme</td>
<td>EV-RMG-804</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-038</td>
<td>Prueba técnica</td>
<td>2026-03-24</td>
<td>Conforme</td>
<td>EV-RMG-968</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-039</td>
<td>Revisión documental</td>
<td>2026-04-27</td>
<td>Conforme</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-040</td>
<td>Simulacro</td>
<td>2026-04-12</td>
<td>Conforme</td>
<td>EV-RMG-670</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-041</td>
<td>Simulacro</td>
<td>2026-04-06</td>
<td>Conforme</td>
<td>EV-RMG-373</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-042</td>
<td>Prueba técnica</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-RMG-949</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-043</td>
<td>Revisión documental</td>
<td>2026-04-09</td>
<td>Conforme</td>
<td>EV-RMG-859</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-044</td>
<td>Revisión documental</td>
<td>2026-04-01</td>
<td>Conforme</td>
<td>EV-RMG-481</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-045</td>
<td>Simulacro</td>
<td>2026-03-22</td>
<td>Conforme</td>
<td>EV-RMG-153</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-046</td>
<td>Prueba técnica</td>
<td>2026-04-17</td>
<td>Conforme</td>
<td>EV-RMG-709</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-048</td>
<td>Revisión documental</td>
<td>2026-03-16</td>
<td>Conforme</td>
<td>EV-RMG-902</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-050</td>
<td>Revisión documental</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-RMG-943</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-051</td>
<td>Revisión documental</td>
<td>2026-03-30</td>
<td>Conforme</td>
<td>EV-RMG-260</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-053</td>
<td>Revisión documental</td>
<td>2026-04-19</td>
<td>Conforme</td>
<td>EV-RMG-994</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-054</td>
<td>Revisión documental</td>
<td>2026-04-07</td>
<td>Conforme</td>
<td>EV-RMG-798</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-055</td>
<td>Revisión documental</td>
<td>2026-04-29</td>
<td>Conforme</td>
<td>EV-RMG-528</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-056</td>
<td>Revisión documental</td>
<td>2026-04-30</td>
<td>Conforme</td>
<td>EV-RMG-465</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-057</td>
<td>Revisión documental</td>
<td>2026-03-31</td>
<td>Conforme</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-058</td>
<td>Revisión documental</td>
<td>2026-04-26</td>
<td>Conforme</td>
<td>EV-RMG-269</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-059</td>
<td>Revisión documental</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-RMG-661</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-060</td>
<td>Análisis</td>
<td>2026-04-29</td>
<td>Conforme</td>
<td>EV-RMG-445</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-061</td>
<td>Revisión documental</td>
<td>2026-03-10</td>
<td>Conforme</td>
<td>EV-RMG-589</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-062</td>
<td>Revisión documental</td>
<td>2026-03-28</td>
<td>Conforme</td>
<td>EV-RMG-884</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-063</td>
<td>Inspección</td>
<td>2026-04-20</td>
<td>Conforme</td>
<td>EV-RMG-184</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-064</td>
<td>Revisión documental</td>
<td>2026-03-13</td>
<td>Conforme</td>
<td>EV-RMG-335</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-065</td>
<td>Revisión documental</td>
<td>2026-03-16</td>
<td>Conforme</td>
<td>EV-RMG-628</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-066</td>
<td>Prueba técnica</td>
<td>2026-04-10</td>
<td>Conforme</td>
<td>EV-RMG-570</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-067</td>
<td>Inspección</td>
<td>2026-03-31</td>
<td>Conforme</td>
<td>EV-RMG-822</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-068</td>
<td>Inspección</td>
<td>2026-03-24</td>
<td>Conforme</td>
<td>EV-RMG-724</td>
<td>—</td>
</tr>
</table>

<!-- página 5 -->

IVS-SEC-RMG v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>Requisito</th>
<th>Método</th>
<th>Fecha</th>
<th>Resultado</th>
<th>Evidencia</th>
<th>Observaciones</th>
</tr>
<tr>
<td>RMG-SEC-069</td>
<td>Prueba técnica</td>
<td>2026-03-23</td>
<td>Conforme</td>
<td>EV-RMG-786</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-070</td>
<td>Inspección</td>
<td>2026-03-26</td>
<td>Conforme</td>
<td>EV-RMG-787</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-071</td>
<td>Prueba técnica</td>
<td>2026-03-10</td>
<td>Conforme</td>
<td>EV-RMG-607</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-072</td>
<td>Prueba técnica</td>
<td>2026-03-18</td>
<td>Conforme</td>
<td>EV-RMG-668</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-073</td>
<td>Prueba técnica</td>
<td>2026-04-06</td>
<td>Conforme</td>
<td>EV-RMG-705</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-074</td>
<td>Inspección</td>
<td>2026-04-21</td>
<td>Conforme</td>
<td>EV-RMG-696</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-075</td>
<td>Prueba técnica</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-RMG-656</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-076</td>
<td>Revisión documental</td>
<td>2026-04-24</td>
<td>Conforme</td>
<td>EV-RMG-466</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-077</td>
<td>Prueba técnica</td>
<td>2026-04-20</td>
<td>Conforme</td>
<td>EV-RMG-846</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-078</td>
<td>Inspección</td>
<td>2026-03-22</td>
<td>Conforme</td>
<td>EV-RMG-962</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-080</td>
<td>Inspección</td>
<td>2026-04-08</td>
<td>Conforme</td>
<td>EV-RMG-368</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-081</td>
<td>Revisión documental</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-RMG-525</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-082</td>
<td>Revisión documental</td>
<td>2026-04-09</td>
<td>Conforme</td>
<td>EV-RMG-413</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-083</td>
<td>Prueba técnica</td>
<td>2026-04-08</td>
<td>Conforme</td>
<td>EV-RMG-124</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-084</td>
<td>Simulacro</td>
<td>2026-04-05</td>
<td>Conforme</td>
<td>EV-RMG-114</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-085</td>
<td>Revisión documental</td>
<td>2026-03-19</td>
<td>Conforme</td>
<td>EV-RMG-442</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-086</td>
<td>Revisión documental</td>
<td>2026-03-16</td>
<td>Conforme</td>
<td>EV-RMG-593</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-087</td>
<td>Inspección</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-RMG-920</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-088</td>
<td>Prueba técnica</td>
<td>2026-04-21</td>
<td>Conforme</td>
<td>EV-RMG-844</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-090</td>
<td>Revisión documental</td>
<td>2026-03-14</td>
<td>Conforme</td>
<td>EV-RMG-291</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-091</td>
<td>Revisión documental</td>
<td>2026-04-21</td>
<td>Conforme</td>
<td>EV-RMG-810</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-092</td>
<td>Revisión documental</td>
<td>2026-04-25</td>
<td>No conforme</td>
<td>EV-RMG-268</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>RMG-SEC-093</td>
<td>Revisión documental</td>
<td>2026-04-12</td>
<td>Conforme</td>
<td>EV-RMG-842</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-094</td>
<td>Prueba técnica</td>
<td>2026-03-16</td>
<td>Conforme</td>
<td>EV-RMG-379</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-095</td>
<td>Prueba técnica</td>
<td>2026-03-26</td>
<td>Conforme</td>
<td>EV-RMG-515</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-096</td>
<td>Inspección</td>
<td>2026-04-03</td>
<td>Conforme</td>
<td>EV-RMG-952</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-097</td>
<td>Prueba técnica</td>
<td>2026-04-26</td>
<td>Conforme</td>
<td>EV-RMG-659</td>
<td>—</td>
</tr>
<tr>
<td>RMG-SEC-098</td>
<td>Prueba técnica</td>
<td>2026-03-12</td>
<td>Conforme</td>
<td>EV-RMG-196</td>
<td>—</td>
</tr>
</table>

<!-- página 6 -->

## 5. Desviaciones

Cada resultado «No conforme» da lugar a una desviación con su acción correctiva.


<table>
<caption>Tabla 4. Desviaciones abiertas.</caption>
<tr>
<th>ID</th>
<th>Requisito</th>
<th>Descripción</th>
<th>Responsable</th>
<th>Fecha comprometida</th>
</tr>
<tr>
<td>DSV-RMG-01</td>
<td>RMG-SEC-092</td>
<td>El comportamiento observado no satisface el criterio de aceptación</td>
<td>U. Iglesias</td>
<td>2026-06-25</td>
</tr>
<tr>
<td>DSV-RMG-02</td>
<td>RMG-SEC-018</td>
<td>El comportamiento observado no satisface el criterio de aceptación</td>
<td>V. Jurado</td>
<td>2026-06-05</td>
</tr>
<tr>
<td>DSV-RMG-03</td>
<td>RMG-SEC-004</td>
<td>El comportamiento observado no satisface el criterio de aceptación</td>
<td>D. Ochoa</td>
<td>2026-07-16</td>
</tr>
</table>


## 6. Conclusión

Todos los requisitos de seguridad del subsistema RMG han resultado conformes, sin desviaciones. Se recomienda la entrada en servicio sin condiciones.

Fin del documento IVS-SEC-RMG v1.0.
