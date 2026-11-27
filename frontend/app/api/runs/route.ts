/** GET /api/runs → historial de ejecuciones auditadas (resumen; sin hallazgos). Cualquier sesión. */
import { sync } from "@/lib/server/ingest";
import { listRuns } from "@/lib/server/repo";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function GET() {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  await sync();
  const runs = listRuns().map((r) => (auth.can.technical ? r : { ...r, n_descartado: 0 }));
  return Response.json({ runs }, { headers: { "Cache-Control": "no-store" } });
}
