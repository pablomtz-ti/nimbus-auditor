---
doc_code: REG-VUL-2026
title: Registro de Vulnerabilidades Segmento terrestre NIMBUS-GCS — ejercicio 2026
subtitle: ''
version: '1.0'
tipo_documento: Registro operativo
family: 05_registros_operativos
rango_jerarquia: 5
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.210
clausulas_declaradas:
- IS.I.OR.210
doc_date: '2026-10-18'
cutoff_date: '2026-09-30'
n_pages: 9
is_scanned: false
file_name: Doc_048_REG-VUL-2026_registro_de_vulnerabilidades_SINTETICO.pdf
sha256: 220dd274732bfa16fce8cf8f7ed5dce2fe40a0a4cbe1a800fde27f1182cb46f9
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
figuras: []
docs_referenciados:
- PR-SEC-029
texto_capa_pdf:
  reemplazados: 4780
  cambiados: 2
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- M. Arroyo
- Z. Olmedo
---

<!-- página 1 -->

# Registro de Vulnerabilidades Segmento terrestre NIMBUS-GCS - ejercicio 2026


<table>
<tr>
<td>Documento</td>
<td>REG-VUL-2026</td>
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
<td>Registro operativo</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.210</td>
</tr>
</table>


Documento de ejemplo generado para el reto. La organización, los sistemas, las personas y los datos son ficticios. No contiene información real ni clasificada.


# Historial de revisiones


<table>
<tr>
<th>Versión</th>
<th>Fecha</th>
<th>Autor</th>
<th>Cambios</th>
</tr>
<tr>
<td>0.9</td>
<td>2026-07-02</td>
<td>Z. Olmedo</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-10-12</td>
<td>Z. Olmedo</td>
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
<td>Z. Olmedo</td>
<td>2026-10-12</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-10-15</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-10-18</td>
</tr>
</table>


## 1. Objeto

Este documento es el registro de vulnerabilidades de NIMBUS Aerospace. Se mantiene como registro del ISMS conforme a PR-SEC-029. Fecha de corte del registro:
2026-09-30.

<!-- página 2 -->

## 2. Registro


<table>
<caption>Tabla 1. Registro de vulnerabilidades.</caption>
<tr>
<th>ID</th>
<th>Sistema</th>
<th>Componente</th>
<th>Severidad</th>
<th>Detección</th>
<th>Fecha límite</th>
<th>Corrección</th>
<th>Cambio</th>
<th>Verificada</th>
<th>Excepción</th>
</tr>
<tr>
<td>VUL-2026-001</td>
<td>MDR</td>
<td>Servicio de directorio</td>
<td>Alta</td>
<td>2026-01-06</td>
<td>2026-02-05</td>
<td>2026-01-07</td>
<td>RFC-2026-001</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-002</td>
<td>MDR</td>
<td>Sistema operativo</td>
<td>Alta</td>
<td>2026-01-06</td>
<td>2026-02-05</td>
<td>2026-01-21</td>
<td>RFC-2026-012</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-003</td>
<td>SLM</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-01-06</td>
<td>2026-04-06</td>
<td>2026-02-05</td>
<td>RFC-2026-029</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-004</td>
<td>C2L</td>
<td>Sistema operativo</td>
<td>Alta</td>
<td>2026-01-06</td>
<td>2026-02-05</td>
<td>2026-01-12</td>
<td>RFC-2026-004</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-005</td>
<td>IAM</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-01-07</td>
<td>2026-04-07</td>
<td>2026-01-21</td>
<td>RFC-2026-010</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-006</td>
<td>OPC</td>
<td>Servicio de directorio</td>
<td>Media</td>
<td>2026-01-07</td>
<td>2026-04-07</td>
<td>2026-01-15</td>
<td>RFC-2026-998</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-007</td>
<td>OPC</td>
<td>Servicio de directorio</td>
<td>Crítica</td>
<td>2026-01-09</td>
<td>2026-01-16</td>
<td>2026-01-15</td>
<td>RFC-2026-007</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-008</td>
<td>MPS</td>
<td>Firmware del módem</td>
<td>Alta</td>
<td>2026-01-10</td>
<td>2026-02-09</td>
<td>2026-01-13</td>
<td>RFC-2026-003</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-009</td>
<td>XIG</td>
<td>Sistema operativo</td>
<td>Alta</td>
<td>2026-01-10</td>
<td>2026-02-09</td>
<td>2026-01-13</td>
<td>RFC-2026-005</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-010</td>
<td>IAM</td>
<td>Sistema operativo</td>
<td>Crítica</td>
<td>2026-01-12</td>
<td>2026-01-19</td>
<td>2026-01-14</td>
<td>RFC-2026-006</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-011</td>
<td>XIG</td>
<td>Servidor de aplicaciones</td>
<td>Crítica</td>
<td>2026-01-12</td>
<td>2026-01-19</td>
<td>2026-01-13</td>
<td>RFC-2026-005</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-012</td>
<td>MDR</td>
<td>Base de datos</td>
<td>Alta</td>
<td>2026-01-13</td>
<td>2026-02-12</td>
<td>2026-01-21</td>
<td>RFC-2026-012</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-013</td>
<td>OPC</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-01-14</td>
<td>2026-02-13</td>
<td>2026-01-22</td>
<td>RFC-2026-013</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-014</td>
<td>MPS</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-01-14</td>
<td>2026-04-14</td>
<td>2026-02-24</td>
<td>RFC-2026-053</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-015</td>
<td>RMG</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-01-15</td>
<td>2026-04-15</td>
<td>2026-01-23</td>
<td>RFC-2026-014</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-016</td>
<td>SLM</td>
<td>Biblioteca TLS</td>
<td>Crítica</td>
<td>2026-01-15</td>
<td>2026-01-22</td>
<td>2026-01-22</td>
<td>RFC-2026-011</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-017</td>
<td>C2L</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-01-17</td>
<td>2026-04-17</td>
<td>2026-03-02</td>
<td>RFC-2026-058</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-018</td>
<td>TLM</td>
<td>Servicio de directorio</td>
<td>Media</td>
<td>2026-01-17</td>
<td>2026-04-17</td>
<td>2026-03-23</td>
<td>RFC-2026-085</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-019</td>
<td>C2L</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-01-17</td>
<td>2026-04-17</td>
<td>2026-01-26</td>
<td>RFC-2026-015</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-020</td>
<td>SLM</td>
<td>Servidor de aplicaciones</td>
<td>Crítica</td>
<td>2026-01-19</td>
<td>2026-01-26</td>
<td>Pendiente</td>
<td>—</td>
<td>No</td>
<td>EXC-024</td>
</tr>
<tr>
<td>VUL-2026-021</td>
<td>SLM</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-01-20</td>
<td>2026-04-20</td>
<td>2026-02-05</td>
<td>RFC-2026-056</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-022</td>
<td>XIG</td>
<td>Firmware del módem</td>
<td>Media</td>
<td>2026-01-21</td>
<td>2026-04-21</td>
<td>2026-01-27</td>
<td>RFC-2026-017</td>
<td>No</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-023</td>
<td>C2L</td>
<td>Base de datos</td>
<td>Crítica</td>
<td>2026-01-21</td>
<td>2026-01-28</td>
<td>2026-01-26</td>
<td>RFC-2026-015</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-024</td>
<td>RMG</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-01-22</td>
<td>2026-04-22</td>
<td>2026-01-23</td>
<td>RFC-2026-014</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-025</td>
<td>C2L</td>
<td>Hipervisor</td>
<td>Alta</td>
<td>2026-01-23</td>
<td>2026-02-22</td>
<td>2026-02-02</td>
<td>RFC-2026-025</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-026</td>
<td>C2L</td>
<td>Firmware del módem</td>
<td>Media</td>
<td>2026-01-25</td>
<td>2026-04-25</td>
<td>2026-02-16</td>
<td>RFC-2026-043</td>
<td>Sí</td>
<td>—</td>
</tr>
</table>

