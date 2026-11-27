/**
 * POST /api/informe-correcciones {doc?, finding_id?, reviews?} → PDF con las correcciones aceptadas (o una propuesta).
 * Cualquier sesión. Lo genera agents/informe_correcciones.py a través de tools/web_bridge.py.
 */
import { FID, informePdf } from "@/lib/server/propuestas";
import { logAction } from "@/lib/server/db";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function POST(req: Request) {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  let b: { doc?: unknown; finding_id?: unknown; reviews?: unknown };
  try {
    b = await req.json();
  } catch {
    return Response.json({ error: "Petición no válida" }, { status: 400 });
  }
  const doc = typeof b.doc === "string" && /^[A-Za-z0-9._-]{1,80}$/.test(b.doc) ? b.doc : undefined;
  const finding = typeof b.finding_id === "string" && b.finding_id ? b.finding_id : undefined;
  if (finding && !FID.test(finding)) return Response.json({ error: "finding_id no válido" }, { status: 400 });
  const reviews = b.reviews && typeof b.reviews === "object" && !Array.isArray(b.reviews) ? b.reviews : {};
  const r = await informePdf({ doc, finding, reviews, who: auth.user.user });
  if (!r.pdf) return Response.json({ error: r.error }, { status: r.status });
  logAction(auth.user.id, "informe_correcciones", { doc: doc ?? null, finding: finding ?? null });
  return new Response(new Uint8Array(r.pdf), {
    headers: {
      "Content-Type": "application/pdf",
      "Content-Disposition": `attachment; filename="${(r.filename ?? "informe.pdf").replace(/[^A-Za-z0-9._-]/g, "_")}"`,
      "Cache-Control": "no-store",
    },
  });
}
