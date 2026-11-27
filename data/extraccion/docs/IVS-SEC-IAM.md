---
doc_code: IVS-SEC-IAM
title: Informe de Verificación de Seguridad Subsistema IAM — Servicio de Identidad
  y Accesos
subtitle: ''
version: '1.0'
tipo_documento: Informe de verificación
family: 06_verificacion
rango_jerarquia: 5
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: IAM
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.210
clausulas_declaradas:
- IS.I.OR.210
doc_date: '2026-06-17'
cutoff_date: null
n_pages: 6
is_scanned: false
file_name: Doc_059_IVS-SEC-IAM_informe_de_verificacion_de_seguridad_SINTETICO.pdf
sha256: 4b9b14ef30e9733b0f8281a88941d5eda9d700f18b6badda4fd5e967dbb1b32a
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
- SRS-SEC-IAM
texto_capa_pdf:
  reemplazados: 1298
  cambiados: 3
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- D. Ochoa
- E. Pascual
- M. Arroyo
- S. Gallardo
- W. Lara
- X. Montiel
---

<!-- página 1 -->

# Informe de Verificación de Seguridad Subsistema IAM - Servicio de Identidad y Accesos


<table>
<tr>
<td>Documento</td>
<td>IVS-SEC-IAM</td>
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
<td>2026-03-02</td>
<td>S. Gallardo</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-06-11</td>
<td>X. Montiel</td>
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
<td>X. Montiel</td>
<td>2026-06-11</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-06-14</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-06-17</td>
</tr>
</table>


## 1. Objeto

Este informe recoge los resultados de la verificación de los requisitos de seguridad del subsistema IAM definidos en SRS-SEC-IAM. Cada requisito se ha verificado con
el método que le asigna la especificación.

<!-- página 2 -->

El plan de verificación se aprobó el 2026-04-02 y la campaña finalizó el 2026-06-01. Todas las actividades de verificación se realizaron entre ambas fechas.


## 2. Entorno y equipo de verificación


<table>
<caption>Tabla 1. Equipo de verificación.</caption>
<tr>
<th>Función</th>
<th>Persona</th>
</tr>
<tr>
<td>Responsable de verificación</td>
<td>D. Ochoa</td>
</tr>
<tr>
<td>Ingeniero de pruebas</td>
<td>W. Lara</td>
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
<td>90</td>
</tr>
<tr>
<td>No conforme</td>
<td>0</td>
</tr>
<tr>
<td>Total verificados</td>
<td>90</td>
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
<td>IAM-SEC-001</td>
<td>Revisión documental</td>
<td>2026-04-26</td>
<td>Conforme</td>
<td>EV-IAM-495</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-002</td>
<td>Revisión documental</td>
<td>2026-05-04</td>
<td>Conforme</td>
<td>EV-IAM-107</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-003</td>
<td>Revisión documental</td>
<td>2026-05-04</td>
<td>Conforme</td>
<td>EV-IAM-487</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-004</td>
<td>Revisión documental</td>
<td>2026-04-26</td>
<td>Conforme</td>
<td>EV-IAM-528</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-005</td>
<td>Revisión documental</td>
<td>2026-05-24</td>
<td>Conforme</td>
<td>EV-IAM-767</td>
<td>—</td>
</tr>
</table>