<!-- página 3 -->

REG-VUL-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Sistema</th>
<th>Componente</th>
<th>Severidad</th>
<th>Detección</th>
<th>Fecha límite</th>
<th>Corrección</th>
<th>Cambio</th>
<th>Verificada</th>
<th>Excepción</th>
</tr>
<tr>
<td>VUL-2026-027</td>
<td>XIG</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-01-25</td>
<td>2026-04-25</td>
<td>2026-01-27</td>
<td>RFC-2026-017</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-028</td>
<td>TLM</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-01-26</td>
<td>2026-04-26</td>
<td>2026-01-11</td>
<td>RFC-2026-002</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-029</td>
<td>SUS</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-01-26</td>
<td>2026-04-26</td>
<td>2026-04-10</td>
<td>RFC-2026-105</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-030</td>
<td>C2L</td>
<td>Biblioteca TLS</td>
<td>Crítica</td>
<td>2026-01-26</td>
<td>2026-04-26</td>
<td>2026-04-16</td>
<td>RFC-2026-117</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-031</td>
<td>XIG</td>
<td>Componente de terceros</td>
<td>Alta</td>
<td>2026-01-26</td>
<td>2026-02-25</td>
<td>2026-03-23</td>
<td>RFC-2026-083</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-032</td>
<td>SLM</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-01-27</td>
<td>2026-04-27</td>
<td>2026-02-26</td>
<td>RFC-2026-057</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-033</td>
<td>XIG</td>
<td>Firmware del módem</td>
<td>Alta</td>
<td>2026-01-27</td>
<td>2026-02-26</td>
<td>2026-02-10</td>
<td>RFC-2026-038</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-034</td>
<td>IAM</td>
<td>Sistema operativo</td>
<td>Alta</td>
<td>2026-01-27</td>
<td>2026-02-26</td>
<td>Pendiente</td>
<td>—</td>
<td>No</td>
<td>EXC-989</td>
</tr>
<tr>
<td>VUL-2026-035</td>
<td>IAM</td>
<td>Agente de monitorización</td>
<td>Crítica</td>
<td>2026-01-28</td>
<td>2026-02-04</td>
<td>2026-02-04</td>
<td>RFC-2026-027</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-036</td>
<td>TLM</td>
<td>Hipervisor</td>
<td>Crítica</td>
<td>2026-01-29</td>
<td>2026-02-05</td>
<td>2026-02-02</td>
<td>RFC-2026-021</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-037</td>
<td>SUS</td>
<td>Firmware del módem</td>
<td>Media</td>
<td>2026-01-30</td>
<td>2026-04-30</td>
<td>2026-02-06</td>
<td>RFC-2026-028</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-038</td>
<td>IAM</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-01-30</td>
<td>2026-04-30</td>
<td>2026-02-11</td>
<td>RFC-2026-033</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-039</td>
<td>MPS</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-01-31</td>
<td>2026-05-01</td>
<td>2026-04-14</td>
<td>RFC-2026-112</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-040</td>
<td>MPS</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-01-31</td>
<td>2026-05-01</td>
<td>2026-03-31</td>
<td>RFC-2026-094</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-041</td>
<td>OPC</td>
<td>Componente de terceros</td>
<td>Crítica</td>
<td>2026-02-01</td>
<td>2026-02-08</td>
<td>2026-02-05</td>
<td>RFC-2026-026</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-042</td>
<td>SUS</td>
<td>Hipervisor</td>
<td>Alta</td>
<td>2026-02-01</td>
<td>2026-03-03</td>
<td>2026-02-06</td>
<td>RFC-2026-028</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-043</td>
<td>TLM</td>
<td>Servicio de directorio</td>
<td>Media</td>
<td>2026-02-02</td>
<td>2026-05-03</td>
<td>2026-03-30</td>
<td>RFC-2026-092</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-044</td>
<td>OPC</td>
<td>Componente de terceros</td>
<td>Crítica</td>
<td>2026-02-03</td>
<td>2026-02-10</td>
<td>2026-02-17</td>
<td>RFC-2026-046</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-045</td>
<td>OPC</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-02-05</td>
<td>2026-03-07</td>
<td>2026-02-19</td>
<td>RFC-2026-047</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-046</td>
<td>C2L</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-02-05</td>
<td>2026-03-07</td>
<td>2026-02-09</td>
<td>RFC-2026-032</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-047</td>
<td>RMG</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-02-05</td>
<td>2026-05-06</td>
<td>2026-02-27</td>
<td>RFC-2026-054</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-048</td>
<td>XIG</td>
<td>Agente de monitorización</td>
<td>Alta</td>
<td>2026-02-06</td>
<td>2026-03-08</td>
<td>2026-02-17</td>
<td>RFC-2026-048</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-049</td>
<td>MPS</td>
<td>Servicio de directorio</td>
<td>Alta</td>
<td>2026-02-06</td>
<td>2026-03-08</td>
<td>2026-02-17</td>
<td>RFC-2026-045</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-050</td>
<td>MDR</td>
<td>Base de datos</td>
<td>Alta</td>
<td>2026-02-06</td>
<td>2026-03-08</td>
<td>2026-02-11</td>
<td>RFC-2026-036</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-051</td>
<td>MPS</td>
<td>Hipervisor</td>
<td>Crítica</td>
<td>2026-02-06</td>
<td>2026-02-13</td>
<td>2026-02-10</td>
<td>RFC-2026-037</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-052</td>
<td>IAM</td>
<td>Componente de terceros</td>
<td>Alta</td>
<td>2026-02-06</td>
<td>2026-03-08</td>
<td>2026-02-25</td>
<td>RFC-2026-055</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-053</td>
<td>TLM</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-02-06</td>
<td>2026-05-07</td>
<td>2026-03-09</td>
<td>RFC-2026-066</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-054</td>
<td>TLM</td>
<td>Servicio de directorio</td>
<td>Media</td>
<td>2026-02-07</td>
<td>2026-05-08</td>
<td>2026-03-09</td>
<td>RFC-2026-066</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-055</td>
<td>MDR</td>
<td>Agente de monitorización</td>
<td>Alta</td>
<td>2026-02-08</td>
<td>2026-03-10</td>
<td>2026-02-18</td>
<td>RFC-2026-049</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-056</td>
<td>SUS</td>
<td>Agente de monitorización</td>
<td>Alta</td>
<td>2026-02-09</td>
<td>2026-03-11</td>
<td>2026-02-13</td>
<td>RFC-2026-035</td>
<td>Sí</td>
<td>—</td>
</tr>
</table>

