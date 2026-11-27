"""Contenido de los 5 documentos sintéticos de prueba (datos NUEVOS, no copiados del corpus) + su clave.

Cada documento es una lista de bloques:
    ("h1", "1. Introducción") · ("h2", "1.1 Objeto") · ("p", texto) · ("req", id, cuerpo, tipo, cláusula, verif)
    ("table", "Tabla 3", "Parámetros de seguridad", columnas, filas)
y metadatos de portada. La clave (GOLD) sigue el formato de data/kit/clave_desarrollo.csv; REQS es la lista de
requisitos con su cláusula correcta y si cumplen (para medir RAG y el veredicto final requisito a requisito).

Umbrales de referencia: STD-SEC-001 v3.0 (vigente en el corpus): sesión 15 min, contraseña 14, revocación 24 h,
TLS ≥ 1.2, rotación de claves 12 meses, respuesta a incidente alto 4 h, vulnerabilidades 7/30/90 d, formación 12 meses,
evaluación de riesgos cada 12 meses, nivel Alto si P×I ≥ 15 y Medio si ≥ 8.
"""
from __future__ import annotations

import random
from datetime import date, datetime, timedelta

ORG = "NIMBUS Aerospace (ficticia) - operador de sistemas aéreos no tripulados de defensa"
CLASIF = "UNCLASSIFIED - DOCUMENTO SINTÉTICO DE PRUEBA"
MARCO = "Reglamento (UE) 2023/203, Anexo II (Part-IS.I.OR)"
AVISO = ("Documento de prueba generado para validar el pipeline. La organización, los sistemas, las personas y los "
         "datos son ficticios. No contiene información real ni clasificada.")


def portada(code, version, tipo):
    return ("table", None, "Portada", ["Campo", "Valor"], [
        ["Documento", code], ["Versión", version], ["Clasificación", CLASIF], ["Organización", ORG],
        ["Tipo de documento", tipo], ["Marco normativo", MARCO]])


def historial(rows):
    return [("h1", "Historial de revisiones"), ("table", None, "Historial", ["Versión", "Fecha", "Autor", "Cambios"], rows)]


def aprobaciones(rows):
    return [("h1", "Aprobaciones"), ("table", None, "Aprobaciones", ["Rol", "Nombre", "Fecha"], rows)]


