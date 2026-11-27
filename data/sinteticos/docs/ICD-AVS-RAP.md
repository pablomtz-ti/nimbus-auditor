---
doc_code: ICD-AVS-RAP
title: ''
subtitle: ''
version: '1.1'
tipo_documento: Documento de control de interfaz (ICD)
family: 07_interfaces
rango_jerarquia: 4
es_referencia: false
vigente: null
estado_lista_doc: null
subsistema: null
marco_normativo: Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)
clausulas_declaradas: []
doc_date: '2026-04-02'
cutoff_date: null
n_pages: 3
is_scanned: false
file_name: ICD-AVS-RAP_prueba_SINTETICO.pdf
sha256: 8f81a07fffa664c026aac2effe79fa4d6b6a2fe759b42e17a1db5d1dacd1b430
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
figuras: []
docs_referenciados:
- STD-SEC-001
texto_capa_pdf:
  reemplazados: 355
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
<td>ICD-AVS-RAP</td>
</tr>
<tr>
<td>Versión</td>
<td>1.1</td>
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
<td>Documento de control de interfaz (ICD)</td>
</tr>
<tr>
<td>Marco normativo</td>
<td>Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)</td>
</tr>
</table>


# Documento de Control de Interfaz Aviónica AVS - Centro de mantenimiento Rapace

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
<td>2025-11-04</td>
<td>S. Barrios</td>
<td>Primera edición</td>
</tr>
<tr>
<td>1.1</td>
<td>2026-04-02</td>
<td>S. Barrios</td>
<td>Nuevos mensajes de diagnóstico</td>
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
<td>2026-03-27</td>
</tr>
<tr>
<td>Revisado</td>
<td>R. Calvo</td>
<td>2026-03-31</td>
</tr>
<tr>
<td>Aprobado</td>
<td>N. Iturbe</td>
<td>2026-04-02</td>
</tr>
</table>


## 1. Objeto

Este documento define la interfaz entre el subsistema AVS de NIMBUS (parte A) y el centro de mantenimiento
de Rapace Avionics Services (parte B): canal, mensajes, conexión, responsabilidades y control de cambios.


## 2. Descripción funcional

La parte B ejecuta el mantenimiento remoto de la aviónica de misión. Todos los mensajes de clasificación
Restringido o superior se firman y se cifran extremo a extremo; los mensajes Interno se cifran en tránsito.


## 3. Seguridad del canal

Los parámetros del canal se ajustan al estándar STD-SEC-001 vigente.


<table>
<caption>Tabla 1. Parámetros de seguridad del canal.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
</tr>
<tr>
<td>Protocolo de transporte</td>
<td>TLS 1.1 o superior</td>
</tr>
<tr>
<td>Autenticación de los extremos</td>
<td>Mutua por certificado X.509</td>
</tr>
<tr>
<td>Cifrado de la carga</td>
<td>AES-256-GCM</td>
</tr>
<tr>
<td>Cierre de sesión por inactividad</td>
<td>30 minutos</td>
</tr>
<tr>
<td>Bloqueo tras intentos fallidos</td>
<td>5 intentos</td>
</tr>
<tr>
<td>Renovación de certificados</td>
<td>12 meses</td>
</tr>
</table>


## 4. Mensajes

Tabla 2. Catálogo de mensajes (A = Subsistema AVS; B = Rapace).

<!-- página 2 -->

<table>
<tr>
<th>ID</th>
<th>Mensaje</th>
<th>Sentido</th>
<th>Clasificación</th>
<th>Firmado</th>
<th>Cifrado</th>
</tr>
<tr>
<td>MSG-01</td>
<td>Solicitud de sesión de mantenimiento</td>
<td>B -+ A</td>
<td>Interno</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG-02</td>
<td>Aprobación de sesión</td>
<td>A - B</td>
<td>Interno</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG-03</td>
<td>Telemetría de estado de la aviónica</td>
<td>A - B</td>
<td>Restringido</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG-04</td>
<td>Paquete de actualización de firmware</td>
<td>B -+ A</td>
<td>Restringido</td>
<td>No</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG-05</td>
<td>Confirmación de instalación</td>
<td>A -+ B</td>
<td>Interno</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG-06</td>
<td>Parámetros de configuración</td>
<td>B -+ A</td>
<td>Restringido</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG-07</td>
<td>Volcado de registros de diagnóstico</td>
<td>A - B</td>
<td>Confidencial</td>
<td>Sí</td>
<td>No</td>
</tr>
<tr>
<td>MSG-08</td>
<td>Informe de intervención</td>
<td>B -+ A</td>
<td>Interno</td>
<td>Sí</td>
<td>Sí</td>
</tr>
<tr>
<td>MSG-09</td>
<td>Latido de sesión</td>
<td>A + B</td>
<td>Público</td>
<td>No</td>
<td>No</td>
</tr>
<tr>
<td>MSG-10</td>
<td>Cierre de sesión</td>
<td>A ++ B</td>
<td>Interno</td>
<td>Sí</td>
<td>Sí</td>
</tr>
</table>


