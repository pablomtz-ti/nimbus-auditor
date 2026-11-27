---
doc_code: LOG-INC-2026-S1
title: Registro de Incidentes de Seguridad de la Información Primer semestre de 2026
subtitle: ''
version: '1.0'
tipo_documento: Registro operativo
family: 05_registros_operativos
rango_jerarquia: 5
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.220 / .230 / .245
clausulas_declaradas:
- IS.I.OR.220
- IS.I.OR.230
- IS.I.OR.245
doc_date: '2026-07-18'
cutoff_date: '2026-06-30'
n_pages: 9
is_scanned: false
file_name: Doc_052_LOG-INC-2026-S1_registro_de_incidentes_de_seguridad_de_la_inform_SINTETICO.pdf
sha256: 45abfb961b0b76444ba2d4d825516285896fe81abeb6f9a6443fdb6966e35ffc
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
- Tabla 2
figuras: []
docs_referenciados:
- PR-SEC-029
texto_capa_pdf:
  reemplazados: 2741
  cambiados: 5
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- G. Rivas
- H. Salcedo
- M. Arroyo
---

<!-- página 1 -->

# Registro de Incidentes de Seguridad de la Información Primer semestre de 2026


<table>
<tr>
<td>Documento</td>
<td>LOG-INC-2026-S1</td>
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
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.220 / .230 / .245</td>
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
<td>2026-04-04</td>
<td>G. Rivas</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-07-12</td>
<td>H. Salcedo</td>
<td>Primera emisión aprobada</td>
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
<td>H. Salcedo</td>
<td>2026-07-12</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-07-15</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-07-18</td>
</tr>
</table>


### 1. Objeto

Este documento es el registro de incidentes de seguridad de la información de NIMBUS Aerospace. Se mantiene como registro del ISMS conforme a PR-SEC-029.
Fecha de corte del registro: 2026-06-30.

<!-- página 2 -->

## 2. Registro


<table>
<caption>Tabla 1. Registro de incidentes.</caption>
<tr>
<th>ID</th>
<th>Detección</th>
<th>Sistema</th>
<th>Severidad</th>
<th>Descripción</th>
<th>Inicio respuesta</th>
<th>Notificable</th>
<th>Ref. notificación</th>
<th>Cierre</th>
<th>Causa raíz</th>
<th>Recuperación verificada</th>
</tr>
<tr>
<td>INC-26A-001</td>
<td>2026-01-01 14:40</td>
<td>C2L</td>
<td>Media</td>
<td>Certificado caducado en una interfaz interna</td>
<td>2026-01-01 16:58</td>
<td>No</td>
<td>—</td>
<td>2026-01- 05</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-002</td>
<td>2026-01-02 18:13</td>
<td>MPS</td>
<td>Media</td>
<td>Degradación del enlace satelital de respaldo</td>
<td>2026-01-02 21:20</td>
<td>Sí</td>
<td>NOT-0019</td>
<td>2026-01- 11</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-003</td>
<td>2026-01-03 18:35</td>
<td>MPS</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-01-06 02:57</td>
<td>No</td>
<td>—</td>
<td>2026-01- 19</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-004</td>
<td>2026-01-04 07:17</td>
<td>SLM</td>
<td>Media</td>
<td>Degradación del enlace satelital de respaldo</td>
<td>2026-01-04 14:32</td>
<td>Sí</td>
<td>NOT-0021</td>
<td>2026-01- 15</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-005</td>
<td>2026-01-04 13:44</td>
<td>SUS</td>
<td>Media</td>
<td>Análisis de puertos desde la red corporativa</td>
<td>2026-01-04 15:33</td>
<td>Sí</td>
<td>NOT-0020</td>
<td>2026-01- 23</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-006</td>
<td>2026-01-06 09:25</td>
<td>C2L</td>
<td>Media</td>
<td>Certificado caducado en una interfaz interna</td>
<td>2026-01-06 18:23</td>
<td>No</td>
<td>—</td>
<td>2026-01- 26</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-007</td>
<td>2026-01-09 20:45</td>
<td>SUS</td>
<td>Alta</td>
<td>Alteración detectada en un plan de misión</td>
<td>2026-01-10 10:45</td>
<td>Sí</td>
<td>NOT-0022</td>
<td>2026-01- 16</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-008</td>
<td>2026-01-11 01:38</td>
<td>SLM</td>
<td>Baja</td>
<td>Intentos de acceso fallidos repetidos</td>
<td>2026-01-12 17:50</td>
<td>No</td>
<td>—</td>
<td>2026-01- 18</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-009</td>
<td>2026-01-11 18:26</td>
<td>XIG</td>
<td>Baja</td>
<td>Sesión no bloqueada detectada en una ronda</td>
<td>2026-01-12 13:39</td>
<td>No</td>
<td>—</td>
<td>2026-01- 27</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-010</td>
<td>2026-01-12 06:36</td>
<td>OPC</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-01-14 11:38</td>
<td>No</td>
<td>—</td>
<td>2026-01- 30</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-011</td>
<td>2026-01-12 21:43</td>
<td>TLM</td>
<td>Baja</td>
<td>Correo de suplantación dirigido a un operador</td>
<td>2026-01-13 03:28</td>
<td>No</td>
<td>—</td>
<td>2026-01- 28</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-012</td>
<td>2026-01-13 11:31</td>
<td>RMG</td>
<td>Baja</td>
<td>Correo de suplantación dirigido a un operador</td>
<td>2026-01-15 01:38</td>
<td>No</td>
<td>—</td>
<td>2026-01- 28</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-013</td>
<td>2026-01-15 12:11</td>
<td>TLM</td>
<td>Baja</td>
<td>Sesión no bloqueada detectada en una ronda</td>
<td>2026-01-17 08:11</td>
<td>No</td>
<td>—</td>
<td>2026-02- 02</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-014</td>
<td>2026-01-15 12:36</td>
<td>MPS</td>
<td>Baja</td>
<td>Alerta de firma antimalware desactualizada</td>
<td>2026-01-17 04:15</td>
<td>No</td>
<td>—</td>
<td>2026-01- 20</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-015</td>
<td>2026-01-21 23:21</td>
<td>C2L</td>
<td>Media</td>
<td>Análisis de puertos desde la red corporativa</td>
<td>2026-01-22 09:21</td>
<td>No</td>
<td>—</td>
<td>2026-02- 06</td>
<td>Sí</td>
<td>Sí</td>
</tr>
</table>

