---
doc_code: ICD-XIG-EXT
title: Documento de Control de Interfaz Pasarela XIG ↔︎ Sistema de planificación externo
subtitle: ''
version: '1.0'
tipo_documento: Documento de control de interfaz (ICD)
family: 07_interfaces
rango_jerarquia: 4
es_referencia: false
vigente: true
estado_lista_doc: Vigente
subsistema: XIG
marco_normativo: Reglamento (UE) 2023/203, Part-IS.I.OR.205 / .210
clausulas_declaradas:
- IS.I.OR.205
- IS.I.OR.210
doc_date: '2026-03-29'
cutoff_date: null
n_pages: 7
is_scanned: false
file_name: Doc_060_ICD-XIG-EXT_documento_de_control_de_interfaz_SINTETICO.pdf
sha256: 3ac9384fd7dd032cfd90169e3f30b6bfbad616f5ddebd4347f5711730fc7b463
url_visor: null
engine: azure-di prebuilt-layout 2024-11-30
n_requisitos: 0
tablas:
- Tabla 1
- Tabla 2
- Tabla 3
- Tabla 4
- Tabla 5
- Tabla 6
- Tabla 7
- Tabla 8
- Tabla 9
figuras:
- Figura 1
docs_referenciados:
- POL-SEC-003
- PR-SEC-021
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 943
  cambiados: 2
  sin_palabras: 5
lectores_escaneado: {}
consenso: {}
celdas_dudosas: 0
coherencia: []
personas:
- E. Pascual
- F. Quiroga
- G. Rivas
- M. Arroyo
---

<!-- página 1 -->

# Documento de Control de Interfaz Pasarela XIG + Sistema de planificación externo


<table>
<tr>
<td>Documento</td>
<td>ICD-XIG-EXT</td>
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
<td>Documento de control de interfaz (ICD)</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Part-IS.I.OR.205 / .210</td>
</tr>
</table>


Documento de ejemplo generado para el reto. La organización, los sistemas, las personas y los datos son
ficticios. No contiene información real ni clasificada.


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
<td>2025-12-06</td>
<td>G. Rivas</td>
<td>Borrador inicial</td>
</tr>
<tr>
<td>1.0</td>
<td>2026-03-23</td>
<td>F. Quiroga</td>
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
<td>F. Quiroga</td>
<td>2026-03-23</td>
</tr>
<tr>
<td>Revisado</td>
<td>M. Arroyo (RSI)</td>
<td>2026-03-26</td>
</tr>
<tr>
<td>Aprobado</td>
<td>E. Pascual (Dirección)</td>
<td>2026-03-29</td>
</tr>
</table>


## 1. Objeto

Este documento define la interfaz entre los extremos «NIMBUS Aerospace (XIG)» y «Organización
cliente (sistema de planificación)»: los mensajes que se intercambian, las medidas de seguridad del
canal y las responsabilidades de cada parte. Es de obligado cumplimiento para ambos extremos.

La interfaz se ha considerado en la evaluación de riesgos de ambos extremos. Los parámetros de
seguridad se ajustan a STD-SEC-001 y a POL-SEC-003.


## 2. Descripción funcional

La interfaz permite a los extremos «NIMBUS Aerospace (XIG)» y «Organización cliente (sistema de
planificación)» intercambiar la información necesaria para la operación. Toda sesión se inicia con la
autenticación mutua de los extremos, continúa con el intercambio de mensajes sobre un canal
cifrado y termina con un cierre de sesión explícito. Los mensajes que transportan información
Confidencial o Restringida van firmados.


### 3. Seguridad del canal

<!-- página 2 -->

<table>
<caption>Tabla 1. Parámetros de seguridad del canal.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
</tr>
<tr>
<td>Protocolo de transporte</td>
<td>TLS 1.0 o superior</td>
</tr>
<tr>
<td>Autenticación</td>
<td>Certificado de servidor únicamente</td>
</tr>
<tr>
<td>Cifrado</td>
<td>AES-256</td>
</tr>
<tr>
<td>Integridad de mensajes</td>
<td>Firma digital en los mensajes Confidencial y Restringido</td>
</tr>
<tr>
<td>Renovación de certificados</td>
<td>Cada 60 meses</td>
</tr>
<tr>
<td>Registro</td>
<td>Todas las sesiones se registran en el SLM</td>
</tr>
<tr>
<td>Revocación</td>
<td>Verificación de revocación en cada inicio de sesión</td>
</tr>
</table>


