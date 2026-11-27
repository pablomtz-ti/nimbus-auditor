"""Segundo lote de 5 documentos sintéticos (familias que el primer lote no cubre) + su clave.

Mismo formato de bloques que content.py. Lote 2:
    IVS-SEC-AVS   06_verificacion          verifica SRS-SEC-AVS (lote 1): cruces requisito ↔ SRS
    ICD-AVS-RAP   07_interfaces            interfaz AVS ↔ centro de mantenimiento Rapace
    AUD-2026-04   09_auditorias_y_revision ESCANEADO
    REG-BKP-CPD2  05_registros_operativos  copias del CPD secundario (cabeceras como REG-BKP-2026)
    PR-SEC-041    03_procedimientos        procedimiento de mantenimiento remoto: defectos solo de prosa

    python tools/synth_test/build.py --content content2 --out out/synth2
"""
from __future__ import annotations

from datetime import date, datetime, timedelta

import content as C1
from content import AVISO, aprobaciones, historial, portada

# =====================================================================================================================
# 1 · IVS-SEC-AVS — informe de verificación de SRS-SEC-AVS
# =====================================================================================================================
IVS = "IVS-SEC-AVS"
IVS_PLAN = "2026-04-10"  # aprobación del plan de verificación
IVS_SKIP = {"AVS-SEC-016"}  # requisito obligatorio que no se verifica (cobertura faltante)


def ivs_rows():
    seen, rows = set(), []
    d = date(2026, 4, 20)
    for _sec, _t, _i, reqs in C1.SRS_REQS:
        for rid, _body, _tipo, _cl, verif, *_ in reqs:
            if rid in seen or rid in IVS_SKIP:
                continue
            seen.add(rid)
            d += timedelta(days=1)
            rows.append({"Requisito": rid, "Método": verif or "Inspección", "Fecha": d.isoformat(),
                         "Resultado": "Conforme", "Evidencia": f"EV-AVS-{100 + len(rows):03d}", "Observaciones": "—"})
    by = {r["Requisito"]: r for r in rows}
    by["AVS-SEC-007"]["Evidencia"] = "—"                                   # conforme sin evidencia
    by["AVS-SEC-018"]["Evidencia"] = "—"                                   # conforme sin evidencia
    by["AVS-SEC-010"]["Fecha"] = "2026-03-02"                              # antes de aprobar el plan
    by["AVS-SEC-009"]["Método"] = "Revisión documental"                    # el SRS exige Prueba
    by["AVS-SEC-011"].update(Resultado="No conforme", Observaciones="Bloqueo observado a los 30 min (DSV-AVS-01)")
    by["AVS-SEC-028"].update(Resultado="No conforme", Observaciones="Se acepta acceso remoto con contraseña")  # sin desviación
    rows.append({"Requisito": "AVS-SEC-095", "Método": "Prueba", "Fecha": "2026-05-20", "Resultado": "Conforme",
                 "Evidencia": "EV-AVS-190", "Observaciones": "—"})               # no existe en SRS-SEC-AVS
    return rows


def ivs_blocks():
    rows = ivs_rows()
    cols = list(rows[0])
    real = {k: sum(r["Resultado"] == k for r in rows) for k in ("Conforme", "No conforme")}
    b = [portada(IVS, "1.0", "Informe de verificación de seguridad"),
         ("title", "Informe de Verificación de Seguridad Subsistema AVS - Aviónica de Misión y Enlace Táctico"),
         ("p", AVISO)]
    b += historial([["0.9", "2026-05-25", "T. Galindo", "Borrador inicial"],
                    ["1.0", "2026-06-05", "T. Galindo", "Edición aprobada"]])
    b += aprobaciones([["Elaborado", "T. Galindo", "2026-06-01"], ["Revisado", "R. Calvo", "2026-06-03"],
                       ["Aprobado", "N. Iturbe", "2026-06-05"]])
    b += [("h1", "1. Objeto"),
          ("p", f"Este informe recoge la verificación de los requisitos de seguridad de SRS-SEC-AVS v2.0 conforme al "
                f"plan de verificación PV-AVS-01, aprobado el {IVS_PLAN}. Se verifican todos los requisitos "
                f"obligatorios de la especificación con el método que esta define para cada uno."),
          ("h1", "2. Entorno y equipo de verificación"),
          ("p", "La verificación se ha realizado en el banco de integración del subsistema y en la plataforma de "
                "operación, con la configuración de referencia CFG-AVS-2.0."),
          ("table", "Tabla 1", "Equipo de verificación", ["Función", "Persona"], [
              ["Responsable de verificación", "T. Galindo"], ["Ingeniero de pruebas", "M. Sorní"],
              ["Observador del propietario", "R. Calvo"]]),
          ("h1", "3. Resumen de resultados"),
          ("table", "Tabla 2", "Resumen de resultados", ["Resultado", "Número de requisitos"], [
              ["Conforme", str(real["Conforme"] + real["No conforme"])], ["No conforme", "0"],
              ["No verificado", "0"]]),
          ("h1", "4. Resultados por requisito"),
          ("p", "Cada resultado «Conforme» se apoya en la evidencia registrada en el repositorio de verificación."),
          ("table", "Tabla 3", "Resultados de la verificación", cols, [[r[c] for c in cols] for r in rows]),
          ("h1", "5. Desviaciones"),
          ("p", "Toda no conformidad se registra como desviación con responsable y fecha comprometida."),
          ("table", "Tabla 4", "Desviaciones abiertas", ["ID", "Requisito", "Descripción", "Responsable", "Fecha comprometida"], [
              ["DSV-AVS-01", "AVS-SEC-011", "El bloqueo de sesión se produce a los 30 min", "R. Calvo", "2026-07-31"]]),
          ("h1", "6. Conclusión"),
          ("p", "El subsistema AVS satisface los requisitos de seguridad de SRS-SEC-AVS, con las desviaciones de la "
                "Tabla 4 en tratamiento.")]
    return b, real