<!-- página 3 -->

LOG-INC-2026-S1 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Detección</th>
<th>Sistema</th>
<th>Severidad</th>
<th>Descripción</th>
<th>Inicio respuesta</th>
<th>Notificable</th>
<th>Ref. notificación</th>
<th>Cierre</th>
<th>Causa raíz</th>
<th>Recuperación verificada</th>
</tr>
<tr>
<td>INC-26A-016</td>
<td>2026-01-25 02:06</td>
<td>C2L</td>
<td>Media</td>
<td>Degradación del enlace satelital de respaldo</td>
<td>2026-01-25 15:33</td>
<td>No</td>
<td>—</td>
<td>2026-02- 04</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-017</td>
<td>2026-01-25 13:00</td>
<td>MPS</td>
<td>Baja</td>
<td>Sesión no bloqueada detectada en una ronda</td>
<td>2026-01-27 21:11</td>
<td>No</td>
<td>—</td>
<td>2026-01- 27</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-018</td>
<td>2026-01-25 23:12</td>
<td>XIG</td>
<td>Media</td>
<td>Copia de seguridad fallida durante varios días</td>
<td>2026-01-26 16:09</td>
<td>No</td>
<td>—</td>
<td>2026-02- 12</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-019</td>
<td>2026-01-26 10:52</td>
<td>SUS</td>
<td>Media</td>
<td>Cuenta de proveedor activa tras finalizar la ventana</td>
<td>2026-01-26 20:28</td>
<td>Sí</td>
<td>NOT-0023</td>
<td>2026-01- 31</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-020</td>
<td>2026-01-28 22:25</td>
<td>MPS</td>
<td>Baja</td>
<td>Intentos de acceso fallidos repetidos</td>
<td>2026-01-30 09:55</td>
<td>No</td>
<td>—</td>
<td>2026-02- 01</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-021</td>
<td>2026-01-29 10:08</td>
<td>XIG</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-01-31 03:20</td>
<td>No</td>
<td>—</td>
<td>2026-01- 31</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-022</td>
<td>2026-02-01 21:53</td>
<td>MDR</td>
<td>Baja</td>
<td>Sesión no bloqueada detectada en una ronda</td>
<td>2026-02-03 13:13</td>
<td>No</td>
<td>—</td>
<td>2026-02- 15</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-023</td>
<td>2026-02-02 01:17</td>
<td>XIG</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-02-03 10:00</td>
<td>No</td>
<td>—</td>
<td>2026-02- 04</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-024</td>
<td>2026-02-05 13:21</td>
<td>SLM</td>
<td>Media</td>
<td>Certificado caducado en una interfaz interna</td>
<td>2026-02-06 02:21</td>
<td>No</td>
<td>—</td>
<td>2026-02- 22</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-025</td>
<td>2026-02-05 20:35</td>
<td>XIG</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-02-07 11:39</td>
<td>No</td>
<td>—</td>
<td>2026-02- 12</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-026</td>
<td>2026-02-07 00:29</td>
<td>OPC</td>
<td>Media</td>
<td>Análisis de puertos desde la red corporativa</td>
<td>2026-02-07 08:00</td>
<td>Sí</td>
<td>NOT-0024</td>
<td>2026-02- 16</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-027</td>
<td>2026-02-08 01:32</td>
<td>SLM</td>
<td>Baja</td>
<td>Intentos de acceso fallidos repetidos</td>
<td>2026-02-10 08:19</td>
<td>No</td>
<td>—</td>
<td>2026-02- 28</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-028</td>
<td>2026-02-10 11:37</td>
<td>OPC</td>
<td>Baja</td>
<td>Alerta de firma antimalware desactualizada</td>
<td>2026-02-12 17:41</td>
<td>No</td>
<td>—</td>
<td>2026-02- 16</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-029</td>
<td>2026-02-11 16:18</td>
<td>MPS</td>
<td>Media</td>
<td>Degradación del enlace satelital de respaldo</td>
<td>2026-02-11 18:52</td>
<td>No</td>
<td>—</td>
<td>2026-02- 23</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-030</td>
<td>2026-02-12 13:32</td>
<td>OPC</td>
<td>Media</td>
<td>Análisis de puertos desde la red corporativa</td>
<td>2026-02-12 15:09</td>
<td>No</td>
<td>—</td>
<td>2026-02- 18</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-031</td>
<td>2026-02-15 09:52</td>
<td>SUS</td>
<td>Baja</td>
<td>Alerta de firma antimalware desactualizada</td>
<td>2026-02-15 15:58</td>
<td>No</td>
<td>—</td>
<td>2026-02- 21</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-032</td>
<td>2026-02-17 20:38</td>
<td>TLM</td>
<td>Baja</td>
<td>Soporte extraíble no autorizado bloqueado</td>
<td>2026-02-18 22:42</td>
<td>No</td>
<td>—</td>
<td>2026-03- 02</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
</table>