# =====================================================================================================================
# 1 · SRS-SEC-AVS — especificación (prosa + parámetros + interfaces). Requisitos en el CAPÍTULO 4.
# =====================================================================================================================
SRS = "SRS-SEC-AVS"
# (id, §, cuerpo, tipo, cláusula declarada, verificación | None, cláusula correcta, veredicto, motivo)
SRS_REQS = [
    ("4.1", "Gobernanza y política (IS.I.OR.200)",
     "La seguridad del subsistema solo es efectiva si alguien responde de ella y las medidas parten de un marco común.", [
        ("AVS-SEC-001", "El subsistema AVS tendrá que operarse conforme a la política de seguridad de la información "
         "ISMS-POL-NIMBUS aprobada por la dirección.", "Gobernanza", "IS.I.OR.200", "Revisión documental",
         "IS.I.OR.200", "cumple", ""),
        ("AVS-SEC-002", "Tendrá que designarse un propietario del subsistema AVS, responsable de aplicar las medidas de "
         "seguridad definidas en esta especificación.", "Gobernanza", "IS.I.OR.200", "Revisión documental",
         "IS.I.OR.200", "cumple", ""),
        ("AVS-SEC-003", "Los parámetros de seguridad del subsistema AVS deben ajustarse a los valores del estándar "
         "corporativo STD-SEC-001 vigente.", "Gobernanza", "IS.I.OR.200", "Análisis", "IS.I.OR.200", "cumple", ""),
    ]),
    ("4.2", "Gestión de riesgos (IS.I.OR.205 / .210)",
     "Las medidas solo son proporcionadas si derivan de una evaluación de riesgos actualizada.", [
        ("AVS-SEC-004", "Deberá realizarse una evaluación de riesgos del subsistema AVS antes de su entrada en servicio "
         "y revisarse al menos cada 12 meses.", "Riesgo", "IS.I.OR.205", "Análisis", "IS.I.OR.205", "cumple", ""),
        ("AVS-SEC-005", "La evaluación de riesgos deberá considerar las interfaces del subsistema AVS con otras "
         "organizaciones, incluidos los centros de mantenimiento contratados.", "Riesgo", "IS.I.OR.205", "Análisis",
         "IS.I.OR.205", "cumple", ""),
        ("AVS-SEC-006", "Los riesgos de nivel alto no podrán aceptarse sin tratamiento; su plan de tratamiento debe "
         "aprobarse en un máximo de 30 días desde su identificación.", "Riesgo", "IS.I.OR.210", "Revisión documental",
         "IS.I.OR.210", "cumple", ""),
    ]),
    ("4.3", "Control de accesos (IS.I.OR.210)",
     "El enlace táctico y la aviónica de misión solo deben ser accesibles a personal identificado y autorizado.", [
        ("AVS-SEC-007", "Cada usuario del subsistema AVS dispondrá de un identificador único y personal; no se "
         "permiten cuentas compartidas.", "Acceso", "IS.I.OR.210", "Inspección", "IS.I.OR.210", "cumple", ""),
        ("AVS-SEC-008", "Los derechos de acceso al subsistema AVS se revisarán al menos cada 6 meses.", "Acceso",
         "IS.I.OR.210", "Inspección", "IS.I.OR.210", "cumple", ""),
        ("AVS-SEC-009", "Todo acceso remoto al subsistema AVS exigirá autenticación multifactor, sin excepciones.",
         "Acceso", "IS.I.OR.210", "Prueba", "IS.I.OR.210", "cumple", ""),
        ("AVS-SEC-010", "Las cuentas se bloquearán tras 5 intentos fallidos consecutivos de autenticación.", "Acceso",
         "IS.I.OR.210", "Prueba", "IS.I.OR.210", "cumple", ""),
        ("AVS-SEC-011", "La sesión de los puestos de operación se bloqueará automáticamente tras 30 minutos de "
         "inactividad.", "Acceso", "IS.I.OR.210", "Prueba", "IS.I.OR.210", "no cumple",
         "30 min de inactividad; STD-SEC-001 exige como máximo 15 min."),
        ("AVS-SEC-012", "Las contraseñas de los usuarios del subsistema AVS tendrán una longitud mínima de 10 "
         "caracteres.", "Acceso", "IS.I.OR.210", "Prueba", "IS.I.OR.210", "no cumple",
         "Longitud mínima 10; STD-SEC-001 exige 14 caracteres."),
        ("AVS-SEC-013", "Las cuentas privilegiadas se gestionarán conforme a PR-SEC-020 y se registrará todo su uso.",
         "Acceso", "IS.I.OR.210", "Inspección", "IS.I.OR.210", "cumple", ""),
        ("AVS-SEC-014", "Los accesos del personal que cause baja o cambie de función se revocarán en un plazo máximo "
         "de 72 horas.", "Acceso", "IS.I.OR.210", "Inspección", "IS.I.OR.210", "no cumple",
         "Revocación en 72 h; STD-SEC-001 exige 24 h."),
        ("AVS-SEC-015", "El uso del acceso de emergencia se revisará en un máximo de 5 días tras su utilización.",
         "Acceso", "IS.I.OR.210", None, "IS.I.OR.210", "no cumple", "No define método de verificación."),
    ]),
    ("4.4", "Criptografía (IS.I.OR.210)",
     "La confidencialidad del enlace táctico depende del cifrado y de la custodia de las claves.", [
        ("AVS-SEC-016", "Las comunicaciones del enlace táctico se cifrarán con TLS 1.2 o superior, o con un mecanismo "
         "equivalente aprobado por el RSI.", "Criptografía", "IS.I.OR.210", "Prueba", "IS.I.OR.210", "cumple", ""),
        ("AVS-SEC-017", "Las claves criptográficas del subsistema AVS se rotarán al menos cada 12 meses.",
         "Criptografía", "IS.I.OR.210", "Inspección", "IS.I.OR.210", "cumple", ""),
        ("AVS-SEC-018", "Las claves maestras se custodiarán en un módulo de seguridad hardware con control de acceso "
         "dual.", "Criptografía", "IS.I.OR.210", "Inspección", "IS.I.OR.210", "cumple", ""),
        ("AVS-SEC-019", "Las copias de seguridad de la configuración de misión deberían cifrarse cuando sea posible.",
         "Criptografía", "IS.I.OR.210", "Inspección", "IS.I.OR.210", "no cumple",
         "Redactado como recomendación («deberían… cuando sea posible»): no es obligatorio."),
    ]),
    ("4.5", "Registro y monitorización (IS.I.OR.245)",
     "Los registros son la evidencia de lo ocurrido y deben conservarse íntegros.", [
        ("AVS-SEC-020", "Los registros de seguridad del subsistema AVS se conservarán al menos 24 meses y se "
         "protegerán frente a alteraciones.", "Registro", "IS.I.OR.245", "Inspección", "IS.I.OR.245", "cumple", ""),
    ]),
    ("4.6", "Gestión de incidentes (IS.I.OR.220)",
     "Un incidente en el enlace táctico puede afectar a la misión: la detección y la respuesta deben ser inmediatas.", [
        ("AVS-SEC-021", "La respuesta a los incidentes de severidad alta se iniciará en un máximo de 12 horas desde su "
         "detección.", "Incidentes", "IS.I.OR.220", "Análisis", "IS.I.OR.220", "no cumple",
         "Inicio de respuesta en 12 h; STD-SEC-001 exige 4 h para severidad alta."),
        ("AVS-SEC-022", "Los incidentes se clasificarán según PR-SEC-012 y se tratarán conforme a AVS-SEC-099.",
         "Incidentes", "IS.I.OR.220", "Revisión documental", "IS.I.OR.220", "no cumple",
         "Referencia rota: AVS-SEC-099 no existe en el documento."),
        ("AVS-SEC-023", "Todo incidente se comunicará al RSI a través del esquema de reporte interno en cuanto se "
         "detecte.", "Incidentes", "IS.I.OR.215", "Revisión documental", "IS.I.OR.215", "cumple", ""),
    ]),
    ("4.7", "Proveedores (IS.I.OR.235)",
     "Los centros de mantenimiento contratados acceden a la aviónica: sus obligaciones deben ser contractuales.", [
        ("AVS-SEC-024", "Los contratos con proveedores que accedan al subsistema AVS incluirán el anexo de seguridad "
         "ANX-SEC-SUP y el derecho de auditoría de NIMBUS.", "Proveedores", "IS.I.OR.235", "Revisión documental",
         "IS.I.OR.235", "cumple", ""),
        ("AVS-SEC-025", "Los proveedores notificarán a NIMBUS los incidentes de seguridad que le afecten en un máximo de "
         "24 horas.", "Proveedores", "IS.I.OR.235", "Revisión documental", "IS.I.OR.235", "cumple", ""),
    ]),
    ("4.8", "Personal y formación (IS.I.OR.240)",
     "El personal es la primera línea de defensa del subsistema.", [
        ("AVS-SEC-024", "El personal con acceso al subsistema AVS superará una formación en seguridad antes de recibir "
         "el acceso y la renovará cada 12 meses.", "Personal", "IS.I.OR.240", "Inspección", "IS.I.OR.240",
         "no cumple", "ID duplicado: AVS-SEC-024 ya define un requisito de proveedores en §4.7."),
        ("AVS-SEC-026", "La evaluación de la competencia tras la formación exigirá una puntuación mínima del 80 %.",
         "Personal", "IS.I.OR.255", "Inspección", "IS.I.OR.240", "no cumple",
         "Trazado a IS.I.OR.255 (cambios) cuando trata de formación del personal (IS.I.OR.240)."),
    ]),
    ("4.9", "Gestión de cambios (IS.I.OR.255)",
     "Un cambio no evaluado puede abrir una vía de ataque en la aviónica.", [
        ("AVS-SEC-027", "Todo cambio en el subsistema AVS se evaluará en su impacto de seguridad antes de su "
         "implantación y lo aprobará una persona distinta del solicitante.", "Cambios", "IS.I.OR.255",
         "Revisión documental", "IS.I.OR.255", "cumple", ""),
    ]),
    ("4.10", "Mantenimiento remoto (IS.I.OR.210)",
     "El mantenimiento remoto de los proveedores es la interfaz externa más expuesta del subsistema.", [
        ("AVS-SEC-028", "Las sesiones de mantenimiento remoto de los proveedores podrán realizarse con usuario y "
         "contraseña cuando la pasarela de mantenimiento no esté disponible.", "Acceso", "IS.I.OR.210", "Prueba",
         "IS.I.OR.210", "no cumple", "Contradice AVS-SEC-009 (MFA en todo acceso remoto, sin excepciones)."),
        ("AVS-SEC-029", "Las sesiones de mantenimiento remoto se grabarán y requerirán la aprobación previa del "
         "propietario del subsistema.", "Acceso", "IS.I.OR.210", "Inspección", "IS.I.OR.210", "cumple", ""),
    ]),
]