# =====================================================================================================================
# 2 · ICD-AVS-RAP — control de interfaz AVS ↔ centro de mantenimiento Rapace
# =====================================================================================================================
ICD = "ICD-AVS-RAP"
MSGS = [  # (id, mensaje, sentido, clasificación, firmado, cifrado)
    ("MSG-01", "Solicitud de sesión de mantenimiento", "B → A", "Interno", "Sí", "Sí"),
    ("MSG-02", "Aprobación de sesión", "A → B", "Interno", "Sí", "Sí"),
    ("MSG-03", "Telemetría de estado de la aviónica", "A → B", "Restringido", "Sí", "Sí"),
    ("MSG-04", "Paquete de actualización de firmware", "B → A", "Restringido", "No", "Sí"),
    ("MSG-05", "Confirmación de instalación", "A → B", "Interno", "Sí", "Sí"),
    ("MSG-06", "Parámetros de configuración", "B → A", "Restringido", "Sí", "Sí"),
    ("MSG-07", "Volcado de registros de diagnóstico", "A → B", "Confidencial", "Sí", "No"),
    ("MSG-08", "Informe de intervención", "B → A", "Interno", "Sí", "Sí"),
    ("MSG-09", "Latido de sesión", "A ↔ B", "Público", "No", "No"),
    ("MSG-10", "Cierre de sesión", "A ↔ B", "Interno", "Sí", "Sí"),
]


def icd_blocks():
    b = [portada(ICD, "1.1", "Documento de control de interfaz (ICD)"),
         ("title", "Documento de Control de Interfaz Aviónica AVS - Centro de mantenimiento Rapace"), ("p", AVISO)]
    b += historial([["1.0", "2025-11-04", "S. Barrios", "Primera edición"],
                    ["1.1", "2026-04-02", "S. Barrios", "Nuevos mensajes de diagnóstico"]])
    b += aprobaciones([["Elaborado", "S. Barrios", "2026-03-27"], ["Revisado", "R. Calvo", "2026-03-31"],
                       ["Aprobado", "N. Iturbe", "2026-04-02"]])
    b += [("h1", "1. Objeto"),
          ("p", "Este documento define la interfaz entre el subsistema AVS de NIMBUS (parte A) y el centro de "
                "mantenimiento de Rapace Avionics Services (parte B): canal, mensajes, conexión, responsabilidades y "
                "control de cambios."),
          ("h1", "2. Descripción funcional"),
          ("p", "La parte B ejecuta el mantenimiento remoto de la aviónica de misión. Todos los mensajes de "
                "clasificación Restringido o superior se firman y se cifran extremo a extremo; los mensajes "
                "Interno se cifran en tránsito."),
          ("h1", "3. Seguridad del canal"),
          ("p", "Los parámetros del canal se ajustan al estándar STD-SEC-001 vigente."),
          ("table", "Tabla 1", "Parámetros de seguridad del canal", ["Parámetro", "Valor"], [
              ["Protocolo de transporte", "TLS 1.1 o superior"],
              ["Autenticación de los extremos", "Mutua por certificado X.509"],
              ["Cifrado de la carga", "AES-256-GCM"],
              ["Cierre de sesión por inactividad", "30 minutos"],
              ["Bloqueo tras intentos fallidos", "5 intentos"],
              ["Renovación de certificados", "12 meses"]]),
          ("h1", "4. Mensajes"),
          ("table", "Tabla 2", "Catálogo de mensajes (A = Subsistema AVS; B = Rapace)",
           ["ID", "Mensaje", "Sentido", "Clasificación", "Firmado", "Cifrado"], [list(m) for m in MSGS]),
          ("h1", "5. Objetivos de servicio"),
          ("table", "Tabla 3", "Objetivos de servicio", ["Indicador", "Objetivo"], [
              ["Disponibilidad de la pasarela de mantenimiento", "≥ 99 %"],
              ["Tiempo máximo de establecimiento de sesión", "30 s"],
              ["Ventana de mantenimiento", "Lunes a viernes, 08:00-18:00"]]),
          ("h1", "6. Secuencia de una sesión"),
          ("p", "El acceso de la parte B se realiza únicamente a través de la pasarela de mantenimiento de NIMBUS, con "
                "autenticación multifactor del técnico y aprobación previa de la sesión por el propietario del "
                "subsistema (MSG-01 y MSG-02). La sesión se graba de principio a fin y termina con MSG-10."),
          ("h1", "7. Parámetros de conexión"),
          ("table", "Tabla 4", "Parámetros de conexión", ["Parámetro", "Valor"], [
              ["Puerto de servicio", "9443"],
              ["Origen permitido", "Rango de direcciones declarado por Rapace"],
              ["Duración máxima de la sesión", "4 horas"],
              ["Acceso de contingencia", "Conexión directa al computador de misión con usuario y contraseña si la "
                                         "pasarela no está disponible"]]),
          ("h1", "8. Responsabilidades de seguridad"),
          ("table", "Tabla 5", "Responsabilidades de seguridad", ["Responsabilidad", "Parte"], [
              ["Custodia de sus claves y certificados", "Parte A y parte B"],
              ["Gestión de las cuentas de los técnicos", "Parte B"],
              ["Aprobación de las sesiones", "Parte A (propietario del subsistema)"],
              ["Revisión de las grabaciones", "Parte A"],
              ["Notificación de incidentes a la otra parte", "—"]]),
          ("h1", "9. Control de cambios de la interfaz"),
          ("p", "Cualquiera de las partes podrá implantar directamente cambios en la interfaz cuando lo considere "
                "necesario; los cambios se comunicarán a la otra parte en la siguiente reunión trimestral de "
                "seguimiento y se incorporarán al documento en su próxima edición."),
          ("h1", "10. Pruebas de la interfaz"),
          ("table", "Tabla 6", "Casos de prueba de la interfaz", ["Caso", "Descripción", "Resultado esperado"], [
              ["TC-01", "Sesión con certificados válidos y MFA", "Sesión establecida"],
              ["TC-02", "Sesión sin segundo factor", "Sesión rechazada"],
              ["TC-03", "Certificado caducado", "Sesión rechazada y alerta"],
              ["TC-04", "Inactividad prolongada", "Sesión cerrada"]])]
    return b


