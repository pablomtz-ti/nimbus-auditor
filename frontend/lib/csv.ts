/**
 * Lectura de respuestas.csv (salida oficial) y comprobación de coherencia con audit_traces.json.
 * verify/writers.py escribe en el CSV exactamente Finding.csv_row() de los hallazgos con
 * status = defecto; aquí solo se comprueba que ambos ficheros siguen diciendo lo mismo.
 */
import type { AuditTrace } from "./schema";

/** Columnas oficiales (shared/schemas.py::CSV_COLUMNS). */
export const CSV_COLUMNS = ["documento", "ubicacion", "tipo", "clausula", "justificacion"] as const;
export type CsvRow = Record<(typeof CSV_COLUMNS)[number], string>;

/** Parser RFC 4180 mínimo: comillas, comillas escapadas, saltos de línea dentro de campos, BOM. */
export function parseCsv(text: string): string[][] {
  const src = text.charCodeAt(0) === 0xfeff ? text.slice(1) : text;
  const out: string[][] = [];
  let row: string[] = [];
  let cell = "";
  let quoted = false;
  for (let i = 0; i < src.length; i++) {
    const ch = src[i];
    if (quoted) {
      if (ch === '"') {
        if (src[i + 1] === '"') {
          cell += '"';
          i++;
        } else quoted = false;
      } else cell += ch;
    } else if (ch === '"') quoted = true;
    else if (ch === ",") {
      row.push(cell);
      cell = "";
    } else if (ch === "\n" || ch === "\r") {
      if (ch === "\r" && src[i + 1] === "\n") i++;
      row.push(cell);
      out.push(row);
      row = [];
      cell = "";
    } else cell += ch;
  }
  if (cell !== "" || row.length) {
    row.push(cell);
    out.push(row);
  }
  return out.filter((r) => !(r.length === 1 && r[0] === ""));
}

export type CsvParse =
  | { ok: true; header: string[]; rows: CsvRow[]; headerOk: boolean }
  | { ok: false; error: string };

export function readResponses(text: string): CsvParse {
  const table = parseCsv(text);
  if (!table.length) return { ok: false, error: "respuestas.csv está vacío o no existe todavía." };
  const [header, ...body] = table;
  const headerOk = CSV_COLUMNS.every((c, i) => header[i] === c);
  const rows = body.map((r) => Object.fromEntries(CSV_COLUMNS.map((c, i) => [c, r[i] ?? ""])) as CsvRow);
  return { ok: true, header, rows, headerOk };
}

const keyOf = (r: CsvRow) => CSV_COLUMNS.map((c) => r[c]).join("\u0001");

export type Coherence = {
  csvRows: number;
  traceDefects: number;
  matched: number;
  onlyInCsv: CsvRow[];
  onlyInTrace: CsvRow[];
};

/** Compara multiconjuntos de filas: CSV frente a defectos del trace. */
export function checkCoherence(csv: CsvRow[], trace: AuditTrace): Coherence {
  const defects: CsvRow[] = trace.findings
    .filter((f) => f.status === "defecto")
    .map((f) => ({ documento: f.documento, ubicacion: f.ubicacion, tipo: f.tipo, clausula: f.clausula, justificacion: f.justificacion }));
  const pool = new Map<string, number>();
  for (const d of defects) pool.set(keyOf(d), (pool.get(keyOf(d)) ?? 0) + 1);
  const onlyInCsv: CsvRow[] = [];
  let matched = 0;
  for (const r of csv) {
    const k = keyOf(r);
    const n = pool.get(k) ?? 0;
    if (n > 0) {
      pool.set(k, n - 1);
      matched++;
    } else onlyInCsv.push(r);
  }
  const onlyInTrace = defects.filter((d) => {
    const k = keyOf(d);
    const n = pool.get(k) ?? 0;
    if (n > 0) {
      pool.set(k, n - 1);
      return true;
    }
    return false;
  });
  return { csvRows: csv.length, traceDefects: defects.length, matched, onlyInCsv, onlyInTrace };
}