<!-- página 4 -->

REG-VUL-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Sistema</th>
<th>Componente</th>
<th>Severidad</th>
<th>Detección</th>
<th>Fecha límite</th>
<th>Corrección</th>
<th>Cambio</th>
<th>Verificada</th>
<th>Excepción</th>
</tr>
<tr>
<td>VUL-2026-057</td>
<td>XIG</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-02-10</td>
<td>2026-05-11</td>
<td>2026-03-17</td>
<td>RFC-2026-077</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-058</td>
<td>SLM</td>
<td>Base de datos</td>
<td>Alta</td>
<td>2026-02-11</td>
<td>2026-03-13</td>
<td>2026-02-26</td>
<td>RFC-2026-057</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-059</td>
<td>RMG</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-02-11</td>
<td>2026-05-12</td>
<td>2026-04-24</td>
<td>RFC-2026-125</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-060</td>
<td>TLM</td>
<td>Base de datos</td>
<td>Alta</td>
<td>2026-02-11</td>
<td>2026-03-13</td>
<td>2026-02-23</td>
<td>RFC-2026-052</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-061</td>
<td>SUS</td>
<td>Sistema operativo</td>
<td>Crítica</td>
<td>2026-02-12</td>
<td>2026-02-19</td>
<td>2026-02-13</td>
<td>RFC-2026-035</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-062</td>
<td>MDR</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-02-12</td>
<td>2026-05-13</td>
<td>2026-04-01</td>
<td>RFC-2026-093</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-063</td>
<td>OPC</td>
<td>Sistema operativo</td>
<td>Alta</td>
<td>2026-02-12</td>
<td>2026-03-14</td>
<td>2026-02-19</td>
<td>RFC-2026-047</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-064</td>
<td>SUS</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-02-12</td>
<td>2026-05-13</td>
<td>2026-04-10</td>
<td>RFC-2026-105</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-065</td>
<td>RMG</td>
<td>Hipervisor</td>
<td>Crítica</td>
<td>2026-02-13</td>
<td>2026-02-20</td>
<td>2026-02-20</td>
<td>RFC-2026-050</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-066</td>
<td>XIG</td>
<td>Sistema operativo</td>
<td>Crítica</td>
<td>2026-02-15</td>
<td>2026-02-22</td>
<td>2026-02-17</td>
<td>RFC-2026-048</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-067</td>
<td>XIG</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-02-15</td>
<td>2026-03-17</td>
<td>2026-03-03</td>
<td>RFC-2026-089</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-068</td>
<td>OPC</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-02-15</td>
<td>2026-05-16</td>
<td>2026-04-09</td>
<td>RFC-2026-109</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-069</td>
<td>SLM</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-02-15</td>
<td>2026-05-16</td>
<td>2026-04-09</td>
<td>RFC-2026-106</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-070</td>
<td>MDR</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-02-17</td>
<td>2026-05-18</td>
<td>2026-04-01</td>
<td>RFC-2026-093</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-071</td>
<td>C2L</td>
<td>Hipervisor</td>
<td>Crítica</td>
<td>2026-02-17</td>
<td>2026-02-24</td>
<td>2026-04-19</td>
<td>RFC-2026-119</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-072</td>
<td>MDR</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-02-17</td>
<td>2026-05-18</td>
<td>2026-04-08</td>
<td>RFC-2026-103</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-073</td>
<td>XIG</td>
<td>Hipervisor</td>
<td>Media</td>
<td>2026-02-18</td>
<td>2026-05-19</td>
<td>2026-03-31</td>
<td>RFC-2026-095</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-074</td>
<td>MDR</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-02-18</td>
<td>2026-03-20</td>
<td>2026-03-11</td>
<td>RFC-2026-071</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-075</td>
<td>OPC</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-02-20</td>
<td>2026-05-21</td>
<td>2026-08-27</td>
<td>RFC-2026-228</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-076</td>
<td>IAM</td>
<td>Hipervisor</td>
<td>Crítica</td>
<td>2026-02-21</td>
<td>2026-02-28</td>
<td>2026-02-25</td>
<td>RFC-2026-055</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-077</td>
<td>RMG</td>
<td>Firmware del módem</td>
<td>Media</td>
<td>2026-02-21</td>
<td>2026-05-22</td>
<td>2026-03-20</td>
<td>RFC-2026-082</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-078</td>
<td>IAM</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-02-23</td>
<td>2026-03-25</td>
<td>2026-02-25</td>
<td>RFC-2026-055</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-079</td>
<td>TLM</td>
<td>Hipervisor</td>
<td>Media</td>
<td>2026-02-23</td>
<td>2026-05-24</td>
<td>2026-03-09</td>
<td>RFC-2026-066</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-080</td>
<td>MDR</td>
<td>Componente de terceros</td>
<td>Alta</td>
<td>2026-02-25</td>
<td>2026-03-27</td>
<td>Pendiente</td>
<td>—</td>
<td>No</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-081</td>
<td>XIG</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-02-25</td>
<td>2026-05-26</td>
<td>2026-05-05</td>
<td>RFC-2026-139</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-082</td>
<td>OPC</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-02-26</td>
<td>2026-05-27</td>
<td>2026-04-23</td>
<td>RFC-2026-124</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-083</td>
<td>TLM</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-02-26</td>
<td>2026-05-27</td>
<td>2026-05-11</td>
<td>RFC-2026-147</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-084</td>
<td>MDR</td>
<td>Hipervisor</td>
<td>Crítica</td>
<td>2026-02-27</td>
<td>2026-03-06</td>
<td>2026-03-04</td>
<td>RFC-2026-061</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-085</td>
<td>IAM</td>
<td>Servicio de directorio</td>
<td>Alta</td>
<td>2026-02-27</td>
<td>2026-03-29</td>
<td>2026-03-18</td>
<td>RFC-2026-079</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-086</td>
<td>MPS</td>
<td>Servicio de directorio</td>
<td>Crítica</td>
<td>2026-03-01</td>
<td>2026-03-08</td>
<td>2026-03-03</td>
<td>RFC-2026-059</td>
<td>Sí</td>
<td>—</td>
</tr>
</table>

