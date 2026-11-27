/**
 * Lectura LOCAL (solo servidor de Next, solo lectura) de los ficheros que ya genera el backend:
 *   out/extraction/docs/<doc>.json  (DocumentRecord de extraction/writer.py)
 *   el PDF original indicado en su file_path (siempre bajo data/).
 * No ejecuta nada ni modifica ficheros. Raíz del repositorio: NIMBUS_REPO_ROOT o la carpeta padre de frontend/.
 */
import { readFile, stat } from "node:fs/promises";
import path from "node:path";

export const ROOT = path.resolve(process.env.NIMBUS_REPO_ROOT ?? path.join(process.cwd(), ".."));
const DOCS = path.join(ROOT, "out", "extraction", "docs");
/** «Datos prueba» (?src=prueba): extracción del corpus oculto (data/corpus_oculto, carpeta 04 de Databricks). */
const DOCS_PRUEBA = path.join(ROOT, "out", "oculto", "extraction", "docs");

/** Origen de los datos que pide el cliente: «prueba» o, por defecto, la extracción local. */
export type LocalSrc = "local" | "prueba";
export const srcOf = (req: Request): LocalSrc => (new URL(req.url).searchParams.get("src") === "prueba" ? "prueba" : "local");
export const docsDir = (src: LocalSrc = "local") => (src === "prueba" ? DOCS_PRUEBA : DOCS);
const DATA = path.join(ROOT, "data");
const CODE = /^[A-Za-z0-9][A-Za-z0-9._-]{0,80}$/;

const inside = (dir: string, p: string) => p === dir || p.startsWith(dir + path.sep);

export function validCode(code: string): boolean {
  return CODE.test(code) && !code.includes("..");
}

/** JSON del DocumentRecord tal cual, o null si no existe. */
export async function readRecordText(code: string, src: LocalSrc = "local"): Promise<string | null> {
  if (!validCode(code)) return null;
  const dir = docsDir(src);
  const p = path.join(dir, `${code}.json`);
  if (!inside(dir, p)) return null;
  try {
    return await readFile(p, "utf8");
  } catch {
    return null;
  }
}

/** PDF original del documento (ruta tomada del DocumentRecord, restringida a data/). */
export async function readPdf(code: string, src: LocalSrc = "local"): Promise<{ bytes: Buffer; name: string } | null> {
  const txt = await readRecordText(code, src);
  if (!txt) return null;
  let rel: unknown;
  try {
    rel = JSON.parse(txt).file_path;
  } catch {
    return null;
  }
  if (typeof rel !== "string" || !rel.toLowerCase().endsWith(".pdf")) return null;
  const p = path.resolve(ROOT, rel);
  if (!inside(DATA, p)) return null;
  try {
    if (!(await stat(p)).isFile()) return null;
    return { bytes: await readFile(p), name: path.basename(p) };
  } catch {
    return null;
  }
}

