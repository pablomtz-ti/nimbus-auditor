---
doc_code: REG-KEY-2026
title: Inventario de Claves y Certificados Segmento terrestre NIMBUS-GCS — ejercicio
  2026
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
n_pages: 11
is_scanned: false
file_name: Doc_055_REG-KEY-2026_inventario_de_claves_y_certificados_SINTETICO.pdf
sha256: 23fa869b2def6d9cc878e186d142102ce6f61c39f3279b84a588446ef5f65962
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
figuras: []
docs_referenciados:
- PR-SEC-029
texto_capa_pdf:
  reemplazados: 3744
  cambiados: 3
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- D. Ochoa
- E. Pascual
- G. Rivas
- M. Arroyo
---

<!-- página 1 -->

# Inventario de Claves y Certificados Segmento terrestre NIMBUS-GCS - ejercicio 2026


<table>
<tr>
<td>Documento</td>
<td>REG-KEY-2026</td>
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
<td>2026-06-30</td>
<td>D. Ochoa</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-10-12</td>
<td>G. Rivas</td>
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
<td>G. Rivas</td>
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

Este documento es el inventario de claves criptográficas y certificados de NIMBUS Aerospace. Se mantiene como registro del ISMS conforme a PR-SEC-029. Fecha de
corte del registro: 2026-09-30.

<!-- página 2 -->

## 2. Inventario


<table>
<caption>Tabla 1. Inventario de claves y certificados.</caption>
<tr>
<th>ID</th>
<th>Tipo</th>
<th>Sistema</th>
<th>Algoritmo</th>
<th>Custodio</th>
<th>Utilizada por</th>
<th>Generación</th>
<th>Límite de rotación</th>
<th>Estado</th>
<th>Destrucción</th>
</tr>
<tr>
<td>KEY- 001</td>
<td>Clave de firma</td>
<td>OPC</td>
<td>ECDSA P-384</td>
<td>E-1030</td>
<td>E-1124</td>
<td>2024-05-02</td>
<td>2025-05-02</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 002</td>
<td>Clave simétrica</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1053</td>
<td>E-1025</td>
<td>2024-08-16</td>
<td>2025-08-16</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 003</td>
<td>Clave de sesión maestra</td>
<td>MDR</td>
<td>AES-256</td>
<td>E-1229</td>
<td>E-1030</td>
<td>2024-11-03</td>
<td>2025-11-03</td>
<td>Retirada</td>
<td>2025-11-20</td>
</tr>
<tr>
<td>KEY- 004</td>
<td>Clave de sesión maestra</td>
<td>TLM</td>
<td>AES-256</td>
<td>E-1008</td>
<td>E-1068</td>
<td>2024-11-11</td>
<td>2025-11-11</td>
<td>Retirada</td>
<td>2025-11-27</td>
</tr>
<tr>
<td>KEY- 005</td>
<td>Clave de firma</td>
<td>TLM</td>
<td>ECDSA P-384</td>
<td>E-1198</td>
<td>E-1060</td>
<td>2024-12-02</td>
<td>2025-12-02</td>
<td>Retirada</td>
<td>2025-12-09</td>
</tr>
<tr>
<td>KEY- 006</td>
<td>Clave de sesión maestra</td>
<td>MPS</td>
<td>AES-256</td>
<td>E-1229</td>
<td>E-1002</td>
<td>2024-12-14</td>
<td>2025-12-14</td>
<td>Retirada</td>
<td>2025-12-23</td>
</tr>
<tr>
<td>KEY- 007</td>
<td>Clave de firma</td>
<td>IAM</td>
<td>ECDSA P-384</td>
<td>E-1033</td>
<td>E-1001</td>
<td>2024-12-17</td>
<td>2025-12-17</td>
<td>Retirada</td>
<td>2025-12-24</td>
</tr>
<tr>
<td>KEY- 008</td>
<td>Clave de sesión maestra</td>
<td>SUS</td>
<td>AES-256</td>
<td>E-1198</td>
<td>E-1046</td>
<td>2024-12-20</td>
<td>2025-12-20</td>
<td>Retirada</td>
<td>2026-01-11</td>
</tr>
<tr>
<td>KEY- 009</td>
<td>Clave de sesión maestra</td>
<td>OPC</td>
<td>AES-256</td>
<td>E-1082</td>
<td>E-1111</td>
<td>2024-12-25</td>
<td>2025-12-25</td>
<td>Retirada</td>
<td>2026-01-07</td>
</tr>
<tr>
<td>KEY- 010</td>
<td>Certificado TLS</td>
<td>XIG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1089</td>
<td>E-1219</td>
<td>2024-12-27</td>
<td>2025-12-27</td>
<td>Retirada</td>
<td>2026-01-03</td>
</tr>
<tr>
<td>KEY- 011</td>
<td>Clave simétrica</td>
<td>MPS</td>
<td>AES-256</td>
<td>E-1080</td>
<td>E-1119</td>
<td>2025-01-04</td>
<td>2026-01-04</td>
<td>Retirada</td>
<td>2026-01-20</td>
</tr>
<tr>
<td>KEY- 012</td>
<td>Clave de sesión maestra</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1057</td>
<td>E-1216</td>
<td>2025-01-07</td>
<td>2026-01-07</td>
<td>Retirada</td>
<td>2026-01-19</td>
</tr>
<tr>
<td>KEY- 013</td>
<td>Certificado TLS</td>
<td>OPC</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1218</td>
<td>E-1097</td>
<td>2025-01-10</td>
<td>2026-01-10</td>
<td>Retirada</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 014</td>
<td>Certificado TLS</td>
<td>OPC</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1156</td>
<td>E-1132</td>
<td>2025-01-16</td>
<td>2026-01-16</td>
<td>Retirada</td>
<td>2026-01-27</td>
</tr>
<tr>
<td>KEY- 015</td>
<td>Clave de firma</td>
<td>TLM</td>
<td>ECDSA P-384</td>
<td>E-1039</td>
<td>E-1174</td>
<td>2025-01-21</td>
<td>2026-01-21</td>
<td>Retirada</td>
<td>2026-02-09</td>
</tr>
<tr>
<td>KEY- 016</td>
<td>Certificado TLS</td>
<td>XIG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1152</td>
<td>E-1219</td>
<td>2025-02-08</td>
<td>2026-02-08</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>

