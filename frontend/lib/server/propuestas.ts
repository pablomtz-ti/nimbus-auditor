/**
 * Propuestas de corrección de un hallazgo (agents/propuesta.py) e informe de correcciones en PDF
 * (agents/informe_correcciones.py). Portado de tools/front.py a Next: mismo contrato que espera lib/propuesta.ts.
 *
 *  - Se generan bajo demanda y en segundo plano (el modelo puede tardar): POST lanza el trabajo y el cliente pregunta
 *    con GET hasta que está lista.
 *  - Se guardan en out/propuestas/<run_id>/<finding_id>.json, donde también las lee el informe en Python
 *    (load_propuestas). No tocan respuestas.csv ni audit_traces.json.
 *  - Se trabaja siempre sobre la ejecución local más reciente (la que revisan los auditores).
 *  - La traza completa (sin filtrar por rol) se pasa a Python en un fichero temporal.
 */
import { mkdir, mkdtemp, readdir, readFile, rename, rm, writeFile } from "node:fs/promises";
import { existsSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { PERMISSIONS } from "@/lib/auth";
import { ROOT } from "@/lib/local-files";
import type { AuditTrace } from "@/lib/schema";
import { logAction } from "./db";
import { runBridge } from "./python";
import { latestRunId, loadTrace } from "./repo";

const PROPUESTAS = path.join(ROOT, "out", "propuestas");
export const FID = /^[A-Za-z0-9_-]{4,64}$/;

type Job = { estado: "generando" } | { estado: "error"; error: string };
type Propuesta = Record<string, unknown> & { finding_id: string; propuesta: string; donde?: string; modo?: string; revision?: Record<string, unknown> };
export type State = { estado: "ninguna" | "generando" | "lista" | "error"; propuesta?: Propuesta; error?: string };

const g = globalThis as unknown as { __nimbusProp?: Map<string, Job> };
const jobs = () => (g.__nimbusProp ??= new Map());

const fullTrace = (runId: string): AuditTrace | null => loadTrace(runId, PERMISSIONS.tecnico);
const propFile = (runId: string, fid: string) => path.join(PROPUESTAS, runId, `${fid}.json`);

async function readProp(runId: string, fid: string): Promise<Propuesta | null> {
  try {
    return JSON.parse(await readFile(propFile(runId, fid), "utf-8")) as Propuesta;
  } catch {
    return null;
  }
}

async function writeProp(runId: string, fid: string, p: unknown) {
  const f = propFile(runId, fid);
  await mkdir(path.dirname(f), { recursive: true });
  await writeFile(`${f}.tmp`, JSON.stringify(p, null, 2), "utf-8");
  await rename(`${f}.tmp`, f);
}

/** Escribe la traza completa en un directorio temporal; fn recibe la ruta. Se borra al terminar. */
async function withTraceFile<T>(trace: AuditTrace, fn: (dir: string, file: string) => Promise<T>): Promise<T> {
  const dir = await mkdtemp(path.join(tmpdir(), "nimbus-"));
  try {
    const file = path.join(dir, "audit_traces.json");
    await writeFile(file, JSON.stringify(trace), "utf-8");
    return await fn(dir, file);
  } finally {
    await rm(dir, { recursive: true, force: true }).catch(() => undefined);
  }
}

export async function propState(fid: string): Promise<State> {
  const runId = latestRunId();
  if (!runId) return { estado: "error", error: "No hay ninguna auditoría cargada." };
  const job = jobs().get(`${runId}/${fid}`);
  if (job?.estado === "generando") return { estado: "generando" };
  const p = await readProp(runId, fid);
  if (p) return { estado: "lista", propuesta: p };
  return job ? { ...job } : { estado: "ninguna" };
}

async function worker(runId: string, fid: string, regenerar: boolean, userId: number) {
  const key = `${runId}/${fid}`;
  try {
    const trace = fullTrace(runId);
    if (!trace) throw new Error("La auditoría ya no está disponible.");
    const r = await withTraceFile(trace, (_dir, file) => runBridge(["propuesta", "--traces", file, "--finding", fid, ...(regenerar ? ["--regenerar"] : [])]));
    if (r.code === 3) {
      jobs().set(key, { estado: "error", error: "El punto no está en la auditoría actual." });
      return;
    }
    if (r.code !== 0) throw new Error(r.stderr.trim().split("\n").pop() || `código ${r.code}`);
    if (latestRunId() !== runId) throw new Error("La auditoría ha cambiado mientras se generaba la propuesta.");
    await writeProp(runId, fid, JSON.parse(r.stdout));
    jobs().delete(key);
    logAction(userId, "propuesta_generada", { run: runId, finding: fid, regenerar });
  } catch (e) {
    jobs().set(key, { estado: "error", error: `No se pudo generar la propuesta (${(e as Error).message.slice(0, 200)}).` });
  }
}

export async function propStart(fid: string, regenerar: boolean, userId: number): Promise<{ status: number; body: State }> {
  const runId = latestRunId();
  if (!runId) return { status: 409, body: { estado: "error", error: "No hay ninguna auditoría cargada." } };
  const key = `${runId}/${fid}`;
  if (jobs().get(key)?.estado === "generando") return { status: 202, body: { estado: "generando" } };
  if (!regenerar && existsSync(propFile(runId, fid))) return { status: 200, body: await propState(fid) };
  jobs().set(key, { estado: "generando" });
  void worker(runId, fid, regenerar, userId);
  return { status: 202, body: { estado: "generando" } };
}

/** Validación humana: aceptada (con el texto final, editado o no), descartada o pendiente (deshace). */
export async function propRevise(fid: string, body: { estado?: unknown; texto?: unknown; donde?: unknown }, user: { id: number; user: string; role: string }): Promise<{ status: number; body: State }> {
  const runId = latestRunId();
  const p = runId ? await readProp(runId, fid) : null;
  if (!runId || !p) return { status: 404, body: { estado: "error", error: "No hay propuesta para este punto." } };
  const estado = body.estado;
  if (estado !== "aceptada" && estado !== "descartada" && estado !== "pendiente") return { status: 400, body: { estado: "error", error: "estado debe ser aceptada, descartada o pendiente" } };
  if (estado === "pendiente") delete p.revision;
  else {
    const texto = String(body.texto ?? p.propuesta).trim().slice(0, 6000);
    const donde = String(body.donde ?? p.donde ?? "").trim().slice(0, 600);
    if (estado === "aceptada" && !texto) return { status: 400, body: { estado: "error", error: "El texto aceptado no puede estar vacío." } };
    p.revision = {
      estado,
      texto,
      donde,
      editada: estado === "aceptada" && (texto !== String(p.propuesta).trim() || donde !== String(p.donde ?? "").trim()),
      por: user.user,
      rol: user.role,
      fecha: new Date().toISOString().slice(0, 19),
    };
  }
  await writeProp(runId, fid, p);
  logAction(user.id, "propuesta_revisada", { run: runId, finding: fid, estado });
  return { status: 200, body: { estado: "lista", propuesta: p } };
}

/** Todas las propuestas de la auditoría actual (para exportarlas con la revisión humana). */
export async function propAll(): Promise<Record<string, { modo?: string; propuesta: string; donde: string; estado: string }>> {
  const runId = latestRunId();
  if (!runId) return {};
  const names = await readdir(path.join(PROPUESTAS, runId)).catch(() => [] as string[]);
  const out: Record<string, { modo?: string; propuesta: string; donde: string; estado: string }> = {};
  for (const n of names.filter((x) => x.endsWith(".json"))) {
    const p = await readProp(runId, n.slice(0, -5));
    if (!p?.finding_id) continue;
    const rv = (p.revision ?? {}) as { texto?: string; donde?: string | null; estado?: string };
    out[p.finding_id] = { modo: p.modo, propuesta: rv.texto || p.propuesta, donde: rv.donde ?? p.donde ?? "", estado: rv.estado || "pendiente" };
  }
  return out;
}

/** PDF del informe de correcciones (todas las aceptadas, las de un documento o una sola propuesta). */
export async function informePdf(opts: { doc?: string; finding?: string; reviews: unknown; who: string }): Promise<{ status: number; error?: string; pdf?: Buffer; filename?: string }> {
  const runId = latestRunId();
  const trace = runId ? fullTrace(runId) : null;
  if (!trace) return { status: 409, error: "No hay ninguna auditoría cargada." };
  return withTraceFile(trace, async (dir, file) => {
    const reviews = path.join(dir, "reviews.json");
    const out = path.join(dir, "informe.pdf");
    await writeFile(reviews, JSON.stringify(opts.reviews ?? {}), "utf-8");
    const args = ["informe", "--traces", file, "--reviews", reviews, "--out", out, "--who", opts.who];
    if (opts.doc) args.push("--doc", opts.doc);
    if (opts.finding) args.push("--finding", opts.finding);
    const r = await runBridge(args, 3 * 60_000);
    if (r.code !== 0) return { status: 500, error: `No se pudo generar el informe (${(r.stderr.trim().split("\n").pop() || `código ${r.code}`).slice(0, 200)})` };
    const res = JSON.parse(r.stdout) as { pdf: boolean; filename?: string };
    if (!res.pdf) {
      const msg = opts.finding ? "No hay propuesta para este punto." : `Todavía no hay correcciones aceptadas${opts.doc ? ` en ${opts.doc}` : ""}.`;
      return { status: 409, error: msg };
    }
    return { status: 200, pdf: await readFile(out), filename: res.filename };
  });
}
