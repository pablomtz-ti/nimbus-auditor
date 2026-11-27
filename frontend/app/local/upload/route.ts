/**
 * Subida de documentación para auditar (solo el administrador general; proxy.ts lo exige y aquí se vuelve a comprobar).
 * Se sube una CARPETA (con sus subcarpetas), no PDF sueltos: data/subidas/<fecha-hora>-<carpeta>/<subcarpetas>/<pdf>.
 * Esa carpeta es la entrada que admite POST /api/run (la extracción recorre subcarpetas: rglob("*.pdf")).
 *
 *  - POST (multipart): «files» (los PDF) + «paths» (ruta relativa de cada uno, en el mismo orden, p. ej.
 *    «corpus/03_procedimientos/Doc_020.pdf»). Todas deben colgar de la misma carpeta raíz.
 *    El proxy de Next solo guarda los primeros MB del cuerpo, así que el navegador sube la carpeta en TANDAS: la primera
 *    sin «dir» crea la carga y devuelve su «dir»; las siguientes envían ese «dir» para añadir a la misma carga.
 *  - GET: cargas anteriores (carpeta, nº de PDF, fecha).
 * Solo PDF reales (cabecera %PDF), cada segmento de la ruta saneado (sin «..», ni rutas absolutas), máx. 8 niveles,
 * 50 MB por archivo, 1000 archivos y 2 GB por carga. Nunca se sobrescribe un archivo.
 */
import { existsSync } from "node:fs";
import { mkdir, readdir, stat, writeFile } from "node:fs/promises";
import path from "node:path";
import { ROOT } from "@/lib/local-files";
import { logAction } from "@/lib/server/db";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

const BASE = path.join(ROOT, "data", "subidas");
const REL = "data/subidas";
const MAX_BYTES = 50 * 1024 * 1024;
const MAX_FILES_PER_UPLOAD = 1000;
const MAX_TOTAL_BYTES = 2 * 1024 * 1024 * 1024;
const MAX_DEPTH = 8;
const DIR_NAME = /^\d{8}-\d{6}-[A-Za-z0-9][A-Za-z0-9._-]{0,89}$/;

const bad = (error: string, status = 400, extra: Record<string, unknown> = {}) => Response.json({ error, ...extra }, { status });

/** «Informe final (v2)» → «Informe_final_v2»; sin separadores, «..» ni caracteres raros. */
function safeSegment(name: string): string {
  const s = name
    .normalize("NFKD")
    .replace(/[̀-ͯ]/g, "")
    .replace(/[^A-Za-z0-9._-]+/g, "_")
    .replace(/\.{2,}/g, "_")
    .replace(/^[._-]+|[._-]+$/g, "")
    .slice(0, 80);
  return s || "carpeta";
}
const safeFile = (name: string) => `${safeSegment(name.replace(/\.pdf$/i, "")).slice(0, 120)}.pdf`;

/** Ruta relativa del navegador → [raíz, ...subcarpetas, archivo] saneados; null si es un PDF suelto o no es válida. */
function splitPath(rel: string): { root: string; sub: string[]; file: string } | null {
  const parts = rel.replace(/\\/g, "/").split("/").filter((p) => p && p !== ".");
  if (parts.length < 2 || parts.length > MAX_DEPTH + 1 || parts.some((p) => p === "..")) return null;
  const file = parts.pop()!;
  if (!/\.pdf$/i.test(file)) return null;
  const [root, ...sub] = parts;
  return { root: safeSegment(root), sub: sub.map(safeSegment), file: safeFile(file) };
}

function stamp(d = new Date()): string {
  const p = (n: number) => String(n).padStart(2, "0");
  return `${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}-${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}`;
}

/** PDF (recursivo) y bytes de una carga. */
async function scan(dir: string): Promise<{ files: number; bytes: number }> {
  let files = 0;
  let bytes = 0;
  for (const e of await readdir(dir, { withFileTypes: true }).catch(() => [])) {
    const full = path.join(dir, e.name);
    if (e.isDirectory()) {
      const s = await scan(full);
      files += s.files;
      bytes += s.bytes;
    } else if (/\.pdf$/i.test(e.name)) {
      files += 1;
      bytes += (await stat(full).catch(() => null))?.size ?? 0;
    }
  }
  return { files, bytes };
}

const inside = (dir: string, p: string) => p.startsWith(dir + path.sep);

