/**
 * Importación a la BBDD de lo que ya escribe el backend Python (no se modifica ningún fichero):
 *  - audit_traces.json (+ respuestas.csv al lado) de out/, out/oculto/ («Datos prueba») y eval/runs/out/<ejecución>/
 *    → runs, documents, findings.
 *  - eval/usage.jsonl (shared/usage.py) → usage, agregado por ejecución, pool y endpoint.
 * Cada fichero se importa una vez por (tamaño, fecha): la tabla meta lo recuerda. sync() se llama desde las rutas de
 * datos y está limitado a una pasada cada pocos segundos.
 */
import { readdir, readFile, stat } from "node:fs/promises";
import path from "node:path";
import { ROOT } from "@/lib/local-files";
import { AuditTraceSchema, type AuditTrace, type Finding } from "@/lib/schema";
import { ENDPOINTS } from "@/lib/admin-model";
import { db, tx } from "./db";

export const OUT_TRACE = path.join(ROOT, "out", "audit_traces.json");
/** «Datos prueba» (?src=prueba): ejecución ya hecha sobre el corpus oculto (data/corpus_oculto). */
export const PRUEBA_TRACE = path.join(ROOT, "out", "oculto", "audit_traces.json");
export const PRUEBA_SOURCE = "out/oculto/audit_traces.json";
const EVAL_RUNS = path.join(ROOT, "eval", "runs", "out");
const USAGE = path.join(ROOT, "eval", "usage.jsonl");
const SYNC_EVERY_MS = 5000;

/** Clave estable de un hallazgo (igual que lib/review-store.tsx). */
export function findingKey(f: Pick<Finding, "finding_id" | "documento" | "ubicacion" | "tipo" | "clausula">): string {
  return f.finding_id || [f.documento, f.ubicacion, f.tipo, f.clausula].join("|");
}

const rel = (p: string) => path.relative(ROOT, p).split(path.sep).join("/");

async function fingerprint(p: string): Promise<string | null> {
  const st = await stat(p).catch(() => null);
  return st?.isFile() ? `${st.size}:${st.mtimeMs}` : null;
}
const seen = (key: string) => (db().prepare("SELECT value FROM meta WHERE key = ?").get(key) as { value: string } | undefined)?.value;
const remember = (key: string, value: string) => db().prepare("INSERT INTO meta (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value").run(key, value);

/** Guarda (o sustituye) una ejecución completa. Devuelve el run_id. */
export function storeTrace(trace: AuditTrace, csvText: string | null, sourcePath: string): string {
  const count = (s: string) => trace.findings.filter((f) => f.status === s).length;
  tx((d) => {
    d.prepare("DELETE FROM runs WHERE run_id = ?").run(trace.run_id); // documentos y hallazgos caen en cascada
    d.prepare(
      `INSERT INTO runs (run_id, started_at, input_dir, total_seconds, schema_version, corpus_rules, csv_text, source_path, n_docs, n_defecto, n_revisar, n_descartado)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    ).run(
      trace.run_id,
      trace.started_at,
      trace.input_dir,
      trace.total_seconds,
      trace.schema_version,
      JSON.stringify(trace.corpus_rules),
      csvText,
      sourcePath,
      trace.docs.length,
      count("defecto"),
      count("revisar"),
      count("descartado"),
    );
    const doc = d.prepare("INSERT INTO documents (run_id, pos, doc_code, family, seconds, n_defecto, n_revisar, error) VALUES (?, ?, ?, ?, ?, ?, ?, ?)");
    trace.docs.forEach((x, i) => doc.run(trace.run_id, i, x.doc_code, x.family, x.seconds, x.n_defecto, x.n_revisar, x.error));
    const fin = d.prepare(
      `INSERT INTO findings (run_id, pos, finding_key, documento, ubicacion, tipo, clausula, canal, source, status, confidence, verdict, data)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    );
    trace.findings.forEach((f, i) =>
      fin.run(trace.run_id, i, findingKey(f), f.documento, f.ubicacion, f.tipo, f.clausula, f.canal, f.source, f.status, f.confidence, f.verifier_verdict, JSON.stringify(f)),
    );
  });
  return trace.run_id;
}