<!-- página 5 -->

REG-VUL-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Sistema</th>
<th>Componente</th>
<th>Severidad</th>
<th>Detección</th>
<th>Fecha límite</th>
<th>Corrección</th>
<th>Cambio</th>
<th>Verificada</th>
<th>Excepción</th>
</tr>
<tr>
<td>VUL-2026-087</td>
<td>C2L</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-03-01</td>
<td>2026-05-30</td>
<td>2026-03-30</td>
<td>RFC-2026-982</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-088</td>
<td>C2L</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-03-03</td>
<td>2026-04-02</td>
<td>2026-03-09</td>
<td>RFC-2026-067</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-089</td>
<td>IAM</td>
<td>Base de datos</td>
<td>Alta</td>
<td>2026-03-03</td>
<td>2026-04-02</td>
<td>2026-03-04</td>
<td>RFC-2026-063</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-090</td>
<td>OPC</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-03-03</td>
<td>2026-06-01</td>
<td>2026-03-26</td>
<td>RFC-2026-087</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-091</td>
<td>OPC</td>
<td>Componente de terceros</td>
<td>Crítica</td>
<td>2026-03-04</td>
<td>2026-03-11</td>
<td>2026-03-05</td>
<td>RFC-2026-064</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-092</td>
<td>MPS</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-03-06</td>
<td>2026-06-04</td>
<td>2026-03-10</td>
<td>RFC-2026-073</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-093</td>
<td>C2L</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-03-06</td>
<td>2026-04-05</td>
<td>2026-03-23</td>
<td>RFC-2026-084</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-094</td>
<td>XIG</td>
<td>Componente de terceros</td>
<td>Crítica</td>
<td>2026-03-07</td>
<td>2026-03-14</td>
<td>2026-03-10</td>
<td>RFC-2026-070</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-095</td>
<td>SLM</td>
<td>Servidor de aplicaciones</td>
<td>Crítica</td>
<td>2026-03-07</td>
<td>2026-03-14</td>
<td>2026-03-12</td>
<td>RFC-2026-074</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-096</td>
<td>C2L</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-03-09</td>
<td>2026-06-07</td>
<td>2026-03-23</td>
<td>RFC-2026-084</td>
<td>No</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-097</td>
<td>SUS</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-03-09</td>
<td>2026-04-08</td>
<td>2026-03-13</td>
<td>RFC-2026-075</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-098</td>
<td>XIG</td>
<td>Agente de monitorización</td>
<td>Crítica</td>
<td>2026-03-10</td>
<td>2026-03-17</td>
<td>2026-03-17</td>
<td>RFC-2026-077</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-099</td>
<td>RMG</td>
<td>Firmware del módem</td>
<td>Alta</td>
<td>2026-03-11</td>
<td>2026-04-10</td>
<td>2026-03-20</td>
<td>RFC-2026-082</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-100</td>
<td>TLM</td>
<td>Servidor de aplicaciones</td>
<td>Crítica</td>
<td>2026-03-11</td>
<td>2026-03-18</td>
<td>2026-03-16</td>
<td>RFC-2026-078</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-101</td>
<td>OPC</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-03-12</td>
<td>2026-04-11</td>
<td>Pendiente</td>
<td>—</td>
<td>No</td>
<td>EXC-038</td>
</tr>
<tr>
<td>VUL-2026-102</td>
<td>OPC</td>
<td>Sistema operativo</td>
<td>Alta</td>
<td>2026-03-13</td>
<td>2026-04-12</td>
<td>2026-03-19</td>
<td>RFC-2026-080</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-103</td>
<td>XIG</td>
<td>Componente de terceros</td>
<td>Alta</td>
<td>2026-03-14</td>
<td>2026-04-13</td>
<td>2026-03-24</td>
<td>RFC-2026-086</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-104</td>
<td>IAM</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-03-14</td>
<td>2026-04-13</td>
<td>2026-03-18</td>
<td>RFC-2026-079</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-105</td>
<td>XIG</td>
<td>Base de datos</td>
<td>Alta</td>
<td>2026-03-14</td>
<td>2026-04-13</td>
<td>2026-03-24</td>
<td>RFC-2026-086</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-106</td>
<td>C2L</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-03-14</td>
<td>2026-06-12</td>
<td>2026-04-13</td>
<td>RFC-2026-110</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-107</td>
<td>MPS</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-03-15</td>
<td>2026-06-13</td>
<td>2026-05-26</td>
<td>RFC-2026-168</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-108</td>
<td>RMG</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-03-16</td>
<td>2026-06-14</td>
<td>2026-04-17</td>
<td>RFC-2026-116</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-109</td>
<td>MPS</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-03-16</td>
<td>2026-06-14</td>
<td>2026-03-31</td>
<td>RFC-2026-094</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-110</td>
<td>OPC</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-03-16</td>
<td>2026-06-14</td>
<td>2026-05-07</td>
<td>RFC-2026-141</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-111</td>
<td>TLM</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-03-17</td>
<td>2026-06-15</td>
<td>2026-04-06</td>
<td>RFC-2026-100</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-112</td>
<td>C2L</td>
<td>Agente de monitorización</td>
<td>Alta</td>
<td>2026-03-18</td>
<td>2026-04-17</td>
<td>2026-04-06</td>
<td>RFC-2026-101</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-113</td>
<td>MDR</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-03-18</td>
<td>2026-06-16</td>
<td>2026-04-22</td>
<td>RFC-2026-120</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-114</td>
<td>SLM</td>
<td>Hipervisor</td>
<td>Alta</td>
<td>2026-03-20</td>
<td>2026-04-19</td>
<td>Pendiente</td>
<td>—</td>
<td>No</td>
<td>EXC-042</td>
</tr>
<tr>
<td>VUL-2026-115</td>
<td>OPC</td>
<td>Servicio de directorio</td>
<td>Crítica</td>
<td>2026-03-21</td>
<td>2026-03-28</td>
<td>2026-03-26</td>
<td>RFC-2026-087</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-116</td>
<td>IAM</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-03-22</td>
<td>2026-06-20</td>
<td>2026-05-06</td>
<td>RFC-2026-140</td>
<td>Sí</td>
<td>—</td>
</tr>
</table>

