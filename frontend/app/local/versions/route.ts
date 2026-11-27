import { requireUser } from "@/lib/server/users";
import { readVersions } from "@/lib/doc-versions";
import { srcOf } from "@/lib/local-files";

/** GET /local/versions → versión, historial, aprobaciones y vigencia de cada documento extraído (solo lectura). */
export async function GET(req: Request) {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  try {
    return Response.json(await readVersions(srcOf(req)), { headers: { "Cache-Control": "no-store" } });
  } catch {
    return Response.json({ error: "No se pudo leer out/extraction/docs/." }, { status: 404 });
  }
}