<!-- página 4 -->

LOG-INC-2026-S1 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Detección</th>
<th>Sistema</th>
<th>Severidad</th>
<th>Descripción</th>
<th>Inicio respuesta</th>
<th>Notificable</th>
<th>Ref. notificación</th>
<th>Cierre</th>
<th>Causa raíz</th>
<th>Recuperación verificada</th>
</tr>
<tr>
<td>INC-26A-033</td>
<td>2026-02-20 17:02</td>
<td>XIG</td>
<td>Baja</td>
<td>Alerta de firma antimalware desactualizada</td>
<td>2026-02-21 14:08</td>
<td>No</td>
<td>—</td>
<td>2026-03- 08</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-033</td>
<td>2026-02-20 17:09</td>
<td>IAM</td>
<td>Baja</td>
<td>Correo de suplantación dirigido a un operador</td>
<td>2026-02-21 18:34</td>
<td>No</td>
<td>—</td>
<td>2026-02- 24</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-035</td>
<td>2026-02-21 23:12</td>
<td>IAM</td>
<td>Media</td>
<td>Degradación del enlace satelital de respaldo</td>
<td>2026-02-22 11:03</td>
<td>No</td>
<td>—</td>
<td>2026-02- 23</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-036</td>
<td>2026-02-23 12:39</td>
<td>OPC</td>
<td>Baja</td>
<td>Intentos de acceso fallidos repetidos</td>
<td>2026-02-25 21:15</td>
<td>No</td>
<td>—</td>
<td>2026-03- 10</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-037</td>
<td>2026-02-23 23:11</td>
<td>MPS</td>
<td>Media</td>
<td>Cuenta de proveedor activa tras finalizar la ventana</td>
<td>2026-02-24 10:12</td>
<td>No</td>
<td>—</td>
<td>2026-02- 25</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-038</td>
<td>2026-02-25 23:08</td>
<td>XIG</td>
<td>Baja</td>
<td>Correo de suplantación dirigido a un operador</td>
<td>2026-02-26 13:46</td>
<td>No</td>
<td>—</td>
<td>2026-03- 12</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-039</td>
<td>2026-02-26 00:45</td>
<td>OPC</td>
<td>Media</td>
<td>Copia de seguridad fallida durante varios días</td>
<td>2026-02-26 12:53</td>
<td>Sí</td>
<td>NOT-0025</td>
<td>2026-03- 12</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-040</td>
<td>2026-02-26 04:18</td>
<td>MDR</td>
<td>Baja</td>
<td>Soporte extraíble no autorizado bloqueado</td>
<td>2026-02-27 06:04</td>
<td>No</td>
<td>—</td>
<td>2026-03- 17</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-041</td>
<td>2026-02-26 17:28</td>
<td>IAM</td>
<td>Media</td>
<td>Certificado caducado en una interfaz interna</td>
<td>2026-02-27 12:03</td>
<td>No</td>
<td>—</td>
<td>2026-03- 16</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-042</td>
<td>2026-02-26 23:39</td>
<td>MDR</td>
<td>Media</td>
<td>Degradación del enlace satelital de respaldo</td>
<td>2026-02-27 03:59</td>
<td>No</td>
<td>—</td>
<td>2026-03- 15</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-043</td>
<td>2026-02-27 17:37</td>
<td>MDR</td>
<td>Media</td>
<td>Análisis de puertos desde la red corporativa</td>
<td>2026-02-27 21:57</td>
<td>Sí</td>
<td>NOT-0026</td>
<td>2026-03- 01</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-044</td>
<td>2026-03-01 03:57</td>
<td>SLM</td>
<td>Media</td>
<td>Fallo de validación en una transferencia externa</td>
<td>2026-03-01 11:16</td>
<td>Sí</td>
<td>NOT-0027</td>
<td>2026-03- 13</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-045</td>
<td>2026-03-03 11:06</td>
<td>TLM</td>
<td>Baja</td>
<td>Intentos de acceso fallidos repetidos</td>
<td>2026-03-05 04:21</td>
<td>No</td>
<td>—</td>
<td>2026-03- 09</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-046</td>
<td>2026-03-03 19:49</td>
<td>SUS</td>
<td>Media</td>
<td>Copia de seguridad fallida durante varios días</td>
<td>2026-03-04 14:46</td>
<td>No</td>
<td>—</td>
<td>2026-03- 17</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-047</td>
<td>2026-03-04 15:49</td>
<td>OPC</td>
<td>Media</td>
<td>Copia de seguridad fallida durante varios días</td>
<td>2026-03-05 00:40</td>
<td>No</td>
<td>—</td>
<td>2026-03- 16</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-048</td>
<td>2026-03-09 01:51</td>
<td>TLM</td>
<td>Baja</td>
<td>Sesión no bloqueada detectada en una ronda</td>
<td>2026-03-11 05:34</td>
<td>No</td>
<td>—</td>
<td>2026-03- 18</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-049</td>
<td>2026-03-09 17:02</td>
<td>IAM</td>
<td>Media</td>
<td>Fallo de validación en una transferencia externa</td>
<td>2026-03-09 19:54</td>
<td>Sí</td>
<td>NOT-0028</td>
<td>2026-03- 16</td>
<td>Sí</td>
<td>Sí</td>
</tr>
</table>