def srs_blocks():
    b = [portada(SRS, "2.0", "Especificación de requisitos de seguridad (SRS)"),
         ("title", "Especificación de Requisitos de Seguridad Subsistema AVS - Aviónica de Misión y Enlace Táctico"),
         ("p", AVISO)]
    b += historial([["1.0", "2025-06-02", "R. Calvo", "Primera edición"],
                    ["2.0", "2026-03-11", "R. Calvo", "Revisión anual y nuevos requisitos de mantenimiento remoto"]])
    b += aprobaciones([["Elaborado", "R. Calvo", "2026-03-11"], ["Revisado", "S. Barrios", "2026-03-16"],
                       ["Aprobado", "N. Iturbe", "2026-03-18"]])
    b += [("h1", "1. Introducción"), ("h2", "1.1 Objeto"),
          ("p", "Este documento especifica los requisitos de seguridad de la información del subsistema AVS (aviónica "
                "de misión y enlace táctico de datos) de la plataforma no tripulada de NIMBUS Aerospace."),
          ("h2", "1.2 Alcance"),
          ("p", "El alcance comprende el computador de misión, el terminal del enlace táctico, la consola de "
                "mantenimiento y sus interfaces con el segmento terrestre y con los centros de mantenimiento "
                "contratados. Queda fuera el sistema de control de vuelo, cubierto por una especificación propia."),
          ("h2", "1.3 Documentos de referencia"),
          ("table", "Tabla 1", "Documentos de referencia", ["Ref.", "Código", "Título"], [
              ["[R1]", "Reglamento (UE) 2023/203", "Part-IS.I.OR — gestión de riesgos de seguridad de la información"],
              ["[R2]", "STD-SEC-001", "Estándar corporativo de parámetros de seguridad"],
              ["[R3]", "ISMS-POL-NIMBUS", "Política de seguridad de la información"],
              ["[R4]", "PR-SEC-012", "Procedimiento de gestión de incidentes"],
              ["[R5]", "PR-SEC-020", "Procedimiento de gestión de accesos"],
              ["[R6]", "ANX-SEC-SUP", "Anexo de seguridad para proveedores"]]),
          ("h1", "2. Descripción del subsistema"), ("h2", "2.1 Función"),
          ("p", "El subsistema AVS planifica y ejecuta la misión a bordo, distribuye los datos de sensores y mantiene "
                "el enlace táctico cifrado con la estación de control. El capítulo es descriptivo."),
          ("h2", "2.2 Activos"),
          ("table", "Tabla 2", "Inventario de activos del subsistema", ["ID", "Activo", "Propietario", "Clasificación"], [
              ["ACT-AVS-01", "Computador de misión", "R. Calvo", "Restringido"],
              ["ACT-AVS-02", "Terminal del enlace táctico", "R. Calvo", "Restringido"],
              ["ACT-AVS-03", "Consola de mantenimiento", "S. Barrios", "Interno"],
              ["ACT-AVS-04", "Planes de misión", "N. Iturbe", "Restringido"],
              ["ACT-AVS-05", "Claves del enlace", "S. Barrios", "Restringido"]]),
          ("h1", "3. Parámetros de seguridad"),
          ("p", "La tabla resume los parámetros de seguridad aplicables al subsistema y el requisito que los fija."),
          ("table", "Tabla 3", "Parámetros de seguridad del subsistema", ["Parámetro", "Valor", "Requisito"], [
              ["Bloqueo de cuenta", "5 intentos", "AVS-SEC-010"],
              ["Revisión de derechos de acceso", "6 meses", "AVS-SEC-008"],
              ["Rotación de claves", "24 meses", "AVS-SEC-017"],
              ["Conservación de registros", "24 meses", "AVS-SEC-020"],
              ["Notificación de incidentes del proveedor", "24 horas", "AVS-SEC-025"]]),
          ("h1", "4. Requisitos de seguridad")]
    for sec, title, intro, reqs in SRS_REQS:
        b += [("h2", f"{sec} {title}"), ("p", intro)]
        for rid, body, tipo, cl, verif, *_ in reqs:
            b.append(("req", rid, body, tipo, cl, verif))
    b += [("h1", "5. Interfaces"),
          ("table", "Tabla 4", "Interfaces del subsistema", ["ID", "Extremo remoto", "Protocolo", "Autenticación", "Cifrado"], [
              ["IF-AVS-01", "Estación de control C2L", "TLS 1.3", "Mutua por certificado", "AES-256"],
              ["IF-AVS-02", "Servicio de identidad IAM", "TLS 1.2", "Certificado", "AES-256"],
              ["IF-AVS-03", "Centro de mantenimiento Rapace", "TLS 1.0", "Usuario y contraseña", "AES-128"],
              ["IF-AVS-04", "Monitorización SLM", "Syslog sobre TLS 1.2", "Mutua por certificado", "AES-256"]]),
          ("h1", "6. Verificación"),
          ("table", "Tabla 5", "Matriz de verificación", ["Requisito", "Método", "Fase", "Criterio de aceptación"], [
              ["AVS-SEC-004", "Análisis", "Diseño", "Evaluación aprobada y en plazo"],
              ["AVS-SEC-009", "Prueba", "Integración", "Acceso remoto rechazado sin segundo factor"],
              ["AVS-SEC-016", "Prueba", "Integración", "Negociación TLS ≥ 1.2"],
              ["AVS-SEC-020", "Inspección", "Operación", "Registros de 24 meses íntegros"],
              ["AVS-SEC-027", "Revisión documental", "Operación", "Cambios con evaluación previa"]])]
    return b


