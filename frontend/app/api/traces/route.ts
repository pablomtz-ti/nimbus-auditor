/**
 * GET /api/traces[?run=<run_id> | ?src=prueba] → AuditTrace de la BBDD (por defecto, la ejecución más reciente), FILTRADA por rol
 * (lib/server/repo.ts).
 */
import { sync } from "@/lib/server/ingest";
import { loadTrace, resolveRunId } from "@/lib/server/repo";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function GET(req: Request) {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  await sync();
  const runId = resolveRunId(req);
  const trace = runId ? loadTrace(runId, auth.can) : null;
  if (!trace) {
    return Response.json(
      { error: runId ? `No existe la ejecución ${runId}.` : "Todavía no hay ninguna ejecución auditada. Sube documentación o lanza una auditoría." },
      { status: 404 },
    );
  }
  return Response.json(trace, { headers: { "Cache-Control": "no-store" } });
}