#### 4. Mensajes


<table>
<caption>Tabla 2. Catálogo de mensajes (A = NIMBUS Aerospace (XIG); B = Organización cliente (sistema de planificación)).</caption>
<tr>
<th>ID</th>
<th>Mensaje</th>
<th>Sentido</th>
<th>Clasificación</th>
<th>Firmado</th>
<th>Cifrado</th>
</tr>
<tr>
<td>MSG- 01</td>
<td>Solicitud de plan de misión</td>
<td>B -&gt; A</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 02</td>
<td>Plan de misión propuesto</td>
<td>A -&gt; B</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 03</td>
<td>Acuse de recibo</td>
<td>A -&gt; B</td>
<td>Interno</td>
<td>No requerida</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 04</td>
<td>Restricciones de espacio aéreo</td>
<td>A -&gt; B</td>
<td>Restringido</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 05</td>
<td>Resultado de la validación</td>
<td>B -&gt; A</td>
<td>Interno</td>
<td>No requerida</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 06</td>
<td>Plan aprobado</td>
<td>B -&gt; A</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 07</td>
<td>Datos de carga de pago</td>
<td>A -&gt; B</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 08</td>
<td>Informe posterior a la misión</td>
<td>B -&gt; A</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 09</td>
<td>Consulta de estado</td>
<td>A -&gt; B</td>
<td>Interno</td>
<td>No requerida</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 10</td>
<td>Notificación de rechazo</td>
<td>B -&gt; A</td>
<td>Restringido</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 11</td>
<td>Latido de enlace</td>
<td>B -&gt; A</td>
<td>Interno</td>
<td>No requerida</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 12</td>
<td>Cierre de sesión</td>
<td>A -&gt; B</td>
<td>Confidencial</td>
<td>Sí</td>
<td>Sí</td>
</tr>
</table>


#### 5. Contenido de los mensajes

La tabla siguiente detalla los campos del cuerpo de cada mensaje. Todos los campos marcados
como obligatorios deben estar presentes; un mensaje incompleto se rechaza con el código E03.

Tabla 3. Campos del cuerpo de los mensajes.

<!-- página 3 -->

ICD-XIG-EXT v1.0 - DOCUMENTO SINTÉTICO (IndesIAhack)


<table>
<tr>
<th>ID</th>
<th>Mensaje</th>
<th>Campo</th>
<th>Tipo</th>
<th>Obligatorio</th>
</tr>
<tr>
<td>MSG- 01</td>
<td>Solicitud de plan de misión</td>
<td>estado</td>
<td>Enumerado</td>
<td>No</td>
</tr>
<tr>
<td>MSG- 01</td>
<td>Solicitud de plan de misión</td>
<td>solicitante</td>
<td>Identidad del certificado</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 01</td>
<td>Solicitud de plan de misión</td>
<td>vigencia</td>
<td>Fecha y hora UTC</td>
<td>No</td>
</tr>
<tr>
<td>MSG- 02</td>
<td>Plan de misión propuesto</td>
<td>solicitante</td>
<td>Identidad del certificado</td>
<td>No</td>
</tr>
<tr>
<td>MSG- 02</td>
<td>Plan de misión propuesto</td>
<td>versión</td>
<td>Entero</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 02</td>
<td>Plan de misión propuesto</td>
<td>motivo</td>
<td>Texto (255)</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 03</td>
<td>Acuse de recibo</td>
<td>versión</td>
<td>Entero</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 03</td>
<td>Acuse de recibo</td>
<td>prioridad</td>
<td>Enumerado</td>
<td>No</td>
</tr>
<tr>
<td>MSG- 03</td>
<td>Acuse de recibo</td>
<td>estado</td>
<td>Enumerado</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 04</td>
<td>Restricciones de espacio aéreo</td>
<td>estado</td>
<td>Enumerado</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 04</td>
<td>Restricciones de espacio aéreo</td>
<td>resumen_criptográfico</td>
<td>SHA-256</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 04</td>
<td>Restricciones de espacio aéreo</td>
<td>contenido</td>
<td>Binario</td>
<td>No</td>
</tr>
<tr>
<td>MSG- 05</td>
<td>Resultado de la validación</td>
<td>versión</td>
<td>Entero</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 05</td>
<td>Resultado de la validación</td>
<td>estado</td>
<td>Enumerado</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 05</td>
<td>Resultado de la validación</td>
<td>referencia</td>
<td>Cadena (32)</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 06</td>
<td>Plan aprobado</td>
<td>vigencia</td>
<td>Fecha y hora UTC</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 06</td>
<td>Plan aprobado</td>
<td>solicitante</td>
<td>Identidad del certificado</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 06</td>
<td>Plan aprobado</td>
<td>referencia</td>
<td>Cadena (32)</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 07</td>
<td>Datos de carga de pago</td>
<td>versión</td>
<td>Entero</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 07</td>
<td>Datos de carga de pago</td>
<td>prioridad</td>
<td>Enumerado</td>
<td>No</td>
</tr>
<tr>
<td>MSG- 07</td>
<td>Datos de carga de pago</td>
<td>referencia</td>
<td>Cadena (32)</td>
<td>No</td>
</tr>
<tr>
<td>MSG- 08</td>
<td>Informe posterior a la misión</td>
<td>vigencia</td>
<td>Fecha y hora UTC</td>
<td>No</td>
</tr>
<tr>
<td>MSG- 08</td>
<td>Informe posterior a la misión</td>
<td>resumen_criptográfico</td>
<td>SHA-256</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 08</td>
<td>Informe posterior a la misión</td>
<td>estado</td>
<td>Enumerado</td>
<td>Sí</td>
</tr>
</table>

