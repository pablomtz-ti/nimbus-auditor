---
doc_code: REG-BKP-CPD2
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
n_pages: 6
is_scanned: false
file_name: REG-BKP-CPD2_prueba_SINTETICO.pdf
sha256: 6c9a16980b9ccda42c0fcb5bf12d806fe0b450b7701ed7f81a45817419fca6b5
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
figuras: []
docs_referenciados: []
texto_capa_pdf:
  reemplazados: 767
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- G. Rivas
- N. Iturbe
- S. Barrios
---

<!-- página 1 -->

<table>
<tr>
<td>Documento</td>
<td>REG-BKP-CPD2</td>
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


# Registro de Copias de Seguridad y Pruebas de Restauración CPD secundario (CPD-2) - ejercicio 2026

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
<td>2026-07-03</td>
<td>G. Rivas</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-10-09</td>
<td>G. Rivas</td>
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
<td>G. Rivas</td>
<td>2026-10-07</td>
</tr>
<tr>
<td>Revisado</td>
<td>S. Barrios</td>
<td>2026-10-08</td>
</tr>
<tr>
<td>Aprobado</td>
<td>N. Iturbe</td>
<td>2026-10-09</td>
</tr>
</table>

<!-- página 2 -->

## 1. Objeto

Registro de las copias de seguridad de los sistemas replicados en el CPD secundario. Conforme a STD-
SEC-001: copia diaria, prueba de restauración al menos cada 6 meses dentro del RTO, una copia fallida se
repite y la incidencia se corrige en 24 horas, y cada sistema mantiene al menos una copia fuera de línea o
inmutable. Fecha de corte del registro: 2026-09-30.


## 2. Pruebas de restauración


<table>
<caption>Tabla 1. Pruebas de restauración.</caption>
<tr>
<th>Sistema</th>
<th>Fecha de la prueba</th>
<th>RTO objetivo (h)</th>
<th>Tiempo real (h)</th>
<th>Resultado</th>
<th>Acción correctiva</th>
</tr>
<tr>
<td>C2L</td>
<td>2025-11-03</td>
<td>4</td>
<td>2.1</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>MPS</td>
<td>2025-11-06</td>
<td>4</td>
<td>2.3</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>MDR</td>
<td>2025-11-09</td>
<td>4</td>
<td>2.5</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>OPC</td>
<td>2025-11-12</td>
<td>4</td>
<td>2.7</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>RMG</td>
<td>2025-11-15</td>
<td>4</td>
<td>2.9</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>TLM</td>
<td>2025-11-18</td>
<td>4</td>
<td>3.1</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>SLM</td>
<td>2025-11-21</td>
<td>4</td>
<td>3.3</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>IAM</td>
<td>2025-11-24</td>
<td>4</td>
<td>3.5</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>C2L</td>
<td>2026-02-02</td>
<td>4</td>
<td>2.1</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>MPS</td>
<td>2026-02-05</td>
<td>4</td>
<td>2.3</td>
<td>Satisfactoria</td>
<td></td>
</tr>
</table>

<!-- página 3 -->

<table>
<tr>
<th>Sistema</th>
<th>Fecha de la prueba</th>
<th>RTO objetivo (h)</th>
<th>Tiempo real (h)</th>
<th>Resultado</th>
<th>Acción correctiva</th>
</tr>
<tr>
<td>MDR</td>
<td>2026-02-08</td>
<td>4</td>
<td>2.5</td>
<td>Satisfactoria</td>
<td>-</td>
</tr>
<tr>
<td>OPC</td>
<td>2026-02-11</td>
<td>4</td>
<td>2.7</td>
<td>Satisfactoria</td>
<td>-</td>
</tr>
<tr>
<td>RMG</td>
<td>2026-02-14</td>
<td>4</td>
<td>2.9</td>
<td>Satisfactoria</td>
<td>-</td>
</tr>
<tr>
<td>TLM</td>
<td>2026-02-17</td>
<td>4</td>
<td>3.1</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>SLM</td>
<td>2026-02-20</td>
<td>4</td>
<td>3.3</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>IAM</td>
<td>2026-02-23</td>
<td>4</td>
<td>3.5</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>C2L</td>
<td>2026-05-04</td>
<td>4</td>
<td>2.1</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>MPS</td>
<td>2026-05-07</td>
<td>4</td>
<td>2.3</td>
<td>Satisfactoria</td>
<td>-</td>
</tr>
<tr>
<td>MDR</td>
<td>2026-05-10</td>
<td>4</td>
<td>—</td>
<td>Fallida</td>
<td>—</td>
</tr>
<tr>
<td>OPC</td>
<td>2026-05-13</td>
<td>4</td>
<td>2.7</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>RMG</td>
<td>2026-05-16</td>
<td>4</td>
<td>9.5</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>SLM</td>
<td>2026-05-22</td>
<td>4</td>
<td>3.3</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>IAM</td>
<td>2026-05-25</td>
<td>4</td>
<td>3.5</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>C2L</td>
<td>2026-08-03</td>
<td>4</td>
<td>2.1</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>MPS</td>
<td>2026-08-06</td>
<td>4</td>
<td>2.3</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>MDR</td>
<td>2026-08-09</td>
<td>4</td>
<td>2.5</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>OPC</td>
<td>2026-08-12</td>
<td>4</td>
<td>2.7</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>RMG</td>
<td>2026-08-15</td>
<td>4</td>
<td>2.9</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>SLM</td>
<td>2026-08-21</td>
<td>4</td>
<td>3.3</td>
<td>Satisfactoria</td>
<td></td>
</tr>
<tr>
<td>IAM</td>
<td>2026-08-24</td>
<td>4</td>
<td>3.5</td>
<td>Satisfactoria</td>
<td>-</td>
</tr>
</table>

