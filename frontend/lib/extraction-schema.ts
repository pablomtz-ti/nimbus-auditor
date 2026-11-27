/**
 * Espejo parcial de la salida en disco de `python -m extraction --out <dir>` (extraction/writer.py):
 *   <dir>/index.json          → lista de filas resumen (INDEX_FIELDS de writer.py)
 *   <dir>/docs/<doc>.json     → DocumentRecord (extraction/models.py, EXTRACTION_VERSION 1.1)
 * Solo se validan los campos que se muestran; el resto se tolera. No es contrato congelado:
 * si extraction/models.py cambia, revisar este fichero.
 */
import { z } from "zod";

const str = z.string().nullable().optional();
const strList = z.array(z.string()).default([]);

/** Fila de index.json (write_index). Varios campos son strings unidos por espacios / «; » / « | ». */
export const IndexRowSchema = z.object({
  doc_code: z.string(),
  version: str,
  family: z.string(),
  tipo_documento: z.string().default(""),
  rango_jerarquia: z.number().nullable().optional(),
  es_referencia: z.boolean().default(false),
  vigente: z.boolean().nullable().optional(),
  estado_lista_doc: str,
  subsistema: str,
  clausulas_declaradas: z.string().default(""),
  doc_date: z.string().default(""),
  cutoff_date: z.string().default(""),
  n_pages: z.number().default(0),
  is_scanned: z.boolean().default(false),
  n_secciones: z.number().default(0),
  n_requisitos: z.number().default(0),
  n_tablas: z.number().default(0),
  n_filas: z.number().default(0),
  n_figuras: z.number().default(0),
  row_checks: z.string().default(""),
  warnings: z.string().default(""),
  file_name: z.string().default(""),
});
export const IndexSchema = z.array(IndexRowSchema);
export type IndexRow = z.infer<typeof IndexRowSchema>;

const NumericValueSchema = z.object({ value: z.number(), unit: z.string(), raw: z.string() });

const RequirementSchema = z.object({
  req_id: z.string(),
  ubicacion: z.string().default(""),
  section_ref: str,
  page: z.number().default(0),
  text: z.string().default(""),
  enunciado: z.string().default(""),
  tipo_req: str,
  clausula_declarada: str,
  cited_clauses: strList,
  verificacion: str,
  refs: strList,
  valores_numericos: z.array(NumericValueSchema).default([]),
  lenguaje_vago: strList,
  fuente: z.string().default("prosa"),
  duplicado: z.boolean().default(false),
});

const TableSchema = z.object({
  table_ref: z.string(),
  kind: z.string().default("contenido"),
  section_ref: str,
  caption: z.string().default(""),
  pages: z.array(z.number()).default([]),
  columns: strList,
  rows: z.array(z.record(z.string(), z.string())).default([]),
  row_ids: z.array(z.string().nullable()).default([]),
  id_column: str,
  merged_from: z.number().default(1),
  row_check: str,
});

const GraphSchema = z.object({
  tipo_diagrama: z.string().default(""),
  nodos: z.array(z.object({ id: z.string(), etiqueta: z.string() }).passthrough()).default([]),
  aristas: z
    .array(
      z.object({
        origen: z.string(),
        destino: z.string(),
        etiqueta: z.string().default(""),
        protocolo: str,
        cifrado: str,
      }),
    )
    .default([]),
  descripcion: z.string().default(""),
});

const FigureSchema = z.object({
  figure_ref: z.string(),
  ubicacion: z.string().default(""),
  caption: z.string().default(""),
  page: z.number().default(0),
  png_path: z.string().default(""),
  ocr_labels: strList,
  graph: GraphSchema.nullable().optional(),
});

export const DocumentRecordSchema = z.object({
  doc_code: z.string(),
  doc_code_source: z.string().default(""),
  /** Markdown de Document Intelligence tal cual (páginas separadas por <!-- PageBreak -->). */
  markdown: z.string().default(""),
  title: z.string().default(""),
  subtitle: z.string().default(""),
  version: str,
  tipo_documento: z.string().default(""),
  clasificacion: z.string().default(""),
  marco_normativo: z.string().default(""),
  clausulas_declaradas: strList,
  family: z.string(),
  rango_jerarquia: z.number().default(4),
  es_referencia: z.boolean().default(false),
  subsistema: str,
  doc_date: str,
  cutoff_date: str,
  vigencia: z
    .object({
      en_lista: z.boolean().default(false),
      version_vigente: str,
      estado: str,
      vigente: z.boolean().nullable().optional(),
    })
    .default({ en_lista: false }),
  file_name: z.string().default(""),
  sha256: z.string().default(""),
  n_pages: z.number().default(0),
  is_scanned: z.boolean().default(false),
  scanned_pages: z.array(z.number()).default([]),
  extraction: z
    .object({
      engine: z.string(),
      extraction_version: z.string().default(""),
      extracted_at: z.string().default(""),
      seconds: z.number().default(0),
      ocr_confidence: z.number().nullable().optional(),
      vision_model: str,
    })
    .nullable()
    .optional(),
  sections: z.array(z.object({ ref: z.string(), title: z.string().default("") }).passthrough()).default([]),
  requirements: z.array(RequirementSchema).default([]),
  tables: z.array(TableSchema).default([]),
  figures: z.array(FigureSchema).default([]),
  docs_referenciados: strList,
  warnings: strList,
});
export type DocumentRecord = z.infer<typeof DocumentRecordSchema>;

/** Mismos criterios que extraction/writer.py::write_index, para tratar igual un record sin index.json. */
export function recordToIndexRow(r: DocumentRecord): IndexRow {
  const content = r.tables.filter((t) => t.kind === "contenido");
  return {
    doc_code: r.doc_code,
    version: r.version ?? null,
    family: r.family,
    tipo_documento: r.tipo_documento,
    rango_jerarquia: r.rango_jerarquia,
    es_referencia: r.es_referencia,
    vigente: r.vigencia.vigente ?? null,
    estado_lista_doc: r.vigencia.estado ?? null,
    subsistema: r.subsistema ?? null,
    clausulas_declaradas: r.clausulas_declaradas.join(" "),
    doc_date: r.doc_date ?? "",
    cutoff_date: r.cutoff_date ?? "",
    n_pages: r.n_pages,
    is_scanned: r.is_scanned,
    n_secciones: r.sections.length,
    n_requisitos: r.requirements.length,
    n_tablas: content.length,
    n_filas: content.reduce((s, t) => s + t.rows.length, 0),
    n_figuras: r.figures.length,
    row_checks: content
      .filter((t) => t.row_check)
      .map((t) => `${t.table_ref}: ${t.row_check}`)
      .join("; "),
    warnings: r.warnings.join(" | "),
    file_name: r.file_name,
  };
}

export function splitList(s: string, sep: string): string[] {
  return s
    .split(sep)
    .map((x) => x.trim())
    .filter(Boolean);
}

/** «faltan N» es el único resultado que writer/extract_pdf trata como aviso. */
export function rowCheckProblems(row: IndexRow): string[] {
  return splitList(row.row_checks, ";").filter((c) => !/:\s*ok\b/i.test(c));
}