<!-- página 6 -->

REG-VUL-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Sistema</th>
<th>Componente</th>
<th>Severidad</th>
<th>Detección</th>
<th>Fecha límite</th>
<th>Corrección</th>
<th>Cambio</th>
<th>Verificada</th>
<th>Excepción</th>
</tr>
<tr>
<td>VUL-2026-117</td>
<td>XIG</td>
<td>Firmware del módem</td>
<td>Alta</td>
<td>2026-03-22</td>
<td>2026-04-21</td>
<td>2026-03-31</td>
<td>RFC-2026-095</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-118</td>
<td>C2L</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-03-23</td>
<td>2026-04-22</td>
<td>2026-04-06</td>
<td>RFC-2026-101</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-119</td>
<td>RMG</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-03-24</td>
<td>2026-06-22</td>
<td>2026-04-10</td>
<td>RFC-2026-104</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-120</td>
<td>SLM</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-03-27</td>
<td>2026-06-25</td>
<td>2026-05-14</td>
<td>RFC-2026-154</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-121</td>
<td>XIG</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-03-27</td>
<td>2026-06-25</td>
<td>2026-04-21</td>
<td>RFC-2026-123</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-122</td>
<td>RMG</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-03-28</td>
<td>2026-04-27</td>
<td>2026-04-03</td>
<td>RFC-2026-099</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-123</td>
<td>SUS</td>
<td>Firmware del módem</td>
<td>Crítica</td>
<td>2026-03-28</td>
<td>2026-04-04</td>
<td>2026-04-03</td>
<td>RFC-2026-096</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-124</td>
<td>XIG</td>
<td>Firmware del módem</td>
<td>Crítica</td>
<td>2026-03-28</td>
<td>2026-04-04</td>
<td>2026-03-31</td>
<td>RFC-2026-095</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-125</td>
<td>SLM</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-03-28</td>
<td>2026-06-26</td>
<td>2026-04-02</td>
<td>RFC-2026-098</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-126</td>
<td>RMG</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-03-29</td>
<td>2026-06-27</td>
<td>2026-06-05</td>
<td>RFC-2026-181</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-127</td>
<td>XIG</td>
<td>Biblioteca TLS</td>
<td>Crítica</td>
<td>2026-03-30</td>
<td>2026-04-06</td>
<td>2026-03-31</td>
<td>RFC-2026-095</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-128</td>
<td>IAM</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-03-31</td>
<td>2026-06-29</td>
<td>2026-06-10</td>
<td>RFC-2026-182</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-129</td>
<td>C2L</td>
<td>Hipervisor</td>
<td>Crítica</td>
<td>2026-04-01</td>
<td>2026-04-08</td>
<td>2026-04-06</td>
<td>RFC-2026-101</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-130</td>
<td>MPS</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-04-01</td>
<td>2026-06-30</td>
<td>Pendiente</td>
<td>—</td>
<td>No</td>
<td>EXC-049</td>
</tr>
<tr>
<td>VUL-2026-131</td>
<td>XIG</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-04-03</td>
<td>2026-07-02</td>
<td>2026-06-16</td>
<td>RFC-2026-187</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-132</td>
<td>MDR</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-04-03</td>
<td>2026-07-02</td>
<td>2026-05-13</td>
<td>RFC-2026-150</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-133</td>
<td>C2L</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-04-04</td>
<td>2026-07-03</td>
<td>2026-05-25</td>
<td>RFC-2026-162</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-134</td>
<td>IAM</td>
<td>Componente de terceros</td>
<td>Crítica</td>
<td>2026-04-05</td>
<td>2026-04-12</td>
<td>2026-04-08</td>
<td>RFC-2026-102</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-135</td>
<td>SLM</td>
<td>Biblioteca TLS</td>
<td>Crítica</td>
<td>2026-04-06</td>
<td>2026-04-13</td>
<td>2026-04-09</td>
<td>RFC-2026-106</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-136</td>
<td>SUS</td>
<td>Hipervisor</td>
<td>Crítica</td>
<td>2026-04-06</td>
<td>2026-04-13</td>
<td>2026-04-10</td>
<td>RFC-2026-105</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-137</td>
<td>IAM</td>
<td>Servicio de directorio</td>
<td>Alta</td>
<td>2026-04-08</td>
<td>2026-05-08</td>
<td>2026-04-15</td>
<td>RFC-2026-111</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-138</td>
<td>C2L</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-04-08</td>
<td>2026-07-07</td>
<td>2026-05-04</td>
<td>RFC-2026-138</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-139</td>
<td>RMG</td>
<td>Sistema operativo</td>
<td>Alta</td>
<td>2026-04-08</td>
<td>2026-05-08</td>
<td>2026-04-17</td>
<td>RFC-2026-116</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-140</td>
<td>C2L</td>
<td>Hipervisor</td>
<td>Media</td>
<td>2026-04-08</td>
<td>2026-07-07</td>
<td>2026-06-01</td>
<td>RFC-2026-175</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-141</td>
<td>RMG</td>
<td>Servicio de directorio</td>
<td>Media</td>
<td>2026-04-09</td>
<td>2026-07-08</td>
<td>2026-05-01</td>
<td>RFC-2026-135</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-142</td>
<td>MDR</td>
<td>Servicio de directorio</td>
<td>Alta</td>
<td>2026-04-09</td>
<td>2026-05-09</td>
<td>2026-04-29</td>
<td>RFC-2026-129</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-143</td>
<td>SLM</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-04-10</td>
<td>2026-07-09</td>
<td>Pendiente</td>
<td>—</td>
<td>No</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-144</td>
<td>XIG</td>
<td>Firmware del módem</td>
<td>Crítica</td>
<td>2026-04-10</td>
<td>2026-04-17</td>
<td>2026-04-14</td>
<td>RFC-2026-114</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-145</td>
<td>OPC</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-04-12</td>
<td>2026-07-11</td>
<td>2026-04-16</td>
<td>RFC-2026-113</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-146</td>
<td>IAM</td>
<td>Componente de terceros</td>
<td>Crítica</td>
<td>2026-04-13</td>
<td>2026-04-20</td>
<td>2026-04-15</td>
<td>RFC-2026-111</td>
<td>Sí</td>
<td>—</td>
</tr>
</table>

