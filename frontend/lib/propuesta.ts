"use client";

/**
 * Propuesta de corrección de un hallazgo (backend: agents/propuesta.py vía lib/server/propuestas.ts · /api/propuesta).
 * Se genera bajo demanda y en segundo plano: POST la lanza y GET se consulta cada pocos segundos hasta que está lista
 * (el modelo puede tardar más que el límite de 30 s del proxy de Next). Pedirla exige el permiso review (proxy.ts);
 * verla, solo sesión. No modifica el documento, audit_traces.json ni respuestas.csv.
 */
import { useCallback, useEffect, useRef, useState } from "react";

export type ModoPropuesta = "redaccion" | "anadir" | "accion" | "comprobar";

/** Validación humana de la propuesta (POST /api/propuesta/revision). Solo las aceptadas salen en el
 *  informe de correcciones, con `texto` (y `donde`) finales: los del modelo o los editados por el auditor. */
export type RevisionPropuesta = {
  estado: "aceptada" | "descartada";
  texto: string;
  donde: string;
  editada: boolean;
  por: string;
  rol: string;
  fecha: string;
};

export type Propuesta = {
  finding_id: string;
  run_id: string;
  documento: string;
  modo: ModoPropuesta;
  /** Texto literal que se sustituye (solo en modo redaccion). */
  original: string;
  cita: string;
  propuesta: string;
  /** Modo anadir: dónde iría el texto. */
  donde: string;
  fragmento_norma: string;
  referencia: string;
  explicacion: string;
  supuestos: string[];
  /** Salvaguardas del backend: cifras sin respaldo, cita de norma no literal, huecos por definir. */
  avisos: string[];
  modelo: string;
  generada: string;
  revision?: RevisionPropuesta;
};

export type EstadoPropuesta =
  | { estado: "cargando" }
  | { estado: "ninguna" }
  | { estado: "generando" }
  | { estado: "lista"; propuesta: Propuesta }
  | { estado: "error"; error: string };

export const MODO_LABEL: Record<ModoPropuesta, string> = {
  redaccion: "Nueva redacción",
  anadir: "Texto a añadir",
  accion: "Acción correctiva",
  comprobar: "Qué comprobar",
};

const POLL_MS = 2500;

async function read(r: Response): Promise<EstadoPropuesta> {
  const body = (await r.json().catch(() => ({}))) as Partial<EstadoPropuesta> & { error?: string };
  if (r.status === 404 && !body.error) return { estado: "error", error: "El servidor aún no tiene esta función: reinicia npm run dev." };
  if (!r.ok && body.estado !== "generando") return { estado: "error", error: body.error ?? `Error ${r.status}` };
  return (body.estado ? body : { estado: "error", error: "Respuesta no válida del servidor" }) as EstadoPropuesta;
}

/** Estado de la propuesta de un hallazgo y `request` para pedirla (o regenerarla sin caché). */
export function usePropuesta(findingId: string | undefined) {
  const [state, setState] = useState<EstadoPropuesta>({ estado: "cargando" });
  const current = useRef(findingId);
  current.current = findingId;

  const fetchState = useCallback(async (fid: string) => {
    try {
      const s = await read(await fetch(`/api/propuesta?finding_id=${encodeURIComponent(fid)}`, { cache: "no-store" }));
      if (current.current === fid) setState(s);
    } catch {
      if (current.current === fid) setState({ estado: "error", error: "No se pudo contactar con el servidor" });
    }
  }, []);

  useEffect(() => {
    setState({ estado: "cargando" });
    if (findingId) void fetchState(findingId);
  }, [findingId, fetchState]);

  // Mientras se genera, se vuelve a preguntar (y se deja de hacerlo al cerrar el hallazgo o cambiar de hallazgo).
  useEffect(() => {
    if (state.estado !== "generando" || !findingId) return;
    const t = setTimeout(() => void fetchState(findingId), POLL_MS);
    return () => clearTimeout(t);
  }, [state, findingId, fetchState]);

  const request = useCallback(
    async (regenerar = false) => {
      if (!findingId) return;
      setState({ estado: "generando" });
      try {
        const s = await read(
          await fetch("/api/propuesta", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ finding_id: findingId, regenerar }) }),
        );
        if (current.current === findingId) setState(s);
      } catch {
        if (current.current === findingId) setState({ estado: "error", error: "No se pudo contactar con el servidor" });
      }
    },
    [findingId],
  );

  /** Aceptar (con texto editado o no), descartar o volver a pendiente. */
  const revise = useCallback(
    async (estado: "aceptada" | "descartada" | "pendiente", texto?: string, donde?: string): Promise<string | null> => {
      if (!findingId) return "Sin punto";
      try {
        const s = await read(
          await fetch("/api/propuesta/revision", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ finding_id: findingId, estado, texto, donde }) }),
        );
        if (s.estado === "error") return s.error;
        if (current.current === findingId) setState(s);
        return null;
      } catch {
        return "No se pudo contactar con el servidor";
      }
    },
    [findingId],
  );

  return { state, request, revise };
}