<!-- página 5 -->

LOG-INC-2026-S1 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Detección</th>
<th>Sistema</th>
<th>Severidad</th>
<th>Descripción</th>
<th>Inicio respuesta</th>
<th>Notificable</th>
<th>Ref. notificación</th>
<th>Cierre</th>
<th>Causa raíz</th>
<th>Recuperación verificada</th>
</tr>
<tr>
<td>INC-26A-050</td>
<td>2026-03-10 08:00</td>
<td>MPS</td>
<td>Alta</td>
<td>Código malicioso en una estación de planificación</td>
<td>2026-03-10 09:11</td>
<td>Sí</td>
<td>NOT-0029</td>
<td>2026-03- 15</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-051</td>
<td>2026-03-12 07:06</td>
<td>MDR</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-03-14 07:36</td>
<td>No</td>
<td>—</td>
<td>2026-03- 17</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-052</td>
<td>2026-03-15 16:34</td>
<td>IAM</td>
<td>Baja</td>
<td>Sesión no bloqueada detectada en una ronda</td>
<td>2026-03-17 09:41</td>
<td>No</td>
<td>—</td>
<td>2026-03- 17</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-053</td>
<td>2026-03-16 09:19</td>
<td>SLM</td>
<td>Baja</td>
<td>Intentos de acceso fallidos repetidos</td>
<td>2026-03-17 06:07</td>
<td>No</td>
<td>—</td>
<td>2026-04- 05</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-054</td>
<td>2026-03-17 09:48</td>
<td>SUS</td>
<td>Baja</td>
<td>Correo de suplantación dirigido a un operador</td>
<td>2026-03-18 17:31</td>
<td>No</td>
<td>—</td>
<td>2026-03- 24</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-055</td>
<td>2026-03-17 15:58</td>
<td>MDR</td>
<td>Baja</td>
<td>Intentos de acceso fallidos repetidos</td>
<td>2026-03-19 22:11</td>
<td>No</td>
<td>—</td>
<td>2026-04- 03</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-056</td>
<td>2026-03-18 11:41</td>
<td>MDR</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-03-18 18:08</td>
<td>No</td>
<td>—</td>
<td>2026-03- 28</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-057</td>
<td>2026-03-19 05:31</td>
<td>MPS</td>
<td>Media</td>
<td>Pérdida de envío de registros desde un subsistema</td>
<td>2026-03-19 16:02</td>
<td>No</td>
<td>—</td>
<td>2026-03- 23</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-058</td>
<td>2026-03-21 09:17</td>
<td>RMG</td>
<td>Baja</td>
<td>Soporte extraíble no autorizado bloqueado</td>
<td>2026-03-22 08:43</td>
<td>No</td>
<td>—</td>
<td>2026-04- 09</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-059</td>
<td>2026-03-22 06:07</td>
<td>MDR</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-03-24 12:56</td>
<td>No</td>
<td>—</td>
<td>2026-03- 29</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-060</td>
<td>2026-03-23 09:12</td>
<td>TLM</td>
<td>Media</td>
<td>Certificado caducado en una interfaz interna</td>
<td>2026-03-24 03:16</td>
<td>No</td>
<td>—</td>
<td>2026-03- 27</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-061</td>
<td>2026-03-26 19:30</td>
<td>SLM</td>
<td>Media</td>
<td>Cuenta de proveedor activa tras finalizar la ventana</td>
<td>2026-03-27 11:00</td>
<td>No</td>
<td>—</td>
<td>2026-04- 03</td>
<td>Sí</td>
<td>No</td>
</tr>
<tr>
<td>INC-26A-062</td>
<td>2026-03-30 00:55</td>
<td>MDR</td>
<td>Media</td>
<td>Copia de seguridad fallida durante varios días</td>
<td>2026-03-30 05:19</td>
<td>Sí</td>
<td>NOT-0030</td>
<td>2026-04- 01</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-063</td>
<td>2026-03-30 09:17</td>
<td>MDR</td>
<td>Baja</td>
<td>Intentos de acceso fallidos repetidos</td>
<td>2026-03-30 10:52</td>
<td>No</td>
<td>—</td>
<td>2026-04- 07</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-064</td>
<td>2026-04-01 16:34</td>
<td>XIG</td>
<td>Baja</td>
<td>Correo de suplantación dirigido a un operador</td>
<td>2026-04-04 00:32</td>
<td>No</td>
<td>—</td>
<td>2026-04- 21</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-065</td>
<td>2026-04-03 06:46</td>
<td>XIG</td>
<td>Media</td>
<td>Pérdida de envío de registros desde un subsistema</td>
<td>2026-04-03 18:28</td>
<td>No</td>
<td>—</td>
<td>2026-04- 07</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-066</td>
<td>2026-04-03 22:14</td>
<td>SUS</td>
<td>Media</td>
<td>Pérdida de envío de registros desde un subsistema</td>
<td>2026-04-04 10:57</td>
<td>No</td>
<td>—</td>
<td>2026-04- 13</td>
<td>Sí</td>
<td>Sí</td>
</tr>
</table>