<!-- página 3 -->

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
<td>IAM-SEC-006</td>
<td>Análisis</td>
<td>2026-04-10</td>
<td>Conforme</td>
<td>EV-IAM-218</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-007</td>
<td>Análisis</td>
<td>2026-04-09</td>
<td>Conforme</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-008</td>
<td>Inspección</td>
<td>2026-04-06</td>
<td>Conforme</td>
<td>EV-IAM-739</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-010</td>
<td>Revisión documental</td>
<td>2026-04-16</td>
<td>Conforme</td>
<td>EV-IAM-428</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-011</td>
<td>Revisión documental</td>
<td>2026-05-19</td>
<td>Conforme</td>
<td>EV-IAM-178</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-012</td>
<td>Revisión documental</td>
<td>2026-05-03</td>
<td>Conforme</td>
<td>EV-IAM-896</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-013</td>
<td>Análisis</td>
<td>2026-05-05</td>
<td>Conforme</td>
<td>EV-IAM-898</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-014</td>
<td>Prueba técnica</td>
<td>2026-04-28</td>
<td>Conforme</td>
<td>EV-IAM-558</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-015</td>
<td>Prueba técnica</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-IAM-256</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-016</td>
<td>Inspección</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-IAM-673</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-017</td>
<td>Revisión documental</td>
<td>2026-04-19</td>
<td>Conforme</td>
<td>EV-IAM-301</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-018</td>
<td>Inspección</td>
<td>2026-05-19</td>
<td>Conforme</td>
<td>EV-IAM-368</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-019</td>
<td>Prueba técnica</td>
<td>2026-05-12</td>
<td>Conforme</td>
<td>EV-IAM-841</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-020</td>
<td>Inspección</td>
<td>2026-05-24</td>
<td>Conforme</td>
<td>EV-IAM-598</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-021</td>
<td>Inspección</td>
<td>2026-05-17</td>
<td>Conforme</td>
<td>EV-IAM-463</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-022</td>
<td>Prueba técnica</td>
<td>2026-04-22</td>
<td>Conforme</td>
<td>EV-IAM-595</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-023</td>
<td>Inspección</td>
<td>2026-05-18</td>
<td>Conforme</td>
<td>EV-IAM-701</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-024</td>
<td>Revisión documental</td>
<td>2026-05-10</td>
<td>Conforme</td>
<td>EV-IAM-692</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-025</td>
<td>Revisión documental</td>
<td>2026-05-27</td>
<td>Conforme</td>
<td>EV-IAM-743</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-026</td>
<td>Prueba técnica</td>
<td>2026-05-26</td>
<td>Conforme</td>
<td>EV-IAM-300</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-027</td>
<td>Revisión documental</td>
<td>2026-04-18</td>
<td>Conforme</td>
<td>EV-IAM-281</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-028</td>
<td>Inspección</td>
<td>2026-05-25</td>
<td>Conforme</td>
<td>EV-IAM-748</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-029</td>
<td>Revisión documental</td>
<td>2026-05-05</td>
<td>Conforme</td>
<td>EV-IAM-468</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-030</td>
<td>Prueba técnica</td>
<td>2026-05-11</td>
<td>Conforme</td>
<td>EV-IAM-251</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-031</td>
<td>Prueba técnica</td>
<td>2026-05-09</td>
<td>Conforme</td>
<td>EV-IAM-519</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-032</td>
<td>Inspección</td>
<td>2026-04-28</td>
<td>Conforme</td>
<td>EV-IAM-611</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-034</td>
<td>Prueba técnica</td>
<td>2026-04-10</td>
<td>Conforme</td>
<td>EV-IAM-807</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-921</td>
<td>Prueba técnica</td>
<td>2026-04-22</td>
<td>Conforme</td>
<td>EV-IAM-167</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-035</td>
<td>Revisión documental</td>
<td>2026-05-19</td>
<td>Conforme</td>
<td>EV-IAM-467</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-036</td>
<td>Prueba técnica</td>
<td>2026-05-22</td>
<td>Conforme</td>
<td>—</td>
<td>—</td>
</tr>
</table>

