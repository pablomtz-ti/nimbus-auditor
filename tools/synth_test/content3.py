"""Tercer lote de 5 documentos sintéticos: familias 02 y 10 y registros operativos aún no cubiertos.

    POL-SEC-007        02_politicas_y_estandares  directrices DIR-nn de aviónica embarcada y despliegue
    MCM-PARTIS-AVS     10_cumplimiento_normativo  matriz de cumplimiento Part-IS del subsistema AVS
    LOG-INC-AVS-2026   05_registros_operativos    incidentes de la plataforma en despliegue (ESCANEADO)
    REG-KEY-AVS        05_registros_operativos    inventario de claves y certificados
    REG-ACC-CPD2       05_registros_operativos    cuentas y revisiones de accesos del CPD secundario

Organización, sistemas y personas ficticios; nada clasificado. Umbrales: STD-SEC-001 v3.0 (ver content.py).
    python tools/synth_test/build.py --content content3 --out out/synth3
"""
from __future__ import annotations

import random
from datetime import date, datetime, timedelta

from content import AVISO, aprobaciones, historial, portada

CUTOFF = date(2026, 9, 30)

# =====================================================================================================================
# 1 · POL-SEC-007 — política de seguridad de la aviónica embarcada y del despliegue
# =====================================================================================================================
POL = "POL-SEC-007"
DIRS = [  # (§, id, texto)
    ("7.1", "DIR-01", "Todo sistema embarcado de la plataforma tendrá un propietario designado, responsable de aplicar "
                      "esta política y de mantener su inventario de activos."),
    ("7.1", "DIR-02", "Todo acceso remoto a la aviónica de misión, incluido el mantenimiento, exigirá autenticación "
                      "multifactor sin excepciones."),
    ("7.2", "DIR-03", "Las claves criptográficas del enlace táctico y de la carga útil se renovarán al menos cada 24 "
                      "meses."),
    ("7.2", "DIR-04", "Las claves maestras se custodiarán en módulos de seguridad hardware con control dual y nunca se "
                      "exportarán en claro."),
    ("7.3", "DIR-05", "Los eventos de seguridad de los sistemas embarcados deberían registrarse cuando sea posible y "
                      "descargarse tras cada misión."),
    ("7.3", "DIR-06", "Los registros descargados se conservarán al menos 24 meses y se protegerán frente a alteraciones."),
    ("7.4", "DIR-07", "Durante un despliegue operativo, el personal de vuelo podrá acceder a la consola de mantenimiento "
                      "sin segundo factor desde la red de la base, para no retrasar la preparación de la misión."),
    ("7.4", "DIR-08", "Los soportes extraíbles con planes de misión se cifrarán y se registrará su custodia de extremo a "
                      "extremo."),
    ("7.5", "DIR-09", "Todo cambio en el software embarcado requerirá una evaluación de impacto de seguridad y la "
                      "aprobación del propietario antes de su carga."),
    ("7.5", "DIR-10", "Los incidentes de seguridad se comunicarán al RSI en cuanto se detecten y se tratarán conforme a "
                      "PR-SEC-012."),
]


