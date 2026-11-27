---
doc_code: REG-VUL-2027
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
doc_date: '2026-10-09'
cutoff_date: '2026-09-30'
n_pages: 4
is_scanned: false
file_name: REG-VUL-2027_prueba_SINTETICO.pdf
sha256: 5a8fbfc5b2f8e151e1c8ccabe0cd0624e5945651585b15d08e0da4d5961bf8dc
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
figuras: []
docs_referenciados:
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 859
  cambiados: 2
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- M. Sorní
- N. Iturbe
- S. Barrios
---

<!-- página 1 -->

<table>
<tr>
<td>Documento</td>
<td>REG-VUL-2027</td>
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


# Registro de Vulnerabilidades y Parches Aviónica AVS - ejercicio 2026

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
<td>2026-07-01</td>
<td>M. Sorní</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-10-05</td>
<td>M. Sorní</td>
<td>Cierre a fecha de corte</td>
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
<td>M. Sorní</td>
<td>2026-10-05</td>
</tr>
<tr>
<td>Revisado</td>
<td>S. Barrios</td>
<td>2026-10-07</td>
</tr>
<tr>
<td>Aprobado</td>
<td>N. Iturbe</td>
<td>2026-10-09</td>
</tr>
</table>

<!-- página 2 -->

## 1. Objeto

Este documento es el registro de vulnerabilidades del subsistema AVS. Los plazos de corrección son los del
estándar STD-SEC-001 vigente. Fecha de corte del registro: 2026-09-30.


## 2. Registro


<table>
<caption>Tabla 1. Registro de vulnerabilidades.</caption>
<tr>
<th>Identificador</th>
<th>Sistema</th>
<th>Elemento afectado</th>
<th>Criticidad</th>
<th>Detectada</th>
<th>Plazo máximo</th>
<th>Resuelta</th>
<th>Comprobada</th>
<th>Excepción</th>
</tr>
<tr>
<td>VUL-2026-601</td>
<td>AVS</td>
<td>Computador de misión</td>
<td>Crítica</td>
<td>2026-01-07</td>
<td>2026-01-14</td>
<td>2026-01-12</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-602</td>
<td>AVS</td>
<td>Terminal del enlace</td>
<td>Media</td>
<td>2026-01-13</td>
<td>2026-04-13</td>
<td>2026-04-08</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-603</td>
<td>AVS</td>
<td>Consola de mantenimiento</td>
<td>Crítica</td>
<td>2026-01-17</td>
<td>2026-01-24</td>
<td>2026-01-18</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-604</td>
<td>AVS</td>
<td>Servidor de planes</td>
<td>Media</td>
<td>2026-01-23</td>
<td>2026-04-23</td>
<td>2026-01-29</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-605</td>
<td>AVS</td>
<td>Pasarela de datos</td>
<td>Media</td>
<td>2026-01-25</td>
<td>2026-04-25</td>
<td>2026-03-02</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-606</td>
<td>AVS</td>
<td>Gestor de claves</td>
<td>Media</td>
<td>2026-01-30</td>
<td>2026-04-30</td>
<td>2026-04-17</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-607</td>
<td>AVS</td>
<td>Firmware del módem</td>
<td>Crítica</td>
<td>2026-02-06</td>
<td>2026-02-13</td>
<td>2026-02-21</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-608</td>
<td>AVS</td>
<td>Servicio de registros</td>
<td>Media</td>
<td>2026-02-11</td>
<td>2026-05-12</td>
<td>2026-05-06</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-609</td>
<td>AVS</td>
<td>Computador de misión</td>
<td>Media</td>
<td>2026-02-17</td>
<td>2026-05-18</td>
<td>2026-03-20</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-610</td>
<td>AVS</td>
<td>Terminal del enlace</td>
<td>Media</td>
<td>2026-02-22</td>
<td>2026-05-23</td>
<td>2026-04-11</td>
<td>Sí</td>
<td>—</td>
</tr>
</table>

<!-- página 3 -->