<!-- página 7 -->

REG-VUL-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Sistema</th>
<th>Componente</th>
<th>Severidad</th>
<th>Detección</th>
<th>Fecha límite</th>
<th>Corrección</th>
<th>Cambio</th>
<th>Verificada</th>
<th>Excepción</th>
</tr>
<tr>
<td>VUL-2026-147</td>
<td>SUS</td>
<td>Sistema operativo</td>
<td>Alta</td>
<td>2026-04-13</td>
<td>2026-05-13</td>
<td>2026-05-01</td>
<td>RFC-2026-136</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-148</td>
<td>RMG</td>
<td>Biblioteca TLS</td>
<td>Crítica</td>
<td>2026-04-13</td>
<td>2026-04-20</td>
<td>2026-04-17</td>
<td>RFC-2026-116</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-149</td>
<td>RMG</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-04-14</td>
<td>2026-07-13</td>
<td>2026-06-05</td>
<td>RFC-2026-181</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-150</td>
<td>TLM</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-04-16</td>
<td>2026-05-16</td>
<td>2026-04-27</td>
<td>RFC-2026-130</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-151</td>
<td>IAM</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-04-16</td>
<td>2026-07-15</td>
<td>2026-05-27</td>
<td>RFC-2026-166</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-152</td>
<td>SLM</td>
<td>Hipervisor</td>
<td>Media</td>
<td>2026-04-16</td>
<td>2026-07-15</td>
<td>2026-06-18</td>
<td>RFC-2026-191</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-153</td>
<td>SUS</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-04-17</td>
<td>2026-07-16</td>
<td>2026-05-15</td>
<td>RFC-2026-153</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-154</td>
<td>TLM</td>
<td>Servicio de directorio</td>
<td>Crítica</td>
<td>2026-04-18</td>
<td>2026-04-25</td>
<td>2026-04-20</td>
<td>RFC-2026-121</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-155</td>
<td>OPC</td>
<td>Hipervisor</td>
<td>Crítica</td>
<td>2026-04-19</td>
<td>2026-04-26</td>
<td>2026-04-23</td>
<td>RFC-2026-124</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-156</td>
<td>OPC</td>
<td>Hipervisor</td>
<td>Alta</td>
<td>2026-04-20</td>
<td>2026-05-20</td>
<td>2026-04-30</td>
<td>RFC-2026-132</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-157</td>
<td>OPC</td>
<td>Sistema operativo</td>
<td>Alta</td>
<td>2026-04-20</td>
<td>2026-05-20</td>
<td>2026-04-30</td>
<td>RFC-2026-132</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-158</td>
<td>MDR</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-04-21</td>
<td>2026-07-20</td>
<td>2026-06-17</td>
<td>RFC-2026-192</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-159</td>
<td>MDR</td>
<td>Componente de terceros</td>
<td>Crítica</td>
<td>2026-04-21</td>
<td>2026-04-28</td>
<td>2026-04-22</td>
<td>RFC-2026-120</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-160</td>
<td>IAM</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-04-22</td>
<td>2026-07-21</td>
<td>2026-05-13</td>
<td>RFC-2026-149</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-161</td>
<td>XIG</td>
<td>Servicio de directorio</td>
<td>Media</td>
<td>2026-04-24</td>
<td>2026-07-23</td>
<td>2026-05-26</td>
<td>RFC-2026-170</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-162</td>
<td>MDR</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-04-24</td>
<td>2026-07-23</td>
<td>2026-06-10</td>
<td>RFC-2026-185</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-163</td>
<td>XIG</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-04-25</td>
<td>2026-07-24</td>
<td>2026-07-07</td>
<td>RFC-2026-205</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-164</td>
<td>SLM</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-04-25</td>
<td>2026-05-25</td>
<td>2026-04-30</td>
<td>RFC-2026-133</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-165</td>
<td>SLM</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-04-26</td>
<td>2026-07-25</td>
<td>2026-04-30</td>
<td>RFC-2026-133</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-166</td>
<td>XIG</td>
<td>Firmware del módem</td>
<td>Crítica</td>
<td>2026-04-28</td>
<td>2026-05-05</td>
<td>2026-05-05</td>
<td>RFC-2026-139</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-167</td>
<td>RMG</td>
<td>Hipervisor</td>
<td>Alta</td>
<td>2026-04-28</td>
<td>2026-05-28</td>
<td>2026-05-08</td>
<td>RFC-2026-143</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-168</td>
<td>C2L</td>
<td>Firmware del módem</td>
<td>Media</td>
<td>2026-04-29</td>
<td>2026-07-28</td>
<td>2026-05-18</td>
<td>RFC-2026-155</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-169</td>
<td>MPS</td>
<td>Hipervisor</td>
<td>Alta</td>
<td>2026-04-29</td>
<td>2026-05-29</td>
<td>2026-05-19</td>
<td>RFC-2026-160</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-170</td>
<td>C2L</td>
<td>Agente de monitorización</td>
<td>Crítica</td>
<td>2026-04-29</td>
<td>2026-05-06</td>
<td>2026-05-04</td>
<td>RFC-2026-138</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-171</td>
<td>MDR</td>
<td>Sistema operativo</td>
<td>Alta</td>
<td>2026-04-29</td>
<td>2026-05-29</td>
<td>2026-05-13</td>
<td>RFC-2026-150</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-172</td>
<td>IAM</td>
<td>Firmware del módem</td>
<td>Media</td>
<td>2026-04-29</td>
<td>2026-07-28</td>
<td>2026-06-17</td>
<td>RFC-2026-188</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-173</td>
<td>SUS</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-04-30</td>
<td>2026-07-29</td>
<td>2026-05-08</td>
<td>RFC-2026-144</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-174</td>
<td>C2L</td>
<td>Servicio de directorio</td>
<td>Media</td>
<td>2026-04-30</td>
<td>2026-07-29</td>
<td>2026-05-18</td>
<td>RFC-2026-155</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-175</td>
<td>MDR</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-04-30</td>
<td>2026-07-29</td>
<td>2026-07-15</td>
<td>RFC-2026-209</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-176</td>
<td>XIG</td>
<td>Servidor de aplicaciones</td>
<td>Crítica</td>
<td>2026-05-01</td>
<td>2026-05-08</td>
<td>2026-05-05</td>
<td>RFC-2026-139</td>
<td>Sí</td>
<td>—</td>
</tr>
</table>

