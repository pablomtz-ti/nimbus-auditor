/**
 * GET /local/admin/history → historial para el administrador general:
 *  - jobs: auditorías lanzadas desde la web (quién, opciones, estado, duración, run_id) con su coste estimado;
 *  - runs: ejecuciones auditadas en la BBDD (también las importadas de out/ y eval/runs/out/);
 *  - by_user: coste y ejecuciones por usuario que las lanzó;
 *  - log: últimas acciones registradas (inicios de sesión, altas, dictámenes, tarifas…).
 * Coste = tokens × tarifa de la BBDD (o por defecto); las llamadas servidas desde la caché local no se facturan.
 */
import { db } from "@/lib/server/db";
import { sync } from "@/lib/server/ingest";
import { currentPrices } from "@/lib/server/prices";
import { listRuns } from "@/lib/server/repo";
import { listJobs } from "@/lib/server/runner";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

/** Coste (USD) y llamadas por run_id. */
function costByRun(): Map<string, { usd: number; calls: number; unpriced: number; tokens_in: number; tokens_out: number }> {
  const p = currentPrices();
  const m = new Map<string, { usd: number; calls: number; unpriced: number; tokens_in: number; tokens_out: number }>();
  const rows = db().prepare("SELECT run_id, endpoint, calls, cached, tokens_in, tokens_out FROM usage").all() as { run_id: string; endpoint: string; calls: number; cached: number; tokens_in: number; tokens_out: number }[];
  for (const r of rows) {
    const c = m.get(r.run_id) ?? { usd: 0, calls: 0, unpriced: 0, tokens_in: 0, tokens_out: 0 };
    const billed = r.calls ? (r.calls - r.cached) / r.calls : 0;
    const price = p[r.endpoint];
    if (price) c.usd += ((r.tokens_in * price.input + r.tokens_out * price.output) / 1e6) * billed;
    else c.unpriced += r.calls - r.cached;
    c.calls += r.calls;
    c.tokens_in += r.tokens_in;
    c.tokens_out += r.tokens_out;
    m.set(r.run_id, c);
  }
  return m;
}

export async function GET() {
  const auth = await requireUser("manage");
  if ("error" in auth) return auth.error;
  await sync();
  const cost = costByRun();
  const jobs = listJobs(100).map((j) => ({ ...j, options: JSON.parse(j.options), cost: j.run_id ? (cost.get(j.run_id) ?? null) : null }));
  const runs = listRuns(100).map((r) => ({ ...r, cost: cost.get(r.run_id) ?? null }));
  const users = new Map<string, { user: string; jobs: number; ok: number; usd: number; seconds: number }>();
  for (const j of jobs) {
    const k = j.user ?? "(desconocido)";
    const u = users.get(k) ?? { user: k, jobs: 0, ok: 0, usd: 0, seconds: 0 };
    u.jobs += 1;
    u.ok += j.state === "ok" ? 1 : 0;
    u.usd += j.cost?.usd ?? 0;
    u.seconds += j.seconds ?? 0;
    users.set(k, u);
  }
  const log = db()
    .prepare("SELECT a.at, u.username AS user, a.action, a.detail FROM audit_log a LEFT JOIN users u ON u.id = a.user_id ORDER BY a.id DESC LIMIT 100")
    .all() as { at: string; user: string | null; action: string; detail: string | null }[];
  return Response.json(
    { jobs, runs, by_user: [...users.values()], log: log.map((l) => ({ ...l, detail: l.detail ? JSON.parse(l.detail) : null })) },
    { headers: { "Cache-Control": "no-store" } },
  );
}