<!-- página 3 -->

REG-KEY-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Tipo</th>
<th>Sistema</th>
<th>Algoritmo</th>
<th>Custodio</th>
<th>Utilizada por</th>
<th>Generación</th>
<th>Límite de rotación</th>
<th>Estado</th>
<th>Destrucción</th>
</tr>
<tr>
<td>KEY- 017</td>
<td>Certificado TLS</td>
<td>XIG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1190</td>
<td>E-1221</td>
<td>2025-03-12</td>
<td>2026-03-12</td>
<td>Retirada</td>
<td>2026-03-15</td>
</tr>
<tr>
<td>KEY- 018</td>
<td>Clave simétrica</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1071</td>
<td>E-1245</td>
<td>2025-03-15</td>
<td>2026-03-15</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 019</td>
<td>Clave de sesión maestra</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1187</td>
<td>E-1021</td>
<td>2025-03-24</td>
<td>2026-03-24</td>
<td>Retirada</td>
<td>2026-03-25</td>
</tr>
<tr>
<td>KEY- 020</td>
<td>Clave simétrica</td>
<td>MDR</td>
<td>AES-256</td>
<td>E-1152</td>
<td>E-1226</td>
<td>2025-04-17</td>
<td>2026-04-17</td>
<td>Retirada</td>
<td>2026-05-08</td>
</tr>
<tr>
<td>KEY- 021</td>
<td>Clave de sesión maestra</td>
<td>TLM</td>
<td>AES-256</td>
<td>E-1213</td>
<td>E-1248</td>
<td>2025-04-23</td>
<td>2026-04-23</td>
<td>Retirada</td>
<td>2026-05-14</td>
</tr>
<tr>
<td>KEY- 022</td>
<td>Certificado TLS</td>
<td>IAM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1134</td>
<td>E-1225</td>
<td>2025-04-29</td>
<td>2026-04-29</td>
<td>Retirada</td>
<td>2026-05-01</td>
</tr>
<tr>
<td>KEY- 023</td>
<td>Clave de firma</td>
<td>C2L</td>
<td>ECDSA P-384</td>
<td>E-1121</td>
<td>E-1245</td>
<td>2025-05-11</td>
<td>2026-05-11</td>
<td>Retirada</td>
<td>2026-05-23</td>
</tr>
<tr>
<td>KEY- 024</td>
<td>Certificado TLS</td>
<td>SUS</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1172</td>
<td>E-1122</td>
<td>2025-05-21</td>
<td>2026-05-21</td>
<td>Retirada</td>
<td>2026-05-31</td>
</tr>
<tr>
<td>KEY- 025</td>
<td>Clave simétrica</td>
<td>MDR</td>
<td>AES-256</td>
<td>E-1212</td>
<td>E-1239</td>
<td>2025-06-03</td>
<td>2026-06-03</td>
<td>Retirada</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 026</td>
<td>Clave simétrica</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1213</td>
<td>E-1172</td>
<td>2025-06-04</td>
<td>2026-06-04</td>
<td>Retirada</td>
<td>2026-06-07</td>
</tr>
<tr>
<td>KEY- 027</td>
<td>Certificado TLS</td>
<td>MDR</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1180</td>
<td>E-1008</td>
<td>2025-06-05</td>
<td>2026-06-05</td>
<td>Retirada</td>
<td>2026-06-09</td>
</tr>
<tr>
<td>KEY- 028</td>
<td>Clave simétrica</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1097</td>
<td>E-1085</td>
<td>2025-07-01</td>
<td>2026-07-01</td>
<td>Retirada</td>
<td>2026-07-15</td>
</tr>
<tr>
<td>KEY- 029</td>
<td>Clave de firma</td>
<td>SUS</td>
<td>ECDSA P-384</td>
<td>E-1120</td>
<td>E-1190</td>
<td>2025-07-18</td>
<td>2026-07-18</td>
<td>Retirada</td>
<td>2026-07-23</td>
</tr>
<tr>
<td>KEY- 030</td>
<td>Clave de sesión maestra</td>
<td>OPC</td>
<td>AES-256</td>
<td>E-1255</td>
<td>E-1124</td>
<td>2025-08-16</td>
<td>2026-08-16</td>
<td>Retirada</td>
<td>2026-09-06</td>
</tr>
<tr>
<td>KEY- 031</td>
<td>Clave de sesión maestra</td>
<td>MPS</td>
<td>AES-256</td>
<td>E-1102</td>
<td>E-1212</td>
<td>2025-10-17</td>
<td>2026-10-17</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 032</td>
<td>Clave de firma</td>
<td>XIG</td>
<td>ECDSA P-384</td>
<td>E-1199</td>
<td>E-1168</td>
<td>2025-10-17</td>
<td>2026-10-17</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 033</td>
<td>Clave de sesión maestra</td>
<td>XIG</td>
<td>AES-256</td>
<td>E-1096</td>
<td>E-1168</td>
<td>2025-10-21</td>
<td>2026-10-21</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 034</td>
<td>Clave de firma</td>
<td>RMG</td>
<td>ECDSA P-384</td>
<td>E-1146</td>
<td>E-1059</td>
<td>2025-10-23</td>
<td>2030-10-22</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>