<!-- página 6 -->

LOG-INC-2026-S1 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Detección</th>
<th>Sistema</th>
<th>Severidad</th>
<th>Descripción</th>
<th>Inicio respuesta</th>
<th>Notificable</th>
<th>Ref. notificación</th>
<th>Cierre</th>
<th>Causa raíz</th>
<th>Recuperación verificada</th>
</tr>
<tr>
<td>INC-26A-067</td>
<td>2026-04-04 13:22</td>
<td>MDR</td>
<td>Alta</td>
<td>Alteración detectada en un plan de misión</td>
<td>2026-04-04 14:47</td>
<td>Sí</td>
<td>NOT-0031</td>
<td>2026-04- 21</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-068</td>
<td>2026-04-05 14:59</td>
<td>SLM</td>
<td>Alta</td>
<td>Intento de suplantación del enlace C2</td>
<td>2026-04-05 15:58</td>
<td>Sí</td>
<td>—</td>
<td>2026-04- 21</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-069</td>
<td>2026-04-05 18:24</td>
<td>MDR</td>
<td>Baja</td>
<td>Intentos de acceso fallidos repetidos</td>
<td>2026-04-07 02:54</td>
<td>No</td>
<td>—</td>
<td>2026-04- 19</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-070</td>
<td>2026-04-10 21:12</td>
<td>MPS</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-04-12 08:56</td>
<td>No</td>
<td>—</td>
<td>2026-04- 30</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-071</td>
<td>2026-04-15 04:57</td>
<td>IAM</td>
<td>Baja</td>
<td>Alerta de firma antimalware desactualizada</td>
<td>2026-04-16 09:36</td>
<td>No</td>
<td>—</td>
<td>2026-04- 21</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-072</td>
<td>2026-04-17 23:41</td>
<td>MDR</td>
<td>Media</td>
<td>Análisis de puertos desde la red corporativa</td>
<td>2026-04-18 04:52</td>
<td>No</td>
<td>—</td>
<td>2026-05- 03</td>
<td>No</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-073</td>
<td>2026-04-22 19:10</td>
<td>SUS</td>
<td>Baja</td>
<td>Soporte extraíble no autorizado bloqueado</td>
<td>2026-04-24 23:31</td>
<td>No</td>
<td>—</td>
<td>2026-04- 30</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-074</td>
<td>2026-04-22 20:56</td>
<td>RMG</td>
<td>Media</td>
<td>Copia de seguridad fallida durante varios días</td>
<td>2026-04-25 00:56</td>
<td>No</td>
<td>—</td>
<td>2026-05- 04</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-075</td>
<td>2026-04-23 21:46</td>
<td>IAM</td>
<td>Alta</td>
<td>Paquete de actualización con firma inválida</td>
<td>2026-04-24 00:48</td>
<td>Sí</td>
<td>NOT-0032</td>
<td>2026-05- 06</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-076</td>
<td>2026-04-24 01:07</td>
<td>RMG</td>
<td>Media</td>
<td>Copia de seguridad fallida durante varios días</td>
<td>2026-04-26 02:07</td>
<td>No</td>
<td>—</td>
<td>2026-04- 29</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-077</td>
<td>2026-04-25 05:25</td>
<td>MPS</td>
<td>Baja</td>
<td>Correo de suplantación dirigido a un operador</td>
<td>2026-04-25 17:22</td>
<td>No</td>
<td>—</td>
<td>2026-05- 04</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-078</td>
<td>2026-04-26 03:43</td>
<td>TLM</td>
<td>Media</td>
<td>Certificado caducado en una interfaz interna</td>
<td>2026-04-26 14:38</td>
<td>No</td>
<td>—</td>
<td>2026-05- 06</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-079</td>
<td>2026-04-26 10:21</td>
<td>OPC</td>
<td>Baja</td>
<td>Soporte extraíble no autorizado bloqueado</td>
<td>2026-04-28 05:26</td>
<td>No</td>
<td>—</td>
<td>2026-05- 15</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-080</td>
<td>2026-04-28 10:55</td>
<td>C2L</td>
<td>Media</td>
<td>Degradación del enlace satelital de respaldo</td>
<td>2026-04-28 17:38</td>
<td>No</td>
<td>—</td>
<td>2026-05- 12</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-081</td>
<td>2026-04-29 15:36</td>
<td>MPS</td>
<td>Alta</td>
<td>Credencial privilegiada utilizada fuera de la pasarela</td>
<td>2026-04-29 18:14</td>
<td>Sí</td>
<td>NOT-9680</td>
<td>2026-05- 12</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-082</td>
<td>2026-04-30 03:49</td>
<td>XIG</td>
<td>Media</td>
<td>Fallo de validación en una transferencia externa</td>
<td>2026-04-30 20:57</td>
<td>No</td>
<td>—</td>
<td>2026-05- 19</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-083</td>
<td>2026-04-30 08:51</td>
<td>SUS</td>
<td>Media</td>
<td>Pérdida de envío de registros desde un subsistema</td>
<td>2026-05-01 02:48</td>
<td>No</td>
<td>—</td>
<td>2026-04- 22</td>
<td>Sí</td>
<td>Sí</td>
</tr>
</table>

