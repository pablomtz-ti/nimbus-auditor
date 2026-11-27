/**
 * Tarifas de los modelos (USD por millón de tokens), guardadas en la BBDD (antes: localStorage del administrador).
 *  GET /local/admin/prices                         → { prices: { [endpoint]: {input, output} | null } } (por defecto + BBDD)
 *  PUT /local/admin/prices {endpoint, price|null}  → fija la tarifa (null = sin tarifa)
 *  DELETE /local/admin/prices                      → vuelve a las tarifas por defecto (lib/admin-model.ts)
 */
import { ENDPOINTS } from "@/lib/admin-model";
import { db, logAction } from "@/lib/server/db";
import { currentPrices } from "@/lib/server/prices";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function GET() {
  const auth = await requireUser("manage");
  if ("error" in auth) return auth.error;
  return Response.json({ prices: currentPrices() }, { headers: { "Cache-Control": "no-store" } });
}

export async function PUT(req: Request) {
  const auth = await requireUser("manage");
  if ("error" in auth) return auth.error;
  let b: { endpoint?: unknown; price?: unknown };
  try {
    b = await req.json();
  } catch {
    return Response.json({ error: "Petición no válida" }, { status: 400 });
  }
  if (typeof b.endpoint !== "string" || !ENDPOINTS[b.endpoint]) return Response.json({ error: "Endpoint no válido" }, { status: 400 });
  let input: number | null = null;
  let output: number | null = null;
  if (b.price !== null) {
    const p = b.price as { input?: unknown; output?: unknown };
    input = Number(p?.input);
    output = Number(p?.output);
    if (!Number.isFinite(input) || !Number.isFinite(output) || input < 0 || output < 0 || input > 1e4 || output > 1e4)
      return Response.json({ error: "Tarifa no válida" }, { status: 400 });
  }
  db()
    .prepare(
      `INSERT INTO prices (endpoint, input, output, updated_by, updated_at) VALUES (?, ?, ?, ?, ?)
       ON CONFLICT(endpoint) DO UPDATE SET input = excluded.input, output = excluded.output, updated_by = excluded.updated_by, updated_at = excluded.updated_at`,
    )
    .run(b.endpoint, input, output, auth.user.id, new Date().toISOString());
  logAction(auth.user.id, "tarifa", { endpoint: b.endpoint, input, output });
  return Response.json({ prices: currentPrices() });
}

export async function DELETE() {
  const auth = await requireUser("manage");
  if ("error" in auth) return auth.error;
  db().exec("DELETE FROM prices");
  logAction(auth.user.id, "tarifas_restablecidas");
  return Response.json({ prices: currentPrices() });
}
