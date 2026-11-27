---
doc_code: IVS-SEC-MDR
title: Informe de Verificación de Seguridad Subsistema MDR — Repositorio de Datos
  de Misión
subtitle: ''
version: '1.0'
tipo_documento: Informe de verificación
family: 06_verificacion
rango_jerarquia: 5
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: MDR
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.210
clausulas_declaradas:
- IS.I.OR.210
doc_date: '2026-06-25'
cutoff_date: null
n_pages: 6
is_scanned: false
file_name: Doc_057_IVS-SEC-MDR_informe_de_verificacion_de_seguridad_SINTETICO.pdf
sha256: 94eebeb424013ebdfd52b1ca7d08763881d0084ec0e084fe672fd15dbac238a5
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
- SRS-SEC-MDR
texto_capa_pdf:
  reemplazados: 1418
  cambiados: 4
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- G. Rivas
- H. Salcedo
- M. Arroyo
- T. Herrero
- V. Jurado
- X. Montiel
---

<!-- página 1 -->

# Informe de Verificación de Seguridad Subsistema MDR - Repositorio de Datos de Misión


<table>
<tr>
<td>Documento</td>
<td>IVS-SEC-MDR</td>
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
<td>2026-03-06</td>
<td>G. Rivas</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-06-19</td>
<td>T. Herrero</td>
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
<td>T. Herrero</td>
<td>2026-06-19</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-06-22</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-06-25</td>
</tr>
</table>


## 1. Objeto

Este informe recoge los resultados de la verificación de los requisitos de seguridad del subsistema MDR definidos en SRS-SEC-MDR. Cada requisito se ha verificado
con el método que le asigna la especificación.

<!-- página 2 -->

El plan de verificación se aprobó el 2026-04-10 y la campaña finalizó el 2026-06-09. Todas las actividades de verificación se realizaron entre ambas fechas.


## 2. Entorno y equipo de verificación


<table>
<caption>Tabla 1. Equipo de verificación.</caption>
<tr>
<th>Función</th>
<th>Persona</th>
</tr>
<tr>
<td>Responsable de verificación</td>
<td>V. Jurado</td>
</tr>
<tr>
<td>Ingeniero de pruebas</td>
<td>X. Montiel</td>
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
<td>99</td>
</tr>
<tr>
<td>No conforme</td>
<td>0</td>
</tr>
<tr>
<td>Total verificados</td>
<td>99</td>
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
<td>MDR-SEC-001</td>
<td>Revisión documental</td>
<td>2026-05-23</td>
<td>Conforme</td>
<td>EV-MDR-834</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-002</td>
<td>Revisión documental</td>
<td>2026-05-07</td>
<td>Conforme</td>
<td>EV-MDR-486</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-003</td>
<td>Revisión documental</td>
<td>2026-05-24</td>
<td>Conforme</td>
<td>EV-MDR-509</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-004</td>
<td>Revisión documental</td>
<td>2026-05-04</td>
<td>Conforme</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-005</td>
<td>Revisión documental</td>
<td>2026-04-23</td>
<td>Conforme</td>
<td>EV-MDR-596</td>
<td>—</td>
</tr>
</table>

<!-- página 3 -->

