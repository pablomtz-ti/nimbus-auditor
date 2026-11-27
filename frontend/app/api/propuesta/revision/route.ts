/** POST /api/propuesta/revision {finding_id, estado: aceptada | descartada | pendiente, texto?, donde?} (permiso review). */
import { FID, propRevise } from "@/lib/server/propuestas";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function POST(req: Request) {
  const auth = await requireUser("review");
  if ("error" in auth) return auth.error;
  let b: { finding_id?: unknown; estado?: unknown; texto?: unknown; donde?: unknown };
  try {
    b = await req.json();
  } catch {
    return Response.json({ error: "Petición no válida" }, { status: 400 });
  }
  const fid = String(b?.finding_id ?? "");
  if (!FID.test(fid)) return Response.json({ error: "Petición no válida" }, { status: 400 });
  const r = await propRevise(fid, b, auth.user);
  return Response.json(r.body, { status: r.status });
}
