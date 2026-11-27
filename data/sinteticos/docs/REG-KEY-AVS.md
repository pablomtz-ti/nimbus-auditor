---
doc_code: REG-KEY-AVS
title: ''
subtitle: ''
version: '1.0'
tipo_documento: Registro del ISMS
family: 05_registros_operativos
rango_jerarquia: 5
es_referencia: false
vigente: null
estado_lista_doc: null
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-10-07'
cutoff_date: '2026-09-30'
n_pages: 3
is_scanned: false
file_name: REG-KEY-AVS_prueba_SINTETICO.pdf
sha256: b87bc137e977a7333ca30745e5c82cc66341913d841fd52514319485798edbf2
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
figuras: []
docs_referenciados:
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 710
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- N. Iturbe
- S. Barrios
---

<!-- página 1 -->

<table>
<tr>
<td>Documento</td>
<td>REG-KEY-AVS</td>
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
<td>Registro del ISMS</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)</td>
</tr>
</table>


# Inventario de Claves y Certificados Aviónica AVS - ejercicio 2026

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
<td>1.0</td>
<td>2026-10-07</td>
<td>S. Barrios</td>
<td>Cierre a fecha de corte</td>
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
<td>S. Barrios</td>
<td>2026-10-03</td>
</tr>
<tr>
<td>Aprobado</td>
<td>N. Iturbe</td>
<td>2026-10-07</td>
</tr>
</table>

<!-- página 2 -->

## 1. Objeto

Inventario de las claves y certificados del subsistema AVS. Conforme a STD-SEC-001: rotación al menos cada
12 meses, algoritmos aprobados (AES-256, ECDSA P-256 o superior, RSA de 3072 bits o más), custodio
distinto de quien la utiliza, revocación inmediata de toda clave comprometida y registro de la fecha de
destrucción. Fecha de corte del registro: 2026-09-30.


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
<td>KEY-301</td>
<td>Clave de cifrado del enlace</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2001</td>
<td>E-2101</td>
<td>2025-10-06</td>
<td>2026-10-06</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-302</td>
<td>Clave de firma de firmware</td>
<td>AVS</td>
<td>ECDSA P-384</td>
<td>E-2002</td>
<td>E-2102</td>
<td>2025-10-17</td>
<td>2026-10-17</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-303</td>
<td>Certificado de la pasarela</td>
<td>AVS</td>
<td>RSA-3072</td>
<td>E-2003</td>
<td>E-2103</td>
<td>2025-10-28</td>
<td>2026-10-28</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-304</td>
<td>Clave de la carga útil</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2004</td>
<td>E-2104</td>
<td>2025-11-08</td>
<td>2028-11-08</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-305</td>
<td>Certificado de la consola</td>
<td>AVS</td>
<td>ECDSA P-256</td>
<td>E-2001</td>
<td>E-2105</td>
<td>2025-11-19</td>
<td>2026-11-19</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-306</td>
<td>Clave de cifrado del enlace</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2002</td>
<td>E-2106</td>
<td>2025-11-30</td>
<td>2026-11-30</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-307</td>
<td>Clave de firma de firmware</td>
<td>AVS</td>
<td>ECDSA P-384</td>
<td>E-2003</td>
<td>E-2107</td>
<td>2025-12-11</td>
<td>2026-12-11</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-308</td>
<td>Certificado de la pasarela</td>
<td>AVS</td>
<td>RSA-3072</td>
<td>E-2004</td>
<td>E-2108</td>
<td>2025-12-22</td>
<td>2026-12-22</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-309</td>
<td>Clave de la carga útil</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2001</td>
<td>E-2109</td>
<td>2025-05-12</td>
<td>2026-05-12</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-310</td>
<td>Certificado de la consola</td>
<td>AVS</td>
<td>ECDSA P-256</td>
<td>E-2002</td>
<td>E-2101</td>
<td>2026-01-13</td>
<td>2027-01-13</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>