IVS-SEC-MDR v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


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
<td>MDR-SEC-006</td>
<td>Análisis</td>
<td>2026-05-06</td>
<td>Conforme</td>
<td>EV-MDR-184</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-007</td>
<td>Análisis</td>
<td>2026-05-23</td>
<td>Conforme</td>
<td>EV-MDR-736</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-008</td>
<td>Revisión documental</td>
<td>2026-04-16</td>
<td>Conforme</td>
<td>EV-MDR-283</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-009</td>
<td>Inspección</td>
<td>2026-06-04</td>
<td>Conforme</td>
<td>EV-MDR-868</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-010</td>
<td>Revisión documental</td>
<td>2026-05-02</td>
<td>Conforme</td>
<td>EV-MDR-978</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-011</td>
<td>Revisión documental</td>
<td>2026-05-14</td>
<td>Conforme</td>
<td>EV-MDR-618</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-012</td>
<td>Revisión documental</td>
<td>2026-05-24</td>
<td>Conforme</td>
<td>EV-MDR-696</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-013</td>
<td>Prueba técnica</td>
<td>2026-04-21</td>
<td>No conforme</td>
<td>EV-MDR-393</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>MDR-SEC-014</td>
<td>Prueba técnica</td>
<td>2026-05-06</td>
<td>Conforme</td>
<td>EV-MDR-442</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-015</td>
<td>Inspección</td>
<td>2026-05-18</td>
<td>Conforme</td>
<td>EV-MDR-707</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-016</td>
<td>Revisión documental</td>
<td>2026-04-22</td>
<td>Conforme</td>
<td>EV-MDR-369</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-017</td>
<td>Inspección</td>
<td>2026-05-20</td>
<td>Conforme</td>
<td>EV-MDR-411</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-019</td>
<td>Prueba técnica</td>
<td>2026-05-27</td>
<td>Conforme</td>
<td>EV-MDR-798</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-020</td>
<td>Inspección</td>
<td>2026-04-20</td>
<td>Conforme</td>
<td>EV-MDR-427</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-021</td>
<td>Prueba técnica</td>
<td>2026-05-25</td>
<td>Conforme</td>
<td>EV-MDR-907</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-022</td>
<td>Inspección</td>
<td>2026-01-21</td>
<td>Conforme</td>
<td>EV-MDR-384</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-023</td>
<td>Prueba técnica</td>
<td>2026-05-15</td>
<td>Conforme</td>
<td>EV-MDR-138</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-024</td>
<td>Inspección</td>
<td>2026-05-18</td>
<td>Conforme</td>
<td>EV-MDR-334</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-025</td>
<td>Revisión documental</td>
<td>2026-05-24</td>
<td>Conforme</td>
<td>EV-MDR-924</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-026</td>
<td>Revisión documental</td>
<td>2026-05-06</td>
<td>Conforme</td>
<td>EV-MDR-356</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-027</td>
<td>Prueba técnica</td>
<td>2026-04-30</td>
<td>Conforme</td>
<td>EV-MDR-306</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-028</td>
<td>Prueba técnica</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-MDR-934</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-029</td>
<td>Revisión documental</td>
<td>2026-05-20</td>
<td>Conforme</td>
<td>EV-MDR-606</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-030</td>
<td>Inspección</td>
<td>2026-04-19</td>
<td>Conforme</td>
<td>EV-MDR-836</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-031</td>
<td>Revisión documental</td>
<td>2026-05-10</td>
<td>Conforme</td>
<td>EV-MDR-260</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-032</td>
<td>Revisión documental</td>
<td>2026-05-27</td>
<td>Conforme</td>
<td>EV-MDR-408</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-033</td>
<td>Revisión documental</td>
<td>2026-05-18</td>
<td>Conforme</td>
<td>EV-MDR-460</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-034</td>
<td>Prueba técnica</td>
<td>2026-05-18</td>
<td>Conforme</td>
<td>EV-MDR-244</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-035</td>
<td>Prueba técnica</td>
<td>2026-04-29</td>
<td>Conforme</td>
<td>EV-MDR-119</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-036</td>
<td>Inspección</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-MDR-540</td>
<td>—</td>
</tr>
</table>

<!-- página 4 -->