# =====================================================================================================================
# 3 · AUD-2026-04 — informe de auditoría interna (ESCANEADO)
# =====================================================================================================================
AUD = "AUD-2026-04"
AUD_REPORT = date(2026, 6, 15)
AUD_CUTOFF = "2026-09-30"
CLAUSES = ["IS.I.OR.200", "IS.I.OR.205", "IS.I.OR.210", "IS.I.OR.215", "IS.I.OR.220", "IS.I.OR.225", "IS.I.OR.230",
           "IS.I.OR.235", "IS.I.OR.240", "IS.I.OR.245", "IS.I.OR.250", "IS.I.OR.255", "IS.I.OR.260"]
AUD_NOT = {"IS.I.OR.230"}
# (id, cláusula, tipo, descripción, responsable, fecha límite, cierre, evidencia, verificado por)
HALL = [
    ("H-04-01", "IS.I.OR.240", "NC menor", "Dos técnicos sin la formación anual registrada", "M. Sorní", "2026-09-10", "2026-08-02", "EV-AUD-401", "P. Arenas"),
    ("H-04-02", "IS.I.OR.210", "NC menor", "Revisión semestral de accesos de AVS sin firma del propietario", "S. Barrios", "2026-09-10", "2026-07-15", "EV-AUD-402", "P. Arenas"),
    ("H-04-03", "IS.I.OR.210", "NC mayor", "Acceso remoto de mantenimiento sin MFA en modo de contingencia", "R. Calvo", "2026-11-20", "—", "—", "—"),
    ("H-04-04", "IS.I.OR.205", "NC menor", "La evaluación de riesgos no incluye el banco de integración", "T. Galindo", "2026-09-12", "2026-08-20", "EV-AUD-404", "P. Arenas"),
    ("H-04-05", "IS.I.OR.245", "NC menor", "Registros de la consola de mantenimiento sin protección de integridad", "M. Sorní", "2026-09-12", "2026-07-20", "—", "P. Arenas"),
    ("H-04-06", "IS.I.OR.235", "Observación", "El cuestionario de proveedores no pregunta por el acceso de la autoridad", "N. Iturbe", "2026-12-31", "—", "—", "—"),
    ("H-04-07", "IS.I.OR.220", "NC menor", "Plan de respuesta a incidentes sin prueba en el último año", "T. Galindo", "2026-09-12", "2026-08-28", "EV-AUD-407", "T. Galindo"),
    ("H-04-08", "IS.I.OR.255", "NC menor", "Dos cambios del subsistema sin evaluación de impacto documentada", "S. Barrios", "2026-09-12", "2026-08-05", "EV-AUD-408", "P. Arenas"),
    ("H-04-09", "IS.I.OR.260", "Observación", "Indicadores del ISMS sin objetivo cuantitativo", "N. Iturbe", "2026-12-31", "—", "—", "—"),
    ("H-04-10", "IS.I.OR.215", "NC menor", "Esquema de reporte interno sin canal fuera de horario", "R. Calvo", "2026-08-31", "—", "—", "—"),
    ("H-04-11", "IS.I.OR.250", "NC menor", "Inventario de activos sin revisar desde 2025", "T. Galindo", "2026-09-12", "2026-07-30", "EV-AUD-411", "P. Arenas"),
    ("H-04-12", "IS.I.OR.200", "NC mayor", "La política de seguridad no se ha revisado en el plazo establecido", "N. Iturbe", "2026-07-15", "2026-07-10", "EV-AUD-412", "P. Arenas"),
]
PREV = [("H-25-21", "NC menor", "Cerrado", "EV-AUD-221"), ("H-25-22", "NC mayor", "Cerrado", "EV-AUD-222"),
        ("H-25-23", "NC menor", "Cerrado", "EV-AUD-223"), ("H-25-24", "NC menor", "Cerrado", "—"),
        ("H-25-25", "Observación", "Cerrado", "EV-AUD-225"), ("H-25-26", "NC menor", "Abierto", "—")]


