/** GET /api/propuestas → todas las propuestas de la auditoría actual (para exportarlas con la revisión humana). */
import { propAll } from "@/lib/server/propuestas";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function GET() {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  return Response.json(await propAll(), { headers: { "Cache-Control": "no-store" } });
}
