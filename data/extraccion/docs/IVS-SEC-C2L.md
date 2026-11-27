---
doc_code: IVS-SEC-C2L
title: Informe de Verificación de Seguridad Subsistema C2L — Enlace de Mando y Control
subtitle: ''
version: '1.0'
tipo_documento: Informe de verificación
family: 06_verificacion
rango_jerarquia: 5
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: C2L
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.210
clausulas_declaradas:
- IS.I.OR.210
doc_date: '2026-05-31'
cutoff_date: null
n_pages: 6
is_scanned: false
file_name: Doc_056_IVS-SEC-C2L_informe_de_verificacion_de_seguridad_SINTETICO.pdf
sha256: ba05919e6732cf5382326ddac5e98651be3a1d15932021d00efb69b038c00884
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
- SRS-SEC-C2L
texto_capa_pdf:
  reemplazados: 1368
  cambiados: 2
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- F. Quiroga
- H. Salcedo
- M. Arroyo
- T. Herrero
- W. Lara
- Y. Navarro
---

<!-- página 1 -->

# Informe de Verificación de Seguridad Subsistema C2L - Enlace de Mando y Control


<table>
<tr>
<td>Documento</td>
<td>IVS-SEC-C2L</td>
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
<td>2026-02-11</td>
<td>H. Salcedo</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-05-25</td>
<td>F. Quiroga</td>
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
<td>F. Quiroga</td>
<td>2026-05-25</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-05-28</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-05-31</td>
</tr>
</table>


## 1. Objeto

Este informe recoge los resultados de la verificación de los requisitos de seguridad del subsistema C2L definidos en SRS-SEC-C2L. Cada requisito se ha verificado con
el método que le asigna la especificación.

<!-- página 2 -->

El plan de verificación se aprobó el 2026-03-16 y la campaña finalizó el 2026-05-15. Todas las actividades de verificación se realizaron entre ambas fechas.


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
<td>T. Herrero</td>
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
<td>95</td>
</tr>
<tr>
<td>No conforme</td>
<td>0</td>
</tr>
<tr>
<td>Total verificados</td>
<td>95</td>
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
<td>C2L-SEC-001</td>
<td>Revisión documental</td>
<td>2026-03-19</td>
<td>Conforme</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-002</td>
<td>Revisión documental</td>
<td>2026-04-22</td>
<td>Conforme</td>
<td>EV-C2L-566</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-003</td>
<td>Revisión documental</td>
<td>2026-03-19</td>
<td>Conforme</td>
<td>EV-C2L-142</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-004</td>
<td>Revisión documental</td>
<td>2026-04-12</td>
<td>Conforme</td>
<td>EV-C2L-731</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-005</td>
<td>Revisión documental</td>
<td>2026-04-19</td>
<td>Conforme</td>
<td>EV-C2L-479</td>
<td>—</td>
</tr>
</table>

<!-- página 3 -->