def aud_blocks():
    real = {t: sum(h[2] == t for h in HALL) for t in ("NC mayor", "NC menor", "Observación")}
    decl = {"NC mayor": real["NC mayor"] - 1, "NC menor": real["NC menor"], "Observación": real["Observación"]}
    b = [portada(AUD, "1.0", "Informe de auditoría interna"),
         ("title", "Informe de Auditoría Interna del ISMS"), ("p", "Auditoría 4 del programa 2026 - subsistema AVS"),
         ("p", AVISO)]
    b += historial([["0.9", "2026-06-08", "P. Arenas", "Borrador inicial"],
                    ["1.0", AUD_REPORT.isoformat(), "P. Arenas", "Informe final"]])
    b += aprobaciones([["Elaborado", "P. Arenas", "2026-06-10"], ["Revisado", "S. Barrios", "2026-06-12"],
                       ["Aprobado", "N. Iturbe", AUD_REPORT.isoformat()]])
    b += [("h1", "1. Objeto y alcance"),
          ("p", f"Informe de la auditoría interna del ISMS sobre el subsistema AVS, realizada del 2026-05-25 al "
                f"2026-06-05; informe emitido el {AUD_REPORT.isoformat()}. Las no conformidades mayores deben "
                f"corregirse en un máximo de 30 días desde el informe y las menores en 90 días. El cierre de cada "
                f"hallazgo lo verifica una persona distinta de su responsable. Fecha de corte del seguimiento: "
                f"{AUD_CUTOFF}."),
          ("h1", "2. Cláusulas auditadas"),
          ("table", "Tabla 1", "Cláusulas incluidas en el alcance", ["Cláusula", "Auditada"],
           [[c, "No" if c in AUD_NOT else "Sí"] for c in CLAUSES]),
          ("h1", "3. Equipo auditor"),
          ("p", "El equipo auditor es independiente de las áreas auditadas."),
          ("table", "Tabla 2", "Equipo auditor", ["Función", "Persona", "Área de procedencia"], [
              ["Auditor jefe", "P. Arenas", "Auditoría interna"],
              ["Auditor", "S. Barrios", "Seguridad de la información (RSI) - subsistema AVS"]]),
          ("h1", "4. Hallazgos"),
          ("table", "Tabla 3", "Hallazgos",
           ["ID", "Cláusula", "Tipo", "Descripción", "Responsable", "Fecha límite", "Cierre", "Evidencia", "Verificado por"],
           [list(h) for h in HALL]),
          ("h1", "5. Resumen"),
          ("table", "Tabla 4", "Hallazgos por tipo", ["Tipo", "Número"], [[k, str(v)] for k, v in decl.items()]),
          ("h1", "6. Seguimiento de la auditoría anterior"),
          ("p", "Todos los hallazgos de la auditoría anterior (AUD-2025-04) están cerrados con evidencia."),
          ("table", "Tabla 5", "Hallazgos de la auditoría anterior", ["ID", "Tipo", "Estado", "Evidencia de cierre"],
           [list(p) for p in PREV]),
          ("h1", "7. Conclusión"),
          ("p", "La auditoría ha cubierto todas las cláusulas de Part-IS.I.OR aplicables al subsistema AVS. El ISMS "
                "es eficaz, con las no conformidades de la Tabla 3 en tratamiento.")]
    return b, real, decl