<!-- página 4 -->

REG-KEY-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Tipo</th>
<th>Sistema</th>
<th>Algoritmo</th>
<th>Custodio</th>
<th>Utilizada por</th>
<th>Generación</th>
<th>Límite de rotación</th>
<th>Estado</th>
<th>Destrucción</th>
</tr>
<tr>
<td>KEY- 035</td>
<td>Clave simétrica</td>
<td>IAM</td>
<td>AES-256</td>
<td>E-1146</td>
<td>E-1117</td>
<td>2025-10-23</td>
<td>2026-10-23</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 036</td>
<td>Clave de sesión maestra</td>
<td>C2L</td>
<td>AES-256</td>
<td>E-1104</td>
<td>E-1090</td>
<td>2025-10-31</td>
<td>2026-10-31</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 037</td>
<td>Certificado TLS</td>
<td>IAM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1212</td>
<td>E-1210</td>
<td>2025-11-01</td>
<td>2026-11-01</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 038</td>
<td>Certificado TLS</td>
<td>RMG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1234</td>
<td>E-1094</td>
<td>2025-11-03</td>
<td>2026-11-03</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 039</td>
<td>Clave de sesión maestra</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1225</td>
<td>E-1079</td>
<td>2025-11-03</td>
<td>2026-11-03</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 040</td>
<td>Clave de firma</td>
<td>OPC</td>
<td>ECDSA P-384</td>
<td>E-1182</td>
<td>E-1061</td>
<td>2025-11-03</td>
<td>2026-11-03</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 041</td>
<td>Clave de sesión maestra</td>
<td>TLM</td>
<td>AES-256</td>
<td>E-1184</td>
<td>E-1165</td>
<td>2025-11-08</td>
<td>2026-11-08</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 042</td>
<td>Clave de sesión maestra</td>
<td>OPC</td>
<td>AES-256</td>
<td>E-1146</td>
<td>E-1127</td>
<td>2025-11-09</td>
<td>2026-11-09</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 043</td>
<td>Certificado TLS</td>
<td>OPC</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1025</td>
<td>E-1025</td>
<td>2025-11-10</td>
<td>2026-11-10</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 044</td>
<td>Clave de sesión maestra</td>
<td>IAM</td>
<td>AES-256</td>
<td>E-1136</td>
<td>E-1192</td>
<td>2025-11-10</td>
<td>2026-11-10</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 045</td>
<td>Certificado TLS</td>
<td>MDR</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1023</td>
<td>E-1055</td>
<td>2025-11-12</td>
<td>2026-11-12</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 046</td>
<td>Clave de sesión maestra</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1141</td>
<td>E-1055</td>
<td>2025-11-13</td>
<td>2026-11-13</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 047</td>
<td>Clave de sesión maestra</td>
<td>SUS</td>
<td>AES-256</td>
<td>E-1091</td>
<td>E-1064</td>
<td>2025-11-14</td>
<td>2026-11-14</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 048</td>
<td>Clave de sesión maestra</td>
<td>OPC</td>
<td>AES-256</td>
<td>E-1028</td>
<td>E-1176</td>
<td>2025-11-17</td>
<td>2026-11-17</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 049</td>
<td>Clave simétrica</td>
<td>C2L</td>
<td>AES-256</td>
<td>E-1211</td>
<td>E-1239</td>
<td>2025-11-23</td>
<td>2026-11-23</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 050</td>
<td>Clave de sesión maestra</td>
<td>MPS</td>
<td>AES-256</td>
<td>E-1117</td>
<td>E-1110</td>
<td>2025-11-24</td>
<td>2026-11-24</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 051</td>
<td>Clave simétrica</td>
<td>MDR</td>
<td>AES-256</td>
<td>E-1195</td>
<td>E-1170</td>
<td>2025-11-27</td>
<td>2026-11-27</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 052</td>
<td>Clave de firma</td>
<td>MDR</td>
<td>ECDSA P-384</td>
<td>E-1015</td>
<td>E-1160</td>
<td>2025-11-29</td>
<td>2026-11-29</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>

<!-- página 5 -->