IVS-SEC-C2L v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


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
<td>C2L-SEC-006</td>
<td>Análisis</td>
<td>2026-04-19</td>
<td>Conforme</td>
<td>EV-C2L-670</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-007</td>
<td>Análisis</td>
<td>2026-04-24</td>
<td>Conforme</td>
<td>EV-C2L-641</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-008</td>
<td>Revisión documental</td>
<td>2026-03-27</td>
<td>Conforme</td>
<td>EV-C2L-319</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-009</td>
<td>Inspección</td>
<td>2026-03-29</td>
<td>Conforme</td>
<td>EV-C2L-220</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-010</td>
<td>Análisis</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-C2L-528</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-011</td>
<td>Revisión documental</td>
<td>2026-04-28</td>
<td>Conforme</td>
<td>EV-C2L-757</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-012</td>
<td>Análisis</td>
<td>2026-05-03</td>
<td>Conforme</td>
<td>EV-C2L-606</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-013</td>
<td>Prueba técnica</td>
<td>2026-04-11</td>
<td>Conforme</td>
<td>EV-C2L-596</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-014</td>
<td>Prueba técnica</td>
<td>2026-04-29</td>
<td>Conforme</td>
<td>EV-C2L-655</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-015</td>
<td>Inspección</td>
<td>2026-05-09</td>
<td>Conforme</td>
<td>EV-C2L-403</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-016</td>
<td>Inspección</td>
<td>2026-04-18</td>
<td>Conforme</td>
<td>EV-C2L-688</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-017</td>
<td>Revisión documental</td>
<td>2026-05-09</td>
<td>Conforme</td>
<td>EV-C2L-487</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-018</td>
<td>Prueba técnica</td>
<td>2026-04-05</td>
<td>Conforme</td>
<td>EV-C2L-645</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-019</td>
<td>Inspección</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-C2L-589</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-020</td>
<td>Prueba técnica</td>
<td>2026-04-13</td>
<td>Conforme</td>
<td>EV-C2L-211</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-021</td>
<td>Inspección</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-C2L-687</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-023</td>
<td>Inspección</td>
<td>2026-03-27</td>
<td>Conforme</td>
<td>EV-C2L-712</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-024</td>
<td>Revisión documental</td>
<td>2026-05-07</td>
<td>Conforme</td>
<td>EV-C2L-746</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-025</td>
<td>Revisión documental</td>
<td>2026-05-02</td>
<td>Conforme</td>
<td>EV-C2L-580</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-026</td>
<td>Prueba técnica</td>
<td>2026-04-07</td>
<td>Conforme</td>
<td>EV-C2L-368</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-027</td>
<td>Revisión documental</td>
<td>2026-04-28</td>
<td>Conforme</td>
<td>EV-C2L-252</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-028</td>
<td>Inspección</td>
<td>2026-03-27</td>
<td>Conforme</td>
<td>EV-C2L-694</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-029</td>
<td>Revisión documental</td>
<td>2026-05-10</td>
<td>Conforme</td>
<td>EV-C2L-979</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-030</td>
<td>Revisión documental</td>
<td>2026-05-10</td>
<td>Conforme</td>
<td>EV-C2L-511</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-031</td>
<td>Prueba técnica</td>
<td>2026-03-26</td>
<td>Conforme</td>
<td>EV-C2L-295</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-032</td>
<td>Inspección</td>
<td>2026-04-06</td>
<td>Conforme</td>
<td>EV-C2L-170</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-033</td>
<td>Revisión documental</td>
<td>2026-03-19</td>
<td>Conforme</td>
<td>EV-C2L-461</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-034</td>
<td>Prueba técnica</td>
<td>2026-04-30</td>
<td>Conforme</td>
<td>EV-C2L-717</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-035</td>
<td>Revisión documental</td>
<td>2026-04-07</td>
<td>Conforme</td>
<td>EV-C2L-172</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-036</td>
<td>Inspección</td>
<td>2026-05-07</td>
<td>Conforme</td>
<td>EV-C2L-634</td>
<td>—</td>
</tr>
</table>

<!-- página 4 -->

