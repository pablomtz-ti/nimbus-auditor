---
doc_code: IVS-SEC-AVS
title: ''
subtitle: ''
version: '1.0'
tipo_documento: Informe de veriﬁcación de seguridad
family: 06_verificacion
rango_jerarquia: 5
es_referencia: false
vigente: null
estado_lista_doc: null
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-06-05'
cutoff_date: null
n_pages: 4
is_scanned: false
file_name: IVS-SEC-AVS_prueba_SINTETICO.pdf
sha256: 8fbac2f9ce90aab2bac1a8c0c8f69265b49e1cc3db9ee8691c517306471c066e
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 1
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
- Tabla 4
figuras: []
docs_referenciados:
- SRS-SEC-AVS
texto_capa_pdf:
  reemplazados: 523
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- M. Sorní
- N. Iturbe
- R. Calvo
- T. Galindo
---

<!-- página 1 -->

<table>
<tr>
<td>Documento</td>
<td>IVS-SEC-AVS</td>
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
<td>Informe de verificación de seguridad</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)</td>
</tr>
</table>


# Informe de Verificación de Seguridad Subsistema AVS - Aviónica de Misión y Enlace Táctico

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
<td>2026-05-25</td>
<td>T. Galindo</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-06-05</td>
<td>T. Galindo</td>
<td>Edición aprobada</td>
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
<td>T. Galindo</td>
<td>2026-06-01</td>
</tr>
<tr>
<td>Revisado</td>
<td>R. Calvo</td>
<td>2026-06-03</td>
</tr>
<tr>
<td>Aprobado</td>
<td>N. Iturbe</td>
<td>2026-06-05</td>
</tr>
</table>


## 1. Objeto

Este informe recoge la verificación de los requisitos de seguridad de SRS-SEC-AVS v2.0 conforme al plan de
verificación PV-AVS-01, aprobado el 2026-04-10. Se verifican todos los requisitos obligatorios de la
especificación con el método que esta define para cada uno.


## 2. Entorno y equipo de verificación

La verificación se ha realizado en el banco de integración del subsistema y en la plataforma de operación, con la
configuración de referencia CFG-AVS-2.0.


<table>
<caption>Tabla 1. Equipo de verificación.</caption>
<tr>
<th>Función</th>
<th>Persona</th>
</tr>
<tr>
<td>Responsable de verificación</td>
<td>T. Galindo</td>
</tr>
<tr>
<td>Ingeniero de pruebas</td>
<td>M. Sorní</td>
</tr>
<tr>
<td>Observador del propietario</td>
<td>R. Calvo</td>
</tr>
</table>


## 3. Resumen de resultados


<table>
<caption>Tabla 2. Resumen de resultados.</caption>
<tr>
<th>Resultado</th>
<th>Número de requisitos</th>
</tr>
<tr>
<td>Conforme</td>
<td>29</td>
</tr>
<tr>
<td>No conforme</td>
<td>0</td>
</tr>
<tr>
<td>No verificado</td>
<td>0</td>
</tr>
</table>

<!-- página 2 -->

## 4. Resultados por requisito