export async function POST(req: Request) {
  const auth = await requireUser("manage");
  if ("error" in auth) return auth.error;
  let form: FormData;
  try {
    form = await req.formData();
  } catch {
    return bad("Petición no válida: se esperaba multipart/form-data (¿la tanda supera el límite del servidor?)");
  }
  const files = form.getAll("files");
  const paths = form.getAll("paths");
  if (!files.length) return bad("No se ha recibido ningún archivo");
  if (files.length !== paths.length || files.some((f) => !(f instanceof File)) || paths.some((p) => typeof p !== "string")) {
    return bad("Sube una carpeta: cada archivo debe llegar con su ruta dentro de la carpeta");
  }

  // Todas las rutas, válidas y bajo la MISMA carpeta raíz.
  const items = (files as File[]).map((f, i) => ({ f, rel: paths[i] as string, p: splitPath(paths[i] as string) }));
  const loose = items.filter((x) => !x.p);
  if (loose.length) return bad("Solo se admiten carpetas, no PDF sueltos (o la ruta no es válida)", 400, { rejected: loose.map((x) => ({ name: x.rel.slice(0, 200), reason: "no está dentro de una carpeta" })) });
  const roots = new Set(items.map((x) => x.p!.root));
  if (roots.size !== 1) return bad("Sube una sola carpeta cada vez");
  const root = [...roots][0];

  // Carga nueva o tanda siguiente de una existente.
  const given = form.get("dir");
  let folder: string;
  if (typeof given === "string" && given) {
    folder = given.replace(`${REL}/`, "");
    // «<fecha-hora>-<raíz>» o «<fecha-hora>-<raíz>_<n>»: la tanda debe ser de la misma carpeta.
    const suffix = folder.slice("YYYYMMDD-HHMMSS-".length);
    const sameRoot = suffix === root || (suffix.startsWith(`${root}_`) && /^\d+$/.test(suffix.slice(root.length + 1)));
    if (!DIR_NAME.test(folder) || !sameRoot || !existsSync(path.join(BASE, folder))) return bad("Carga no válida", 404);
  } else {
    folder = `${stamp()}-${root}`;
    const base = folder;
    for (let i = 2; existsSync(path.join(BASE, folder)); i++) folder = `${base}_${i}`;
  }
  const dir = path.join(BASE, folder);
  const before = await scan(dir);

  const accepted: { name: string; bytes: number }[] = [];
  const rejected: { name: string; reason: string }[] = [];
  const writes: { target: string; data: Buffer; name: string }[] = [];
  let files_n = before.files;
  let bytes_n = before.bytes;
  const used = new Set<string>();
  for (const { f, rel, p } of items) {
    const name = rel.slice(0, 200);
    if (f.size > MAX_BYTES) {
      rejected.push({ name, reason: "supera 50 MB" });
      continue;
    }
    if (files_n + 1 > MAX_FILES_PER_UPLOAD || bytes_n + f.size > MAX_TOTAL_BYTES) {
      rejected.push({ name, reason: "la carga supera el máximo (1000 PDF / 2 GB)" });
      continue;
    }
    const data = Buffer.from(await f.arrayBuffer());
    if (data.subarray(0, 5).toString("latin1") !== "%PDF-") {
      rejected.push({ name, reason: "no es un PDF" });
      continue;
    }
    const subdir = path.join(dir, ...p!.sub);
    let target = path.join(subdir, p!.file);
    for (let i = 2; used.has(target.toLowerCase()) || existsSync(target); i++) target = path.join(subdir, p!.file.replace(/\.pdf$/, `_${i}.pdf`));
    if (!inside(BASE, target)) {
      rejected.push({ name, reason: "ruta no válida" });
      continue;
    }
    used.add(target.toLowerCase());
    writes.push({ target, data, name: path.relative(dir, target).split(path.sep).join("/") });
    files_n += 1;
    bytes_n += f.size;
  }
  if (!writes.length && !before.files) return bad("Ningún PDF válido en la carpeta", 400, { rejected });

  for (const w of writes) {
    await mkdir(path.dirname(w.target), { recursive: true });
    await writeFile(w.target, w.data, { flag: "wx" });
    accepted.push({ name: w.name, bytes: w.data.length });
  }
  logAction(auth.user.id, "documentacion_subida", { dir: `${REL}/${folder}`, files: accepted.length, rejected: rejected.length, tanda: !!given });
  return Response.json({ dir: `${REL}/${folder}`, accepted, rejected });
}

export async function GET() {
  const auth = await requireUser("manage");
  if ("error" in auth) return auth.error;
  let names: string[] = [];
  try {
    names = await readdir(BASE);
  } catch {
    return Response.json({ uploads: [] }, { headers: { "Cache-Control": "no-store" } });
  }
  const uploads = [];
  for (const n of names) {
    const full = path.join(BASE, n);
    const st = await stat(full).catch(() => null);
    if (!st?.isDirectory()) continue;
    uploads.push({ dir: `${REL}/${n}`, files: (await scan(full)).files, at: st.mtime.toISOString() });
  }
  uploads.sort((a, b) => b.at.localeCompare(a.at));
  return Response.json({ uploads: uploads.slice(0, 20) }, { headers: { "Cache-Control": "no-store" } });
}
