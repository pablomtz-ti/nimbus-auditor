/**
 * Lanzamiento de auditorías desde la web (sustituye a tools/front.py): ejecuta run_audit.py en un proceso hijo,
 * guarda el historial en la tabla jobs (quién, opciones, duración, código de salida, final del log) y, al terminar,
 * importa out/audit_traces.json a la BBDD.
 *
 * Seguridad: sin shell (spawn con argumentos), la carpeta de entrada debe estar dentro de data/ del repositorio, «only»
 * solo admite códigos de documento y «workers» se acota. Una sola ejecución a la vez.
 */
import { spawn } from "node:child_process";
import { existsSync, statSync } from "node:fs";
import path from "node:path";
import { ROOT } from "@/lib/local-files";
import type { SessionUser } from "@/lib/auth";
import { db, logAction } from "./db";
import { PY_ENV, python } from "./python";
import { OUT_TRACE, importTraceFile } from "./ingest";

export type RunOptions = { queue?: boolean; mock?: boolean; input?: string; only?: string; no_llm?: boolean; no_vision?: boolean; no_verify?: boolean; workers?: number };

const LOG_MAX = 200_000; // caracteres de log que se guardan en memoria
const LOG_TAIL_DB = 20_000; // y en la BBDD al terminar
const DATA = path.join(ROOT, "data");

type Live = { jobId: number; running: boolean; log: string; rc: number | null; started: number; cmd: string };
type Pending = { by: SessionUser; opts: RunOptions };
const g = globalThis as unknown as { __nimbusRun?: Live; __nimbusQueue?: Pending[] };
const queue = () => (g.__nimbusQueue ??= []);

export class RunError extends Error {
  constructor(
    message: string,
    public status = 400,
  ) {
    super(message);
  }
}

function buildArgs(o: RunOptions): string[] {
  const args = ["run_audit.py", "--output", path.join("out", "respuestas.csv"), "-v"];
  if (o.mock) args.push("--mock");
  else {
    const input = (o.input || "data/corpus").trim();
    const abs = path.resolve(ROOT, input);
    if (!(abs === DATA || abs.startsWith(DATA + path.sep))) throw new RunError("La carpeta de entrada debe estar dentro de data/");
    if (!existsSync(abs) || !statSync(abs).isDirectory()) throw new RunError(`No existe la carpeta ${input}`);
    args.push("--input", path.relative(ROOT, abs));
  }
  if (o.only) {
    const codes = o.only.replace(/,/g, " ").split(/\s+/).filter(Boolean);
    // Empieza por letra o número: un código «--output …» se inyectaría como otra opción de run_audit.py.
    if (codes.length > 500 || codes.some((c) => !/^[A-Za-z0-9][A-Za-z0-9._-]{0,79}$/.test(c))) throw new RunError("«only» solo admite códigos de documento");
    if (codes.length) args.push("--only", ...codes);
  }
  if (o.no_llm) args.push("--no-llm");
  if (o.no_vision) args.push("--no-vision");
  if (o.no_verify) args.push("--no-verify");
  if (o.workers !== undefined && o.workers !== null) {
    const w = Math.trunc(Number(o.workers));
    if (!(w >= 1 && w <= 32)) throw new RunError("workers debe estar entre 1 y 32");
    args.push("--workers", String(w));
  }
  return args;
}

/**
 * Lanza una auditoría. Si ya hay una en curso: con opts.queue (subidas de documentación) se pone en cola y arranca sola
 * al terminar la anterior, sin que nadie tenga que hacer nada; sin queue, 409 como antes.
 * Devuelve el id del trabajo, o null si quedó en cola.
 */
export function startRun(by: SessionUser, opts: RunOptions): number | null {
  buildArgs(opts); // valida antes de aceptar, también lo que va a la cola
  if (g.__nimbusRun?.running) {
    if (!opts.queue) throw new RunError("Ya hay una ejecución en curso", 409);
    queue().push({ by, opts });
    logAction(by.id, "auditoria_en_cola", { input: opts.input ?? null });
    return null;
  }
  return launch(by, opts);
}

function next() {
  const p = queue().shift();
  if (!p) return;
  try {
    launch(p.by, p.opts);
  } catch {
    next(); // p. ej. la carpeta ya no existe: se pasa a la siguiente
  }
}