def pol_blocks():
    b = [portada(POL, "1.0", "Política del ISMS"),
         ("title", "Política de Seguridad de la Aviónica Embarcada y del Despliegue Operativo"), ("p", AVISO)]
    b += historial([["1.0", "2026-03-20", "N. Iturbe", "Primera edición"]])
    b += aprobaciones([["Elaborado", "S. Barrios", "2026-03-12"], ["Revisado", "R. Calvo", "2026-03-16"],
                       ["Aprobado", "N. Iturbe", "2026-03-20"]])
    b += [("h1", "1. Objeto"),
          ("p", "Esta política fija las directrices de seguridad de la información de los sistemas embarcados de la "
                "plataforma no tripulada y de su operación en despliegue, en desarrollo de ISMS-POL-NIMBUS."),
          ("h1", "2. Alcance"),
          ("p", "Aplica a la aviónica de misión, al enlace táctico, a la carga útil y a la consola de mantenimiento, "
                "en la base principal y en los despliegues operativos, y al personal propio y de proveedores."),
          ("h1", "3. Documentos relacionados"),
          ("table", "Tabla 1", "Documentos relacionados", ["Código", "Título"], [
              ["ISMS-POL-NIMBUS", "Política del sistema de gestión de seguridad de la información"],
              ["STD-SEC-001", "Estándar corporativo de parámetros de seguridad"],
              ["PR-SEC-012", "Procedimiento de gestión de incidentes"]]),
          ("h1", "4. Principios"),
          ("p", "Las directrices de esta política son de obligado cumplimiento y nunca pueden ser menos exigentes que "
                "el estándar STD-SEC-001 vigente."),
          ("h1", "5. Definiciones"),
          ("p", "Directriz: regla de obligado cumplimiento identificada como DIR-nn. Despliegue operativo: operación "
                "de la plataforma fuera de la base principal, en instalaciones temporales."),
          ("h1", "6. Roles"),
          ("p", "La dirección aprueba la política; el RSI la mantiene y supervisa su cumplimiento; el propietario de "
                "cada sistema la aplica; todo el personal la conoce y la cumple."),
          ("h1", "7. Directrices")]
    titles = {"7.1": "Gobierno y acceso", "7.2": "Criptografía", "7.3": "Registro", "7.4": "Despliegue operativo",
              "7.5": "Cambios e incidentes"}
    cur = None
    for sec, did, txt in DIRS:
        if sec != cur:
            b.append(("h2", f"{sec} {titles[sec]}"))
            cur = sec
        b.append(("p", f"{did} - {txt}"))
    b += [("h1", "8. Aplicación por subsistema"),
          ("table", "Tabla 2", "Aplicación por subsistema", ["Subsistema", "Especificación", "Activos de mayor relevancia"], [
              ["AVS - Aviónica de misión", "SRS-SEC-AVS", "Computador de misión; terminal del enlace táctico"],
              ["PLD - Carga útil de sensores", "SRS-SEC-PLD", "Sensores electroópticos; grabador de datos"],
              ["MNT - Consola de mantenimiento", "SRS-SEC-AVS", "Consola de mantenimiento; pasarela remota"]]),
          ("h1", "9. Excepciones"),
          ("p", "Cualquier excepción a estas directrices la aprueba el RSI por escrito, con plazo y medidas "
                "compensatorias, y se registra en el registro de excepciones."),
          ("h1", "10. Responsabilidades"),
          ("table", "Tabla 3", "Matriz RACI", ["Actividad", "Dirección", "RSI", "Propietario del sistema", "Personal"], [
              ["Aprobación de la política", "A", "R", "C", "I"],
              ["Gestión de claves del enlace", "I", "A", "R", "I"],
              ["Aceptación del riesgo residual", "C", "R", "R", "I"],
              ["Descarga de registros tras la misión", "I", "A", "R", "I"]]),
          ("h1", "11. Indicadores"),
          ("table", "Tabla 4", "Indicadores de cumplimiento", ["Indicador", "Objetivo", "Medición", "Directriz"], [
              ["Accesos remotos con MFA", "100 %", "Mensual", "DIR-02"],
              ["Claves renovadas en plazo", "100 %", "Trimestral", "DIR-03"],
              ["Soportes extraíbles sin registro de custodia", "0", "Por despliegue", "DIR-12"]])]
    return b