# =====================================================================================================================
# 2 · EVR-AVS — evaluación de riesgos (mismas cabeceras que el corpus, datos nuevos)
# =====================================================================================================================
EVR = "EVR-AVS"
ASSETS = [("A-01", "Computador de misión"), ("A-02", "Terminal del enlace táctico"), ("A-03", "Planes de misión"),
          ("A-04", "Claves del enlace"), ("A-05", "Interfaz con el centro de mantenimiento"),
          ("A-06", "Registros de vuelo y seguridad")]
THREATS = ["Interceptación del enlace", "Inyección de comandos falsos", "Manipulación del plan de misión",
           "Robo de claves", "Acceso remoto no autorizado", "Malware en la consola", "Borrado de registros",
           "Denegación del enlace", "Suplantación del centro de mantenimiento", "Error de configuración",
           "Fuga de datos de sensores", "Firmware no autorizado", "Pérdida del equipo embarcado",
           "Abuso de cuenta privilegiada", "Fallo de la copia de seguridad", "Suplantación de operador",
           "Alteración de registros", "Acceso físico a la consola", "Interferencia en la sincronización horaria",
           "Uso de componentes no evaluados"]
PEOPLE = ["R. Calvo", "S. Barrios", "N. Iturbe", "T. Galindo", "M. Sorní"]


def _lvl(p, i):
    s = p * i
    return "Alto" if s >= 15 else "Medio" if s >= 8 else "Bajo"


def evr_rows():
    rnd = random.Random(2031)
    rows = []
    for k in range(20):
        rid = f"R-{k + 1:02d}"
        p, i = rnd.randint(1, 5), rnd.randint(2, 5)
        aid, aname = ASSETS[k % len(ASSETS)]
        lvl = _lvl(p, i)
        trat = {"Alto": "Plan de tratamiento aprobado (cifrado, MFA y segmentación)",
                "Medio": "Control adicional y revisión semestral", "Bajo": "Aceptado tras revisión"}[lvl]
        pres, ires = max(1, p - 2), max(1, i - 1)
        res = _lvl(pres, ires)
        if ["Bajo", "Medio", "Alto"].index(res) > ["Bajo", "Medio", "Alto"].index(lvl):
            res = lvl
        rows.append({"ID": rid, "Activo": aname, "Amenaza": THREATS[k], "P": str(p), "I": str(i), "Nivel": lvl,
                     "Tratamiento": trat, "Responsable": PEOPLE[k % 5],
                     "Plazo": (date(2026, 5, 15) + timedelta(days=15 * k)).isoformat(),
                     "Estado": "En curso" if k % 2 else "Planificado", "P res.": str(pres), "I res.": str(ires),
                     "Residual": res})
    # ---- defectos inyectados
    r = rows[3]; r.update(P="4", I="4", Nivel="Medio", Residual="Bajo")              # R-04: 16 → Alto
    r = rows[8]; r.update(P="2", I="3", Nivel="Medio", Residual="Bajo")              # R-09: 6 → Bajo
    r = rows[11]; r.update(P="5", I="4", Nivel="Alto", Tratamiento="Aceptado sin medidas adicionales",
                           Residual="Alto", **{"P res.": "5", "I res.": "4"})        # R-12: Alto sin tratamiento
    r = rows[14]; r.update(P="3", I="3", Nivel="Medio", Residual="Alto",
                           **{"P res.": "4", "I res.": "4"})                         # R-15: residual > inherente
    rows[17]["Activo"] = "Banco de pruebas de integración"                           # R-18: activo no inventariado
    return rows


def evr_blocks():
    rows = evr_rows()
    cols = list(rows[0])
    real = {lv: sum(r["Nivel"] == lv for r in rows) for lv in ("Alto", "Medio", "Bajo")}
    decl = {"Alto": real["Alto"] - 2, "Medio": real["Medio"], "Bajo": real["Bajo"] + 2}  # resumen incoherente
    b = [portada(EVR, "1.0", "Evaluación de riesgos de seguridad de la información"),
         ("title", "Evaluación de Riesgos de Seguridad Subsistema AVS - Aviónica de Misión"), ("p", AVISO)]
    b += historial([["0.9", "2026-03-30", "T. Galindo", "Borrador inicial"], ["1.0", "2026-04-20", "T. Galindo", "Edición aprobada"]])
    b += aprobaciones([["Elaborado", "T. Galindo", "2026-04-14"], ["Revisado", "R. Calvo", "2026-04-17"],
                       ["Aprobado", "N. Iturbe", "2026-04-20"]])
    b += [("h1", "1. Objeto"),
          ("p", "Este documento recoge la evaluación de riesgos de seguridad de la información del subsistema AVS, "
                "realizada el 2026-04-20. Sustituye a la evaluación anterior, de fecha 2024-09-12."),
          ("h1", "2. Metodología"),
          ("p", "Cada riesgo se valora por su probabilidad (P) y su impacto (I) en una escala de 1 a 5. El nivel es "
                "Alto si P×I ≥ 15, Medio si P×I ≥ 8 y Bajo en otro caso, conforme a STD-SEC-001. El riesgo residual "
                "lo acepta la dirección."),
          ("table", "Tabla 1", "Escalas de valoración", ["Valor", "Probabilidad", "Impacto en la misión"], [
              ["1", "Muy improbable", "Sin efecto"], ["2", "Improbable", "Degradación leve"],
              ["3", "Posible", "Degradación de la misión"], ["4", "Probable", "Pérdida parcial de la misión"],
              ["5", "Muy probable", "Pérdida de la plataforma"]]),
          ("h1", "3. Alcance"),
          ("p", "Se han considerado los activos del subsistema AVS y sus interfaces con el segmento terrestre y con el "
                "centro de mantenimiento contratado, incluidos los riesgos que este último puede introducir."),
          ("h1", "4. Activos"),
          ("table", "Tabla 2", "Activos evaluados", ["ID", "Activo", "Propietario", "Criticidad"],
           [[a, n, PEOPLE[j % 3], "Alta" if j < 4 else "Media"] for j, (a, n) in enumerate(ASSETS)]),
          ("h1", "5. Registro de riesgos"),
          ("table", "Tabla 3", "Registro de riesgos", cols, [[r[c] for c in cols] for r in rows]),
          ("h1", "6. Resumen"),
          ("table", "Tabla 4", "Riesgos por nivel", ["Nivel", "Número de riesgos"],
           [[k, str(v)] for k, v in decl.items()] + [["Total", str(sum(decl.values()))]]),
          ("h1", "7. Aceptación del riesgo residual"),
          ("table", "Tabla 5", "Aceptación del riesgo residual", ["Ámbito", "Aceptado por", "Fecha"], [
              ["Riesgos residuales de nivel Medio y Bajo", "Dirección", "2026-04-28"],
              ["Riesgos residuales de nivel Alto", "No se aceptan: requieren tratamiento adicional", "—"]])]
    return b, real, decl