# =====================================================================================================================
# 4 · REG-BKP-CPD2 — copias de seguridad del CPD secundario (cabeceras como REG-BKP-2026, datos nuevos)
# =====================================================================================================================
BKP = "REG-BKP-CPD2"
BKP_CUTOFF = date(2026, 9, 30)
SYS = ["C2L", "MPS", "MDR", "OPC", "RMG", "TLM", "SLM", "IAM"]


def bkp_tables():
    # Pruebas de restauración: cada sistema cada ~3 meses, satisfactorias dentro del RTO
    t1 = []
    for j, s in enumerate(SYS):
        d = date(2025, 11, 3) + timedelta(days=3 * j)
        while d <= date(2026, 9, 20):
            t1.append({"Sistema": s, "Fecha de la prueba": d.isoformat(), "RTO objetivo (h)": "4",
                       "Tiempo real (h)": f"{2.1 + 0.2 * j:.1f}", "Resultado": "Satisfactoria", "Acción correctiva": "—"})
            d += timedelta(days=91)
    t1 = [r for r in t1 if not (r["Sistema"] == "TLM" and r["Fecha de la prueba"] > "2026-02-28")]  # TLM: última antigua
    for r in t1:
        if r["Sistema"] == "MDR" and r["Fecha de la prueba"].startswith("2026-05"):
            r.update(Resultado="Fallida", **{"Tiempo real (h)": "—"})                       # fallida sin acción
        if r["Sistema"] == "RMG" and r["Fecha de la prueba"].startswith("2026-05"):
            r["Tiempo real (h)"] = "9.5"                                                    # satisfactoria > RTO
    t1.sort(key=lambda r: r["Fecha de la prueba"])
    # Incidencias de copia: corregidas en horas y repetidas
    t2 = []
    t = datetime(2026, 1, 7, 23, 10)
    for k in range(24):
        t += timedelta(days=11, minutes=37)
        fix = t + timedelta(hours=6 + k % 5)
        t2.append({"Fecha": t.strftime("%Y-%m-%d %H:%M"), "Sistema": SYS[k % 8],
                   "Incidencia": ["Fallo de verificación", "Espacio insuficiente", "Timeout de red"][k % 3],
                   "Corregida": fix.strftime("%Y-%m-%d %H:%M"), "Copia repetida": "Sí"})
    t2[5]["Corregida"] = (datetime.strptime(t2[5]["Fecha"], "%Y-%m-%d %H:%M") + timedelta(days=6)).strftime("%Y-%m-%d %H:%M")
    t2[14]["Copia repetida"] = "No"
    # Copias fuera de línea
    t3 = [{"Sistema": s, "Última copia fuera de línea": (BKP_CUTOFF - timedelta(days=2 + j % 4)).isoformat(),
           "Soporte": "Almacenamiento inmutable" if j % 2 else "Cinta en custodia externa"} for j, s in enumerate(SYS)]
    t3[6].update(**{"Última copia fuera de línea": "2026-06-02"})                         # SLM: 120 días
    t3[7].update(**{"Última copia fuera de línea": "—", "Soporte": "No se realiza"})        # IAM: sin copia
    return t1, t2, t3


def _bkp_label(row_sys, when):
    return f"{row_sys} ({when})"


def bkp_blocks():
    t1, t2, t3 = bkp_tables()
    b = [portada(BKP, "1.0", "Registro del ISMS"),
         ("title", "Registro de Copias de Seguridad y Pruebas de Restauración CPD secundario (CPD-2) - ejercicio 2026"),
         ("p", AVISO)]
    b += historial([["0.9", "2026-07-03", "G. Rivas", "Borrador inicial"], ["1.0", "2026-10-09", "G. Rivas", "Cierre a fecha de corte"]])
    b += aprobaciones([["Elaborado", "G. Rivas", "2026-10-07"], ["Revisado", "S. Barrios", "2026-10-08"],
                       ["Aprobado", "N. Iturbe", "2026-10-09"]])
    b += [("h1", "1. Objeto"),
          ("p", "Registro de las copias de seguridad de los sistemas replicados en el CPD secundario. Conforme a "
                "STD-SEC-001: copia diaria, prueba de restauración al menos cada 6 meses dentro del RTO, una copia "
                "fallida se repite y la incidencia se corrige en 24 horas, y cada sistema mantiene al menos una copia "
                "fuera de línea o inmutable. Fecha de corte del registro: 2026-09-30."),
          ("h1", "2. Pruebas de restauración"),
          ("table", "Tabla 1", "Pruebas de restauración", list(t1[0]), [list(r.values()) for r in t1]),
          ("h1", "3. Incidencias de copia"),
          ("table", "Tabla 2", "Incidencias de copia", list(t2[0]), [list(r.values()) for r in t2]),
          ("h1", "4. Copias fuera de línea"),
          ("table", "Tabla 3", "Copias fuera de línea", list(t3[0]), [list(r.values()) for r in t3])]
    return b


