/**
 * GET /local/admin/usage → uso real de modelos por ejecución (tabla usage de la BBDD ← eval/usage.jsonl) y la
 * última evaluación (eval/report.json). Solo el administrador general (proxy.ts y aquí). Solo lectura.
 */
import { readFile, stat } from "node:fs/promises";
import path from "node:path";
import { ROOT } from "@/lib/local-files";
import type { RunUsage, UsageRow } from "@/lib/admin-model";
import { db } from "@/lib/server/db";
import { sync } from "@/lib/server/ingest";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";
const MAX_RUNS = 15;

type URow = UsageRow & { run_id: string; first_ts: string; last_ts: string };

/** Uso por ejecución desde la tabla usage (importada de eval/usage.jsonl por lib/server/ingest.ts). */
function readUsage(): RunUsage[] {
  const rows = db().prepare("SELECT run_id, pool, endpoint, calls, cached, tokens_in, tokens_out, latency_ms, first_ts, last_ts FROM usage").all() as URow[];
  const runs = new Map<string, RunUsage>();
  for (const r of rows) {
    const run = runs.get(r.run_id) ?? { run_id: r.run_id, first: r.first_ts, last: r.last_ts, rows: [] };
    if (r.first_ts < run.first) run.first = r.first_ts;
    if (r.last_ts > run.last) run.last = r.last_ts;
    run.rows.push({ pool: r.pool, endpoint: r.endpoint, calls: r.calls, cached: r.cached, tokens_in: r.tokens_in, tokens_out: r.tokens_out, latency_ms: r.latency_ms });
    runs.set(r.run_id, run);
  }
  return [...runs.values()].sort((a, b) => b.first.localeCompare(a.first)).slice(0, MAX_RUNS);
}

type Score = { precision: number; recall: number; f1: number; pct_clausulas: number; presentados: number; aciertos: number; defectos_clave: number; recall_por?: { canal?: Record<string, [number, number]> } };

async function readReport() {
  const file = path.join(ROOT, "eval", "report.json");
  try {
    const [txt, st] = await Promise.all([readFile(file, "utf-8"), stat(file)]);
    const j = JSON.parse(txt) as { completo?: Score; sin_nucleo?: Score };
    const pick = (s?: Score) =>
      s && { precision: s.precision, recall: s.recall, f1: s.f1, pct_clausulas: s.pct_clausulas, presentados: s.presentados, aciertos: s.aciertos, defectos_clave: s.defectos_clave, canal: s.recall_por?.canal ?? {} };
    return { at: st.mtime.toISOString(), completo: pick(j.completo), sin_nucleo: pick(j.sin_nucleo) };
  } catch {
    return null;
  }
}

export async function GET() {
  const auth = await requireUser("manage");
  if ("error" in auth) return auth.error;
  await sync();
  const [runs, report] = [readUsage(), await readReport()];
  return Response.json({ runs, report }, { headers: { "Cache-Control": "no-store" } });
}