<!-- página 4 -->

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
<td>IAM-SEC-037</td>
<td>Revisión documental</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-IAM-319</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-038</td>
<td>Simulacro</td>
<td>2026-05-17</td>
<td>Conforme</td>
<td>EV-IAM-199</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-039</td>
<td>Simulacro</td>
<td>2026-04-16</td>
<td>Conforme</td>
<td>EV-IAM-729</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-040</td>
<td>Prueba técnica</td>
<td>2026-04-11</td>
<td>Conforme</td>
<td>EV-IAM-250</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-041</td>
<td>Revisión documental</td>
<td>2026-04-27</td>
<td>Conforme</td>
<td>EV-IAM-809</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-042</td>
<td>Revisión documental</td>
<td>2026-05-16</td>
<td>Conforme</td>
<td>EV-IAM-421</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-043</td>
<td>Prueba técnica</td>
<td>2026-05-03</td>
<td>Conforme</td>
<td>EV-IAM-308</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-044</td>
<td>Revisión documental</td>
<td>2026-05-17</td>
<td>Conforme</td>
<td>EV-IAM-249</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-045</td>
<td>Revisión documental</td>
<td>2026-05-23</td>
<td>Conforme</td>
<td>EV-IAM-145</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-046</td>
<td>Revisión documental</td>
<td>2026-05-23</td>
<td>Conforme</td>
<td>EV-IAM-294</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-047</td>
<td>Revisión documental</td>
<td>2026-05-15</td>
<td>Conforme</td>
<td>EV-IAM-541</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-048</td>
<td>Revisión documental</td>
<td>2026-05-19</td>
<td>Conforme</td>
<td>EV-IAM-313</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-049</td>
<td>Revisión documental</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-IAM-725</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-050</td>
<td>Revisión documental</td>
<td>2026-05-20</td>
<td>Conforme</td>
<td>EV-IAM-262</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-051</td>
<td>Revisión documental</td>
<td>2026-05-27</td>
<td>Conforme</td>
<td>EV-IAM-688</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-052</td>
<td>Análisis</td>
<td>2026-04-17</td>
<td>Conforme</td>
<td>EV-IAM-695</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-053</td>
<td>Revisión documental</td>
<td>2026-05-06</td>
<td>Conforme</td>
<td>EV-IAM-660</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-054</td>
<td>Revisión documental</td>
<td>2026-05-24</td>
<td>No conforme</td>
<td>EV-IAM-504</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>IAM-SEC-055</td>
<td>Revisión documental</td>
<td>2026-05-18</td>
<td>Conforme</td>
<td>EV-IAM-372</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-056</td>
<td>Inspección</td>
<td>2026-05-14</td>
<td>Conforme</td>
<td>EV-IAM-449</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-057</td>
<td>Revisión documental</td>
<td>2026-05-21</td>
<td>Conforme</td>
<td>EV-IAM-810</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-058</td>
<td>Revisión documental</td>
<td>2026-05-12</td>
<td>Conforme</td>
<td>EV-IAM-606</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-059</td>
<td>Inspección</td>
<td>2026-05-08</td>
<td>Conforme</td>
<td>EV-IAM-502</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-051</td>
<td>Inspección</td>
<td>2026-05-20</td>
<td>No conforme</td>
<td>EV-IAM-509</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>IAM-SEC-061</td>
<td>Prueba técnica</td>
<td>2026-05-07</td>
<td>Conforme</td>
<td>EV-IAM-498</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-062</td>
<td>Inspección</td>
<td>2026-05-07</td>
<td>Conforme</td>
<td>EV-IAM-649</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-063</td>
<td>Prueba técnica</td>
<td>2026-05-22</td>
<td>Conforme</td>
<td>EV-IAM-473</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-064</td>
<td>Prueba técnica</td>
<td>2026-05-07</td>
<td>Conforme</td>
<td>EV-IAM-353</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-065</td>
<td>Prueba técnica</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-IAM-257</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-066</td>
<td>Revisión documental</td>
<td>2026-05-13</td>
<td>Conforme</td>
<td>EV-IAM-492</td>
<td>—</td>
</tr>
</table>

