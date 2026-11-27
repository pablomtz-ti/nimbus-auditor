/**
 * Localiza la evidencia de un hallazgo en el TEXTO EXTRAÍDO del documento (DocumentRecord del
 * extractor, cargado por el usuario). Es una ayuda de lectura para el auditor: no cambia el
 * estado del hallazgo ni lo que hay en respuestas.csv.
 */
import type { Finding } from "./schema";
import type { DocumentRecord } from "./extraction-schema";

/** extraction/writer.py usa este marcador de Document Intelligence entre páginas. */
const PAGEBREAK = "<!-- PageBreak -->";
const DI_COMMENT = /<!--\s*Page(?:Header|Footer|Number)=.*?-->/g;

const norm = (s: string) =>
  s
    .replace(/<[^>]+>/g, " ")
    .replace(/\s+/g, " ")
    .trim()
    .toLowerCase();

export type TextContext = {
  page: number | null;
  /** Fragmento alrededor de la coincidencia, sin HTML. */
  before: string;
  match: string;
  after: string;
  method: "cita literal" | "identificador";
  key?: string;
};

export type RowContext = { tableRef: string; sectionRef: string | null; pages: number[]; columns: string[]; row: Record<string, string>; rowId: string };

export function pagesOf(rec: DocumentRecord): string[] {
  if (!rec.markdown) return [];
  return rec.markdown.replace(DI_COMMENT, "").split(PAGEBREAK);
}

function plain(s: string) {
  return s
    .replace(/<\/(td|th)>/gi, " | ")
    .replace(/<\/tr>/gi, "\n")
    .replace(/<[^>]+>/g, " ")
    .replace(/[ \t]+/g, " ")
    .replace(/\n\s*\n+/g, "\n")
    .trim();
}

function around(text: string, start: number, len: number, radius = 260): Omit<TextContext, "page" | "method" | "key"> {
  const a = Math.max(0, start - radius);
  const b = Math.min(text.length, start + len + radius);
  return {
    before: (a > 0 ? "… " : "") + text.slice(a, start),
    match: text.slice(start, start + len),
    after: text.slice(start + len, b) + (b < text.length ? " …" : ""),
  };
}

/** 1.º la cita literal (preferentemente en la página indicada); 2.º un identificador específico de match_keys. */
export function locateEvidence(rec: DocumentRecord, f: Finding): TextContext | null {
  const pages = pagesOf(rec).map(plain);
  if (!pages.length) return null;
  const order = f.evidence_page && f.evidence_page <= pages.length ? [f.evidence_page - 1, ...pages.keys()] : [...pages.keys()];
  const seen = new Set<number>();
  const quote = norm(f.evidence_quote);

  if (quote.length >= 8) {
    for (const i of order) {
      if (seen.has(i)) continue;
      seen.add(i);
      const p = pages[i];
      const lower = p.toLowerCase().replace(/\s+/g, " ");
      const flat = p.replace(/\s+/g, " ");
      const at = lower.indexOf(quote);
      if (at >= 0) return { page: i + 1, method: "cita literal", ...around(flat, at, quote.length) };
    }
  }
  // Identificadores específicos (VUL-2026-071, C2L-SEC-025…) que el validador extrajo de la ubicación.
  const keys = f.match_keys.filter((k) => /\d/.test(k) && !/^(tabla|figura|§)/i.test(k));
  for (const key of keys) {
    seen.clear();
    for (const i of order) {
      if (seen.has(i)) continue;
      seen.add(i);
      const flat = pages[i].replace(/\s+/g, " ");
      const at = flat.indexOf(key);
      if (at >= 0) return { page: i + 1, method: "identificador", key, ...around(flat, at, key.length) };
    }
  }
  return null;
}

/** Fila de tabla cuyo ID coincide con una clave del hallazgo (TableRecord.row_ids del extractor). */
export function locateRow(rec: DocumentRecord, f: Finding): RowContext | null {
  const keys = new Set(f.match_keys);
  for (const t of rec.tables) {
    if (t.kind !== "contenido") continue;
    const refInUbic = f.ubicacion.includes(t.table_ref);
    for (let i = 0; i < t.rows.length; i++) {
      const id = t.row_ids[i];
      if (id && keys.has(id) && (refInUbic || !/Tabla/.test(f.ubicacion))) {
        return { tableRef: t.table_ref, sectionRef: t.section_ref ?? null, pages: t.pages, columns: t.columns, row: t.rows[i], rowId: id };
      }
    }
  }
  return null;
}
