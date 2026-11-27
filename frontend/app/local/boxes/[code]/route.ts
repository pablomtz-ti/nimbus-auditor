import { requireUser } from "@/lib/server/users";
import { locateBoxes } from "@/lib/di-boxes";
import { srcOf, validCode } from "@/lib/local-files";

/**
 * GET /local/boxes/<doc>?page=&keys=a,b&quote=&canal=&ubicacion= → recuadros (pulgadas) de la evidencia sobre el PDF,
 * según los polígonos de Document Intelligence cacheados. Solo lectura.
 */
export async function GET(req: Request, { params }: { params: Promise<{ code: string }> }) {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  const { code } = await params;
  if (!validCode(code)) return Response.json({ error: "Código no válido." }, { status: 400 });
  const u = new URL(req.url).searchParams;
  const page = Number(u.get("page")) || null;
  const keys = (u.get("keys") ?? "").split(",").map((k) => k.trim()).filter(Boolean).slice(0, 12);
  const res = await locateBoxes(code, { keys, quote: (u.get("quote") ?? "").slice(0, 2000), page, canal: u.get("canal") ?? "", ubicacion: (u.get("ubicacion") ?? "").slice(0, 300) }, srcOf(req));
  return Response.json(res, { status: "error" in res ? 404 : 200, headers: { "Cache-Control": "no-store" } });
}