REG-KEY-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Tipo</th>
<th>Sistema</th>
<th>Algoritmo</th>
<th>Custodio</th>
<th>Utilizada por</th>
<th>Generación</th>
<th>Límite de rotación</th>
<th>Estado</th>
<th>Destrucción</th>
</tr>
<tr>
<td>KEY- 053</td>
<td>Clave de firma</td>
<td>SUS</td>
<td>ECDSA P-384</td>
<td>E-1247</td>
<td>E-1199</td>
<td>2025-11-30</td>
<td>2026-11-30</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 054</td>
<td>Certificado TLS</td>
<td>RMG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1173</td>
<td>E-1173</td>
<td>2025-12-04</td>
<td>2026-12-04</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 055</td>
<td>Certificado TLS</td>
<td>SLM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1023</td>
<td>E-1104</td>
<td>2025-12-08</td>
<td>2030-12-07</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 056</td>
<td>Clave de sesión maestra</td>
<td>MPS</td>
<td>AES-256</td>
<td>E-1039</td>
<td>E-1041</td>
<td>2025-12-10</td>
<td>2026-12-10</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 057</td>
<td>Certificado TLS</td>
<td>MDR</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1236</td>
<td>E-1096</td>
<td>2025-12-13</td>
<td>2026-12-13</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 058</td>
<td>Clave de firma</td>
<td>MDR</td>
<td>ECDSA P-384</td>
<td>E-1180</td>
<td>E-1051</td>
<td>2025-12-21</td>
<td>2026-12-21</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 059</td>
<td>Clave simétrica</td>
<td>RMG</td>
<td>AES-256</td>
<td>E-1025</td>
<td>E-1108</td>
<td>2025-12-24</td>
<td>2026-12-24</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 060</td>
<td>Clave simétrica</td>
<td>RMG</td>
<td>AES-256</td>
<td>E-1213</td>
<td>E-1241</td>
<td>2025-12-24</td>
<td>2026-12-24</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 061</td>
<td>Clave de firma</td>
<td>TLM</td>
<td>ECDSA P-384</td>
<td>E-1023</td>
<td>E-1185</td>
<td>2025-12-25</td>
<td>2026-12-25</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 062</td>
<td>Clave de sesión maestra</td>
<td>SUS</td>
<td>AES-256</td>
<td>E-1213</td>
<td>E-1153</td>
<td>2025-12-25</td>
<td>2026-12-25</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 063</td>
<td>Certificado TLS</td>
<td>RMG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1148</td>
<td>E-1076</td>
<td>2025-12-27</td>
<td>2026-12-27</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 064</td>
<td>Clave de firma</td>
<td>SLM</td>
<td>ECDSA P-384</td>
<td>E-1156</td>
<td>E-1220</td>
<td>2025-12-27</td>
<td>2026-12-27</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 065</td>
<td>Clave de sesión maestra</td>
<td>C2L</td>
<td>AES-256</td>
<td>E-1250</td>
<td>E-1141</td>
<td>2025-12-30</td>
<td>2026-12-30</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 066</td>
<td>Certificado TLS</td>
<td>MPS</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1072</td>
<td>E-1107</td>
<td>2026-01-06</td>
<td>2027-01-06</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 067</td>
<td>Certificado TLS</td>
<td>TLM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1031</td>
<td>E-1219</td>
<td>2026-01-08</td>
<td>2027-01-08</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 068</td>
<td>Certificado TLS</td>
<td>TLM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1132</td>
<td>E-1224</td>
<td>2026-01-08</td>
<td>2027-01-08</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 069</td>
<td>Certificado TLS</td>
<td>XIG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1028</td>
<td>E-1234</td>
<td>2026-01-10</td>
<td>2027-01-10</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 070</td>
<td>Clave simétrica</td>
<td>RMG</td>
<td>AES-256</td>
<td>E-1037</td>
<td>E-1027</td>
<td>2026-01-11</td>
<td>2027-01-11</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>

<!-- página 6 -->