# =====================================================================================================================
# 2 · MCM-PARTIS-AVS — matriz de cumplimiento de Part-IS.I.OR del subsistema AVS
# =====================================================================================================================
MCM = "MCM-PARTIS-AVS"
MATRIZ = [  # (id, punto, obligación, documento, estado)
    ("MC-01", "IS.I.OR.200(a)(1)", "Política de seguridad de la información aprobada por la dirección", "ISMS-POL-NIMBUS", "Cumple"),
    ("MC-02", "IS.I.OR.200(a)(2)", "Identificación y revisión de los riesgos de seguridad de la información", "EVR-AVS", "Cumple"),
    ("MC-03", "IS.I.OR.205(a)", "Identificación de los elementos de la organización expuestos a riesgos", "EVR-AVS", "Cumple"),
    ("MC-04", "IS.I.OR.210(a)", "Medidas de tratamiento de los riesgos inaceptables", "SRS-SEC-AVS", "Cumple"),
    ("MC-05", "IS.I.OR.215(a)", "Notificación a la autoridad competente de los incidentes con impacto significativo", "PR-SEC-012", "Cumple"),
    ("MC-06", "IS.I.OR.215(a)", "Esquema de reporte interno de sucesos de seguridad", "PR-SEC-012", "Cumple"),
    ("MC-07", "IS.I.OR.220(a)", "Detección de incidentes y respuesta ante ellos", "PR-SEC-012", "Cumple"),
    ("MC-08", "IS.I.OR.220(b)", "Recuperación tras un incidente", "REG-BKP-CPD2", "Cumple"),
    ("MC-09", "IS.I.OR.225(a)", "Respuesta a las constataciones de la autoridad competente", "PR-SEC-077", "Cumple"),
    ("MC-10", "IS.I.OR.240(a)", "Personal competente y formado en seguridad", "REG-FOR-2026", "Cumple"),
    ("MC-11", "IS.I.OR.240(b)", "Verificación de la idoneidad del personal con acceso", "PR-SEC-020", "Cumple"),
    ("MC-12", "IS.I.OR.210(a)", "Parámetros técnicos de seguridad de los sistemas", "STD-SEC-001-V2", "Cumple"),
    ("MC-13", "IS.I.OR.245(a)", "Conservación de registros de la gestión de la seguridad", "REG-SES-2026", "Cumple"),
    ("MC-14", "IS.I.OR.250(a)", "Manual de gestión de la seguridad de la información", "MAN-ISMS-001", "Cumple"),
    ("MC-15", "IS.I.OR.255(a)", "Gestión de los cambios que afecten a la seguridad", "—", "Cumple"),
    ("MC-16", "IS.I.OR.260(a)", "Mejora continua mediante auditorías internas", "AUD-2026-04", "Parcial"),
]


def mcm_blocks():
    real = {e: sum(m[4] == e for m in MATRIZ) for e in ("Cumple", "Parcial", "No cumple")}
    b = [portada(MCM, "1.0", "Matriz de cumplimiento normativo"),
         ("title", "Matriz de Cumplimiento de Part-IS.I.OR Subsistema AVS"), ("p", AVISO)]
    b += historial([["1.0", "2026-07-08", "N. Iturbe", "Primera edición"]])
    b += aprobaciones([["Elaborado", "R. Calvo", "2026-07-01"], ["Revisado", "S. Barrios", "2026-07-06"],
                       ["Aprobado", "N. Iturbe", "2026-07-08"]])
    b += [("h1", "1. Objeto"),
          ("p", "Esta matriz demuestra cómo el subsistema AVS satisface cada requisito aplicable de Part-IS.I.OR y "
                "qué documento vigente lo evidencia."),
          ("h1", "2. Criterio"),
          ("p", "Cada punto se marca «Cumple» solo si existe un documento vigente que lo evidencia. La matriz cubre "
                "todos los requisitos IS.I.OR.200 a IS.I.OR.260 aplicables al subsistema."),
          ("h1", "3. Matriz"),
          ("table", "Tabla 1", "Matriz de cumplimiento de Part-IS.I.OR",
           ["ID", "Punto", "Obligación", "Documento", "Estado"], [list(m) for m in MATRIZ]),
          ("h1", "4. Resumen"),
          ("table", "Tabla 2", "Resumen por estado", ["Estado", "Puntos"],
           [["Cumple", str(real["Cumple"] + 1)], ["Parcial", "0"], ["No cumple", "0"]])]
    return b, real