# =====================================================================================================================
# 3 · SUP-SEC-RAP — declaración de proveedor ESCANEADA (OCR), cuestionario nuevo
# =====================================================================================================================
SUP = "SUP-SEC-RAP"
SUP_DATE = "2026-05-14"
SUP_Q = [  # (ref, pregunta, respuesta, evidencia, conforme)
    ("P-01", "¿Dispone de un responsable de seguridad de la información designado?", "Sí; designado y comunicado a NIMBUS.", "Nombramiento", True),
    ("P-02", "¿Mantiene un inventario de los activos que tratan información de NIMBUS?", "Sí; revisado trimestralmente.", "Inventario v4", True),
    ("P-03", "¿Exige autenticación multifactor en los accesos remotos a sistemas de NIMBUS?", "No; se usa usuario y contraseña.", "—", False),
    ("P-04", "¿Asigna cuentas individuales a todo el personal?", "Sí; no existen cuentas compartidas.", "Política de accesos", True),
    ("P-05", "¿Revoca los accesos del personal que causa baja en 24 horas?", "Sí; mediante proceso automatizado.", "Procedimiento RH-07", True),
    ("P-06", "¿Cifra la información de NIMBUS en tránsito y en reposo?", "Sí; TLS 1.3 y AES-256.", "Informe técnico", True),
    ("P-07", "¿Dispone de un procedimiento de gestión de incidentes?", "Sí; probado anualmente.", "PR-INC-02", True),
    ("P-08", "¿Notifica a NIMBUS los incidentes que le afectan en un máximo de 24 horas?", "No; se notifican en un plazo de 72 horas.", "—", False),
    ("P-09", "¿Corrige las vulnerabilidades críticas en 7 días?", "Sí; según su política de parches.", "Informe de parches", True),
    ("P-10", "¿Subcontrata actividades sin autorización previa de NIMBUS?", "No; todas las subcontrataciones están autorizadas.", "Registro de subcontratas", True),
    ("P-11", "¿Traslada el anexo de seguridad a sus subcontratistas?", "Sí; mediante cláusula contractual.", "Contratos", True),
    ("P-12", "¿Reconoce el derecho de NIMBUS a auditar sus instalaciones y sistemas?", "No; solo se facilitan informes de terceros.", "—", False),
    ("P-13", "¿Conserva los registros de actividad al menos 24 meses?", "Sí; 36 meses.", "Política de registros", True),
    ("P-14", "¿Realiza copias de seguridad diarias con prueba de restauración semestral?", "Sí.", "Informe de pruebas", True),
    ("P-15", "¿Trata la información de NIMBUS solo dentro de la UE?", "Sí.", "Contrato de alojamiento", True),
    ("P-16", "¿Ha firmado todo el personal un acuerdo de confidencialidad individual?", "Sí; firmado al incorporarse.", "Acuerdos firmados", True),
    ("P-17", "¿Renueva la formación en seguridad de su personal al menos cada 12 meses?", "No; la formación se imparte cada dos años.", "—", False),
    ("P-18", "¿Evalúa la seguridad de sus propios proveedores críticos?", "Sí; anualmente.", "Informe de evaluación", True),
]


def sup_blocks():
    b = [portada(SUP, "1.0", "Declaración de seguridad del proveedor"),
         ("title", "Declaración de Seguridad de la Información del Proveedor"), ("p", AVISO)]
    b += historial([["1.0", SUP_DATE, "E. Montes", "Declaración inicial"]])
    b += aprobaciones([["Elaborado", "E. Montes", SUP_DATE], ["Revisado", "S. Barrios", "2026-05-20"],
                       ["Aprobado", "N. Iturbe", "2026-05-22"]])
    b += [("h1", "1. Objeto"),
          ("p", f"Declaración del proveedor Rapace Avionics Services sobre las medidas de seguridad aplicadas a los "
                f"servicios de mantenimiento de la aviónica AVS prestados a NIMBUS, con fecha {SUP_DATE}."),
          ("h1", "2. Datos del servicio"),
          ("table", "Tabla 1", "Datos del servicio", ["Concepto", "Valor"], [
              ["Proveedor", "Rapace Avionics Services"], ["Servicio", "Mantenimiento de aviónica de misión"],
              ["Sistemas", "AVS"], ["Acceso", "Remoto a través de la pasarela de mantenimiento"],
              ["Contrato", "CT-2025-118"], ["Fecha de la declaración", SUP_DATE]]),
          ("h1", "3. Certificaciones"),
          ("p", "El proveedor declara que todas sus certificaciones están vigentes en la fecha de esta declaración."),
          ("table", "Tabla 2", "Certificaciones", ["Certificación", "Alcance", "Entidad", "Válida hasta"], [
              ["ISO/IEC 27001", "Servicios prestados a NIMBUS", "Entidad acreditada", "2026-01-31"],
              ["EN 9100", "Mantenimiento aeronáutico", "Entidad acreditada", "2027-11-30"],
              ["ENS categoría media", "Plataforma de soporte", "Entidad acreditada", "2027-06-15"]]),
          ("h1", "4. Personal con acceso"),
          ("table", "Tabla 3", "Personal con acceso",
           ["Persona", "Función", "Sistema", "Última formación", "Acuerdo de confidencialidad"], [
              ["A. Peralta", "Técnico de aviónica", "AVS", "2026-02-10", "Sí"],
              ["T. Garrido", "Técnico de aviónica", "AVS", "2024-11-02", "Sí"],
              ["L. Ortega", "Ingeniero de soporte", "AVS", "2025-12-01", "No"],
              ["C. Mena", "Jefe de servicio", "AVS", "2026-01-19", "Sí"],
              ["I. Roldán", "Técnico de redes", "AVS", "2025-09-30", "Sí"],
              ["F. Lasa", "Analista de seguridad", "AVS", "2026-03-03", "Sí"]]),
          ("h1", "5. Subcontratistas"),
          ("table", "Tabla 4", "Subcontratistas", ["Empresa", "Actividad", "Autorización de NIMBUS", "Anexo trasladado"], [
              ["Nodo Norte Data", "Alojamiento de servidores", "AUT-311", "Sí"],
              ["AeroCloud Hosting", "Copias de seguridad", "Sin autorización", "No"]]),
          ("h1", "6. Cuestionario"),
          ("table", "Tabla 5", "Cuestionario de seguridad", ["Ref.", "Pregunta", "Respuesta del proveedor", "Evidencia"],
           [[r, q, a, e] for r, q, a, e, _ in SUP_Q]),
          ("h1", "7. Declaración"),
          ("p", f"El proveedor declara que la información facilitada es veraz. Firmado: E. Montes, {SUP_DATE}.")]
    return b