<!-- página 3 -->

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
<td>KEY-311</td>
<td>Clave de cifrado del enlace</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2003</td>
<td>E-2102</td>
<td>2026-01-24</td>
<td>2027-01-24</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-312</td>
<td>Clave de firma de firmware</td>
<td>AVS</td>
<td>ECDSA P-384</td>
<td>E-2004</td>
<td>E-2103</td>
<td>2026-02-04</td>
<td>2027-02-04</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-313</td>
<td>Certificado de la pasarela</td>
<td>AVS</td>
<td>RSA-1024</td>
<td>E-2001</td>
<td>E-2104</td>
<td>2026-02-15</td>
<td>2027-02-15</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-314</td>
<td>Clave de la carga útil</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2002</td>
<td>E-2105</td>
<td>2026-02-26</td>
<td>2027-02-26</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-315</td>
<td>Certificado de la consola</td>
<td>AVS</td>
<td>ECDSA P-256</td>
<td>E-2003</td>
<td>E-2106</td>
<td>2026-03-09</td>
<td>2027-03-09</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-316</td>
<td>Clave de cifrado del enlace</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2004</td>
<td>E-2107</td>
<td>2026-03-20</td>
<td>2027-03-20</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-317</td>
<td>Clave de firma de firmware</td>
<td>AVS</td>
<td>ECDSA P-384</td>
<td>E-2001</td>
<td>E-2001</td>
<td>2026-03-31</td>
<td>2027-03-31</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-318</td>
<td>Certificado de la pasarela</td>
<td>AVS</td>
<td>RSA-3072</td>
<td>E-2002</td>
<td>E-2109</td>
<td>2026-04-11</td>
<td>2027-04-11</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-319</td>
<td>Clave de la carga útil</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2003</td>
<td>E-2101</td>
<td>2026-04-22</td>
<td>2027-04-22</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-320</td>
<td>Certificado de la consola</td>
<td>AVS</td>
<td>ECDSA P-256</td>
<td>E-2004</td>
<td>E-2102</td>
<td>2026-05-03</td>
<td>2027-05-03</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-321</td>
<td>Clave de cifrado del enlace</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2001</td>
<td>E-2103</td>
<td>2026-05-14</td>
<td>2027-05-14</td>
<td>Comprometida</td>
<td>-</td>
</tr>
<tr>
<td>KEY-322</td>
<td>Clave de firma de firmware</td>
<td>AVS</td>
<td>ECDSA P-384</td>
<td>E-2002</td>
<td>E-2104</td>
<td>2026-05-25</td>
<td>2027-05-25</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-323</td>
<td>Certificado de la pasarela</td>
<td>AVS</td>
<td>RSA-3072</td>
<td>E-2003</td>
<td>E-2105</td>
<td>2026-06-05</td>
<td>2027-06-05</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-324</td>
<td>Clave de la carga útil</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2004</td>
<td>E-2106</td>
<td>2026-06-16</td>
<td>2027-06-16</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-325</td>
<td>Certificado de la consola</td>
<td>AVS</td>
<td>ECDSA P-256</td>
<td>E-2001</td>
<td>E-2107</td>
<td>2026-06-27</td>
<td>2027-06-27</td>
<td>Destruida</td>
<td>—</td>
</tr>
<tr>
<td>KEY-326</td>
<td>Clave de cifrado del enlace</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2002</td>
<td>E-2108</td>
<td>2026-07-08</td>
<td>2027-07-08</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-327</td>
<td>Clave de firma de firmware</td>
<td>AVS</td>
<td>ECDSA P-384</td>
<td>E-2003</td>
<td>E-2109</td>
<td>2026-07-19</td>
<td>2027-07-19</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-328</td>
<td>Certificado de la pasarela</td>
<td>AVS</td>
<td>RSA-3072</td>
<td>E-2004</td>
<td>E-2101</td>
<td>2026-07-30</td>
<td>2027-07-30</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-329</td>
<td>Clave de la carga útil</td>
<td>AVS</td>
<td>AES-256</td>
<td>E-2001</td>
<td>E-2102</td>
<td>2026-08-10</td>
<td>2027-08-10</td>
<td>Activa</td>
<td>—</td>
</tr>
<tr>
<td>KEY-330</td>
<td>Certificado de la consola</td>
<td>AVS</td>
<td>ECDSA P-256</td>
<td>E-2002</td>
<td>E-2103</td>
<td>2026-08-21</td>
<td>2027-08-21</td>
<td>Activa</td>
<td>—</td>
</tr>
</table>
