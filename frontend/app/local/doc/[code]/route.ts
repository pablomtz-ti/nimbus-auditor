import { requireUser } from "@/lib/server/users";
import { readRecordText, srcOf } from "@/lib/local-files";

/** GET /local/doc/<doc>[?src=prueba] → out/extraction/docs/<doc>.json (o out/oculto/extraction/docs/). Solo lectura. */
export async function GET(req: Request, { params }: { params: Promise<{ code: string }> }) {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  const { code } = await params;
  const src = srcOf(req);
  const txt = await readRecordText(code, src);
  const dir = src === "prueba" ? "out/oculto/extraction/docs/" : "out/extraction/docs/";
  if (!txt) return Response.json({ error: `No hay extracción de ${code} en ${dir}.` }, { status: 404 });
  return new Response(txt, { headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" } });
}