<!-- página 8 -->

REG-VUL-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Sistema</th>
<th>Componente</th>
<th>Severidad</th>
<th>Detección</th>
<th>Fecha límite</th>
<th>Corrección</th>
<th>Cambio</th>
<th>Verificada</th>
<th>Excepción</th>
</tr>
<tr>
<td>VUL-2026-177</td>
<td>XIG</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-05-02</td>
<td>2026-07-31</td>
<td>2026-07-07</td>
<td>RFC-2026-205</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-178</td>
<td>MPS</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-05-04</td>
<td>2026-06-03</td>
<td>2026-05-12</td>
<td>RFC-2026-151</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-179</td>
<td>OPC</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-05-06</td>
<td>2026-06-05</td>
<td>2026-05-14</td>
<td>RFC-2026-152</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-180</td>
<td>RMG</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-05-06</td>
<td>2026-06-05</td>
<td>2026-05-08</td>
<td>RFC-2026-143</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-181</td>
<td>MDR</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-05-08</td>
<td>2026-06-07</td>
<td>2026-05-13</td>
<td>RFC-2026-150</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-182</td>
<td>C2L</td>
<td>Biblioteca TLS</td>
<td>Crítica</td>
<td>2026-05-08</td>
<td>2026-05-15</td>
<td>2026-05-11</td>
<td>RFC-2026-145</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-183</td>
<td>IAM</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-05-09</td>
<td>2026-08-07</td>
<td>2026-06-10</td>
<td>RFC-2026-182</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-184</td>
<td>TLM</td>
<td>Servicio de directorio</td>
<td>Alta</td>
<td>2026-05-09</td>
<td>2026-06-08</td>
<td>2026-05-25</td>
<td>RFC-2026-165</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-185</td>
<td>IAM</td>
<td>Servicio de directorio</td>
<td>Alta</td>
<td>2026-05-09</td>
<td>2026-06-08</td>
<td>2026-05-20</td>
<td>RFC-2026-159</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-186</td>
<td>IAM</td>
<td>Hipervisor</td>
<td>Media</td>
<td>2026-05-10</td>
<td>2026-08-08</td>
<td>2026-06-17</td>
<td>RFC-2026-188</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-187</td>
<td>RMG</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-05-10</td>
<td>2026-08-08</td>
<td>2026-05-15</td>
<td>RFC-2026-148</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-188</td>
<td>IAM</td>
<td>Firmware del módem</td>
<td>Media</td>
<td>2026-05-10</td>
<td>2026-08-08</td>
<td>2026-06-24</td>
<td>RFC-2026-193</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-189</td>
<td>RMG</td>
<td>Hipervisor</td>
<td>Media</td>
<td>2026-05-11</td>
<td>2026-08-09</td>
<td>2026-05-15</td>
<td>RFC-2026-148</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-190</td>
<td>TLM</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-05-11</td>
<td>2026-08-09</td>
<td>2026-06-22</td>
<td>RFC-2026-196</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-191</td>
<td>IAM</td>
<td>Hipervisor</td>
<td>Media</td>
<td>2026-05-11</td>
<td>2026-08-09</td>
<td>2026-05-13</td>
<td>RFC-2026-149</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-192</td>
<td>OPC</td>
<td>Servicio de directorio</td>
<td>Media</td>
<td>2026-05-12</td>
<td>2026-08-10</td>
<td>2026-05-28</td>
<td>RFC-2026-172</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-193</td>
<td>SLM</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-05-14</td>
<td>2026-08-12</td>
<td>2026-06-11</td>
<td>RFC-2026-184</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-194</td>
<td>OPC</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-05-14</td>
<td>2026-06-13</td>
<td>2026-05-28</td>
<td>RFC-2026-172</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-195</td>
<td>TLM</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-05-16</td>
<td>2026-08-14</td>
<td>2026-06-22</td>
<td>RFC-2026-196</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-196</td>
<td>SLM</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-05-16</td>
<td>2026-06-15</td>
<td>2026-05-28</td>
<td>RFC-2026-173</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-197</td>
<td>C2L</td>
<td>Biblioteca TLS</td>
<td>Alta</td>
<td>2026-05-16</td>
<td>2026-06-15</td>
<td>2026-05-25</td>
<td>RFC-2026-162</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-198</td>
<td>C2L</td>
<td>Biblioteca TLS</td>
<td>Crítica</td>
<td>2026-05-16</td>
<td>2026-05-23</td>
<td>2026-05-18</td>
<td>RFC-2026-155</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-199</td>
<td>MPS</td>
<td>Agente de monitorización</td>
<td>Media</td>
<td>2026-05-17</td>
<td>2026-08-15</td>
<td>2026-07-28</td>
<td>RFC-2026-219</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-200</td>
<td>XIG</td>
<td>Sistema operativo</td>
<td>Alta</td>
<td>2026-05-18</td>
<td>2026-06-17</td>
<td>2026-06-02</td>
<td>RFC-2026-177</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-201</td>
<td>TLM</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-05-18</td>
<td>2026-08-16</td>
<td>2026-06-15</td>
<td>RFC-2026-186</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-202</td>
<td>IAM</td>
<td>Servidor de aplicaciones</td>
<td>Crítica</td>
<td>2026-05-19</td>
<td>2026-05-26</td>
<td>2026-05-20</td>
<td>RFC-2026-159</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-203</td>
<td>C2L</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-05-20</td>
<td>2026-08-18</td>
<td>2026-07-06</td>
<td>RFC-2026-203</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-204</td>
<td>TLM</td>
<td>Servicio de directorio</td>
<td>Media</td>
<td>2026-05-20</td>
<td>2026-08-18</td>
<td>Pendiente</td>
<td>—</td>
<td>No</td>
<td>EXC-060</td>
</tr>
<tr>
<td>VUL-2026-205</td>
<td>SUS</td>
<td>Firmware del módem</td>
<td>Media</td>
<td>2026-05-21</td>
<td>2026-08-19</td>
<td>2026-07-24</td>
<td>RFC-2026-217</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-206</td>
<td>MPS</td>
<td>Servicio de directorio</td>
<td>Alta</td>
<td>2026-05-21</td>
<td>2026-06-20</td>
<td>2026-05-26</td>
<td>RFC-2026-168</td>
<td>Sí</td>
<td>—</td>
</tr>
</table>