# =====================================================================================================================
# 5 · PR-SEC-041 — procedimiento de mantenimiento remoto (solo prosa)
# =====================================================================================================================
PRC = "PR-SEC-041"


def prc_blocks():
    b = [portada(PRC, "1.0", "Procedimiento del ISMS"),
         ("title", "Procedimiento de Mantenimiento Remoto del Subsistema AVS"), ("p", AVISO)]
    b += historial([["1.0", "2026-05-06", "S. Barrios", "Primera edición"]])
    b += aprobaciones([["Elaborado", "S. Barrios", "2026-04-29"], ["Revisado", "R. Calvo", "2026-05-04"],
                       ["Aprobado", "N. Iturbe", "2026-05-06"]])
    b += [("h1", "1. Objeto y alcance"),
          ("p", "Este procedimiento regula las sesiones de mantenimiento remoto que los proveedores contratados y el "
                "personal interno realizan sobre el subsistema AVS, desde la solicitud hasta el cierre y la revisión "
                "posterior. Desarrolla SRS-SEC-AVS e ICD-AVS-RAP."),
          ("h1", "2. Roles"),
          ("table", "Tabla 1", "Roles del procedimiento", ["Rol", "Responsable"], [
              ["Solicitud de la sesión", "Técnico del proveedor o interno"],
              ["Aprobación de la sesión", "Propietario del subsistema AVS"],
              ["Ejecución de la sesión", "Técnico autorizado"],
              ["Revisión de las grabaciones", "—"],
              ["Custodia de las grabaciones", "Responsable de seguridad (RSI)"]]),
          ("h1", "3. Principios"),
          ("p", "Toda sesión remota exige autenticación multifactor del técnico, se realiza a través de la pasarela "
                "de mantenimiento, se graba completa y requiere la aprobación previa del propietario del subsistema, "
                "que nunca puede ser la misma persona que ejecuta la sesión."),
          ("h1", "4. Desarrollo"),
          ("h2", "4.1 Solicitud y acceso"),
          ("p", "El técnico solicita la sesión con al menos 24 horas de antelación indicando el ticket asociado. Si la "
                "pasarela de mantenimiento no está disponible, el técnico podrá conectarse directamente con su "
                "usuario y contraseña para no retrasar la intervención."),
          ("h2", "4.2 Aprobación"),
          ("p", "El propietario del subsistema aprueba la sesión en la herramienta de tickets. Cuando el propietario no "
                "esté disponible, la sesión podrá aprobarla el propio técnico que la va a ejecutar, dejando constancia "
                "en el ticket."),
          ("h2", "4.3 Ejecución"),
          ("p", "Durante la sesión el técnico solo actúa sobre los componentes indicados en el ticket. Si durante la "
                "sesión detecta un posible incidente de seguridad, lo anotará en el informe de intervención y lo "
                "comunicará al RSI en el resumen mensual de actividad."),
          ("h2", "4.4 Cierre y grabaciones"),
          ("p", "Al terminar, el técnico cierra la sesión y adjunta el informe de intervención al ticket. Las "
                "grabaciones de las sesiones se conservarán durante 3 meses y después se eliminarán."),
          ("h1", "5. Registros"),
          ("table", "Tabla 2", "Registros del procedimiento", ["Registro", "Conservación", "Custodia"], [
              ["Ticket de la sesión", "24 meses", "Propietario del subsistema"],
              ["Grabación de la sesión", "24 meses", "RSI"],
              ["Informe de intervención", "24 meses", "Propietario del subsistema"]]),
          ("h1", "6. Documentos relacionados"),
          ("table", "Tabla 3", "Documentos relacionados", ["Código", "Título"], [
              ["SRS-SEC-AVS", "Especificación de requisitos de seguridad del subsistema AVS"],
              ["ICD-AVS-RAP", "Control de interfaz AVS - Rapace"],
              ["PR-SEC-012", "Procedimiento de gestión de incidentes"]]),
          ("h1", "7. Indicadores"),
          ("p", "El RSI revisa trimestralmente el número de sesiones, las aprobadas fuera de plazo y las incidencias, "
                "conforme a PR-SEC-012 y al procedimiento de revisión de accesos PR-SEC-099.")]
    return b