REG-KEY-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Tipo</th>
<th>Sistema</th>
<th>Algoritmo</th>
<th>Custodio</th>
<th>Utilizada por</th>
<th>Generación</th>
<th>Límite de rotación</th>
<th>Estado</th>
<th>Destrucción</th>
</tr>
<tr>
<td>KEY- 071</td>
<td>Clave simétrica</td>
<td>C2L</td>
<td>AES-256</td>
<td>E-1137</td>
<td>E-1138</td>
<td>2026-01-21</td>
<td>2027-01-21</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 072</td>
<td>Clave de sesión maestra</td>
<td>C2L</td>
<td>AES-256</td>
<td>E-1024</td>
<td>E-1246</td>
<td>2026-01-23</td>
<td>2027-01-23</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 073</td>
<td>Clave de firma</td>
<td>IAM</td>
<td>ECDSA P-384</td>
<td>E-1157</td>
<td>E-1146</td>
<td>2026-01-25</td>
<td>2027-01-25</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 074</td>
<td>Clave de sesión maestra</td>
<td>MDR</td>
<td>AES-256</td>
<td>E-1093</td>
<td>E-1003</td>
<td>2026-01-26</td>
<td>2027-01-26</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 075</td>
<td>Clave de firma</td>
<td>RMG</td>
<td>ECDSA P-384</td>
<td>E-1103</td>
<td>E-1032</td>
<td>2026-02-02</td>
<td>2027-02-02</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 076</td>
<td>Clave simétrica</td>
<td>IAM</td>
<td>AES-256</td>
<td>E-1159</td>
<td>E-1075</td>
<td>2026-02-06</td>
<td>2027-02-06</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 077</td>
<td>Clave simétrica</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1156</td>
<td>E-1222</td>
<td>2026-02-07</td>
<td>2027-02-07</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 078</td>
<td>Certificado TLS</td>
<td>RMG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1106</td>
<td>E-1066</td>
<td>2026-02-09</td>
<td>2027-02-09</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 079</td>
<td>Clave de firma</td>
<td>OPC</td>
<td>ECDSA P-384</td>
<td>E-1075</td>
<td>E-1137</td>
<td>2026-02-13</td>
<td>2027-02-13</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 080</td>
<td>Certificado TLS</td>
<td>IAM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1116</td>
<td>E-1225</td>
<td>2026-02-13</td>
<td>2027-02-13</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 081</td>
<td>Clave de firma</td>
<td>SUS</td>
<td>ECDSA P-384</td>
<td>E-1088</td>
<td>E-1082</td>
<td>2026-02-16</td>
<td>2027-02-16</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 082</td>
<td>Clave de firma</td>
<td>SUS</td>
<td>ECDSA P-384</td>
<td>E-1131</td>
<td>E-1155</td>
<td>2026-02-26</td>
<td>2027-02-26</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 083</td>
<td>Clave de firma</td>
<td>TLM</td>
<td>ECDSA P-384</td>
<td>E-1136</td>
<td>E-1217</td>
<td>2026-02-26</td>
<td>2027-02-26</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 084</td>
<td>Certificado TLS</td>
<td>SLM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1235</td>
<td>E-1114</td>
<td>2026-02-27</td>
<td>2027-02-27</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 085</td>
<td>Clave simétrica</td>
<td>IAM</td>
<td>AES-256</td>
<td>E-1245</td>
<td>E-1129</td>
<td>2026-03-03</td>
<td>2027-03-03</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 086</td>
<td>Certificado TLS</td>
<td>C2L</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1082</td>
<td>E-1073</td>
<td>2026-03-05</td>
<td>2027-03-05</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 087</td>
<td>Clave de firma</td>
<td>TLM</td>
<td>ECDSA P-384</td>
<td>E-1155</td>
<td>E-1263</td>
<td>2026-03-06</td>
<td>2027-03-06</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 088</td>
<td>Clave simétrica</td>
<td>OPC</td>
<td>AES-256</td>
<td>E-1225</td>
<td>E-1212</td>
<td>2026-03-08</td>
<td>2027-03-08</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>

<!-- página 7 -->

REG-KEY-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Tipo</th>
<th>Sistema</th>
<th>Algoritmo</th>
<th>Custodio</th>
<th>Utilizada por</th>
<th>Generación</th>
<th>Límite de rotación</th>
<th>Estado</th>
<th>Destrucción</th>
</tr>
<tr>
<td>KEY- 089</td>
<td>Certificado TLS</td>
<td>RMG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1090</td>
<td>E-1146</td>
<td>2026-03-09</td>
<td>2027-03-09</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 090</td>
<td>Certificado TLS</td>
<td>IAM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1026</td>
<td>E-1141</td>
<td>2026-03-09</td>
<td>2027-03-09</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 091</td>
<td>Clave de firma</td>
<td>MPS</td>
<td>ECDSA P-384</td>
<td>E-1043</td>
<td>E-1127</td>
<td>2026-03-09</td>
<td>2027-03-09</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 092</td>
<td>Clave de sesión maestra</td>
<td>SUS</td>
<td>AES-256</td>
<td>E-1038</td>
<td>E-1148</td>
<td>2026-03-11</td>
<td>2027-03-11</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 093</td>
<td>Certificado TLS</td>
<td>C2L</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1167</td>
<td>E-1242</td>
<td>2026-03-13</td>
<td>2027-03-13</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 094</td>
<td>Clave de firma</td>
<td>SLM</td>
<td>ECDSA P-384</td>
<td>E-1173</td>
<td>E-1055</td>
<td>2026-03-13</td>
<td>2027-03-13</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 095</td>
<td>Clave de sesión maestra</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1218</td>
<td>E-1234</td>
<td>2026-03-16</td>
<td>2027-03-16</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 096</td>
<td>Clave de sesión maestra</td>
<td>MDR</td>
<td>AES-256</td>
<td>E-1023</td>
<td>E-1169</td>
<td>2026-03-20</td>
<td>2027-03-20</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 097</td>
<td>Clave de firma</td>
<td>IAM</td>
<td>ECDSA P-384</td>
<td>E-1146</td>
<td>E-1226</td>
<td>2026-03-22</td>
<td>2027-03-22</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 098</td>
<td>Clave de sesión maestra</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1136</td>
<td>E-1068</td>
<td>2026-03-26</td>
<td>2027-03-26</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 099</td>
<td>Clave de sesión maestra</td>
<td>XIG</td>
<td>AES-256</td>
<td>E-1048</td>
<td>E-1026</td>
<td>2026-03-31</td>
<td>2027-03-31</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 100</td>
<td>Clave de firma</td>
<td>MPS</td>
<td>ECDSA P-384</td>
<td>E-1068</td>
<td>E-1262</td>
<td>2026-03-31</td>
<td>2027-03-31</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 101</td>
<td>Clave de sesión maestra</td>
<td>MDR</td>
<td>AES-256</td>
<td>E-1028</td>
<td>E-1056</td>
<td>2026-04-01</td>
<td>2027-04-01</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 102</td>
<td>Clave de sesión maestra</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1034</td>
<td>E-1129</td>
<td>2026-04-01</td>
<td>2027-04-01</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 103</td>
<td>Clave de firma</td>
<td>C2L</td>
<td>ECDSA P-384</td>
<td>—</td>
<td>E-1213</td>
<td>2026-04-04</td>
<td>2027-04-04</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 104</td>
<td>Certificado TLS</td>
<td>MDR</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1190</td>
<td>E-1153</td>
<td>2026-04-05</td>
<td>2027-04-05</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 105</td>
<td>Clave simétrica</td>
<td>OPC</td>
<td>RSA-2048 / SHA-1</td>
<td>E-1046</td>
<td>E-1115</td>
<td>2026-04-07</td>
<td>2027-04-07</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 106</td>
<td>Clave simétrica</td>
<td>C2L</td>
<td>AES-256</td>
<td>E-1151</td>
<td>E-1018</td>
<td>2026-04-21</td>
<td>2027-04-21</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>

