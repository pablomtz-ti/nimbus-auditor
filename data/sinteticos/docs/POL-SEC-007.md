---
doc_code: POL-SEC-007
title: ''
subtitle: ''
version: '1.0'
tipo_documento: Política del ISMS
family: 02_politicas_y_estandares
rango_jerarquia: 4
es_referencia: false
vigente: null
estado_lista_doc: null
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-03-20'
cutoff_date: null
n_pages: 3
is_scanned: false
file_name: POL-SEC-007_prueba_SINTETICO.pdf
sha256: a4895fe378025b0e598a5797764a0cb6d2640f93c828e15c774dcdfdd0f670a1
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 10
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
- Tabla 4
figuras: []
docs_referenciados:
- ISMS-POL-NIMBUS
- PR-SEC-012
- SRS-SEC-AVS
- SRS-SEC-PLD
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 227
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- N. Iturbe
- R. Calvo
- S. Barrios
---

<!-- página 1 -->

<table>
<tr>
<td>Documento</td>
<td>POL-SEC-007</td>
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
<td>Política del ISMS</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)</td>
</tr>
</table>


# Política de Seguridad de la Aviónica Embarcada y del Despliegue Operativo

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
<td>2026-03-20</td>
<td>N. Iturbe</td>
<td>Primera edición</td>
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
<td>S. Barrios</td>
<td>2026-03-12</td>
</tr>
<tr>
<td>Revisado</td>
<td>R. Calvo</td>
<td>2026-03-16</td>
</tr>
<tr>
<td>Aprobado</td>
<td>N. Iturbe</td>
<td>2026-03-20</td>
</tr>
</table>


## 1. Objeto

Esta política fija las directrices de seguridad de la información de los sistemas embarcados de la plataforma no
tripulada y de su operación en despliegue, en desarrollo de ISMS-POL-NIMBUS.


## 2. Alcance

Aplica a la aviónica de misión, al enlace táctico, a la carga útil y a la consola de mantenimiento, en la base
principal y en los despliegues operativos, y al personal propio y de proveedores.


## 3. Documentos relacionados


<table>
<caption>Tabla 1. Documentos relacionados.</caption>
<tr>
<th>Código</th>
<th>Título</th>
</tr>
<tr>
<td>ISMS-POL-NIMBUS</td>
<td>Política del sistema de gestión de seguridad de la información</td>
</tr>
<tr>
<td>STD-SEC-001</td>
<td>Estándar corporativo de parámetros de seguridad</td>
</tr>
<tr>
<td>PR-SEC-012</td>
<td>Procedimiento de gestión de incidentes</td>
</tr>
</table>


## 4. Principios

Las directrices de esta política son de obligado cumplimiento y nunca pueden ser menos exigentes que el
estándar STD-SEC-001 vigente.


## 5. Definiciones

Directriz: regla de obligado cumplimiento identificada como DIR-nn. Despliegue operativo: operación de la
plataforma fuera de la base principal, en instalaciones temporales.

<!-- página 2 -->

## 6. Roles

La dirección aprueba la política; el RSI la mantiene y supervisa su cumplimiento; el propietario de cada sistema
la aplica; todo el personal la conoce y la cumple.


## 7. Directrices


### 7.1 Gobierno y acceso

DIR-01 - Todo sistema embarcado de la plataforma tendrá un propietario designado, responsable de aplicar esta
política y de mantener su inventario de activos.

DIR-02 - Todo acceso remoto a la aviónica de misión, incluido el mantenimiento, exigirá autenticación multifactor
sin excepciones.


### 7.2 Criptografía

DIR-03 - Las claves criptográficas del enlace táctico y de la carga útil se renovarán al menos cada 24 meses.

DIR-04 - Las claves maestras se custodiarán en módulos de seguridad hardware con control dual y nunca se
exportarán en claro.


### 7.3 Registro

DIR-05 - Los eventos de seguridad de los sistemas embarcados deberían registrarse cuando sea posible y
descargarse tras cada misión.

DIR-06 - Los registros descargados se conservarán al menos 24 meses y se protegerán frente a alteraciones.


### 7.4 Despliegue operativo

DIR-07 - Durante un despliegue operativo, el personal de vuelo podrá acceder a la consola de mantenimiento sin
segundo factor desde la red de la base, para no retrasar la preparación de la misión.

DIR-08 - Los soportes extraíbles con planes de misión se cifrarán y se registrará su custodia de extremo a
extremo.


### 7.5 Cambios e incidentes

DIR-09 - Todo cambio en el software embarcado requerirá una evaluación de impacto de seguridad y la
aprobación del propietario antes de su carga.

DIR-10 - Los incidentes de seguridad se comunicarán al RSI en cuanto se detecten y se tratarán conforme a PR-
SEC-012.


## 8. Aplicación por subsistema


<table>
<caption>Tabla 2. Aplicación por subsistema.</caption>
<tr>
<th>Subsistema</th>
<th>Especificación</th>
<th>Activos de mayor relevancia</th>
</tr>
<tr>
<td>AVS - Aviónica de misión</td>
<td>SRS-SEC-AVS</td>
<td>Computador de misión; terminal del enlace táctico</td>
</tr>
<tr>
<td>PLD - Carga útil de sensores</td>
<td>SRS-SEC-PLD</td>
<td>Sensores electroópticos; grabador de datos</td>
</tr>
<tr>
<td>MNT - Consola de mantenimiento</td>
<td>SRS-SEC-AVS</td>
<td>Consola de mantenimiento; pasarela remota</td>
</tr>
</table>


## 9. Excepciones

Cualquier excepción a estas directrices la aprueba el RSI por escrito, con plazo y medidas compensatorias, y se
registra en el registro de excepciones.


## 10. Responsabilidades

Tabla 3. Matriz RACI.

Actividad

Dirección

RSI

Propietario del sistema

Personal

<!-- página 3 -->

<table>
<tr>
<td>Aprobación de la política</td>
<td>A</td>
<td>R</td>
<td>C</td>
<td>I</td>
</tr>
<tr>
<td>Gestión de claves del enlace</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Aceptación del riesgo residual</td>
<td>C</td>
<td>R</td>
<td>R</td>
<td>I</td>
</tr>
<tr>
<td>Descarga de registros tras la misión</td>
<td>I</td>
<td>A</td>
<td>R</td>
<td>I</td>
</tr>
</table>


## 11. Indicadores


<table>
<caption>Tabla 4. Indicadores de cumplimiento.</caption>
<tr>
<th>Indicador</th>
<th>Objetivo</th>
<th>Medición</th>
<th>Directriz</th>
</tr>
<tr>
<td>Accesos remotos con MFA</td>
<td>100 %</td>
<td>Mensual</td>
<td>DIR-02</td>
</tr>
<tr>
<td>Claves renovadas en plazo</td>
<td>100 %</td>
<td>Trimestral</td>
<td>DIR-03</td>
</tr>
<tr>
<td>Soportes extraíbles sin registro de custodia</td>
<td>0</td>
<td>Por despliegue</td>
<td>DIR-12</td>
</tr>
</table>