/**
 * Descarga el informe de correcciones (PDF con las propuestas ACEPTADAS) de toda la auditoría o de un documento, o, con
 * `findingId`, el PDF de UNA propuesta en cualquier estado («Descargar propuesta»).
 * Se envían los dictámenes del navegador para que figuren junto a cada corrección. Devuelve un error legible o null.
 */
export async function downloadInforme(reviews: Record<string, { mark: string; note: string }>, doc?: string, findingId?: string): Promise<string | null> {
  try {
    const r = await fetch("/api/informe-correcciones", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ doc, reviews, finding_id: findingId }) });
    if (!r.ok) return ((await r.json().catch(() => ({}))) as { error?: string }).error ?? (r.status === 404 ? "El servidor aún no tiene esta función: reinicia npm run dev." : `Error ${r.status}`);
    const blob = await r.blob();
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    // Nombre legible que decide el servidor (Propuesta_AUD-2026-01_H-01-14.pdf, Informe_correcciones_<doc>_<fecha>.pdf)
    const cd = r.headers.get("Content-Disposition") ?? "";
    a.download = /filename="([^"]+)"/.exec(cd)?.[1] ?? (findingId ? `Propuesta_${doc ?? "punto"}.pdf` : `Informe_correcciones_${doc ?? "auditoria"}.pdf`);
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
    return null;
  } catch {
    return "No se pudo contactar con el servidor";
  }
}

/** Todas las propuestas de la auditoría actual (para la exportación de la revisión humana). Vacío si falla. */
export async function fetchPropuestas(): Promise<Record<string, { modo: ModoPropuesta; propuesta: string; donde: string; estado: "aceptada" | "descartada" | "pendiente" }>> {
  try {
    const r = await fetch("/api/propuestas", { cache: "no-store" });
    return r.ok ? await r.json() : {};
  } catch {
    return {};
  }
}

// ------------------------------------------------------------------ comparación palabra a palabra
export type Tok = { t: string; kind: "same" | "del" | "add" };

/** Palabras, espacios y huecos «[… A DEFINIR]» (un hueco es una sola pieza). */
export function tokenize(s: string): string[] {
  return s.match(/\[[^\]]*\]|\s+|[^\s[]+/g) ?? [];
}

export const isHole = (t: string) => t.startsWith("[") && t.endsWith("]");

/** Diferencias entre el texto original y la propuesta (LCS por palabras; textos cortos). */
export function diffWords(before: string, after: string): { before: Tok[]; after: Tok[] } {
  const a = tokenize(before);
  const b = tokenize(after);
  const n = a.length;
  const m = b.length;
  const L: number[][] = Array.from({ length: n + 1 }, () => new Array<number>(m + 1).fill(0));
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) L[i][j] = a[i] === b[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
  const outA: Tok[] = [];
  const outB: Tok[] = [];
  let i = 0;
  let j = 0;
  while (i < n && j < m) {
    if (a[i] === b[j]) {
      outA.push({ t: a[i], kind: "same" });
      outB.push({ t: b[j], kind: "same" });
      i++;
      j++;
    } else if (L[i + 1][j] >= L[i][j + 1]) outA.push({ t: a[i++], kind: "del" });
    else outB.push({ t: b[j++], kind: "add" });
  }
  while (i < n) outA.push({ t: a[i++], kind: "del" });
  while (j < m) outB.push({ t: b[j++], kind: "add" });
  // Los espacios no se marcan como cambio (solo ensucian el resaltado).
  const calm = (ts: Tok[]) => ts.map((x) => (/^\s+$/.test(x.t) ? { ...x, kind: "same" as const } : x));
  return { before: calm(outA), after: calm(outB) };
}