<!-- página 8 -->

REG-KEY-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Tipo</th>
<th>Sistema</th>
<th>Algoritmo</th>
<th>Custodio</th>
<th>Utilizada por</th>
<th>Generación</th>
<th>Límite de rotación</th>
<th>Estado</th>
<th>Destrucción</th>
</tr>
<tr>
<td>KEY- 107</td>
<td>Clave de firma</td>
<td>SLM</td>
<td>ECDSA P-384</td>
<td>E-1160</td>
<td>E-1163</td>
<td>2026-04-23</td>
<td>2027-04-23</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 108</td>
<td>Clave simétrica</td>
<td>MPS</td>
<td>AES-256</td>
<td>E-1184</td>
<td>E-1218</td>
<td>2026-04-30</td>
<td>2027-04-30</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 109</td>
<td>Certificado TLS</td>
<td>OPC</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1151</td>
<td>E-1114</td>
<td>2026-05-01</td>
<td>2027-05-01</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 110</td>
<td>Clave simétrica</td>
<td>MPS</td>
<td>AES-256</td>
<td>E-1246</td>
<td>E-1097</td>
<td>2026-05-07</td>
<td>2027-05-07</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 111</td>
<td>Clave simétrica</td>
<td>OPC</td>
<td>AES-256</td>
<td>E-1114</td>
<td>E-1152</td>
<td>2026-05-08</td>
<td>2027-05-08</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 112</td>
<td>Clave de firma</td>
<td>RMG</td>
<td>ECDSA P-384</td>
<td>E-1124</td>
<td>E-1207</td>
<td>2026-05-10</td>
<td>2027-05-10</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 113</td>
<td>Clave simétrica</td>
<td>TLM</td>
<td>AES-256</td>
<td>E-1077</td>
<td>E-1241</td>
<td>2026-05-12</td>
<td>2027-05-12</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 114</td>
<td>Clave de sesión maestra</td>
<td>MPS</td>
<td>AES-256</td>
<td>E-1114</td>
<td>E-1132</td>
<td>2026-05-15</td>
<td>2027-05-15</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 115</td>
<td>Clave simétrica</td>
<td>TLM</td>
<td>AES-256</td>
<td>E-1208</td>
<td>E-1014</td>
<td>2026-05-15</td>
<td>2027-05-15</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 116</td>
<td>Clave simétrica</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1157</td>
<td>E-1170</td>
<td>2026-05-17</td>
<td>2027-05-17</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 117</td>
<td>Certificado TLS</td>
<td>XIG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1044</td>
<td>E-1020</td>
<td>2026-05-19</td>
<td>2027-05-19</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 118</td>
<td>Clave simétrica</td>
<td>TLM</td>
<td>RC4</td>
<td>E-1218</td>
<td>E-1201</td>
<td>2026-05-21</td>
<td>2027-05-21</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 119</td>
<td>Clave de firma</td>
<td>MPS</td>
<td>ECDSA P-384</td>
<td>E-1089</td>
<td>E-1244</td>
<td>2026-05-21</td>
<td>2027-05-21</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 120</td>
<td>Clave de sesión maestra</td>
<td>XIG</td>
<td>AES-256</td>
<td>E-1033</td>
<td>E-1062</td>
<td>2026-05-23</td>
<td>2027-05-23</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 121</td>
<td>Clave de firma</td>
<td>OPC</td>
<td>ECDSA P-384</td>
<td>E-1155</td>
<td>E-1170</td>
<td>2026-05-29</td>
<td>2027-05-29</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 122</td>
<td>Clave de sesión maestra</td>
<td>TLM</td>
<td>AES-256</td>
<td>E-1105</td>
<td>E-1049</td>
<td>2026-05-30</td>
<td>2027-05-30</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 123</td>
<td>Certificado TLS</td>
<td>SLM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1026</td>
<td>E-1020</td>
<td>2026-06-01</td>
<td>2027-06-01</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 124</td>
<td>Clave simétrica</td>
<td>RMG</td>
<td>AES-256</td>
<td>E-1019</td>
<td>E-1105</td>
<td>2026-06-03</td>
<td>2027-06-03</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>

<!-- página 9 -->

