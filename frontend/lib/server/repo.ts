/**
 * Lectura de ejecuciones desde la BBDD, ya FILTRADA por rol (el navegador nunca recibe lo que su rol no puede ver).
 *
 *  Rol con «technical» (técnico, administrador): la traza completa.
 *  Auditor de calidad: solo lo que tiene que dictaminar, sin los detalles internos del motor:
 *    - hallazgos «defecto» y «revisar» (no los «descartado» por el validador);
 *    - sin regla de origen, claves de emparejamiento, notas del validador ni modelos que intervinieron.
 *    Sí conserva lo necesario para decidir: justificación, cita literal, página, norma, documentos relacionados,
 *    figura, canal, confianza y veredicto del verificador.
 */
import type { Permissions } from "@/lib/auth";
import type { AuditTrace, Finding } from "@/lib/schema";
import { db } from "./db";
import { PRUEBA_SOURCE } from "./ingest";

type RunRow = { run_id: string; started_at: string; input_dir: string; total_seconds: number; schema_version: string; corpus_rules: string; csv_text: string | null };

const HIDDEN_FOR_REVIEWERS = ["source_rule", "match_keys", "notes", "auditor_model", "verifier_model"] as const;

/** Ejecución más reciente de «Última ejecución local» (sin la de «Datos prueba», que va aparte con ?src=prueba). */
export function latestRunId(): string | null {
  const r = db().prepare("SELECT run_id FROM runs WHERE source_path IS NOT ? ORDER BY started_at DESC LIMIT 1").get(PRUEBA_SOURCE) as { run_id: string } | undefined;
  return r?.run_id ?? null;
}

/** Ejecución de «Datos prueba» (out/oculto/audit_traces.json), si se ha importado. */
export function pruebaRunId(): string | null {
  const r = db().prepare("SELECT run_id FROM runs WHERE source_path = ? ORDER BY imported_at DESC LIMIT 1").get(PRUEBA_SOURCE) as { run_id: string } | undefined;
  return r?.run_id ?? null;
}

/** Qué ejecución pide la petición: ?run=<id>, ?src=prueba o, por defecto, la última local. */
export function resolveRunId(req: Request): string | null {
  const q = new URL(req.url).searchParams;
  return q.get("run") || (q.get("src") === "prueba" ? pruebaRunId() : latestRunId());
}

function visibleFinding(f: Finding, can: Permissions): Finding {
  if (can.technical) return f;
  const out: Record<string, unknown> = { ...f };
  for (const k of HIDDEN_FOR_REVIEWERS) delete out[k];
  return out as Finding;
}

export function loadTrace(runId: string, can: Permissions): AuditTrace | null {
  const r = db().prepare("SELECT * FROM runs WHERE run_id = ?").get(runId) as RunRow | undefined;
  if (!r) return null;
  const docs = db()
    .prepare("SELECT doc_code, family, seconds, n_defecto, n_revisar, error FROM documents WHERE run_id = ? ORDER BY pos")
    .all(runId) as AuditTrace["docs"];
  const statuses = can.technical ? ["defecto", "revisar", "descartado"] : ["defecto", "revisar"];
  const rows = db()
    .prepare(`SELECT data FROM findings WHERE run_id = ? AND status IN (${statuses.map(() => "?").join(",")}) ORDER BY pos`)
    .all(runId, ...statuses) as { data: string }[];
  return {
    schema_version: r.schema_version,
    run_id: r.run_id,
    started_at: r.started_at,
    input_dir: r.input_dir,
    total_seconds: r.total_seconds,
    corpus_rules: JSON.parse(r.corpus_rules),
    docs,
    findings: rows.map((x) => visibleFinding(JSON.parse(x.data), can)),
  };
}

export function loadCsv(runId: string): string | null {
  const r = db().prepare("SELECT csv_text FROM runs WHERE run_id = ?").get(runId) as { csv_text: string | null } | undefined;
  return r?.csv_text ?? null;
}

export type RunSummary = {
  run_id: string;
  started_at: string;
  input_dir: string;
  total_seconds: number;
  n_docs: number;
  n_defecto: number;
  n_revisar: number;
  n_descartado: number;
  n_reviews: number;
  launched_by: string | null;
};

/** Historial de ejecuciones auditadas (más recientes primero). */
export function listRuns(limit = 50): RunSummary[] {
  return db()
    .prepare(
      `SELECT r.run_id, r.started_at, r.input_dir, r.total_seconds, r.n_docs, r.n_defecto, r.n_revisar, r.n_descartado,
              (SELECT COUNT(*) FROM reviews v WHERE v.run_id = r.run_id) AS n_reviews,
              (SELECT u.username FROM jobs j JOIN users u ON u.id = j.user_id WHERE j.run_id = r.run_id ORDER BY j.id DESC LIMIT 1) AS launched_by
         FROM runs r ORDER BY r.started_at DESC LIMIT ?`,
    )
    .all(limit) as RunSummary[];
}

export function runExists(runId: string): boolean {
  return !!db().prepare("SELECT 1 FROM runs WHERE run_id = ?").get(runId);
}