## 5. Objetivos de servicio


<table>
<caption>Tabla 3. Objetivos de servicio.</caption>
<tr>
<th>Indicador</th>
<th>Objetivo</th>
</tr>
<tr>
<td>Disponibilidad de la pasarela de mantenimiento</td>
<td>≥ 99 %</td>
</tr>
<tr>
<td>Tiempo máximo de establecimiento de sesión</td>
<td>30 s</td>
</tr>
<tr>
<td>Ventana de mantenimiento</td>
<td>Lunes a viernes, 08:00-18:00</td>
</tr>
</table>


## 6. Secuencia de una sesión

El acceso de la parte B se realiza únicamente a través de la pasarela de mantenimiento de NIMBUS, con
autenticación multifactor del técnico y aprobación previa de la sesión por el propietario del subsistema (MSG-01
y MSG-02). La sesión se graba de principio a fin y termina con MSG-10.


## 7. Parámetros de conexión


<table>
<caption>Tabla 4. Parámetros de conexión.</caption>
<tr>
<th>Parámetro</th>
<th>Valor</th>
</tr>
<tr>
<td>Puerto de servicio</td>
<td>9443</td>
</tr>
<tr>
<td>Origen permitido</td>
<td>Rango de direcciones declarado por Rapace</td>
</tr>
<tr>
<td>Duración máxima de la sesión</td>
<td>4 horas</td>
</tr>
<tr>
<td>Acceso de contingencia</td>
<td>Conexión directa al computador de misión con usuario y contraseña si la pasarela no está disponible</td>
</tr>
</table>


## 8. Responsabilidades de seguridad


<table>
<caption>Tabla 5. Responsabilidades de seguridad.</caption>
<tr>
<th>Responsabilidad</th>
<th>Parte</th>
</tr>
<tr>
<td>Custodia de sus claves y certificados</td>
<td>Parte A y parte B</td>
</tr>
<tr>
<td>Gestión de las cuentas de los técnicos</td>
<td>Parte B</td>
</tr>
<tr>
<td>Aprobación de las sesiones</td>
<td>Parte A (propietario del subsistema)</td>
</tr>
<tr>
<td>Revisión de las grabaciones</td>
<td>Parte A</td>
</tr>
<tr>
<td>Notificación de incidentes a la otra parte</td>
<td>—</td>
</tr>
</table>


## 9. Control de cambios de la interfaz

Cualquiera de las partes podrá implantar directamente cambios en la interfaz cuando lo considere necesario; los
cambios se comunicarán a la otra parte en la siguiente reunión trimestral de seguimiento y se incorporarán al
documento en su próxima edición.

<!-- página 3 -->

## 10. Pruebas de la interfaz


<table>
<caption>Tabla 6. Casos de prueba de la interfaz.</caption>
<tr>
<th>Caso</th>
<th>Descripción</th>
<th>Resultado esperado</th>
</tr>
<tr>
<td>TC-01</td>
<td>Sesión con certificados válidos y MFA</td>
<td>Sesión establecida</td>
</tr>
<tr>
<td>TC-02</td>
<td>Sesión sin segundo factor</td>
<td>Sesión rechazada</td>
</tr>
<tr>
<td>TC-03</td>
<td>Certificado caducado</td>
<td>Sesión rechazada y alerta</td>
</tr>
<tr>
<td>TC-04</td>
<td>Inactividad prolongada</td>
<td>Sesión cerrada</td>
</tr>
</table>
