/**
 * Propuesta de corrección de un hallazgo (lib/server/propuestas.ts → agents/propuesta.py).
 *  GET  /api/propuesta?finding_id=<id>          → {estado: ninguna | generando | lista | error, propuesta?, error?}
 *  POST /api/propuesta {finding_id, regenerar?} → la lanza en segundo plano (solo quien dictamina: permiso review)
 */
import { FID, propStart, propState } from "@/lib/server/propuestas";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";
const bad = (error: string) => Response.json({ error }, { status: 400 });

export async function GET(req: Request) {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  const fid = new URL(req.url).searchParams.get("finding_id") ?? "";
  if (!FID.test(fid)) return bad("finding_id no válido");
  return Response.json(await propState(fid), { headers: { "Cache-Control": "no-store" } });
}

export async function POST(req: Request) {
  const auth = await requireUser("review");
  if ("error" in auth) return auth.error;
  let b: { finding_id?: unknown; regenerar?: unknown };
  try {
    b = await req.json();
  } catch {
    return bad("JSON no válido");
  }
  const fid = String(b.finding_id ?? "");
  if (!FID.test(fid)) return bad("finding_id no válido");
  const r = await propStart(fid, !!b.regenerar, auth.user.id);
  return Response.json(r.body, { status: r.status });
}