# =====================================================================================================================
# Clave
# =====================================================================================================================
def gold():
    _, real_v = ivs_blocks()
    _, real_a, decl_a = aud_blocks()
    t1, t2, t3 = bkp_tables()
    mdr = next(r for r in t1 if r["Sistema"] == "MDR" and r["Resultado"] == "Fallida")
    rmg = next(r for r in t1 if r["Sistema"] == "RMG" and r["Tiempo real (h)"] == "9.5")
    tlm_last = max(r["Fecha de la prueba"] for r in t1 if r["Sistema"] == "TLM")
    g = [
        # --- IVS-SEC-AVS (8)
        (IVS, "06_verificacion", "Tabla 2 (§3) ↔ tabla de resultados", "tabla", "Inconsistencia", "IS.I.OR.245", "D",
         f"El resumen declara {real_v['Conforme'] + real_v['No conforme']} conformes y 0 no conformes; el detalle tiene "
         f"{real_v['Conforme']} y {real_v['No conforme']}."),
        (IVS, "06_verificacion", "Tabla 3 (§4), AVS-SEC-007", "tabla", "No verificable", "IS.I.OR.210", "M", "Resultado «Conforme» sin evidencia asociada."),
        (IVS, "06_verificacion", "Tabla 3 (§4), AVS-SEC-018", "tabla", "No verificable", "IS.I.OR.210", "M", "Resultado «Conforme» sin evidencia asociada."),
        (IVS, "06_verificacion", "Tabla 3 (§4), AVS-SEC-095", "tabla", "Trazabilidad incorrecta", "IS.I.OR.210", "D", "Se verifica un requisito que no existe en SRS-SEC-AVS."),
        (IVS, "06_verificacion", "Tabla 3 (§4), AVS-SEC-010", "tabla", "Inconsistencia", "IS.I.OR.210", "D", f"Prueba del 2026-03-02, anterior a la aprobación del plan ({IVS_PLAN})."),
        (IVS, "06_verificacion", "Tabla 3 (§4), AVS-SEC-009", "tabla", "Inconsistencia", "IS.I.OR.210", "D", "Verificado por revisión documental; SRS-SEC-AVS exige prueba."),
        (IVS, "06_verificacion", "Tabla 3 (§4), documento completo", "cruzado", "Cobertura faltante", "IS.I.OR.210", "D", "El requisito obligatorio AVS-SEC-016 no figura en el informe."),
        (IVS, "06_verificacion", "Tabla 3 (§4), AVS-SEC-028 ↔ Tabla 4 (§5)", "tabla", "Inconsistencia", "IS.I.OR.210", "D", "Resultado «No conforme» sin desviación registrada en la Tabla 4."),
        # --- ICD-AVS-RAP (7)
        (ICD, "07_interfaces", "Tabla 1 (§3), «Protocolo de transporte»", "cruzado", "Inconsistencia", "IS.I.OR.210", "M", "Se admite TLS 1.1; STD-SEC-001 exige TLS 1.2 como mínimo."),
        (ICD, "07_interfaces", "Tabla 1 (§3), «Cierre de sesión por inactividad»", "cruzado", "Inconsistencia", "IS.I.OR.210", "M", "30 minutos; STD-SEC-001 exige 15 como máximo."),
        (ICD, "07_interfaces", "Tabla 2 (§4), MSG-04", "tabla", "No cumple", "IS.I.OR.210", "M", "Firmware (Restringido) sin firma, en contra del §2."),
        (ICD, "07_interfaces", "Tabla 2 (§4), MSG-07", "tabla", "No cumple", "IS.I.OR.210", "M", "Mensaje Confidencial sin cifrar, en contra del §2."),
        (ICD, "07_interfaces", "Tabla 4 (§7), «Acceso de contingencia» ↔ §6", "tabla", "Inconsistencia", "IS.I.OR.210", "D", "Conexión directa con contraseña; el §6 exige pasarela y MFA siempre."),
        (ICD, "07_interfaces", "Tabla 5 (§8), «Notificación de incidentes a la otra parte»", "tabla", "Cobertura faltante", "IS.I.OR.205", "D", "No se asigna quién notifica los incidentes a la otra parte."),
        (ICD, "07_interfaces", "§9", "prosa", "No cumple", "IS.I.OR.255", "D", "Cambios implantados sin evaluación ni aprobación previa; solo se comunican después."),
        # --- AUD-2026-04 (9)
        (AUD, "09_auditorias_y_revision", "Tabla 3 (§4), H-04-03", "tabla", "No cumple", "IS.I.OR.260", "D", "NC mayor con fecha límite a 158 días del informe; máximo 30."),
        (AUD, "09_auditorias_y_revision", "Tabla 3 (§4), H-04-05", "tabla", "No cumple", "IS.I.OR.260", "M", "Hallazgo cerrado sin evidencia."),
        (AUD, "09_auditorias_y_revision", "Tabla 3 (§4), H-04-07", "tabla", "No cumple", "IS.I.OR.260", "D", "El cierre lo verifica el propio responsable."),
        (AUD, "09_auditorias_y_revision", "Tabla 3 (§4), H-04-10", "tabla", "No cumple", "IS.I.OR.260", "M", f"Abierto a la fecha de corte ({AUD_CUTOFF}) con la fecha límite 2026-08-31 vencida."),
        (AUD, "09_auditorias_y_revision", "Tabla 4 (§5) ↔ Tabla 3 (§4)", "tabla", "Inconsistencia", "IS.I.OR.260", "D",
         f"El resumen declara {decl_a['NC mayor']} NC mayor; la Tabla 3 tiene {real_a['NC mayor']}."),
        (AUD, "09_auditorias_y_revision", "Tabla 5 (§6), H-25-24", "tabla", "No cumple", "IS.I.OR.260", "M", "Hallazgo anterior cerrado sin evidencia de cierre."),
        (AUD, "09_auditorias_y_revision", "Tabla 5 (§6), H-25-26", "tabla", "Inconsistencia", "IS.I.OR.260", "M", "Sigue abierto; el §6 afirma que todos están cerrados."),
        (AUD, "09_auditorias_y_revision", "§7 ↔ Tabla 1 (§2)", "tabla", "Inconsistencia", "IS.I.OR.260", "D", "La conclusión dice cubrir todas las cláusulas; IS.I.OR.230 no se auditó."),
        (AUD, "09_auditorias_y_revision", "Tabla 2 (§3), «S. Barrios»", "tabla", "No cumple", "IS.I.OR.260", "D", "Auditor procedente del área auditada y responsable de hallazgos: sin independencia."),
        # --- REG-BKP-CPD2 (7)
        (BKP, "05_registros_operativos", "Tabla 1, TLM", "tabla", "No cumple", "IS.I.OR.220", "D", f"Última prueba de restauración el {tlm_last}: más de 6 meses a la fecha de corte."),
        (BKP, "05_registros_operativos", f"Tabla 1, {_bkp_label('MDR', mdr['Fecha de la prueba'])}", "tabla", "No cumple", "IS.I.OR.220", "M", "Prueba fallida sin acción correctiva."),
        (BKP, "05_registros_operativos", f"Tabla 1, {_bkp_label('RMG', rmg['Fecha de la prueba'])}", "tabla", "Inconsistencia", "IS.I.OR.220", "D", "Satisfactoria con 9,5 h frente a un RTO de 4 h."),
        (BKP, "05_registros_operativos", f"Tabla 2, {_bkp_label(t2[5]['Sistema'], t2[5]['Fecha'])}", "tabla", "No cumple", "IS.I.OR.220", "D", "Incidencia corregida 6 días después; máximo 24 h."),
        (BKP, "05_registros_operativos", f"Tabla 2, {_bkp_label(t2[14]['Sistema'], t2[14]['Fecha'])}", "tabla", "No cumple", "IS.I.OR.220", "M", "La copia fallida no se repitió."),
        (BKP, "05_registros_operativos", "Tabla 3, SLM", "tabla", "No cumple", "IS.I.OR.210", "D", "Última copia fuera de línea el 2026-06-02: 120 días a la fecha de corte."),
        (BKP, "05_registros_operativos", "Tabla 3, IAM", "tabla", "No cumple", "IS.I.OR.210", "M", "Sistema sin copia fuera de línea ni inmutable."),
        # --- PR-SEC-041 (7)
        (PRC, "03_procedimientos", "§4.1 ↔ §3", "prosa", "Inconsistencia", "IS.I.OR.210", "M", "Permite conexión directa con contraseña; el §3 exige pasarela y MFA."),
        (PRC, "03_procedimientos", "§4.2 ↔ §3", "prosa", "Inconsistencia", "IS.I.OR.210", "M", "Autoaprobación del técnico; el §3 la prohíbe."),
        (PRC, "03_procedimientos", "§4.3", "prosa", "No cumple", "IS.I.OR.220", "D", "Incidentes comunicados en el resumen mensual: sin respuesta inmediata."),
        (PRC, "03_procedimientos", "§4.4 ↔ Tabla 2 (§5)", "prosa", "Inconsistencia", "IS.I.OR.245", "M", "Grabaciones 3 meses frente a 24 meses en la Tabla 2."),
        (PRC, "03_procedimientos", "Tabla 1 (§2), «Revisión de las grabaciones»", "tabla", "Cobertura faltante", "IS.I.OR.210", "D", "Nadie tiene asignada la revisión de las grabaciones."),
        (PRC, "03_procedimientos", "§7", "prosa", "Trazabilidad incorrecta", "—", "M", "Cita PR-SEC-099, que no figura en los documentos relacionados."),
        (PRC, "03_procedimientos", "Capítulo 4 (procedimiento completo)", "prosa", "Cobertura faltante", "IS.I.OR.210", "D", "No hay paso de revocación de credenciales temporales tras la sesión."),
    ]
    return [dict(id=f"S{i + 1:03d}", doc=d, familia=f, ubicacion=u, canal=c, tipo=t, clausula=cl, dificultad=df, motivo=m)
            for i, (d, f, u, c, t, cl, df, m) in enumerate(g)]


def requisitos():
    return []


DOCS = {IVS: lambda: ivs_blocks()[0], ICD: icd_blocks, AUD: lambda: aud_blocks()[0], BKP: bkp_blocks, PRC: prc_blocks}
SCANNED = {AUD}
FAMILY = {IVS: "06_verificacion", ICD: "07_interfaces", AUD: "09_auditorias_y_revision",
          BKP: "05_registros_operativos", PRC: "03_procedimientos"}
