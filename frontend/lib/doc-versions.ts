/**
 * Control de versiones de la documentación (solo lectura, servidor): de cada out/extraction/docs/<doc>.json
 * se toman versión, historial de versiones, aprobaciones, fechas, vigencia frente a la lista maestra
 * (calculada por extraction/, no aquí) y documentos referenciados.
 */
import { readFile, readdir, stat } from "node:fs/promises";
import path from "node:path";
import { docsDir, type LocalSrc } from "./local-files";

export type DocVersion = {
  doc_code: string;
  title: string;
  version: string | null;
  family: string | null;
  doc_date: string | null;
  cutoff_date: string | null;
  file_name: string | null;
  vigencia: { en_lista: boolean | null; version_vigente: string | null; estado: string | null; vigente: boolean | null };
  historial: { version: string; fecha: string | null; autor: string | null; cambios: string | null }[];
  aprobaciones: { rol: string; nombre: string | null; fecha: string | null }[];
  docs_referenciados: string[];
};

const cache = new Map<LocalSrc, { key: string; data: DocVersion[] }>();

const str = (v: unknown): string | null => (typeof v === "string" && v.trim() ? v : typeof v === "number" ? String(v) : null);
const arr = (v: unknown): Record<string, unknown>[] => (Array.isArray(v) ? v.filter((x) => x && typeof x === "object") : []);

export async function readVersions(src: LocalSrc = "local"): Promise<DocVersion[]> {
  const DOCS = docsDir(src);
  const names = (await readdir(DOCS)).filter((n) => n.endsWith(".json")).sort();
  const stamps = await Promise.all(names.map(async (n) => (await stat(path.join(DOCS, n))).mtimeMs));
  const key = names.map((n, i) => `${n}:${stamps[i]}`).join("|");
  const hit = cache.get(src);
  if (hit?.key === key) return hit.data;
  const data: DocVersion[] = [];
  for (const n of names) {
    try {
      const d = JSON.parse(await readFile(path.join(DOCS, n), "utf8"));
      const v = (d.vigencia ?? {}) as Record<string, unknown>;
      data.push({
        doc_code: String(d.doc_code ?? n.replace(/\.json$/, "")),
        title: str(d.title) ?? "",
        version: str(d.version),
        family: str(d.family),
        doc_date: str(d.doc_date),
        cutoff_date: str(d.cutoff_date),
        file_name: str(d.file_name),
        vigencia: {
          en_lista: typeof v.en_lista === "boolean" ? v.en_lista : null,
          version_vigente: str(v.version_vigente),
          estado: str(v.estado),
          vigente: typeof v.vigente === "boolean" ? v.vigente : null,
        },
        historial: arr(d.historial).map((h) => ({ version: str(h.version) ?? "—", fecha: str(h.fecha), autor: str(h.autor), cambios: str(h.cambios) })),
        aprobaciones: arr(d.aprobaciones).map((a) => ({ rol: str(a.rol) ?? "—", nombre: str(a.nombre), fecha: str(a.fecha) })),
        docs_referenciados: Array.isArray(d.docs_referenciados) ? d.docs_referenciados.filter((x: unknown) => typeof x === "string") : [],
      });
    } catch {
      /* fichero ilegible: se omite */
    }
  }
  cache.set(src, { key, data });
  return data;
}