# =====================================================================================================================
# 3 · LOG-INC-AVS-2026 — incidentes de la plataforma en despliegue (ESCANEADO)
# =====================================================================================================================
INC = "LOG-INC-AVS-2026"
INC_DESC = ["Intento de acceso a la consola de mantenimiento con credenciales erróneas", "Pérdida temporal del enlace táctico",
            "Certificado caducado en la pasarela de mantenimiento", "Soporte extraíble sin registro de custodia",
            "Alerta de integridad en el firmware del módem", "Malware detectado en un portátil de mantenimiento",
            "Interferencia en la sincronización horaria", "Fallo de descarga de registros tras la misión",
            "Acceso físico no autorizado al hangar de despliegue", "Configuración de cortafuegos no conforme"]


def inc_rows():
    rnd = random.Random(4242)
    rows = []
    t = datetime(2026, 7, 2, 7, 20)
    for k in range(28):
        t += timedelta(days=2, hours=rnd.randint(0, 9), minutes=rnd.choice([5, 20, 35, 50]))
        sev = ["Media", "Baja", "Alta", "Media", "Baja", "Media", "Alta"][k % 7]
        notif = "Sí" if sev == "Alta" and k % 2 == 0 else "No"
        rows.append({"ID": f"INC-26B-{201 + k}", "Detección": t.strftime("%Y-%m-%d %H:%M"), "Sistema": "AVS",
                     "Severidad": sev, "Descripción": INC_DESC[k % len(INC_DESC)],
                     "Inicio respuesta": (t + timedelta(minutes=25 + 5 * (k % 4))).strftime("%Y-%m-%d %H:%M"),
                     "Notificable": notif, "Ref. notificación": f"NOT-{2610 + k}" if notif == "Sí" else "—",
                     "Cierre": (t + timedelta(days=2)).strftime("%Y-%m-%d"), "Causa raíz": "Identificada y documentada",
                     "Recuperación verificada": "Sí"})
    det = lambda i: datetime.strptime(rows[i]["Detección"], "%Y-%m-%d %H:%M")  # noqa: E731
    rows[2].update(**{"Inicio respuesta": (det(2) + timedelta(hours=9)).strftime("%Y-%m-%d %H:%M")})  # Alta > 4 h
    rows[8].update(Severidad="Alta", Notificable="Sí", **{"Ref. notificación": "—"})                 # sin notificar
    rows[13].update(Severidad="Alta", **{"Causa raíz": "—"})                                           # sin causa raíz
    rows[17].update(**{"Recuperación verificada": "No"})                                                # sin verificar
    rows[22].update(Cierre=(det(22) - timedelta(days=3)).strftime("%Y-%m-%d"))                        # cierre < detección
    return rows


def inc_blocks():
    rows = inc_rows()
    cols = list(rows[0])
    real = {s: sum(r["Severidad"] == s for r in rows) for s in ("Alta", "Media", "Baja")}
    decl = {"Alta": real["Alta"] - 1, "Media": real["Media"] + 1, "Baja": real["Baja"]}
    b = [portada(INC, "1.0", "Registro del ISMS"),
         ("title", "Registro de Incidentes de Seguridad Plataforma AVS en despliegue - tercer trimestre 2026"),
         ("p", AVISO)]
    b += historial([["1.0", "2026-10-06", "M. Sorní", "Cierre a fecha de corte"]])
    b += aprobaciones([["Elaborado", "M. Sorní", "2026-10-02"], ["Revisado", "S. Barrios", "2026-10-05"],
                       ["Aprobado", "N. Iturbe", "2026-10-06"]])
    b += [("h1", "1. Objeto"),
          ("p", "Registro de los incidentes de seguridad de la plataforma AVS durante el despliegue del tercer "
                "trimestre. Conforme a STD-SEC-001 y PR-SEC-012, la respuesta a un incidente de severidad alta se "
                "inicia en 4 horas como máximo; todo incidente notificable lleva su referencia de notificación; al "
                "cierre se documenta la causa raíz y se verifica la recuperación. Fecha de corte: 2026-09-30."),
          ("h1", "2. Registro"),
          ("table", "Tabla 1", "Registro de incidentes", cols, [[r[c] for c in cols] for r in rows]),
          ("h1", "3. Resumen"),
          ("table", "Tabla 2", "Incidentes por severidad", ["Severidad", "Número"],
           [[k, str(v)] for k, v in decl.items()] + [["Total", str(sum(decl.values()))]])]
    return b, rows, real, decl