Cada resultado «Conforme» se apoya en la evidencia registrada en el repositorio de verificación.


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
<td>AVS-SEC-001</td>
<td>Revisión documental</td>
<td>2026-04-21</td>
<td>Conforme</td>
<td>EV-AVS-100</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-002</td>
<td>Revisión documental</td>
<td>2026-04-22</td>
<td>Conforme</td>
<td>EV-AVS-101</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-003</td>
<td>Análisis</td>
<td>2026-04-23</td>
<td>Conforme</td>
<td>EV-AVS-102</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-004</td>
<td>Análisis</td>
<td>2026-04-24</td>
<td>Conforme</td>
<td>EV-AVS-103</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-005</td>
<td>Análisis</td>
<td>2026-04-25</td>
<td>Conforme</td>
<td>EV-AVS-104</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-006</td>
<td>Revisión documental</td>
<td>2026-04-26</td>
<td>Conforme</td>
<td>EV-AVS-105</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-007</td>
<td>Inspección</td>
<td>2026-04-27</td>
<td>Conforme</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-008</td>
<td>Inspección</td>
<td>2026-04-28</td>
<td>Conforme</td>
<td>EV-AVS-107</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-009</td>
<td>Revisión documental</td>
<td>2026-04-29</td>
<td>Conforme</td>
<td>EV-AVS-108</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-010</td>
<td>Prueba</td>
<td>2026-03-02</td>
<td>Conforme</td>
<td>EV-AVS-109</td>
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
<td>AVS-SEC-011</td>
<td>Prueba</td>
<td>2026-05-01</td>
<td>No conforme</td>
<td>EV-AVS-110</td>
<td>Bloqueo observado a los 30 min (DSV-AVS-01)</td>
</tr>
<tr>
<td>AVS-SEC-012</td>
<td>Prueba</td>
<td>2026-05-02</td>
<td>Conforme</td>
<td>EV-AVS-111</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-013</td>
<td>Inspección</td>
<td>2026-05-03</td>
<td>Conforme</td>
<td>EV-AVS-112</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-014</td>
<td>Inspección</td>
<td>2026-05-04</td>
<td>Conforme</td>
<td>EV-AVS-113</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-015</td>
<td>Inspección</td>
<td>2026-05-05</td>
<td>Conforme</td>
<td>EV-AVS-114</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-017</td>
<td>Inspección</td>
<td>2026-05-06</td>
<td>Conforme</td>
<td>EV-AVS-115</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-018</td>
<td>Inspección</td>
<td>2026-05-07</td>
<td>Conforme</td>
<td>—</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-019</td>
<td>Inspección</td>
<td>2026-05-08</td>
<td>Conforme</td>
<td>EV-AVS-117</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-020</td>
<td>Inspección</td>
<td>2026-05-09</td>
<td>Conforme</td>
<td>EV-AVS-118</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-021</td>
<td>Análisis</td>
<td>2026-05-10</td>
<td>Conforme</td>
<td>EV-AVS-119</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-022</td>
<td>Revisión documental</td>
<td>2026-05-11</td>
<td>Conforme</td>
<td>EV-AVS-120</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-023</td>
<td>Revisión documental</td>
<td>2026-05-12</td>
<td>Conforme</td>
<td>EV-AVS-121</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-024</td>
<td>Revisión documental</td>
<td>2026-05-13</td>
<td>Conforme</td>
<td>EV-AVS-122</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-025</td>
<td>Revisión documental</td>
<td>2026-05-14</td>
<td>Conforme</td>
<td>EV-AVS-123</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-026</td>
<td>Inspección</td>
<td>2026-05-15</td>
<td>Conforme</td>
<td>EV-AVS-124</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-027</td>
<td>Revisión documental</td>
<td>2026-05-16</td>
<td>Conforme</td>
<td>EV-AVS-125</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-028</td>
<td>Prueba</td>
<td>2026-05-17</td>
<td>No conforme</td>
<td>EV-AVS-126</td>
<td>Se acepta acceso remoto con contraseña</td>
</tr>
<tr>
<td>AVS-SEC-029</td>
<td>Inspección</td>
<td>2026-05-18</td>
<td>Conforme</td>
<td>EV-AVS-127</td>
<td>—</td>
</tr>
<tr>
<td>AVS-SEC-095</td>
<td>Prueba</td>
<td>2026-05-20</td>
<td>Conforme</td>
<td>EV-AVS-190</td>
<td>—</td>
</tr>
</table>

<!-- página 4 -->

## 5. Desviaciones

Toda no conformidad se registra como desviación con responsable y fecha comprometida.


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
<td>DSV-AVS-01</td>
<td>AVS-SEC-011</td>
<td>El bloqueo de sesión se produce a los 30 min</td>
<td>R. Calvo</td>
<td>2026-07-31</td>
</tr>
</table>


## 6. Conclusión

El subsistema AVS satisface los requisitos de seguridad de SRS-SEC-AVS, con las desviaciones de la Tabla 4
en tratamiento.