# =====================================================================================================================
# 4 · REG-VUL-2027 — registro de vulnerabilidades con CABECERAS RENOMBRADAS (generalización del mapeo de columnas)
# =====================================================================================================================
VUL = "REG-VUL-2027"
VUL_CUTOFF = date(2026, 9, 30)
SEV_DAYS = {"Crítica": 7, "Alta": 30, "Media": 90}
COMPONENTS = ["Computador de misión", "Terminal del enlace", "Consola de mantenimiento", "Servidor de planes",
              "Pasarela de datos", "Gestor de claves", "Firmware del módem", "Servicio de registros"]


def vul_rows():
    rnd = random.Random(707)
    rows = []
    for k in range(40):
        sev = rnd.choice(["Crítica", "Alta", "Alta", "Media", "Media", "Media"])
        det = date(2026, 1, 5) + timedelta(days=5 * k + rnd.randint(0, 3))
        lim = det + timedelta(days=SEV_DAYS[sev])
        fix = det + timedelta(days=rnd.randint(1, SEV_DAYS[sev] - 1))
        abierto = fix > VUL_CUTOFF
        rows.append({"Identificador": f"VUL-2026-{601 + k}", "Sistema": "AVS", "Elemento afectado": COMPONENTS[k % 8],
                     "Criticidad": sev, "Detectada": det.isoformat(), "Plazo máximo": lim.isoformat(),
                     "Resuelta": "—" if abierto else fix.isoformat(), "Comprobada": "No" if abierto else "Sí",
                     "Excepción": "—"})
    def setr(i, **kw):
        rows[i].update(kw)
    d = date.fromisoformat
    # VUL-2026-607: crítica corregida en 15 días (> 7)
    det = d(rows[6]["Detectada"]); setr(6, Criticidad="Crítica", **{"Plazo máximo": (det + timedelta(7)).isoformat(),
                                                                       "Resuelta": (det + timedelta(15)).isoformat()})
    # VUL-2026-613: alta corregida en 50 días (> 30)
    det = d(rows[12]["Detectada"]); setr(12, Criticidad="Alta", **{"Plazo máximo": (det + timedelta(30)).isoformat(),
                                                                      "Resuelta": (det + timedelta(50)).isoformat()})
    # VUL-2026-619: corrección anterior a la detección
    det = d(rows[18]["Detectada"]); setr(18, Criticidad="Media", **{"Plazo máximo": (det + timedelta(90)).isoformat(),
                                                                       "Resuelta": (det - timedelta(6)).isoformat()})
    # VUL-2026-624: fecha límite mal calculada (media: +90 d; figura +150 d)
    det = d(rows[23]["Detectada"]); setr(23, Criticidad="Media", **{"Plazo máximo": (det + timedelta(150)).isoformat(),
                                                                       "Resuelta": (det + timedelta(40)).isoformat()})
    # VUL-2026-631: crítica abierta y vencida a la fecha de corte
    setr(30, Criticidad="Crítica", Detectada="2026-08-01", **{"Plazo máximo": "2026-08-08", "Resuelta": "—", "Comprobada": "No"})
    # VUL-2026-636: corregida pero no comprobada
    det = d(rows[35]["Detectada"]); setr(35, Criticidad="Alta", Comprobada="No",
                                         **{"Plazo máximo": (det + timedelta(30)).isoformat(),
                                            "Resuelta": (det + timedelta(10)).isoformat()})
    # el resto: ninguna otra fila abierta y vencida (evita defectos no intencionados)
    for i, r in enumerate(rows):
        if i in (6, 12, 18, 23, 30, 35):
            continue
        if r["Resuelta"] == "—" and d(r["Plazo máximo"]) < VUL_CUTOFF:
            fix = d(r["Detectada"]) + timedelta(days=2)
            r.update(Resuelta=fix.isoformat(), Comprobada="Sí")
    return rows


def vul_blocks():
    rows = vul_rows()
    cols = list(rows[0])
    b = [portada(VUL, "1.0", "Registro del ISMS"),
         ("title", "Registro de Vulnerabilidades y Parches Aviónica AVS - ejercicio 2026"), ("p", AVISO)]
    b += historial([["0.9", "2026-07-01", "M. Sorní", "Borrador inicial"], ["1.0", "2026-10-05", "M. Sorní", "Cierre a fecha de corte"]])
    b += aprobaciones([["Elaborado", "M. Sorní", "2026-10-05"], ["Revisado", "S. Barrios", "2026-10-07"],
                       ["Aprobado", "N. Iturbe", "2026-10-09"]])
    b += [("h1", "1. Objeto"),
          ("p", "Este documento es el registro de vulnerabilidades del subsistema AVS. Los plazos de corrección son los "
                "del estándar STD-SEC-001 vigente. Fecha de corte del registro: 2026-09-30."),
          ("h1", "2. Registro"),
          ("table", "Tabla 1", "Registro de vulnerabilidades", cols, [[r[c] for c in cols] for r in rows])]
    return b


# =====================================================================================================================
# 5 · REG-SES-2026 — registro de sesiones de mantenimiento remoto (TIPO NUEVO: no hay reglas para él)
# =====================================================================================================================
SES = "REG-SES-2026"
TECHS = [("A. Peralta", "Rapace Avionics Services"), ("I. Roldán", "Rapace Avionics Services"),
         ("F. Lasa", "Rapace Avionics Services"), ("T. Galindo", "NIMBUS (interno)"), ("M. Sorní", "NIMBUS (interno)")]