/** Importa un audit_traces.json (y el respuestas.csv de la misma carpeta) si cambió desde la última vez. */
export async function importTraceFile(file: string, force = false): Promise<string | null> {
  const fp = await fingerprint(file);
  if (!fp) return null;
  const key = `trace:${rel(file)}`;
  if (!force && seen(key) === fp) return null;
  let raw: unknown;
  try {
    raw = JSON.parse(await readFile(file, "utf-8"));
  } catch {
    return null; // se está escribiendo o no es JSON: se reintenta en la próxima pasada
  }
  const parsed = AuditTraceSchema.safeParse(raw);
  if (!parsed.success) {
    remember(key, fp); // contrato roto: no reintentar en bucle
    return null;
  }
  const csv = await readFile(path.join(path.dirname(file), "respuestas.csv"), "utf-8").catch(() => null);
  const runId = storeTrace(parsed.data, csv, rel(file));
  remember(key, fp);
  return runId;
}

type UsageRec = { ts: string; run_id?: string | null; pool: string; model: string; tokens_in: number; tokens_out: number; latency_ms: number; cached: boolean };

/** Recalcula la tabla usage a partir de eval/usage.jsonl si el fichero cambió. */
export async function importUsage(): Promise<void> {
  const fp = await fingerprint(USAGE);
  if (!fp || seen("usage") === fp) return;
  const txt = await readFile(USAGE, "utf-8").catch(() => "");
  const agg = new Map<string, { run_id: string; pool: string; endpoint: string; calls: number; cached: number; tokens_in: number; tokens_out: number; latency_ms: number; first: string; last: string }>();
  for (const line of txt.split("\n")) {
    if (!line.trim()) continue;
    let r: UsageRec;
    try {
      r = JSON.parse(line);
    } catch {
      continue;
    }
    // Sin run_id (tests, pruebas sueltas) o endpoint ajeno a config.yaml: no es una ejecución de la plataforma.
    if (!r.run_id || !ENDPOINTS[r.model]) continue;
    const k = `${r.run_id}|${r.pool}|${r.model}`;
    const a = agg.get(k) ?? { run_id: r.run_id, pool: r.pool, endpoint: r.model, calls: 0, cached: 0, tokens_in: 0, tokens_out: 0, latency_ms: 0, first: r.ts, last: r.ts };
    a.calls += 1;
    a.cached += r.cached ? 1 : 0;
    a.tokens_in += r.tokens_in || 0;
    a.tokens_out += r.tokens_out || 0;
    a.latency_ms += r.latency_ms || 0;
    if (r.ts < a.first) a.first = r.ts;
    if (r.ts > a.last) a.last = r.ts;
    agg.set(k, a);
  }
  tx((d) => {
    d.exec("DELETE FROM usage");
    const ins = d.prepare("INSERT INTO usage (run_id, pool, endpoint, calls, cached, tokens_in, tokens_out, latency_ms, first_ts, last_ts) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)");
    for (const a of agg.values()) ins.run(a.run_id, a.pool, a.endpoint, a.calls, a.cached, a.tokens_in, a.tokens_out, a.latency_ms, a.first, a.last);
  });
  remember("usage", fp);
}

const g = globalThis as unknown as { __nimbusSync?: { at: number; p: Promise<void> | null } };

/** Importa lo nuevo de out/, eval/runs/out/ y eval/usage.jsonl (como mucho una pasada cada 5 s). */
export async function sync(force = false): Promise<void> {
  const s = (g.__nimbusSync ??= { at: 0, p: null });
  if (s.p) return s.p;
  if (!force && Date.now() - s.at < SYNC_EVERY_MS) return;
  s.p = (async () => {
    try {
      await importTraceFile(OUT_TRACE);
      await importTraceFile(PRUEBA_TRACE);
      const dirs = await readdir(EVAL_RUNS).catch(() => [] as string[]);
      for (const dir of dirs) await importTraceFile(path.join(EVAL_RUNS, dir, "audit_traces.json"));
      await importUsage();
    } finally {
      s.at = Date.now();
      s.p = null;
    }
  })();
  return s.p;
}
