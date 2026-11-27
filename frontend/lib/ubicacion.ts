/**
 * Descompone la columna «ubicacion» de respuestas.csv (formato de la guía del reto) en partes legibles:
 *   «Tabla 3 (§4), H-01-14»      → elemento H-01-14 · Tabla 3 · Apartado 4
 *   «IAM-SEC-059 (§6.11)»        → elemento IAM-SEC-059 · Apartado 6.11
 *   «Tabla 1 (falta E-1033)»     → elemento «falta E-1033» · Tabla 1
 *   «Tabla 1, C2L (2026-05-11)»  → elemento C2L (2026-05-11) · Tabla 1
 * Solo es presentación: el texto original se conserva tal cual en respuestas.csv y en el detalle.
 */
export type Ubicacion = { item: string; table: string | null; sections: string[] };

export function parseUbicacion(u: string): Ubicacion {
  let rest = u;
  const table = /\b(Tabla|Figura|Anexo)\s+[\w./-]+/i.exec(rest)?.[0] ?? null;
  if (table) rest = rest.replace(table, " ");
  const sections = [...rest.matchAll(/§\s?([\d.]+[a-z]?)/gi)].map((m) => m[1].replace(/\.$/, ""));
  rest = rest
    .replace(/§\s?[\d.]+[a-z]?/gi, " ")
    .replace(/\(\s*(y\s*)?\)/g, " ")
    .replace(/\(\s*,?\s*\)/g, " ")
    .replace(/^\s*[,;]\s*|\s*[,;]\s*$/g, "")
    .replace(/\s+/g, " ")
    .trim()
    .replace(/^\((.*)\)$/, "$1")
    .replace(/^[,\s]+|[,\s]+$/g, "");
  return { item: rest || table || u, table: rest ? table : null, sections };
}