<!-- página 7 -->

LOG-INC-2026-S1 v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Detección</th>
<th>Sistema</th>
<th>Severidad</th>
<th>Descripción</th>
<th>Inicio respuesta</th>
<th>Notificable</th>
<th>Ref. notificación</th>
<th>Cierre</th>
<th>Causa raíz</th>
<th>Recuperación verificada</th>
</tr>
<tr>
<td>INC-26A-084</td>
<td>2026-05-03 05:08</td>
<td>SUS</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-05-04 21:00</td>
<td>No</td>
<td>—</td>
<td>2026-05- 14</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-085</td>
<td>2026-05-04 06:06</td>
<td>TLM</td>
<td>Baja</td>
<td>Alerta de firma antimalware desactualizada</td>
<td>2026-05-04 12:12</td>
<td>No</td>
<td>—</td>
<td>2026-05- 11</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-086</td>
<td>2026-05-04 22:20</td>
<td>SLM</td>
<td>Media</td>
<td>Análisis de puertos desde la red corporativa</td>
<td>2026-05-05 04:19</td>
<td>No</td>
<td>—</td>
<td>2026-05- 13</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-087</td>
<td>2026-05-05 00:35</td>
<td>XIG</td>
<td>Alta</td>
<td>Intento de suplantación del enlace C2</td>
<td>2026-05-05 02:05</td>
<td>Sí</td>
<td>NOT-0033</td>
<td>2026-05- 12</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-088</td>
<td>2026-05-05 01:52</td>
<td>OPC</td>
<td>Media</td>
<td>Copia de seguridad fallida durante varios días</td>
<td>2026-05-05 11:33</td>
<td>No</td>
<td>—</td>
<td>2026-05- 07</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-089</td>
<td>2026-05-08 00:29</td>
<td>XIG</td>
<td>Baja</td>
<td>Soporte extraíble no autorizado bloqueado</td>
<td>2026-05-09 04:37</td>
<td>No</td>
<td>—</td>
<td>2026-05- 25</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-090</td>
<td>2026-05-08 13:26</td>
<td>C2L</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-05-08 18:02</td>
<td>No</td>
<td>—</td>
<td>2026-05- 27</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-091</td>
<td>2026-05-10 06:05</td>
<td>XIG</td>
<td>Baja</td>
<td>Soporte extraíble no autorizado bloqueado</td>
<td>2026-05-10 12:00</td>
<td>No</td>
<td>—</td>
<td>2026-05- 15</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-092</td>
<td>2026-05-12 00:05</td>
<td>TLM</td>
<td>Media</td>
<td>Degradación del enlace satelital de respaldo</td>
<td>2026-05-12 00:32</td>
<td>No</td>
<td>—</td>
<td>2026-05- 27</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-093</td>
<td>2026-05-12 21:02</td>
<td>IAM</td>
<td>Baja</td>
<td>Soporte extraíble no autorizado bloqueado</td>
<td>2026-05-13 16:46</td>
<td>No</td>
<td>—</td>
<td>2026-05- 21</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-094</td>
<td>2026-05-13 05:19</td>
<td>SLM</td>
<td>Alta</td>
<td>Credencial privilegiada utilizada fuera de la pasarela</td>
<td>2026-05-13 05:41</td>
<td>Sí</td>
<td>—</td>
<td>2026-05- 29</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-095</td>
<td>2026-05-16 07:06</td>
<td>OPC</td>
<td>Alta</td>
<td>Credencial privilegiada utilizada fuera de la pasarela</td>
<td>2026-05-16 09:31</td>
<td>Sí</td>
<td>NOT-0035</td>
<td>2026-05- 20</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-096</td>
<td>2026-05-17 02:34</td>
<td>SUS</td>
<td>Media</td>
<td>Cuenta de proveedor activa tras finalizar la ventana</td>
<td>2026-05-17 14:53</td>
<td>Sí</td>
<td>NOT-0034</td>
<td>2026-06- 02</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-097</td>
<td>2026-05-17 12:56</td>
<td>XIG</td>
<td>Alta</td>
<td>Código malicioso en una estación de planificación</td>
<td>2026-05-17 15:42</td>
<td>Sí</td>
<td>NOT-0040</td>
<td>2026-05- 19</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-098</td>
<td>2026-05-18 00:14</td>
<td>OPC</td>
<td>Baja</td>
<td>Intentos de acceso fallidos repetidos</td>
<td>2026-05-18 05:08</td>
<td>No</td>
<td>—</td>
<td>2026-06- 06</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-099</td>
<td>2026-05-18 07:19</td>
<td>C2L</td>
<td>Alta</td>
<td>Credencial privilegiada utilizada fuera de la pasarela</td>
<td>2026-05-18 08:01</td>
<td>Sí</td>
<td>NOT-0036</td>
<td>2026-05- 23</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-100</td>
<td>2026-05-18 12:39</td>
<td>XIG</td>
<td>Media</td>
<td>Pérdida de envío de registros desde un subsistema</td>
<td>2026-05-19 00:19</td>
<td>Sí</td>
<td>NOT-0037</td>
<td>2026-05- 25</td>
<td>Sí</td>
<td>Sí</td>
</tr>
</table>