<!-- página 9 -->

<table>
<tr>
<th>ID</th>
<th>Sistema</th>
<th>Componente</th>
<th>Severidad</th>
<th>Detección</th>
<th>Fecha límite</th>
<th>Corrección</th>
<th>Cambio</th>
<th>Verificada</th>
<th>Excepción</th>
</tr>
<tr>
<td>VUL-2026-207</td>
<td>MPS</td>
<td>Servidor de aplicaciones</td>
<td>Media</td>
<td>2026-05-21</td>
<td>2026-08-19</td>
<td>2026-06-16</td>
<td>RFC-2026-189</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-208</td>
<td>MPS</td>
<td>Agente de monitorización</td>
<td>Alta</td>
<td>2026-05-22</td>
<td>2026-06-21</td>
<td>2026-05-26</td>
<td>RFC-2026-168</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-209</td>
<td>SUS</td>
<td>Hipervisor</td>
<td>Alta</td>
<td>2026-05-22</td>
<td>2026-06-21</td>
<td>2026-05-29</td>
<td>RFC-2026-169</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-210</td>
<td>TLM</td>
<td>Servicio de directorio</td>
<td>Crítica</td>
<td>2026-05-22</td>
<td>2026-05-29</td>
<td>2026-05-25</td>
<td>RFC-2026-165</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-211</td>
<td>SLM</td>
<td>Hipervisor</td>
<td>Alta</td>
<td>2026-05-24</td>
<td>2026-06-23</td>
<td>2026-07-28</td>
<td>RFC-2026-220</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-212</td>
<td>SLM</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-05-24</td>
<td>2026-08-22</td>
<td>2026-08-06</td>
<td>RFC-2026-223</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-213</td>
<td>XIG</td>
<td>Firmware del módem</td>
<td>Media</td>
<td>2026-05-25</td>
<td>2026-08-23</td>
<td>2026-07-21</td>
<td>RFC-2026-214</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-214</td>
<td>IAM</td>
<td>Hipervisor</td>
<td>Alta</td>
<td>2026-05-26</td>
<td>2026-06-25</td>
<td>2026-06-03</td>
<td>RFC-2026-176</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-215</td>
<td>OPC</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-05-26</td>
<td>2026-08-24</td>
<td>2026-06-04</td>
<td>RFC-2026-179</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-216</td>
<td>IAM</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-05-26</td>
<td>2026-06-25</td>
<td>2026-06-03</td>
<td>RFC-2026-176</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-217</td>
<td>MPS</td>
<td>Sistema operativo</td>
<td>Media</td>
<td>2026-05-28</td>
<td>2026-08-26</td>
<td>2026-06-23</td>
<td>RFC-2026-195</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-218</td>
<td>C2L</td>
<td>Hipervisor</td>
<td>Alta</td>
<td>2026-05-29</td>
<td>2026-06-28</td>
<td>2026-06-01</td>
<td>RFC-2026-175</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-219</td>
<td>SUS</td>
<td>Biblioteca TLS</td>
<td>Media</td>
<td>2026-05-29</td>
<td>2026-08-27</td>
<td>2026-06-05</td>
<td>RFC-2026-180</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-220</td>
<td>RMG</td>
<td>Agente de monitorización</td>
<td>Alta</td>
<td>2026-05-30</td>
<td>2026-06-29</td>
<td>2026-06-19</td>
<td>RFC-2026-190</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-221</td>
<td>MPS</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-05-30</td>
<td>2026-08-28</td>
<td>2026-07-14</td>
<td>RFC-2026-210</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-222</td>
<td>RMG</td>
<td>Servicio de directorio</td>
<td>Crítica</td>
<td>2026-05-31</td>
<td>2026-06-07</td>
<td>2026-06-05</td>
<td>RFC-2026-181</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-223</td>
<td>IAM</td>
<td>Componente de terceros</td>
<td>Media</td>
<td>2026-05-31</td>
<td>2026-08-29</td>
<td>2026-07-08</td>
<td>RFC-2026-206</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-224</td>
<td>MDR</td>
<td>Hipervisor</td>
<td>Alta</td>
<td>2026-06-01</td>
<td>2026-07-01</td>
<td>2026-06-10</td>
<td>RFC-2026-185</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-225</td>
<td>SUS</td>
<td>Servidor de aplicaciones</td>
<td>Alta</td>
<td>2026-06-03</td>
<td>2026-07-03</td>
<td>2026-06-05</td>
<td>RFC-2026-180</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-226</td>
<td>C2L</td>
<td>Base de datos</td>
<td>Media</td>
<td>2026-06-04</td>
<td>2026-09-02</td>
<td>2026-07-27</td>
<td>RFC-2026-218</td>
<td>Sí</td>
<td>—</td>
</tr>
</table>