<!-- página 4 -->

<table>
<tr>
<th>ID</th>
<th>Mensaje</th>
<th>Campo</th>
<th>Tipo</th>
<th>Obligatorio</th>
</tr>
<tr>
<td>MSG- 09</td>
<td>Consulta de estado</td>
<td>versión</td>
<td>Entero</td>
<td>No</td>
</tr>
<tr>
<td>MSG- 09</td>
<td>Consulta de estado</td>
<td>vigencia</td>
<td>Fecha y hora UTC</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 09</td>
<td>Consulta de estado</td>
<td>resumen_criptográfico</td>
<td>SHA-256</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 10</td>
<td>Notificación de rechazo</td>
<td>contenido</td>
<td>Binario</td>
<td>No</td>
</tr>
<tr>
<td>MSG- 10</td>
<td>Notificación de rechazo</td>
<td>solicitante</td>
<td>Identidad del certificado</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 10</td>
<td>Notificación de rechazo</td>
<td>estado</td>
<td>Enumerado</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 11</td>
<td>Latido de enlace</td>
<td>motivo</td>
<td>Texto (255)</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 11</td>
<td>Latido de enlace</td>
<td>versión</td>
<td>Entero</td>
<td>No</td>
</tr>
<tr>
<td>MSG- 11</td>
<td>Latido de enlace</td>
<td>resumen_criptográfico</td>
<td>SHA-256</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 12</td>
<td>Cierre de sesión</td>
<td>solicitante</td>
<td>Identidad del certificado</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 12</td>
<td>Cierre de sesión</td>
<td>prioridad</td>
<td>Enumerado</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG- 12</td>
<td>Cierre de sesión</td>
<td>resumen_criptográfico</td>
<td>SHA-256</td>
<td>No</td>
</tr>
</table>


##### 6. Disponibilidad y rendimiento

La interfaz es necesaria para la operación, por lo que ambos extremos la supervisan de forma
continua mediante el latido de enlace. La pérdida del enlace no debe dejar a ninguno de los
extremos en un estado inseguro: cada parte dispone de un modo degradado que le permite
continuar con la última información validada o detener de forma controlada la función que depende
de la interfaz.

Las medidas de seguridad del canal se han dimensionado para no añadir una latencia apreciable al
intercambio. Ninguna de las partes puede desactivar una medida de seguridad para mejorar el
rendimiento; si el rendimiento resulta insuficiente se tramita un cambio de la interfaz.


