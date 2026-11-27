/** GET /api/csv[?run=<run_id> | ?src=prueba] → respuestas.csv original de la ejecución (salida oficial: solo defectos). Cuerpo vacío si no hay. */
import { sync } from "@/lib/server/ingest";
import { loadCsv, resolveRunId } from "@/lib/server/repo";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function GET(req: Request) {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  await sync();
  const runId = resolveRunId(req);
  const text = (runId && loadCsv(runId)) || "";
  return new Response(text, { headers: { "Content-Type": "text/csv; charset=utf-8", "Cache-Control": "no-store" } });
}