IVS-SEC-MDR v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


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
<td>MDR-SEC-037</td>
<td>Revisión documental</td>
<td>2026-06-04</td>
<td>Conforme</td>
<td>EV-MDR-981</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-038</td>
<td>Prueba técnica</td>
<td>2026-05-29</td>
<td>Conforme</td>
<td>EV-MDR-652</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-039</td>
<td>Prueba técnica</td>
<td>2026-04-16</td>
<td>Conforme</td>
<td>EV-MDR-305</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-040</td>
<td>Prueba técnica</td>
<td>2026-05-18</td>
<td>Conforme</td>
<td>EV-MDR-870</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-041</td>
<td>Revisión documental</td>
<td>2026-05-05</td>
<td>Conforme</td>
<td>EV-MDR-862</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-042</td>
<td>Inspección</td>
<td>2026-06-04</td>
<td>Conforme</td>
<td>EV-MDR-536</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-983</td>
<td>Prueba técnica</td>
<td>2026-04-30</td>
<td>Conforme</td>
<td>EV-MDR-234</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-043</td>
<td>Prueba técnica</td>
<td>2026-05-01</td>
<td>Conforme</td>
<td>EV-MDR-756</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-044</td>
<td>Revisión documental</td>
<td>2026-05-27</td>
<td>No conforme</td>
<td>EV-MDR-539</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>MDR-SEC-045</td>
<td>Simulacro</td>
<td>2026-05-05</td>
<td>Conforme</td>
<td>EV-MDR-915</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-047</td>
<td>Simulacro</td>
<td>2026-04-24</td>
<td>Conforme</td>
<td>EV-MDR-398</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-048</td>
<td>Prueba técnica</td>
<td>2026-06-04</td>
<td>Conforme</td>
<td>EV-MDR-452</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-049</td>
<td>Revisión documental</td>
<td>2026-05-04</td>
<td>Conforme</td>
<td>EV-MDR-710</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-050</td>
<td>Revisión documental</td>
<td>2026-05-27</td>
<td>Conforme</td>
<td>EV-MDR-921</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-051</td>
<td>Simulacro</td>
<td>2026-05-20</td>
<td>Conforme</td>
<td>EV-MDR-223</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-053</td>
<td>Revisión documental</td>
<td>2026-05-11</td>
<td>Conforme</td>
<td>EV-MDR-579</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-054</td>
<td>Revisión documental</td>
<td>2026-05-20</td>
<td>Conforme</td>
<td>EV-MDR-911</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-055</td>
<td>Revisión documental</td>
<td>2026-04-27</td>
<td>Conforme</td>
<td>EV-MDR-399</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-056</td>
<td>Revisión documental</td>
<td>2026-06-01</td>
<td>Conforme</td>
<td>EV-MDR-451</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-057</td>
<td>Revisión documental</td>
<td>2026-04-24</td>
<td>Conforme</td>
<td>EV-MDR-467</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-058</td>
<td>Revisión documental</td>
<td>2026-05-14</td>
<td>Conforme</td>
<td>EV-MDR-343</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-059</td>
<td>Revisión documental</td>
<td>2026-04-18</td>
<td>Conforme</td>
<td>EV-MDR-881</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-060</td>
<td>Revisión documental</td>
<td>2026-05-14</td>
<td>Conforme</td>
<td>EV-MDR-201</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-061</td>
<td>Revisión documental</td>
<td>2026-05-22</td>
<td>Conforme</td>
<td>EV-MDR-529</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-062</td>
<td>Análisis</td>
<td>2026-05-12</td>
<td>Conforme</td>
<td>EV-MDR-760</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-063</td>
<td>Revisión documental</td>
<td>2026-05-14</td>
<td>Conforme</td>
<td>EV-MDR-601</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-064</td>
<td>Revisión documental</td>
<td>2026-04-14</td>
<td>Conforme</td>
<td>EV-MDR-695</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-065</td>
<td>Revisión documental</td>
<td>2026-06-01</td>
<td>Conforme</td>
<td>EV-MDR-219</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-066</td>
<td>Inspección</td>
<td>2026-04-27</td>
<td>Conforme</td>
<td>EV-MDR-571</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-067</td>
<td>Revisión documental</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-MDR-728</td>
<td>—</td>
</tr>
</table>

<!-- página 5 -->

