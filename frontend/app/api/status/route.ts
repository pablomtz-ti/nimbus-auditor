/** GET /api/status → estado de la última auditoría lanzada. El log y el comando solo para roles técnicos. */
import { runStatus } from "@/lib/server/runner";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function GET() {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  return Response.json(runStatus(auth.can.technical), { headers: { "Cache-Control": "no-store" } });
}