<!-- página 8 -->

<table>
<tr>
<th>ID</th>
<th>Detección</th>
<th>Sistema</th>
<th>Severidad</th>
<th>Descripción</th>
<th>Inicio respuesta</th>
<th>Notificable</th>
<th>Ref. notificación</th>
<th>Cierre</th>
<th>Causa raíz</th>
<th>Recuperación verificada</th>
</tr>
<tr>
<td>INC-26A-101</td>
<td>2026-05-20 06:09</td>
<td>SUS</td>
<td>Baja</td>
<td>Soporte extraíble no autorizado bloqueado</td>
<td>2026-05-20 13:46</td>
<td>No</td>
<td>—</td>
<td>2026-05- 31</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-102</td>
<td>2026-05-22 06:44</td>
<td>SLM</td>
<td>Media</td>
<td>Pérdida de envío de registros desde un subsistema</td>
<td>2026-05-22 12:08</td>
<td>No</td>
<td>—</td>
<td>2026-06- 08</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-103</td>
<td>2026-05-22 21:10</td>
<td>MDR</td>
<td>Media</td>
<td>Cuenta de proveedor activa tras finalizar la ventana</td>
<td>2026-05-22 21:58</td>
<td>Sí</td>
<td>NOT-0038</td>
<td>2026-06- 06</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-104</td>
<td>2026-05-23 15:46</td>
<td>OPC</td>
<td>Alta</td>
<td>Interferencia sostenida del enlace de mando</td>
<td>2026-05-23 18:48</td>
<td>Sí</td>
<td>NOT-0039</td>
<td>2026-06- 12</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-105</td>
<td>2026-05-25 02:25</td>
<td>TLM</td>
<td>Baja</td>
<td>Intentos de acceso fallidos repetidos</td>
<td>2026-05-26 22:07</td>
<td>No</td>
<td>—</td>
<td>2026-06- 04</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-106</td>
<td>2026-05-25 15:34</td>
<td>C2L</td>
<td>Media</td>
<td>Degradación del enlace satelital de respaldo</td>
<td>2026-05-26 08:58</td>
<td>No</td>
<td>—</td>
<td>2026-06- 04</td>
<td>Sí</td>
<td>No</td>
</tr>
<tr>
<td>INC-26A-107</td>
<td>2026-05-28 17:52</td>
<td>OPC</td>
<td>Alta</td>
<td>Alteración detectada en un plan de misión</td>
<td>2026-05-28 19:32</td>
<td>Sí</td>
<td>NOT-0041</td>
<td>2026-06- 02</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-108</td>
<td>2026-05-29 06:14</td>
<td>TLM</td>
<td>Alta</td>
<td>Acceso no autorizado a una consola de operador</td>
<td>2026-05-29 06:54</td>
<td>No</td>
<td>—</td>
<td>2026-06- 07</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-109</td>
<td>2026-05-29 06:43</td>
<td>OPC</td>
<td>Baja</td>
<td>Consulta de registros fuera de horario</td>
<td>2026-05-30 16:15</td>
<td>No</td>
<td>—</td>
<td>2026-06- 15</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-110</td>
<td>2026-05-29 18:13</td>
<td>MDR</td>
<td>Baja</td>
<td>Soporte extraíble no autorizado bloqueado</td>
<td>2026-05-31 06:57</td>
<td>No</td>
<td>—</td>
<td>2026-06- 13</td>
<td>No aplica</td>
<td>No aplica</td>
</tr>
<tr>
<td>INC-26A-111</td>
<td>2026-05-31 13:56</td>
<td>OPC</td>
<td>Media</td>
<td>Fallo de validación en una transferencia externa</td>
<td>2026-05-31 16:44</td>
<td>No</td>
<td>—</td>
<td>2026-06- 19</td>
<td>No</td>
<td>Sí</td>
</tr>
<tr>
<td>INC-26A-112</td>
<td>2026-06-01 09:38</td>
<td>XIG</td>
<td>Media</td>
<td>Degradación del enlace satelital de respaldo</td>
<td>2026-06-01 22:49</td>
<td>No</td>
<td>—</td>
<td>2026-06- 03</td>
<td>Sí</td>
<td>Sí</td>
</tr>
</table>


## 3. Resumen del periodo


<table>
<caption>Tabla 2. Incidentes por severidad.</caption>
<tr>
<th>Severidad</th>
<th>Número</th>
</tr>
<tr>
<td>Alta</td>
<td>14</td>
</tr>
<tr>
<td>Media</td>
<td>46</td>
</tr>
<tr>
<td>Baja</td>
<td>52</td>
</tr>
<tr>
<td>Total</td>
<td>112</td>
</tr>
</table>

<!-- página 9 -->

Fin del documento LOG-INC-2026-S1 v1.0.