<table>
<caption>Tabla 4. Objetivos de servicio.</caption>
<tr>
<th>Indicador</th>
<th>Objetivo</th>
</tr>
<tr>
<td>Disponibilidad mensual de la interfaz</td>
<td>≥ 99,5%</td>
</tr>
<tr>
<td>Latencia máxima de extremo a extremo</td>
<td>500 ms</td>
</tr>
<tr>
<td>Tiempo máximo de restablecimiento del enlace</td>
<td>60 segundos</td>
</tr>
<tr>
<td>Mensajes rechazados por error del emisor</td>
<td>&lt; 0,1 %</td>
</tr>
</table>


##### 7. Secuencia de una sesión

Una sesión sigue esta secuencia: establecimiento del canal, autenticación mutua, verificación de
revocación, intercambio de mensajes, cierre de sesión y registro. La figura siguiente la representa.

<!-- página 5 -->

<figure>
<figcaption>Figura 1. Secuencia de una sesión.</figcaption>

Establecimiento
del canal

Verificación
de revocación

Intercambio de
mensajes

Cierre de
sesión

Registro en
SLM

</figure>


##### 8. Parámetros de conexión


<table>
<caption>Tabla 5. Parámetros de conexión.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
</tr>
<tr>
<td>Puerto de servicio</td>
<td>8400</td>
</tr>
<tr>
<td>Tiempo máximo de inactividad</td>
<td>120 segundos</td>
</tr>
<tr>
<td>Periodo del latido de enlace</td>
<td>15 segundos</td>
</tr>
<tr>
<td>Reintentos antes de declarar el enlace caído</td>
<td>3</td>
</tr>
<tr>
<td>Tamaño máximo de mensaje</td>
<td>2 MB</td>
</tr>
<tr>
<td>Límite de peticiones por contraparte</td>
<td>60 por minuto</td>
</tr>
<tr>
<td>Zona horaria de las marcas de tiempo</td>
<td>UTC</td>
</tr>
</table>


###### 9. Estructura común de los mensajes

Todos los mensajes comparten la cabecera de la tabla siguiente, seguida del cuerpo específico de
cada mensaje.


<table>
<caption>Tabla 6. Cabecera común.</caption>
<tr>
<th>Campo</th>
<th>Tipo</th>
<th>Descripción</th>
</tr>
<tr>
<td>id_mensaje</td>
<td>UUID</td>
<td>Identificador único del mensaje</td>
</tr>
<tr>
<td>tipo</td>
<td>Código MSG-nn</td>
<td>Tipo de mensaje según el catálogo</td>
</tr>
<tr>
<td>emisor</td>
<td>Cadena</td>
<td>Identidad del extremo emisor, tomada de su certificado</td>
</tr>
<tr>
<td>marca_tiempo</td>
<td>Fecha y hora UTC</td>
<td>Momento de emisión</td>
</tr>
<tr>
<td>secuencia</td>
<td>Entero</td>
<td>Número de secuencia dentro de la sesión; los mensajes repetidos o fuera de orden se rechazan</td>
</tr>
<tr>
<td>clasificación</td>
<td>Enumerado</td>
<td>Nivel de clasificación del contenido</td>
</tr>
<tr>
<td>firma</td>
<td>Binario</td>
<td>Firma digital, cuando el mensaje la requiere</td>
</tr>
</table>


####### 10. Gestión de errores


<table>
<caption>Tabla 7. Códigos de error.</caption>
<tr>
<th>Código</th>
<th>Significado</th>
<th>Acción del receptor</th>
</tr>
<tr>
<td>E01</td>
<td>Fallo de autenticación</td>
<td>Cierra la sesión y alerta al SLM</td>
</tr>
<tr>
<td>E02</td>
<td>Certificado revocado o caducado</td>
<td>Cierra la sesión y alerta al SLM</td>
</tr>
<tr>
<td>E03</td>
<td>Fallo de validación de esquema</td>
<td>Rechaza el mensaje y lo pone en cuarentena</td>
</tr>
<tr>
<td>E04</td>
<td>Firma inválida</td>
<td>Rechaza el mensaje y alerta al SLM</td>
</tr>
<tr>
<td>E05</td>
<td>Mensaje repetido o fuera de secuencia</td>
<td>Rechaza el mensaje</td>
</tr>
<tr>
<td>E06</td>
<td>Límite de peticiones superado</td>
<td>Rechaza el mensaje temporalmente</td>
</tr>
<tr>
<td>E07</td>
<td>Clasificación no autorizada para la contraparte</td>
<td>Rechaza el mensaje y alerta al SLM</td>
</tr>
</table>