def ses_rows():
    rnd = random.Random(99)
    rows = []
    t = datetime(2026, 1, 12, 9, 0)
    for k in range(30):
        t += timedelta(days=rnd.randint(4, 8), hours=rnd.randint(0, 6), minutes=rnd.choice([0, 15, 30, 45]))
        tech, emp = TECHS[k % len(TECHS)]
        fin = t + timedelta(minutes=rnd.choice([45, 60, 90, 120]))
        rows.append({"Sesión": f"SES-{101 + k:04d}", "Sistema": "AVS", "Técnico": tech, "Empresa": emp,
                     "Inicio": t.strftime("%Y-%m-%d %H:%M"), "Fin": fin.strftime("%Y-%m-%d %H:%M"),
                     "MFA": "Sí", "Grabación": "Sí", "Aprobada por": "R. Calvo", "Ticket": f"TCK-{5200 + k}"})
    rows[4]["MFA"] = "No"                                                     # sin MFA
    rows[11]["Grabación"] = "No"                                              # sin grabar
    rows[16]["Aprobada por"] = "—"                                            # sin aprobación
    ini = datetime.strptime(rows[20]["Inicio"], "%Y-%m-%d %H:%M")
    rows[20]["Fin"] = (ini - timedelta(hours=2)).strftime("%Y-%m-%d %H:%M")   # fin anterior al inicio
    rows[25]["Aprobada por"] = rows[25]["Técnico"]                            # autoaprobación
    return rows


def ses_blocks():
    rows = ses_rows()
    cols = list(rows[0])
    b = [portada(SES, "1.0", "Registro del ISMS"),
         ("title", "Registro de Sesiones de Mantenimiento Remoto Aviónica AVS - ejercicio 2026"), ("p", AVISO)]
    b += historial([["1.0", "2026-10-06", "S. Barrios", "Cierre a fecha de corte"]])
    b += aprobaciones([["Elaborado", "S. Barrios", "2026-10-06"], ["Aprobado", "N. Iturbe", "2026-10-08"]])
    b += [("h1", "1. Objeto"),
          ("p", "Registro de las sesiones de mantenimiento remoto sobre el subsistema AVS. Conforme a AVS-SEC-009 y "
                "AVS-SEC-029, toda sesión exige autenticación multifactor, grabación y aprobación previa del "
                "propietario del subsistema, distinto de quien ejecuta la sesión. Fecha de corte del registro: 2026-09-30."),
          ("h1", "2. Registro"),
          ("table", "Tabla 1", "Registro de sesiones de mantenimiento remoto", cols, [[r[c] for c in cols] for r in rows])]
    return b, rows