REG-KEY-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Tipo</th>
<th>Sistema</th>
<th>Algoritmo</th>
<th>Custodio</th>
<th>Utilizada por</th>
<th>Generación</th>
<th>Límite de rotación</th>
<th>Estado</th>
<th>Destrucción</th>
</tr>
<tr>
<td>KEY- 125</td>
<td>Clave de firma</td>
<td>XIG</td>
<td>ECDSA P-384</td>
<td>E-1110</td>
<td>E-1085</td>
<td>2026-06-04</td>
<td>2027-06-04</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 126</td>
<td>Certificado TLS</td>
<td>XIG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1039</td>
<td>E-1074</td>
<td>2026-06-05</td>
<td>2027-06-05</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 127</td>
<td>Clave de firma</td>
<td>IAM</td>
<td>ECDSA P-384</td>
<td>E-1263</td>
<td>E-1171</td>
<td>2026-06-14</td>
<td>2027-06-14</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 128</td>
<td>Certificado TLS</td>
<td>IAM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1220</td>
<td>E-1241</td>
<td>2026-06-15</td>
<td>2027-06-15</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 129</td>
<td>Clave de sesión maestra</td>
<td>SUS</td>
<td>AES-256</td>
<td>E-1172</td>
<td>E-1096</td>
<td>2026-06-24</td>
<td>2027-06-24</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 130</td>
<td>Clave de firma</td>
<td>SLM</td>
<td>ECDSA P-384</td>
<td>E-1138</td>
<td>E-1139</td>
<td>2026-06-24</td>
<td>2027-06-24</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 131</td>
<td>Clave simétrica</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1069</td>
<td>E-1080</td>
<td>2026-06-26</td>
<td>2027-06-26</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 132</td>
<td>Clave de firma</td>
<td>RMG</td>
<td>ECDSA P-384</td>
<td>E-1202</td>
<td>E-1023</td>
<td>2026-06-27</td>
<td>2027-06-27</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 133</td>
<td>Clave de firma</td>
<td>C2L</td>
<td>ECDSA P-384</td>
<td>E-1030</td>
<td>E-1076</td>
<td>2026-06-27</td>
<td>2027-06-27</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 134</td>
<td>Certificado TLS</td>
<td>MDR</td>
<td>3DES</td>
<td>E-1157</td>
<td>E-1262</td>
<td>2026-07-03</td>
<td>2027-07-03</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 135</td>
<td>Clave simétrica</td>
<td>TLM</td>
<td>AES-256</td>
<td>E-1231</td>
<td>E-1222</td>
<td>2026-07-04</td>
<td>2027-07-04</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 136</td>
<td>Certificado TLS</td>
<td>TLM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1145</td>
<td>E-1224</td>
<td>2026-07-08</td>
<td>2027-07-08</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 137</td>
<td>Clave de firma</td>
<td>RMG</td>
<td>ECDSA P-384</td>
<td>E-1106</td>
<td>E-1153</td>
<td>2026-07-11</td>
<td>2027-07-11</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 138</td>
<td>Clave de firma</td>
<td>MDR</td>
<td>ECDSA P-384</td>
<td>E-1144</td>
<td>E-1068</td>
<td>2026-07-12</td>
<td>2027-07-12</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 139</td>
<td>Clave simétrica</td>
<td>OPC</td>
<td>AES-256</td>
<td>—</td>
<td>E-1075</td>
<td>2026-07-13</td>
<td>2027-07-13</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 140</td>
<td>Clave de sesión maestra</td>
<td>MDR</td>
<td>AES-256</td>
<td>E-1094</td>
<td>E-1189</td>
<td>2026-07-18</td>
<td>2027-07-18</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 141</td>
<td>Clave de firma</td>
<td>XIG</td>
<td>ECDSA P-384</td>
<td>E-1147</td>
<td>E-1030</td>
<td>2026-07-19</td>
<td>2027-07-19</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 142</td>
<td>Clave de firma</td>
<td>MPS</td>
<td>ECDSA P-384</td>
<td>E-1189</td>
<td>E-1190</td>
<td>2026-07-23</td>
<td>2027-07-23</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>

<!-- página 10 -->