# =====================================================================================================================
# 4 · REG-KEY-AVS — inventario de claves y certificados
# =====================================================================================================================
KEY = "REG-KEY-AVS"
KTYPES = [("Clave de cifrado del enlace", "AES-256"), ("Clave de firma de firmware", "ECDSA P-384"),
          ("Certificado de la pasarela", "RSA-3072"), ("Clave de la carga útil", "AES-256"),
          ("Certificado de la consola", "ECDSA P-256")]


def key_rows():
    rows = []
    for k in range(30):
        tipo, alg = KTYPES[k % len(KTYPES)]
        gen = date(2025, 10, 6) + timedelta(days=11 * k)
        rows.append({"ID": f"KEY-{301 + k}", "Tipo": tipo, "Sistema": "AVS", "Algoritmo": alg,
                     "Custodio": f"E-{2001 + k % 4}", "Utilizada por": f"E-{2101 + k % 9}", "Generación": gen.isoformat(),
                     "Límite de rotación": gen.replace(year=gen.year + 1).isoformat(), "Estado": "Activa",
                     "Destrucción": "—"})
    r = rows
    r[3]["Límite de rotación"] = date.fromisoformat(r[3]["Generación"]).replace(year=2027 + 1).isoformat()  # 36 meses
    r[8].update(Generación="2025-05-12", **{"Límite de rotación": "2026-05-12"})                            # vencida y activa
    r[12]["Algoritmo"] = "RSA-1024"                                                                         # débil
    r[16]["Utilizada por"] = r[16]["Custodio"]                                                              # sin segregación
    r[20].update(Estado="Comprometida")                                                                     # sigue sin revocar
    r[24].update(Estado="Destruida")                                                                        # sin fecha de destrucción
    return rows


def key_blocks():
    rows = key_rows()
    cols = list(rows[0])
    b = [portada(KEY, "1.0", "Registro del ISMS"),
         ("title", "Inventario de Claves y Certificados Aviónica AVS - ejercicio 2026"), ("p", AVISO)]
    b += historial([["1.0", "2026-10-07", "S. Barrios", "Cierre a fecha de corte"]])
    b += aprobaciones([["Elaborado", "S. Barrios", "2026-10-03"], ["Aprobado", "N. Iturbe", "2026-10-07"]])
    b += [("h1", "1. Objeto"),
          ("p", "Inventario de las claves y certificados del subsistema AVS. Conforme a STD-SEC-001: rotación al menos "
                "cada 12 meses, algoritmos aprobados (AES-256, ECDSA P-256 o superior, RSA de 3072 bits o más), "
                "custodio distinto de quien la utiliza, revocación inmediata de toda clave comprometida y registro de "
                "la fecha de destrucción. Fecha de corte del registro: 2026-09-30."),
          ("h1", "2. Inventario"),
          ("table", "Tabla 1", "Inventario de claves y certificados", cols, [[r[c] for c in cols] for r in rows])]
    return b


# =====================================================================================================================
# 5 · REG-ACC-CPD2 — cuentas y revisiones de accesos del CPD secundario
# =====================================================================================================================
ACC = "REG-ACC-CPD2"
SYS = ["C2L", "MPS", "MDR", "OPC", "RMG", "TLM"]
OWNERS = {"C2L": "H. Pardo", "MPS": "L. Vidal", "MDR": "R. Calvo", "OPC": "C. Soler", "RMG": "A. Ferrán", "TLM": "J. Moya"}