function launch(by: SessionUser, opts: RunOptions): number {
  const args = buildArgs(opts);
  const exe = python();
  const cmd = [path.basename(exe), ...args].join(" ");
  const started = Date.now();
  const clean = { mock: !!opts.mock, input: opts.input ?? null, only: opts.only ?? null, no_llm: !!opts.no_llm, no_vision: !!opts.no_vision, no_verify: !!opts.no_verify, workers: opts.workers ?? null };
  const { lastInsertRowid } = db()
    .prepare("INSERT INTO jobs (user_id, options, cmd, state, started_at) VALUES (?, ?, ?, 'running', ?)")
    .run(by.id, JSON.stringify(clean), cmd, new Date(started).toISOString());
  const jobId = Number(lastInsertRowid);
  const live: Live = { jobId, running: true, log: "", rc: null, started, cmd };
  g.__nimbusRun = live;
  logAction(by.id, "auditoria_lanzada", { job: jobId, ...clean });

  const append = (s: string) => {
    live.log += s;
    if (live.log.length > LOG_MAX) live.log = live.log.slice(-LOG_MAX);
  };
  let done = false;
  const finish = async (rc: number) => {
    if (done) return; // «error» y «close» pueden llegar los dos
    done = true;
    live.rc = rc;
    let runId: string | null = null;
    if (rc === 0) runId = await importTraceFile(OUT_TRACE, true).catch(() => null);
    const end = Date.now();
    db()
      .prepare("UPDATE jobs SET state = ?, rc = ?, run_id = ?, finished_at = ?, seconds = ?, log_tail = ? WHERE id = ?")
      .run(rc === 0 ? "ok" : "error", rc, runId, new Date(end).toISOString(), (end - started) / 1000, live.log.slice(-LOG_TAIL_DB), jobId);
    logAction(by.id, "auditoria_terminada", { job: jobId, rc, run_id: runId });
    live.running = false;
    next();
  };

  try {
    const p = spawn(exe, args, { cwd: ROOT, env: PY_ENV, windowsHide: true });
    p.stdout.setEncoding("utf-8").on("data", append);
    p.stderr.setEncoding("utf-8").on("data", append);
    p.on("error", (e) => {
      append(`\n[servidor] No se pudo ejecutar ${exe}: ${e.message}\n`);
      void finish(-1);
    });
    p.on("close", (code) => void finish(code ?? -1));
  } catch (e) {
    append(`\n[servidor] ${(e as Error).message}\n`);
    void finish(-1);
  }
  return jobId;
}

/** Estado de la última ejecución (formato de RunStatusSchema en lib/schema.ts). */
export function runStatus(withLog: boolean) {
  const live = g.__nimbusRun;
  if (live) {
    return {
      running: live.running,
      log: withLog ? live.log : "",
      rc: live.rc,
      started: live.started / 1000,
      cmd: withLog ? live.cmd : "",
      elapsed: live.running ? Math.round((Date.now() - live.started) / 100) / 10 : null,
    };
  }
  // Tras reiniciar el servidor: el último trabajo guardado.
  const j = db().prepare("SELECT * FROM jobs ORDER BY id DESC LIMIT 1").get() as { rc: number | null; started_at: string; cmd: string; log_tail: string } | undefined;
  if (!j) return { running: false, log: "", rc: null, started: null, cmd: "", elapsed: null };
  return { running: false, log: withLog ? j.log_tail : "", rc: j.rc, started: Date.parse(j.started_at) / 1000, cmd: withLog ? j.cmd : "", elapsed: null };
}

export type JobRow = { id: number; user: string | null; options: string; cmd: string; state: string; rc: number | null; run_id: string | null; started_at: string; finished_at: string | null; seconds: number | null };

/** Historial de procesamiento (sin el log). */
export function listJobs(limit = 50): JobRow[] {
  return db()
    .prepare(
      `SELECT j.id, u.username AS user, j.options, j.cmd, j.state, j.rc, j.run_id, j.started_at, j.finished_at, j.seconds
         FROM jobs j LEFT JOIN users u ON u.id = j.user_id ORDER BY j.id DESC LIMIT ?`,
    )
    .all(limit) as JobRow[];
}
