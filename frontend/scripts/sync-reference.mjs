/**
 * Copia datos de referencia VERSIONADOS por el backend a public/reference/ para que el navegador
 * los lea como ficheros estáticos. No es un endpoint ni transforma nada: la fuente de verdad sigue
 * siendo ../data/. Se ejecuta antes de `dev` y `build` (package.json).
 *
 *   data/easa_clauses.json  (rag/easa_xml_parser.py: Part-IS IS.I.OR.200–260, IR/AMC/GM)
 */
import { copyFileSync, existsSync, mkdirSync, statSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const out = join(root, "public", "reference");
mkdirSync(out, { recursive: true });

const files = [{ src: join(root, "..", "data", "easa_clauses.json"), dst: "easa_clauses.json" }];
const manifest = {};
for (const f of files) {
  if (existsSync(f.src)) {
    copyFileSync(f.src, join(out, f.dst));
    manifest[f.dst] = { source: "data/" + f.dst, modified: statSync(f.src).mtime.toISOString() };
    console.log(`[sync-reference] ${f.dst} ← data/${f.dst}`);
  } else {
    manifest[f.dst] = { source: "data/" + f.dst, missing: true };
    console.warn(`[sync-reference] falta data/${f.dst}; la interfaz lo indicará como no disponible`);
  }
}
writeFileSync(join(out, "manifest.json"), JSON.stringify(manifest, null, 2));

// Worker de pdf.js (visor del PDF con el error marcado). Copia local: sin CDN.
const worker = join(root, "node_modules", "pdfjs-dist", "build", "pdf.worker.min.mjs");
if (existsSync(worker)) {
  mkdirSync(join(root, "public", "pdfjs"), { recursive: true });
  copyFileSync(worker, join(root, "public", "pdfjs", "pdf.worker.min.mjs"));
  console.log("[sync-reference] pdfjs/pdf.worker.min.mjs ← node_modules/pdfjs-dist");
}
