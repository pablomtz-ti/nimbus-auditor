/** Cliente del backend de la plataforma (rutas /api/* del propio servidor de Next; datos en la BBDD SQLite). */
import { parseTrace, RunStatusSchema, type ParseResult, type RunStatus } from "./schema";

export type RunOptions = {
  /** Si hay otra auditoría en curso, ponerla en cola en lugar de fallar (subidas de documentación). */
  queue?: boolean;
  mock: boolean;
  input?: string;
  only?: string;
  no_llm?: boolean;
  no_vision?: boolean;
  no_verify?: boolean;
  workers?: number;
};

export const UNREACHABLE =
  "No se pudo contactar con el servidor de la plataforma. Comprueba que `npm run dev` (o `npm run start`) sigue en marcha.";

/**
 * Añade ?src=prueba a una URL de /api/* o /local/* cuando el origen es «Datos prueba» (corpus oculto, out/oculto/).
 * Con cualquier otro origen la URL queda igual (out/ y out/extraction/ de siempre).
 */
export function withSrc(url: string, source: string): string {
  if (source !== "prueba") return url;
  return `${url}${url.includes("?") ? "&" : "?"}src=prueba`;
}

async function readError(r: Response): Promise<string> {
  try {
    const j = await r.json();
    if (j && typeof j.error === "string") return j.error;
  } catch {
    /* cuerpo no JSON */
  }
  // El proxy de Next responde 500 cuando el destino no está levantado.
  if (r.status >= 500) return UNREACHABLE;
  return `HTTP ${r.status} ${r.statusText}`;
}

export async function fetchTraces(source = "local"): Promise<ParseResult> {
  let r: Response;
  try {
    r = await fetch(withSrc("/api/traces", source), { cache: "no-store" });
  } catch {
    return { ok: false, error: UNREACHABLE };
  }
  if (r.status === 404) return { ok: false, notFound: true, error: await readError(r) };
  if (!r.ok) return { ok: false, error: await readError(r) };
  let raw: unknown;
  try {
    raw = await r.json();
  } catch {
    return { ok: false, error: "La respuesta de /api/traces no es JSON válido." };
  }
  return parseTrace(raw);
}

export async function fetchStatus(): Promise<{ ok: true; status: RunStatus } | { ok: false; error: string }> {
  let r: Response;
  try {
    r = await fetch("/api/status", { cache: "no-store" });
  } catch {
    return { ok: false, error: UNREACHABLE };
  }
  if (!r.ok) return { ok: false, error: await readError(r) };
  try {
    const s = RunStatusSchema.safeParse(await r.json());
    if (!s.success) return { ok: false, error: "Respuesta de /api/status con formato inesperado." };
    return { ok: true, status: s.data };
  } catch {
    return { ok: false, error: "Respuesta de /api/status no es JSON." };
  }
}

export async function startRun(opts: RunOptions): Promise<{ ok: true } | { ok: false; error: string }> {
  let r: Response;
  try {
    r = await fetch("/api/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(opts),
    });
  } catch {
    return { ok: false, error: UNREACHABLE };
  }
  if (r.status === 409) return { ok: false, error: "Ya hay una ejecución en curso." };
  if (!r.ok) return { ok: false, error: await readError(r) };
  return { ok: true };
}

/** GET /api/csv[?src=prueba] → respuestas.csv de la ejecución, tal cual se generó (cuerpo vacío si no hay). */
export async function fetchCsv(source = "local"): Promise<{ ok: true; text: string } | { ok: false; error: string }> {
  let r: Response;
  try {
    r = await fetch(withSrc("/api/csv", source), { cache: "no-store" });
  } catch {
    return { ok: false, error: UNREACHABLE };
  }
  if (!r.ok) return { ok: false, error: await readError(r) };
  return { ok: true, text: await r.text() };
}