REG-KEY-2026 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Tipo</th>
<th>Sistema</th>
<th>Algoritmo</th>
<th>Custodio</th>
<th>Utilizada por</th>
<th>Generación</th>
<th>Límite de rotación</th>
<th>Estado</th>
<th>Destrucción</th>
</tr>
<tr>
<td>KEY- 143</td>
<td>Clave de firma</td>
<td>C2L</td>
<td>ECDSA P-384</td>
<td>E-1185</td>
<td>E-1102</td>
<td>2026-07-25</td>
<td>2027-07-25</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 144</td>
<td>Clave simétrica</td>
<td>RMG</td>
<td>AES-256</td>
<td>E-1138</td>
<td>E-1254</td>
<td>2026-07-26</td>
<td>2027-07-26</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 145</td>
<td>Clave de sesión maestra</td>
<td>OPC</td>
<td>AES-256</td>
<td>E-1023</td>
<td>E-1106</td>
<td>2026-07-27</td>
<td>2027-07-27</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 146</td>
<td>Certificado TLS</td>
<td>XIG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1213</td>
<td>E-1013</td>
<td>2026-07-28</td>
<td>2027-07-28</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 147</td>
<td>Clave de sesión maestra</td>
<td>XIG</td>
<td>AES-256</td>
<td>E-1262</td>
<td>E-1082</td>
<td>2026-07-28</td>
<td>2027-07-28</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 148</td>
<td>Certificado TLS</td>
<td>XIG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1168</td>
<td>E-1141</td>
<td>2026-07-30</td>
<td>2027-07-30</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 149</td>
<td>Certificado TLS</td>
<td>XIG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1122</td>
<td>E-1218</td>
<td>2026-07-31</td>
<td>2027-07-31</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 150</td>
<td>Clave simétrica</td>
<td>MPS</td>
<td>AES-128 / MD5</td>
<td>E-1155</td>
<td>E-1048</td>
<td>2026-07-31</td>
<td>2027-07-31</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 151</td>
<td>Clave de sesión maestra</td>
<td>OPC</td>
<td>AES-256</td>
<td>E-1191</td>
<td>E-1030</td>
<td>2026-08-01</td>
<td>2027-08-01</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 152</td>
<td>Clave simétrica</td>
<td>IAM</td>
<td>AES-256</td>
<td>E-1248</td>
<td>E-1068</td>
<td>2026-08-02</td>
<td>2027-08-02</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 153</td>
<td>Clave de sesión maestra</td>
<td>SUS</td>
<td>AES-256</td>
<td>E-1106</td>
<td>E-1120</td>
<td>2026-08-04</td>
<td>2027-08-04</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 154</td>
<td>Clave de firma</td>
<td>MPS</td>
<td>ECDSA P-384</td>
<td>E-1160</td>
<td>E-1092</td>
<td>2026-08-05</td>
<td>2027-08-05</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 155</td>
<td>Clave de firma</td>
<td>SUS</td>
<td>ECDSA P-384</td>
<td>E-1195</td>
<td>E-1105</td>
<td>2026-08-07</td>
<td>2027-08-07</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 156</td>
<td>Clave simétrica</td>
<td>SUS</td>
<td>AES-256</td>
<td>E-1165</td>
<td>E-1050</td>
<td>2026-08-09</td>
<td>2027-08-09</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 157</td>
<td>Clave de sesión maestra</td>
<td>SLM</td>
<td>AES-256</td>
<td>E-1192</td>
<td>E-1139</td>
<td>2026-08-14</td>
<td>2027-08-14</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 158</td>
<td>Certificado TLS</td>
<td>IAM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1235</td>
<td>E-1214</td>
<td>2026-08-15</td>
<td>2027-08-15</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 159</td>
<td>Certificado TLS</td>
<td>C2L</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1016</td>
<td>E-1245</td>
<td>2026-08-18</td>
<td>2027-08-18</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 160</td>
<td>Clave de firma</td>
<td>XIG</td>
<td>ECDSA P-384</td>
<td>E-1226</td>
<td>E-1169</td>
<td>2026-08-26</td>
<td>2027-08-26</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>

<!-- página 11 -->

<table>
<tr>
<th>ID</th>
<th>Tipo</th>
<th>Sistema</th>
<th>Algoritmo</th>
<th>Custodio</th>
<th>Utilizada por</th>
<th>Generación</th>
<th>Límite de rotación</th>
<th>Estado</th>
<th>Destrucción</th>
</tr>
<tr>
<td>KEY- 161</td>
<td>Certificado TLS</td>
<td>XIG</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1014</td>
<td>E-1091</td>
<td>2026-08-26</td>
<td>2027-08-26</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 162</td>
<td>Certificado TLS</td>
<td>C2L</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1066</td>
<td>E-1246</td>
<td>2026-08-28</td>
<td>2027-08-28</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 163</td>
<td>Clave de sesión maestra</td>
<td>OPC</td>
<td>AES-256</td>
<td>E-1089</td>
<td>E-1122</td>
<td>2026-08-29</td>
<td>2027-08-29</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 164</td>
<td>Clave simétrica</td>
<td>MDR</td>
<td>AES-256</td>
<td>E-1143</td>
<td>E-1221</td>
<td>2026-08-30</td>
<td>2027-08-30</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 165</td>
<td>Clave de firma</td>
<td>RMG</td>
<td>ECDSA P-384</td>
<td>E-1067</td>
<td>E-1163</td>
<td>2026-09-02</td>
<td>2027-09-02</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 166</td>
<td>Clave de firma</td>
<td>MDR</td>
<td>ECDSA P-384</td>
<td>E-1189</td>
<td>E-1129</td>
<td>2026-09-03</td>
<td>2027-09-03</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 167</td>
<td>Clave de sesión maestra</td>
<td>IAM</td>
<td>AES-256</td>
<td>E-1159</td>
<td>E-1056</td>
<td>2026-09-03</td>
<td>2027-09-03</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 168</td>
<td>Clave simétrica</td>
<td>MDR</td>
<td>AES-256</td>
<td>E-1184</td>
<td>E-1124</td>
<td>2026-09-04</td>
<td>2027-09-04</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 169</td>
<td>Clave de sesión maestra</td>
<td>MPS</td>
<td>AES-256</td>
<td>E-1066</td>
<td>E-1162</td>
<td>2026-09-09</td>
<td>2027-09-09</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 170</td>
<td>Certificado TLS</td>
<td>TLM</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1139</td>
<td>E-1046</td>
<td>2026-09-14</td>
<td>2027-09-14</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 171</td>
<td>Clave de sesión maestra</td>
<td>IAM</td>
<td>AES-256</td>
<td>E-1225</td>
<td>E-1244</td>
<td>2026-09-18</td>
<td>2027-09-18</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY- 172</td>
<td>Certificado TLS</td>
<td>OPC</td>
<td>RSA-3072 / SHA-256</td>
<td>E-1252</td>
<td>E-1061</td>
<td>2026-09-19</td>
<td>2027-09-19</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>


Fin del documento REG-KEY-2026 v1.0.
