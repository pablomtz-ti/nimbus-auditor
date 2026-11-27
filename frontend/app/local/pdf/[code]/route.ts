import { requireUser } from "@/lib/server/users";
import { readPdf, srcOf } from "@/lib/local-files";

/** GET /local/pdf/<doc>[?src=prueba] → PDF original (file_path del DocumentRecord, bajo data/). Solo lectura. */
export async function GET(req: Request, { params }: { params: Promise<{ code: string }> }) {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  const { code } = await params;
  const pdf = await readPdf(code, srcOf(req));
  if (!pdf) return Response.json({ error: `No se encontró el PDF de ${code}.` }, { status: 404 });
  return new Response(new Uint8Array(pdf.bytes), {
    headers: {
      "Content-Type": "application/pdf",
      // Solo ASCII imprimible en filename (sin comillas, «\» ni saltos de línea) y el nombre real en filename*.
      "Content-Disposition": `inline; filename="${pdf.name.replace(/[^\x20-\x7e]|["\\]/g, "_")}"; filename*=UTF-8''${encodeURIComponent(pdf.name)}`,
      "X-Content-Type-Options": "nosniff",
      "Cache-Control": "no-store",
    },
  });
}