<table>
<tr>
<th>Identificador</th>
<th>Sistema</th>
<th>Elemento afectado</th>
<th>Criticidad</th>
<th>Detectada</th>
<th>Plazo máximo</th>
<th>Resuelta</th>
<th>Comprobada</th>
<th>Excepción</th>
</tr>
<tr>
<td>VUL-2026-611</td>
<td>AVS</td>
<td>Consola de mantenimiento</td>
<td>Media</td>
<td>2026-02-26</td>
<td>2026-05-27</td>
<td>2026-05-01</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-612</td>
<td>AVS</td>
<td>Servidor de planes</td>
<td>Media</td>
<td>2026-03-01</td>
<td>2026-05-30</td>
<td>2026-04-23</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-613</td>
<td>AVS</td>
<td>Pasarela de datos</td>
<td>Alta</td>
<td>2026-03-09</td>
<td>2026-04-08</td>
<td>2026-04-28</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-614</td>
<td>AVS</td>
<td>Gestor de claves</td>
<td>Media</td>
<td>2026-03-14</td>
<td>2026-06-12</td>
<td>2026-05-03</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-615</td>
<td>AVS</td>
<td>Firmware del módem</td>
<td>Media</td>
<td>2026-03-17</td>
<td>2026-06-15</td>
<td>2026-03-19</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-616</td>
<td>AVS</td>
<td>Servicio de registros</td>
<td>Media</td>
<td>2026-03-23</td>
<td>2026-06-21</td>
<td>2026-05-01</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-617</td>
<td>AVS</td>
<td>Computador de misión</td>
<td>Media</td>
<td>2026-03-28</td>
<td>2026-06-26</td>
<td>2026-03-29</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-618</td>
<td>AVS</td>
<td>Terminal del enlace</td>
<td>Alta</td>
<td>2026-04-02</td>
<td>2026-05-02</td>
<td>2026-04-17</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-619</td>
<td>AVS</td>
<td>Consola de mantenimiento</td>
<td>Media</td>
<td>2026-04-05</td>
<td>2026-07-04</td>
<td>2026-03-30</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-620</td>
<td>AVS</td>
<td>Servidor de planes</td>
<td>Alta</td>
<td>2026-04-11</td>
<td>2026-05-11</td>
<td>2026-04-17</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-621</td>
<td>AVS</td>
<td>Pasarela de datos</td>
<td>Alta</td>
<td>2026-04-16</td>
<td>2026-05-16</td>
<td>2026-05-04</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-622</td>
<td>AVS</td>
<td>Gestor de claves</td>
<td>Alta</td>
<td>2026-04-23</td>
<td>2026-05-23</td>
<td>2026-05-08</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-623</td>
<td>AVS</td>
<td>Firmware del módem</td>
<td>Media</td>
<td>2026-04-25</td>
<td>2026-07-24</td>
<td>2026-07-11</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-624</td>
<td>AVS</td>
<td>Servicio de registros</td>
<td>Media</td>
<td>2026-04-30</td>
<td>2026-09-27</td>
<td>2026-06-09</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-625</td>
<td>AVS</td>
<td>Computador de misión</td>
<td>Media</td>
<td>2026-05-07</td>
<td>2026-08-05</td>
<td>2026-05-12</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-626</td>
<td>AVS</td>
<td>Terminal del enlace</td>
<td>Media</td>
<td>2026-05-11</td>
<td>2026-08-09</td>
<td>2026-08-05</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-627</td>
<td>AVS</td>
<td>Consola de mantenimiento</td>
<td>Crítica</td>
<td>2026-05-17</td>
<td>2026-05-24</td>
<td>2026-05-22</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-628</td>
<td>AVS</td>
<td>Servidor de planes</td>
<td>Crítica</td>
<td>2026-05-22</td>
<td>2026-05-29</td>
<td>2026-05-25</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-629</td>
<td>AVS</td>
<td>Pasarela de datos</td>
<td>Alta</td>
<td>2026-05-26</td>
<td>2026-06-25</td>
<td>2026-06-07</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-630</td>
<td>AVS</td>
<td>Gestor de claves</td>
<td>Alta</td>
<td>2026-06-01</td>
<td>2026-07-01</td>
<td>2026-06-13</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-631</td>
<td>AVS</td>
<td>Firmware del módem</td>
<td>Crítica</td>
<td>2026-08-01</td>
<td>2026-08-08</td>
<td>—</td>
<td>No</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-632</td>
<td>AVS</td>
<td>Servicio de registros</td>
<td>Alta</td>
<td>2026-06-09</td>
<td>2026-07-09</td>
<td>2026-06-19</td>
<td>Sí</td>
<td>—</td>
</tr>
</table>

<!-- página 4 -->

<table>
<tr>
<th>Identificador</th>
<th>Sistema</th>
<th>Elemento afectado</th>
<th>Criticidad</th>
<th>Detectada</th>
<th>Plazo máximo</th>
<th>Resuelta</th>
<th>Comprobada</th>
<th>Excepción</th>
</tr>
<tr>
<td>VUL-2026-633</td>
<td>AVS</td>
<td>Computador de misión</td>
<td>Alta</td>
<td>2026-06-16</td>
<td>2026-07-16</td>
<td>2026-07-06</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-634</td>
<td>AVS</td>
<td>Terminal del enlace</td>
<td>Crítica</td>
<td>2026-06-21</td>
<td>2026-06-28</td>
<td>2026-06-22</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-635</td>
<td>AVS</td>
<td>Consola de mantenimiento</td>
<td>Crítica</td>
<td>2026-06-24</td>
<td>2026-07-01</td>
<td>2026-06-29</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-636</td>
<td>AVS</td>
<td>Servidor de planes</td>
<td>Alta</td>
<td>2026-06-29</td>
<td>2026-07-29</td>
<td>2026-07-09</td>
<td>No</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-637</td>
<td>AVS</td>
<td>Pasarela de datos</td>
<td>Media</td>
<td>2026-07-04</td>
<td>2026-10-02</td>
<td>2026-07-23</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-638</td>
<td>AVS</td>
<td>Gestor de claves</td>
<td>Alta</td>
<td>2026-07-12</td>
<td>2026-08-11</td>
<td>2026-07-13</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-639</td>
<td>AVS</td>
<td>Firmware del modem</td>
<td>Media</td>
<td>2026-07-16</td>
<td>2026-10-14</td>
<td>2026-08-23</td>
<td>Sí</td>
<td>—</td>
</tr>
<tr>
<td>VUL-2026-640</td>
<td>AVS</td>
<td>Servicio de registros</td>
<td>Crítica</td>
<td>2026-07-21</td>
<td>2026-07-28</td>
<td>2026-07-22</td>
<td>Sí</td>
<td>—</td>
</tr>
</table>