def acc_tables():
    t1 = []
    for k in range(36):
        priv = k % 6 == 0
        s = SYS[k % 6]
        alta = date(2025, 9, 1) + timedelta(days=9 * k)
        t1.append({"Cuenta": f"adm{3001 + k}" if priv else f"u{3001 + k}", "Empleado": f"E-{3001 + k}", "Sistema": s,
                   "Tipo": "Privilegiada" if priv else "Usuario", "MFA": "Sí", "Alta de la cuenta": alta.isoformat(),
                   "Revocación": "—", "Estado": "Activa"})
    t1[6]["MFA"] = "No"                                                                  # adm3007 privilegiada sin MFA
    t1[10].update(Empleado="— (cuenta compartida de turno)")                             # u3011 compartida
    t1[15].update(Revocación="2026-05-02")                                               # u3016 revocada y activa
    t1[21].update(**{"Alta de la cuenta": "2026-06-10", "Revocación": "2026-03-01", "Estado": "Revocada"})  # u3022
    t2 = []
    for s in SYS:
        prev, cur = date(2025, 10, 6), date(2026, 4, 2)
        for a, b_ in ((date(2025, 4, 7), prev), (prev, cur)):
            t2.append({"Sistema": s, "Propietario": OWNERS[s], "Revisión anterior": a.isoformat(),
                       "Revisión": b_.isoformat(), "Accesos revisados": "18", "Accesos revocados": "2",
                       "Firmada por": OWNERS[s]})
    tlm = next(r for r in t2 if r["Sistema"] == "TLM" and r["Revisión"] == "2026-04-02")
    tlm.update(Revisión="2026-07-14")                                                    # 9 meses entre revisiones
    mps = next(r for r in t2 if r["Sistema"] == "MPS" and r["Revisión"] == "2026-04-02")
    mps["Firmada por"] = "E. Montes"                                                     # no la firma el propietario
    opc = next(r for r in t2 if r["Sistema"] == "OPC" and r["Revisión"] == "2026-04-02")
    opc.update(**{"Accesos revisados": "12", "Accesos revocados": "15"})                 # revocados > revisados
    return t1, t2


def acc_blocks():
    t1, t2 = acc_tables()
    b = [portada(ACC, "1.0", "Registro del ISMS"),
         ("title", "Registro de Cuentas y Revisiones de Acceso CPD secundario (CPD-2) - ejercicio 2026"), ("p", AVISO)]
    b += historial([["1.0", "2026-10-08", "G. Rivas", "Cierre a fecha de corte"]])
    b += aprobaciones([["Elaborado", "G. Rivas", "2026-10-05"], ["Revisado", "S. Barrios", "2026-10-07"],
                       ["Aprobado", "N. Iturbe", "2026-10-08"]])
    b += [("h1", "1. Objeto"),
          ("p", "Registro de las cuentas de los sistemas replicados en el CPD secundario y de sus revisiones "
                "periódicas. Conforme a STD-SEC-001: cuentas individuales, MFA en toda cuenta privilegiada, revisión "
                "de accesos al menos cada 6 meses firmada por el propietario del sistema. Fecha de corte: 2026-09-30."),
          ("h1", "2. Cuentas"),
          ("table", "Tabla 1", "Cuentas de usuario", list(t1[0]), [list(r.values()) for r in t1]),
          ("h1", "3. Revisiones periódicas"),
          ("table", "Tabla 2", "Revisiones periódicas de accesos", list(t2[0]), [list(r.values()) for r in t2])]
    return b