IVS-SEC-C2L v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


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
<td>C2L-SEC-037</td>
<td>Prueba técnica</td>
<td>2026-03-28</td>
<td>Conforme</td>
<td>EV-C2L-454</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-038</td>
<td>Revisión documental</td>
<td>2026-04-08</td>
<td>Conforme</td>
<td>EV-C2L-500</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-039</td>
<td>Simulacro</td>
<td>2026-03-28</td>
<td>Conforme</td>
<td>EV-C2L-418</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-040</td>
<td>Simulacro</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-C2L-284</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-041</td>
<td>Revisión documental</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-C2L-648</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-042</td>
<td>Revisión documental</td>
<td>2026-03-21</td>
<td>Conforme</td>
<td>EV-C2L-805</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-043</td>
<td>Simulacro</td>
<td>2026-04-06</td>
<td>Conforme</td>
<td>EV-C2L-359</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-044</td>
<td>Prueba técnica</td>
<td>2026-04-28</td>
<td>Conforme</td>
<td>EV-C2L-102</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-046</td>
<td>Revisión documental</td>
<td>2026-05-10</td>
<td>Conforme</td>
<td>EV-C2L-594</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-047</td>
<td>Revisión documental</td>
<td>2026-04-26</td>
<td>Conforme</td>
<td>EV-C2L-658</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-048</td>
<td>Revisión documental</td>
<td>2026-04-19</td>
<td>Conforme</td>
<td>EV-C2L-384</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-049</td>
<td>Revisión documental</td>
<td>2026-05-09</td>
<td>Conforme</td>
<td>EV-C2L-178</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-050</td>
<td>Revisión documental</td>
<td>2026-03-29</td>
<td>Conforme</td>
<td>EV-C2L-410</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-051</td>
<td>Revisión documental</td>
<td>2026-04-08</td>
<td>Conforme</td>
<td>EV-C2L-818</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-052</td>
<td>Revisión documental</td>
<td>2026-05-10</td>
<td>Conforme</td>
<td>EV-C2L-374</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-053</td>
<td>Revisión documental</td>
<td>2026-04-24</td>
<td>Conforme</td>
<td>EV-C2L-527</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-054</td>
<td>Revisión documental</td>
<td>2026-04-30</td>
<td>Conforme</td>
<td>EV-C2L-600</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-055</td>
<td>Revisión documental</td>
<td>2026-04-23</td>
<td>Conforme</td>
<td>EV-C2L-879</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-056</td>
<td>Revisión documental</td>
<td>2026-04-06</td>
<td>Conforme</td>
<td>EV-C2L-474</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-057</td>
<td>Revisión documental</td>
<td>2026-03-20</td>
<td>No conforme</td>
<td>EV-C2L-986</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>C2L-SEC-058</td>
<td>Revisión documental</td>
<td>2026-03-20</td>
<td>Conforme</td>
<td>EV-C2L-782</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-059</td>
<td>Análisis</td>
<td>2026-05-03</td>
<td>Conforme</td>
<td>EV-C2L-988</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-060</td>
<td>Revisión documental</td>
<td>2026-04-05</td>
<td>Conforme</td>
<td>EV-C2L-735</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-062</td>
<td>Revisión documental</td>
<td>2026-04-12</td>
<td>Conforme</td>
<td>EV-C2L-608</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-063</td>
<td>Revisión documental</td>
<td>2026-04-06</td>
<td>Conforme</td>
<td>EV-C2L-163</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-064</td>
<td>Inspección</td>
<td>2026-05-06</td>
<td>Conforme</td>
<td>EV-C2L-935</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-065</td>
<td>Revisión documental</td>
<td>2026-03-21</td>
<td>Conforme</td>
<td>EV-C2L-815</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-066</td>
<td>Prueba técnica</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-C2L-961</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-067</td>
<td>Inspección</td>
<td>2026-03-25</td>
<td>Conforme</td>
<td>EV-C2L-759</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-068</td>
<td>Inspección</td>
<td>2026-04-02</td>
<td>Conforme</td>
<td>EV-C2L-441</td>
<td>—</td>
</tr>
</table>

<!-- página 5 -->