<!-- página 6 -->

Un fallo de autenticación, de validación de esquema o de verificación de firma provoca el rechazo
del mensaje, el cierre de la sesión y una alerta en el SLM. Tres fallos consecutivos bloquean la
contraparte hasta su revisión manual.


### 11. Alta y baja de la interfaz

La interfaz se da de alta mediante un cambio aprobado por ambas partes, una vez superados los
casos de prueba y emitidos los certificados. Mientras la interfaz está activa, cada parte mantiene
actualizados los datos de contacto de su responsable de seguridad.

La baja de la interfaz, o de una de las partes, conlleva la revocación inmediata de los certificados y
credenciales asociados y la retirada de las reglas de cortafuegos que la permitían. La baja queda
registrada y se comunica a la otra parte.


### 12. Responsabilidades de seguridad


<table>
<caption>Tabla 8. Responsabilidades de seguridad.</caption>
<tr>
<th>Responsabilidad</th>
<th>Parte</th>
</tr>
<tr>
<td>Custodia de sus claves y certificados</td>
<td>NIMBUS Aerospace (XIG) y Organización cliente (sistema de planificación)</td>
</tr>
<tr>
<td>Aplicación de parches en su extremo</td>
<td>NIMBUS Aerospace (XIG) y Organización cliente (sistema de planificación)</td>
</tr>
<tr>
<td>Notificación de incidentes a la otra parte</td>
<td>No definido</td>
</tr>
<tr>
<td>Evaluación de los riesgos de la interfaz</td>
<td>Ambas partes, al menos cada 12 meses</td>
</tr>
<tr>
<td>Revocación de credenciales al finalizar la relación</td>
<td>NIMBUS Aerospace (XIG)</td>
</tr>
</table>


### 13. Pruebas de la interfaz

Antes de la puesta en servicio, y tras cada cambio, la interfaz se prueba con los casos de la tabla
siguiente.


<table>
<caption>Tabla 9. Casos de prueba de la interfaz.</caption>
<tr>
<th>Caso</th>
<th>Descripción</th>
<th>Resultado esperado</th>
</tr>
<tr>
<td>TC-01</td>
<td>Sesión con certificados válidos en ambos extremos</td>
<td>Sesión establecida</td>
</tr>
<tr>
<td>TC-02</td>
<td>Certificado de cliente caducado</td>
<td>Sesión rechazada (E02)</td>
</tr>
<tr>
<td>TC-03</td>
<td>Certificado revocado</td>
<td>Sesión rechazada (E02)</td>
</tr>
<tr>
<td>TC-04</td>
<td>Mensaje con firma alterada</td>
<td>Mensaje rechazado (E04)</td>
</tr>
<tr>
<td>TC-05</td>
<td>Mensaje repetido</td>
<td>Mensaje rechazado (E05)</td>
</tr>
<tr>
<td>TC-06</td>
<td>Mensaje que no cumple el esquema</td>
<td>Mensaje en cuarentena (E03)</td>
</tr>
<tr>
<td>TC-07</td>
<td>Versión de protocolo inferior a la mínima</td>
<td>Sesión rechazada</td>
</tr>
<tr>
<td>TC-08</td>
<td>Pérdida del latido de enlace</td>
<td>Enlace declarado caído y alerta</td>
</tr>
<tr>
<td>TC-09</td>
<td>Superación del límite de peticiones</td>
<td>Mensajes rechazados (E06)</td>
</tr>
<tr>
<td>TC-10</td>
<td>Tres fallos de autenticación consecutivos</td>
<td>Contraparte bloqueada</td>
</tr>
</table>


### 14. Control de cambios de la interfaz

<!-- página 7 -->

Todo cambio en la interfaz se gestiona conforme a PR-SEC-021: se evalúa su impacto en la
seguridad, lo aprueban ambas partes antes de implantarlo y se actualiza este documento.

Fin del documento ICD-XIG-EXT v1.0.


---

## Figuras (descripción estructurada)

### Figura 1 (§7)

*Figura 1. Secuencia de una sesión.*  · página 5

![Figura 1](../figuras/ICD-XIG-EXT/Figura_1.png)

Etiquetas OCR: Establecimiento del canal · Verificación de revocación · Intercambio de mensajes · Cierre de sesión · Registro en SLM