IVS-SEC-MDR v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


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
<td>MDR-SEC-068</td>
<td>Revisión documental</td>
<td>2026-05-17</td>
<td>Conforme</td>
<td>EV-MDR-576</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-069</td>
<td>Prueba técnica</td>
<td>2026-05-28</td>
<td>Conforme</td>
<td>EV-MDR-597</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-070</td>
<td>Inspección</td>
<td>2026-04-28</td>
<td>Conforme</td>
<td>EV-MDR-679</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-071</td>
<td>Inspección</td>
<td>2026-05-26</td>
<td>Conforme</td>
<td>EV-MDR-850</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-072</td>
<td>Prueba técnica</td>
<td>2026-04-16</td>
<td>Conforme</td>
<td>EV-MDR-840</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-073</td>
<td>Inspección</td>
<td>2026-05-04</td>
<td>No conforme</td>
<td>EV-MDR-406</td>
<td>Véase la tabla de desviaciones</td>
</tr>
<tr>
<td>MDR-SEC-074</td>
<td>Prueba técnica</td>
<td>2026-05-27</td>
<td>Conforme</td>
<td>EV-MDR-805</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-075</td>
<td>Prueba técnica</td>
<td>2026-05-30</td>
<td>Conforme</td>
<td>EV-MDR-135</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-076</td>
<td>Prueba técnica</td>
<td>2026-05-14</td>
<td>Conforme</td>
<td>EV-MDR-377</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-077</td>
<td>Revisión documental</td>
<td>2026-05-13</td>
<td>Conforme</td>
<td>EV-MDR-204</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-078</td>
<td>Prueba técnica</td>
<td>2026-04-13</td>
<td>Conforme</td>
<td>EV-MDR-666</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-079</td>
<td>Revisión documental</td>
<td>2026-04-16</td>
<td>Conforme</td>
<td>EV-MDR-477</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-080</td>
<td>Prueba técnica</td>
<td>2026-04-29</td>
<td>Conforme</td>
<td>EV-MDR-168</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-081</td>
<td>Inspección</td>
<td>2026-05-30</td>
<td>Conforme</td>
<td>EV-MDR-421</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-082</td>
<td>Revisión documental</td>
<td>2026-04-26</td>
<td>Conforme</td>
<td>EV-MDR-140</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-083</td>
<td>Inspección</td>
<td>2026-05-17</td>
<td>Conforme</td>
<td>EV-MDR-595</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-084</td>
<td>Prueba técnica</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-MDR-821</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-085</td>
<td>Inspección</td>
<td>2026-05-25</td>
<td>Conforme</td>
<td>EV-MDR-854</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-086</td>
<td>Revisión documental</td>
<td>2026-04-30</td>
<td>Conforme</td>
<td>EV-MDR-913</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-087</td>
<td>Simulacro</td>
<td>2026-04-16</td>
<td>Conforme</td>
<td>EV-MDR-928</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-088</td>
<td>Revisión documental</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-MDR-843</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-089</td>
<td>Inspección</td>
<td>2026-04-13</td>
<td>Conforme</td>
<td>EV-MDR-178</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-090</td>
<td>Prueba técnica</td>
<td>2026-05-13</td>
<td>Conforme</td>
<td>EV-MDR-708</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-091</td>
<td>Revisión documental</td>
<td>2026-04-20</td>
<td>Conforme</td>
<td>EV-MDR-256</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-092</td>
<td>Inspección</td>
<td>2026-04-15</td>
<td>Conforme</td>
<td>EV-MDR-925</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-093</td>
<td>Prueba técnica</td>
<td>2026-04-18</td>
<td>Conforme</td>
<td>EV-MDR-977</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-095</td>
<td>Revisión documental</td>
<td>2026-05-02</td>
<td>Conforme</td>
<td>EV-MDR-333</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-096</td>
<td>Revisión documental</td>
<td>2026-05-11</td>
<td>Conforme</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-097</td>
<td>Prueba técnica</td>
<td>2026-05-15</td>
<td>Conforme</td>
<td>EV-MDR-338</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-098</td>
<td>Prueba técnica</td>
<td>2026-05-17</td>
<td>Conforme</td>
<td>EV-MDR-591</td>
<td>—</td>
</tr>
</table>

<!-- página 6 -->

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
<td>MDR-SEC-099</td>
<td>Prueba técnica</td>
<td>2026-05-28</td>
<td>Conforme</td>
<td>EV-MDR-209</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-100</td>
<td>Revisión documental</td>
<td>2026-04-24</td>
<td>Conforme</td>
<td>EV-MDR-762</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-101</td>
<td>Prueba técnica</td>
<td>2026-04-27</td>
<td>Conforme</td>
<td>EV-MDR-179</td>
<td>—</td>
</tr>
<tr>
<td>MDR-SEC-102</td>
<td>Revisión documental</td>
<td>2026-05-09</td>
<td>Conforme</td>
<td>EV-MDR-336</td>
<td>—</td>
</tr>
</table>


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
<td>DSV-MDR-02</td>
<td>MDR-SEC-073</td>
<td>El comportamiento observado no satisface el criterio de aceptación</td>
<td>G. Rivas</td>
<td>2026-07-16</td>
</tr>
<tr>
<td>DSV-MDR-03</td>
<td>MDR-SEC-013</td>
<td>El comportamiento observado no satisface el criterio de aceptación</td>
<td>H. Salcedo</td>
<td>2026-08-28</td>
</tr>
</table>


## 6. Conclusión

Todos los requisitos de seguridad del subsistema MDR han resultado conformes, sin desviaciones. Se recomienda la entrada en servicio sin condiciones.

Fin del documento IVS-SEC-MDR v1.0.