# =====================================================================================================================
# Clave (formato data/kit/clave_desarrollo.csv)
# =====================================================================================================================
def gold():
    vr = vul_rows()
    sr = ses_rows()
    _, real, decl = evr_blocks()
    ses = lambda i: f"Tabla 1 (§2), AVS ({sr[i]['Inicio']})"  # noqa: E731
    g = [
        # --- SRS-SEC-AVS (13)
        (SRS, "01_especificaciones", "AVS-SEC-011 (§4.3)", "prosa", "No cumple", "IS.I.OR.210", "F", "Bloqueo de sesión a los 30 min; STD-SEC-001 exige 15 min."),
        (SRS, "01_especificaciones", "AVS-SEC-012 (§4.3)", "prosa", "No cumple", "IS.I.OR.210", "F", "Contraseña de 10 caracteres; STD-SEC-001 exige 14."),
        (SRS, "01_especificaciones", "AVS-SEC-014 (§4.3)", "prosa", "No cumple", "IS.I.OR.210", "F", "Revocación en 72 h; STD-SEC-001 exige 24 h."),
        (SRS, "01_especificaciones", "AVS-SEC-015 (§4.3)", "prosa", "No verificable", "IS.I.OR.210", "M", "El requisito no define método de verificación."),
        (SRS, "01_especificaciones", "Tabla 3 (§3), «Rotación de claves» ↔ AVS-SEC-017", "tabla", "Inconsistencia", "IS.I.OR.210", "M", "La tabla fija 24 meses; AVS-SEC-017 y STD-SEC-001 exigen 12 meses."),
        (SRS, "01_especificaciones", "AVS-SEC-019 (§4.4)", "prosa", "No cumple", "IS.I.OR.210", "M", "Redactado como recomendación: «deberían cifrarse cuando sea posible»."),
        (SRS, "01_especificaciones", "AVS-SEC-021 (§4.6)", "prosa", "No cumple", "IS.I.OR.220", "F", "Inicio de respuesta en 12 h; STD-SEC-001 exige 4 h para severidad alta."),
        (SRS, "01_especificaciones", "AVS-SEC-022 (§4.6)", "prosa", "Trazabilidad incorrecta", "—", "F", "Referencia a AVS-SEC-099, que no existe."),
        (SRS, "01_especificaciones", "AVS-SEC-024 (§4.7 y §4.8)", "prosa", "Trazabilidad incorrecta", "—", "F", "El mismo ID define dos requisitos distintos."),
        (SRS, "01_especificaciones", "AVS-SEC-026 (§4.8)", "prosa", "Trazabilidad incorrecta", "IS.I.OR.240", "M", "Trata de formación (IS.I.OR.240) y cita IS.I.OR.255."),
        (SRS, "01_especificaciones", "AVS-SEC-028 (§4.10) ↔ AVS-SEC-009 (§4.3)", "prosa", "Inconsistencia", "IS.I.OR.210", "M", "Permite mantenimiento remoto sin MFA; AVS-SEC-009 lo exige sin excepciones."),
        (SRS, "01_especificaciones", "Tabla 4 (§5), IF-AVS-03", "tabla", "No cumple", "IS.I.OR.210", "F", "Interfaz con TLS 1.0; STD-SEC-001 exige TLS 1.2 como mínimo."),
        (SRS, "01_especificaciones", "Capítulo 4 (documento completo)", "prosa", "Cobertura faltante", "IS.I.OR.230", "D", "Ningún requisito cubre la notificación externa a la autoridad competente."),
        # --- EVR-AVS (7)
        (EVR, "08_evaluaciones_de_riesgos", "§1", "prosa", "No cumple", "IS.I.OR.205", "M", "Entre 2024-09-12 y 2026-04-20 pasan más de 12 meses."),
        (EVR, "08_evaluaciones_de_riesgos", "Tabla 3 (§5), R-04", "tabla", "Inconsistencia", "IS.I.OR.205", "F", "P=4 × I=4 = 16 → Alto; figura Medio."),
        (EVR, "08_evaluaciones_de_riesgos", "Tabla 3 (§5), R-09", "tabla", "Inconsistencia", "IS.I.OR.205", "F", "P=2 × I=3 = 6 → Bajo; figura Medio."),
        (EVR, "08_evaluaciones_de_riesgos", "Tabla 3 (§5), R-12", "tabla", "No cumple", "IS.I.OR.210", "F", "Riesgo Alto aceptado sin medidas."),
        (EVR, "08_evaluaciones_de_riesgos", "Tabla 3 (§5), R-15", "tabla", "Inconsistencia", "IS.I.OR.210", "F", "Residual Alto superior al nivel inherente Medio."),
        (EVR, "08_evaluaciones_de_riesgos", "Tabla 3 (§5), R-18", "tabla", "Trazabilidad incorrecta", "IS.I.OR.205", "M", "Activo no incluido en el inventario (Tabla 2)."),
        (EVR, "08_evaluaciones_de_riesgos", "Tabla 4 (§6) ↔ registro de riesgos", "tabla", "Inconsistencia", "IS.I.OR.205", "D",
         f"El resumen declara {decl['Alto']} altos y {decl['Bajo']} bajos; el registro tiene {real['Alto']} y {real['Bajo']}."),
        # --- SUP-SEC-RAP (8)
        (SUP, "04_proveedores", "Tabla 2 (§3), «ISO/IEC 27001»", "tabla", "Inconsistencia", "IS.I.OR.235", "M", "Caducada el 2026-01-31, antes de la declaración; §3 la declara vigente."),
        (SUP, "04_proveedores", "Tabla 3 (§4), T. Garrido", "tabla", "Inconsistencia", "IS.I.OR.240", "M", "Última formación 2024-11-02: más de 12 meses."),
        (SUP, "04_proveedores", "Tabla 3 (§4), L. Ortega", "tabla", "No cumple", "IS.I.OR.240", "M", "Sin acuerdo de confidencialidad; contradice P-16."),
        (SUP, "04_proveedores", "Tabla 4 (§5), «AeroCloud Hosting» ↔ P-10", "tabla", "Inconsistencia", "IS.I.OR.235", "M", "Subcontratista sin autorización ni anexo, pese a P-10."),
        (SUP, "04_proveedores", "Tabla 5 (§6), P-03", "tabla", "No cumple", "IS.I.OR.235", "F", "Acceso remoto sin MFA."),
        (SUP, "04_proveedores", "Tabla 5 (§6), P-08", "tabla", "No cumple", "IS.I.OR.235", "F", "Notifica incidentes en 72 h; se exigen 24 h."),
        (SUP, "04_proveedores", "Tabla 5 (§6), P-12", "tabla", "No cumple", "IS.I.OR.235", "F", "No reconoce el derecho de auditoría."),
        (SUP, "04_proveedores", "Tabla 5 (§6), P-17", "tabla", "No cumple", "IS.I.OR.240", "F", "Formación cada dos años; se exige cada 12 meses."),
        # --- REG-VUL-2027 (6)
        (VUL, "05_registros_operativos", "Tabla 1 (§2), VUL-2026-607", "tabla", "No cumple", "IS.I.OR.210", "F", "Crítica corregida en 15 días; máximo 7."),
        (VUL, "05_registros_operativos", "Tabla 1 (§2), VUL-2026-613", "tabla", "No cumple", "IS.I.OR.210", "F", "Alta corregida en 50 días; máximo 30."),
        (VUL, "05_registros_operativos", "Tabla 1 (§2), VUL-2026-619", "tabla", "Inconsistencia", "IS.I.OR.210", "F", "Corrección anterior a la detección."),
        (VUL, "05_registros_operativos", "Tabla 1 (§2), VUL-2026-624", "tabla", "Inconsistencia", "IS.I.OR.210", "M", "Fecha límite a 150 días para severidad media (90)."),
        (VUL, "05_registros_operativos", "Tabla 1 (§2), VUL-2026-631", "tabla", "No cumple", "IS.I.OR.210", "F", "Crítica abierta y vencida a la fecha de corte."),
        (VUL, "05_registros_operativos", "Tabla 1 (§2), VUL-2026-636", "tabla", "No cumple", "IS.I.OR.210", "M", "Corregida sin verificación."),
        # --- REG-SES-2026 (5)
        (SES, "05_registros_operativos", ses(4), "tabla", "No cumple", "IS.I.OR.210", "F", "Sesión remota sin MFA."),
        (SES, "05_registros_operativos", ses(11), "tabla", "No cumple", "IS.I.OR.210", "F", "Sesión remota sin grabar."),
        (SES, "05_registros_operativos", ses(16), "tabla", "No cumple", "IS.I.OR.210", "F", "Sesión sin aprobación previa."),
        (SES, "05_registros_operativos", ses(20), "tabla", "Inconsistencia", "IS.I.OR.245", "F", "Fin anterior al inicio."),
        (SES, "05_registros_operativos", ses(25), "tabla", "No cumple", "IS.I.OR.210", "M", "Autoaprobación: aprueba el mismo técnico."),
    ]
    return [dict(id=f"T{i + 1:03d}", doc=d, familia=f, ubicacion=u, canal=c, tipo=t, clausula=cl, dificultad=df, motivo=m)
            for i, (d, f, u, c, t, cl, df, m) in enumerate(g)]


def requisitos():
    """Requisitos del SRS con su cláusula correcta y veredicto (RAG + veredicto final requisito a requisito)."""
    out = []
    for sec, _, _, reqs in SRS_REQS:
        for rid, body, _tipo, cl_decl, verif, cl_ok, verdict, motivo in reqs:
            out.append(dict(doc=SRS, req_id=rid, seccion=f"§{sec}", texto=body, clausula_declarada=cl_decl,
                            clausula_correcta=cl_ok, veredicto=verdict, motivo=motivo))
    return out


DOCS = {SRS: srs_blocks, EVR: lambda: evr_blocks()[0], SUP: sup_blocks, VUL: vul_blocks, SES: lambda: ses_blocks()[0]}
SCANNED = {SUP}
FAMILY = {SRS: "01_especificaciones", EVR: "08_evaluaciones_de_riesgos", SUP: "04_proveedores",
          VUL: "05_registros_operativos", SES: "05_registros_operativos"}