# =====================================================================================================================
# Clave
# =====================================================================================================================
def gold():
    _, real_m = mcm_blocks()
    _, rows, real_i, decl_i = inc_blocks()
    t1, t2 = acc_tables()
    i = lambda k: rows[k]["ID"]  # noqa: E731
    g = [
        # --- POL-SEC-007 (7)
        (POL, "02_politicas_y_estandares", "DIR-03 (§7.2)", "cruzado", "No cumple", "IS.I.OR.210", "F", "Renovación cada 24 meses; STD-SEC-001 exige 12."),
        (POL, "02_politicas_y_estandares", "DIR-05 (§7.3)", "prosa", "No cumple", "IS.I.OR.245", "M", "Redactada como recomendación («deberían… cuando sea posible»)."),
        (POL, "02_politicas_y_estandares", "DIR-07 (§7.4) ↔ DIR-02 (§7.1)", "prosa", "Inconsistencia", "IS.I.OR.210", "M", "Permite acceso sin segundo factor; DIR-02 exige MFA sin excepciones."),
        (POL, "02_politicas_y_estandares", "Tabla 2 (§8), «PLD - Carga útil de sensores»", "cruzado", "Trazabilidad incorrecta", "—", "D", "SRS-SEC-PLD no existe en el corpus documental."),
        (POL, "02_politicas_y_estandares", "Tabla 3 (§10), «Aceptación del riesgo residual»", "tabla", "Inconsistencia", "IS.I.OR.200", "M", "Actividad sin responsable final (A) y con dos R."),
        (POL, "02_politicas_y_estandares", "Tabla 4 (§11), «Soportes extraíbles sin registro de custodia»", "tabla", "Trazabilidad incorrecta", "—", "F", "Remite a DIR-12, que no existe (la política llega a DIR-10)."),
        (POL, "02_politicas_y_estandares", "§7 (documento completo)", "prosa", "Cobertura faltante", "IS.I.OR.230", "D", "Ninguna directriz cubre la notificación externa a la autoridad competente."),
        # --- MCM-PARTIS-AVS (6)
        (MCM, "10_cumplimiento_normativo", "Tabla 1 (§3), MC-05", "tabla", "Trazabilidad incorrecta", "IS.I.OR.230", "M", "La notificación a la autoridad es IS.I.OR.230, no IS.I.OR.215."),
        (MCM, "10_cumplimiento_normativo", "Tabla 1 (§3), MC-09", "cruzado", "Trazabilidad incorrecta", "IS.I.OR.225", "M", "PR-SEC-077 no existe en el corpus."),
        (MCM, "10_cumplimiento_normativo", "Tabla 1 (§3), MC-12", "cruzado", "Inconsistencia", "IS.I.OR.210", "D", "Evidencia en STD-SEC-001-V2, versión no vigente."),
        (MCM, "10_cumplimiento_normativo", "Tabla 1 (§3), MC-15", "tabla", "No verificable", "IS.I.OR.255", "F", "«Cumple» sin documento que lo evidencie."),
        (MCM, "10_cumplimiento_normativo", "Tabla 1 (§3), documento completo", "prosa", "Cobertura faltante", "IS.I.OR.235", "D", "La matriz no incluye IS.I.OR.235 (proveedores) pese a declarar cobertura completa."),
        (MCM, "10_cumplimiento_normativo", "Tabla 2 (§4) ↔ Tabla 1 (§3)", "tabla", "Inconsistencia", "IS.I.OR.200", "M",
         f"El resumen declara {real_m['Cumple'] + 1} «Cumple» y 0 «Parcial»; la matriz tiene {real_m['Cumple']} y {real_m['Parcial']}."),
        # --- LOG-INC-AVS-2026 (6)
        (INC, "05_registros_operativos", f"Tabla 1, {i(2)}", "tabla", "No cumple", "IS.I.OR.220", "F", "Severidad alta con inicio de respuesta a las 9 h; máximo 4 h."),
        (INC, "05_registros_operativos", f"Tabla 1, {i(8)}", "tabla", "No cumple", "IS.I.OR.230", "F", "Notificable sin referencia de notificación."),
        (INC, "05_registros_operativos", f"Tabla 1, {i(13)}", "tabla", "No cumple", "IS.I.OR.220", "M", "Incidente alto cerrado sin causa raíz."),
        (INC, "05_registros_operativos", f"Tabla 1, {i(17)}", "tabla", "No cumple", "IS.I.OR.220", "M", "Cerrado sin recuperación verificada."),
        (INC, "05_registros_operativos", f"Tabla 1, {i(22)}", "tabla", "Inconsistencia", "IS.I.OR.220", "F", "Cierre anterior a la detección."),
        (INC, "05_registros_operativos", "Tabla 2 (§3) ↔ Tabla 1 (§2)", "tabla", "Inconsistencia", "IS.I.OR.220", "D",
         f"El resumen declara {decl_i['Alta']} altas; el registro tiene {real_i['Alta']}."),
        # --- REG-KEY-AVS (6)
        (KEY, "05_registros_operativos", "Tabla 1, KEY-304", "tabla", "No cumple", "IS.I.OR.210", "M", "Límite de rotación a más de 12 meses de la generación."),
        (KEY, "05_registros_operativos", "Tabla 1, KEY-309", "tabla", "No cumple", "IS.I.OR.210", "F", "Activa con el límite de rotación (2026-05-12) vencido."),
        (KEY, "05_registros_operativos", "Tabla 1, KEY-313", "tabla", "No cumple", "IS.I.OR.210", "F", "RSA-1024: algoritmo no aprobado."),
        (KEY, "05_registros_operativos", "Tabla 1, KEY-317", "tabla", "No cumple", "IS.I.OR.210", "M", "El custodio es también quien la utiliza."),
        (KEY, "05_registros_operativos", "Tabla 1, KEY-321", "tabla", "No cumple", "IS.I.OR.210", "M", "Clave comprometida sin revocar ni destruir."),
        (KEY, "05_registros_operativos", "Tabla 1, KEY-325", "tabla", "Inconsistencia", "IS.I.OR.210", "F", "Estado «Destruida» sin fecha de destrucción."),
        # --- REG-ACC-CPD2 (7)
        (ACC, "05_registros_operativos", f"Tabla 1, cuenta {t1[6]['Cuenta']}", "tabla", "No cumple", "IS.I.OR.210", "F", "Cuenta privilegiada sin MFA."),
        (ACC, "05_registros_operativos", f"Tabla 1, cuenta {t1[10]['Cuenta']}", "tabla", "No cumple", "IS.I.OR.210", "F", "Cuenta compartida de turno, sin titular individual."),
        (ACC, "05_registros_operativos", f"Tabla 1, cuenta {t1[15]['Cuenta']}", "tabla", "Inconsistencia", "IS.I.OR.210", "F", "Revocada el 2026-05-02 y sigue activa."),
        (ACC, "05_registros_operativos", f"Tabla 1, cuenta {t1[21]['Cuenta']}", "tabla", "Inconsistencia", "IS.I.OR.210", "F", "Revocación anterior al alta."),
        (ACC, "05_registros_operativos", "Tabla 2, TLM (revisión del 2026-07-14)", "tabla", "No cumple", "IS.I.OR.210", "M", "Más de 9 meses entre revisiones; máximo 6."),
        (ACC, "05_registros_operativos", "Tabla 2, MPS (revisión del 2026-04-02)", "tabla", "No cumple", "IS.I.OR.210", "M", "Revisión firmada por quien no es el propietario."),
        (ACC, "05_registros_operativos", "Tabla 2, OPC (revisión del 2026-04-02)", "tabla", "Inconsistencia", "IS.I.OR.245", "F", "15 accesos revocados de 12 revisados."),
    ]
    return [dict(id=f"U{k + 1:03d}", doc=d, familia=f, ubicacion=u, canal=c, tipo=t, clausula=cl, dificultad=df, motivo=m)
            for k, (d, f, u, c, t, cl, df, m) in enumerate(g)]


def requisitos():
    return []


DOCS = {POL: pol_blocks, MCM: lambda: mcm_blocks()[0], INC: lambda: inc_blocks()[0], KEY: key_blocks, ACC: acc_blocks}
SCANNED = {INC}
FAMILY = {POL: "02_politicas_y_estandares", MCM: "10_cumplimiento_normativo", INC: "05_registros_operativos",
          KEY: "05_registros_operativos", ACC: "05_registros_operativos"}