<!-- página 4 -->

## 3. Incidencias de copia


<table>
<caption>Tabla 2. Incidencias de copia.</caption>
<tr>
<th>Fecha</th>
<th>Sistema</th>
<th>Incidencia</th>
<th>Corregida</th>
<th>Copia repetida</th>
</tr>
<tr>
<td>2026-01-18 23:47</td>
<td>C2L</td>
<td>Fallo de verificación</td>
<td>2026-01-19 05:47</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-01-30 00:24</td>
<td>MPS</td>
<td>Espacio insuficiente</td>
<td>2026-01-30 07:24</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-02-10 01:01</td>
<td>MDR</td>
<td>Timeout de red</td>
<td>2026-02-10 09:01</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-02-21 01:38</td>
<td>OPC</td>
<td>Fallo de verificación</td>
<td>2026-02-21 10:38</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-03-04 02:15</td>
<td>RMG</td>
<td>Espacio insuficiente</td>
<td>2026-03-04 12:15</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-03-15 02:52</td>
<td>TLM</td>
<td>Timeout de red</td>
<td>2026-03-21 02:52</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-03-26 03:29</td>
<td>SLM</td>
<td>Fallo de verificación</td>
<td>2026-03-26 10:29</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-04-06 04:06</td>
<td>IAM</td>
<td>Espacio insuficiente</td>
<td>2026-04-06 12:06</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-04-17 04:43</td>
<td>C2L</td>
<td>Timeout de red</td>
<td>2026-04-17 13:43</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-04-28 05:20</td>
<td>MPS</td>
<td>Fallo de verificación</td>
<td>2026-04-28 15:20</td>
<td>Sí</td>
</tr>
</table>

<!-- página 5 -->

<table>
<tr>
<th>Fecha</th>
<th>Sistema</th>
<th>Incidencia</th>
<th>Corregida</th>
<th>Copia repetida</th>
</tr>
<tr>
<td>2026-05-09 05:57</td>
<td>MDR</td>
<td>Espacio insuficiente</td>
<td>2026-05-09 11:57</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-05-20 06:34</td>
<td>OPC</td>
<td>Timeout de red</td>
<td>2026-05-20 13:34</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-05-31 07:11</td>
<td>RMG</td>
<td>Fallo de verificación</td>
<td>2026-05-31 15:11</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-06-11 07:48</td>
<td>TLM</td>
<td>Espacio insuficiente</td>
<td>2026-06-11 16:48</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-06-22 08:25</td>
<td>SLM</td>
<td>Timeout de red</td>
<td>2026-06-22 18:25</td>
<td>No</td>
</tr>
<tr>
<td>2026-07-03 09:02</td>
<td>IAM</td>
<td>Fallo de verificación</td>
<td>2026-07-03 15:02</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-07-14 09:39</td>
<td>C2L</td>
<td>Espacio insuficiente</td>
<td>2026-07-14 16:39</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-07-25 10:16</td>
<td>MPS</td>
<td>Timeout de red</td>
<td>2026-07-25 18:16</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-08-05 10:53</td>
<td>MDR</td>
<td>Fallo de verificación</td>
<td>2026-08-05 19:53</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-08-16 11:30</td>
<td>OPC</td>
<td>Espacio insuficiente</td>
<td>2026-08-16 21:30</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-08-27 12:07</td>
<td>RMG</td>
<td>Timeout de red</td>
<td>2026-08-27 18:07</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-09-07 12:44</td>
<td>TLM</td>
<td>Fallo de verificación</td>
<td>2026-09-07 19:44</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-09-18 13:21</td>
<td>SLM</td>
<td>Espacio insuficiente</td>
<td>2026-09-18 21:21</td>
<td>Sí</td>
</tr>
<tr>
<td>2026-09-29 13:58</td>
<td>IAM</td>
<td>Timeout de red</td>
<td>2026-09-29 22:58</td>
<td>Sí</td>
</tr>
</table>

<!-- página 6 -->

## 4. Copias fuera de línea


<table>
<caption>Tabla 3. Copias fuera de línea.</caption>
<tr>
<th>Sistema</th>
<th>Última copia fuera de línea</th>
<th>Soporte</th>
</tr>
<tr>
<td>C2L</td>
<td>2026-09-28</td>
<td>Cinta en custodia externa</td>
</tr>
<tr>
<td>MPS</td>
<td>2026-09-27</td>
<td>Almacenamiento inmutable</td>
</tr>
<tr>
<td>MDR</td>
<td>2026-09-26</td>
<td>Cinta en custodia externa</td>
</tr>
<tr>
<td>OPC</td>
<td>2026-09-25</td>
<td>Almacenamiento inmutable</td>
</tr>
<tr>
<td>RMG</td>
<td>2026-09-28</td>
<td>Cinta en custodia externa</td>
</tr>
<tr>
<td>TLM</td>
<td>2026-09-27</td>
<td>Almacenamiento inmutable</td>
</tr>
<tr>
<td>SLM</td>
<td>2026-06-02</td>
<td>Cinta en custodia externa</td>
</tr>
<tr>
<td>IAM</td>
<td>—</td>
<td>No se realiza</td>
</tr>
</table>