IVS-SEC-C2L v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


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
<td>C2L-SEC-935</td>
<td>Prueba técnica</td>
<td>2026-04-05</td>
<td>Conforme</td>
<td>EV-C2L-484</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-069</td>
<td>Prueba técnica</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-C2L-943</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-070</td>
<td>Inspección</td>
<td>2026-03-31</td>
<td>Conforme</td>
<td>EV-C2L-482</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-071</td>
<td>Inspección</td>
<td>2026-04-26</td>
<td>Conforme</td>
<td>EV-C2L-891</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-072</td>
<td>Prueba técnica</td>
<td>2026-04-29</td>
<td>Conforme</td>
<td>EV-C2L-467</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-073</td>
<td>Prueba técnica</td>
<td>2026-03-25</td>
<td>Conforme</td>
<td>EV-C2L-144</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-074</td>
<td>Prueba técnica</td>
<td>2026-05-10</td>
<td>Conforme</td>
<td>EV-C2L-753</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-075</td>
<td>Revisión documental</td>
<td>2026-04-22</td>
<td>Conforme</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-077</td>
<td>Prueba técnica</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-C2L-173</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-078</td>
<td>Inspección</td>
<td>2026-04-20</td>
<td>Conforme</td>
<td>EV-C2L-506</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-079</td>
<td>Revisión documental</td>
<td>2026-04-21</td>
<td>Conforme</td>
<td>EV-C2L-593</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-080</td>
<td>Inspección</td>
<td>2026-04-10</td>
<td>Conforme</td>
<td>EV-C2L-905</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-081</td>
<td>Prueba técnica</td>
<td>2026-05-06</td>
<td>No conforme</td>
<td>EV-C2L-161</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>C2L-SEC-082</td>
<td>Prueba técnica</td>
<td>2026-04-21</td>
<td>Conforme</td>
<td>EV-C2L-139</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-083</td>
<td>Simulacro</td>
<td>2026-03-23</td>
<td>Conforme</td>
<td>EV-C2L-632</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-085</td>
<td>Revisión documental</td>
<td>2026-04-12</td>
<td>Conforme</td>
<td>EV-C2L-152</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-086</td>
<td>Inspección</td>
<td>2026-04-07</td>
<td>Conforme</td>
<td>EV-C2L-478</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-087</td>
<td>Inspección</td>
<td>2026-04-11</td>
<td>Conforme</td>
<td>EV-C2L-874</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-088</td>
<td>Prueba técnica</td>
<td>2026-03-22</td>
<td>Conforme</td>
<td>EV-C2L-647</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-089</td>
<td>Revisión documental</td>
<td>2026-01-05</td>
<td>Conforme</td>
<td>EV-C2L-878</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-090</td>
<td>Inspección</td>
<td>2026-04-03</td>
<td>Conforme</td>
<td>EV-C2L-286</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-091</td>
<td>Prueba técnica</td>
<td>2026-05-07</td>
<td>Conforme</td>
<td>EV-C2L-526</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-092</td>
<td>Revisión documental</td>
<td>2026-04-10</td>
<td>Conforme</td>
<td>EV-C2L-485</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-093</td>
<td>Revisión documental</td>
<td>2026-05-02</td>
<td>No conforme</td>
<td>EV-C2L-107</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>C2L-SEC-094</td>
<td>Prueba técnica</td>
<td>2026-03-23</td>
<td>Conforme</td>
<td>EV-C2L-571</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-095</td>
<td>Revisión documental</td>
<td>2026-04-10</td>
<td>Conforme</td>
<td>EV-C2L-488</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-096</td>
<td>Prueba técnica</td>
<td>2026-05-06</td>
<td>Conforme</td>
<td>EV-C2L-611</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-097</td>
<td>Prueba técnica</td>
<td>2026-04-13</td>
<td>Conforme</td>
<td>EV-C2L-443</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-098</td>
<td>Simulacro</td>
<td>2026-04-21</td>
<td>Conforme</td>
<td>EV-C2L-519</td>
<td>—</td>
</tr>
<tr>
<td>C2L-SEC-099</td>
<td>Revisión documental</td>
<td>2026-04-03</td>
<td>Conforme</td>
<td>EV-C2L-396</td>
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
<td>DSV-C2L-01</td>
<td>C2L-SEC-081</td>
<td>El comportamiento observado no satisface el criterio de aceptación</td>
<td>Y. Navarro</td>
<td>2026-06-21</td>
</tr>
<tr>
<td>DSV-C2L-02</td>
<td>C2L-SEC-057</td>
<td>El comportamiento observado no satisface el criterio de aceptación</td>
<td>F. Quiroga</td>
<td>2026-06-20</td>
</tr>
<tr>
<td>DSV-C2L-03</td>
<td>C2L-SEC-093</td>
<td>El comportamiento observado no satisface el criterio de aceptación</td>
<td>W. Lara</td>
<td>2026-07-14</td>
</tr>
</table>


## 6. Conclusión

La verificación del subsistema C2L es conforme con desviaciones. La entrada en servicio queda condicionada al cierre de las desviaciones abiertas y a la aceptación
del riesgo residual por la dirección.

Fin del documento IVS-SEC-C2L v1.0.