<!-- página 5 -->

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
<td>IAM-SEC-067</td>
<td>Prueba técnica</td>
<td>2026-04-23</td>
<td>Conforme</td>
<td>EV-IAM-316</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-068</td>
<td>Revisión documental</td>
<td>2026-05-01</td>
<td>Conforme</td>
<td>EV-IAM-893</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-070</td>
<td>Prueba técnica</td>
<td>2026-05-15</td>
<td>Conforme</td>
<td>EV-IAM-280</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-071</td>
<td>Inspección</td>
<td>2026-05-10</td>
<td>Conforme</td>
<td>EV-IAM-182</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-072</td>
<td>Revisión documental</td>
<td>2026-05-04</td>
<td>Conforme</td>
<td>EV-IAM-614</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-073</td>
<td>Revisión documental</td>
<td>2026-05-25</td>
<td>Conforme</td>
<td>EV-IAM-401</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-074</td>
<td>Inspección</td>
<td>2026-05-21</td>
<td>Conforme</td>
<td>EV-IAM-876</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-075</td>
<td>Prueba técnica</td>
<td>2026-04-10</td>
<td>Conforme</td>
<td>EV-IAM-126</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-076</td>
<td>Inspección</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-IAM-760</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-077</td>
<td>Revisión documental</td>
<td>2026-05-08</td>
<td>Conforme</td>
<td>EV-IAM-604</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-078</td>
<td>Inspección</td>
<td>2026-04-12</td>
<td>Conforme</td>
<td>EV-IAM-761</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-079</td>
<td>Inspección</td>
<td>2026-04-06</td>
<td>Conforme</td>
<td>EV-IAM-164</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-080</td>
<td>Prueba técnica</td>
<td>2026-04-14</td>
<td>Conforme</td>
<td>EV-IAM-377</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-081</td>
<td>Revisión documental</td>
<td>2026-04-07</td>
<td>Conforme</td>
<td>EV-IAM-489</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-082</td>
<td>Inspección</td>
<td>2026-04-20</td>
<td>Conforme</td>
<td>EV-IAM-586</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-083</td>
<td>Prueba técnica</td>
<td>2026-05-04</td>
<td>Conforme</td>
<td>EV-IAM-557</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-085</td>
<td>Revisión documental</td>
<td>2026-05-02</td>
<td>Conforme</td>
<td>EV-IAM-270</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-086</td>
<td>Revisión documental</td>
<td>2026-04-19</td>
<td>Conforme</td>
<td>EV-IAM-228</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-087</td>
<td>Revisión documental</td>
<td>2026-04-05</td>
<td>Conforme</td>
<td>EV-IAM-955</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-088</td>
<td>Prueba técnica</td>
<td>2026-05-08</td>
<td>Conforme</td>
<td>EV-IAM-702</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-089</td>
<td>Revisión documental</td>
<td>2026-05-06</td>
<td>Conforme</td>
<td>EV-IAM-503</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-090</td>
<td>Prueba técnica</td>
<td>2026-05-18</td>
<td>Conforme</td>
<td>EV-IAM-652</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-091</td>
<td>Revisión documental</td>
<td>2026-05-10</td>
<td>No conforme</td>
<td>EV-IAM-464</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>IAM-SEC-092</td>
<td>Prueba técnica</td>
<td>2026-04-19</td>
<td>Conforme</td>
<td>EV-IAM-583</td>
<td>—</td>
</tr>
<tr>
<td>IAM-SEC-093</td>
<td>Prueba técnica</td>
<td>2026-04-08</td>
<td>Conforme</td>
<td>EV-IAM-480</td>
<td>—</td>
</tr>
</table>


## 5. Desviaciones

Cada resultado «No conforme» da lugar a una desviación con su acción correctiva.

<!-- página 6 -->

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
<td>DSV-IAM-02</td>
<td>IAM-SEC-091</td>
<td>El comportamiento observado no satisface el criterio de aceptación</td>
<td>M. Arroyo</td>
<td>2026-07-05</td>
</tr>
<tr>
<td>DSV-IAM-03</td>
<td>IAM-SEC-051</td>
<td>El comportamiento observado no satisface el criterio de aceptación</td>
<td>M. Arroyo</td>
<td>2026-07-12</td>
</tr>
</table>


## 6. Conclusión

Todos los requisitos de seguridad del subsistema IAM han resultado conformes, sin desviaciones. Se recomienda la entrada en servicio sin condiciones.

Fin del documento IVS-SEC-IAM v1.0.
