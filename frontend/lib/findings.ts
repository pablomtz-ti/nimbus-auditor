/**
 * Utilidades de presentación sobre AuditTrace. NO contienen lógica de auditoría:
 * solo agrupan y filtran lo que el backend ya decidió (status, tipo, cláusula…).
 */
import { STATUSES, type AuditTrace, type Finding, type Status } from "./schema";

export type FindingRow = Finding & {
  /** Familia documental, obtenida de trace.docs[].family (Finding no la trae). */
  family: string | null;
  /** Posición en trace.findings: identificador estable dentro de la vista. */
  idx: number;
};

export function enrichFindings(trace: AuditTrace): FindingRow[] {
  const fam = new Map(trace.docs.map((d) => [d.doc_code, d.family]));
  return trace.findings.map((f, idx) => ({ ...f, family: fam.get(f.documento) ?? null, idx }));
}

export type StatusCounts = Record<Status, number> & { total: number };

export function emptyCounts(): StatusCounts {
  return { total: 0, defecto: 0, revisar: 0, descartado: 0 };
}

export function countStatuses(rows: Finding[]): StatusCounts {
  const c = emptyCounts();
  for (const f of rows) {
    c[f.status] += 1;
    c.total += 1;
  }
  return c;
}

export type GroupRow = StatusCounts & { key: string };

/** Agrupa por una dimensión y cuenta por estado. Orden: más defectos, luego más total. */
export function groupBy(rows: Finding[], dim: (f: Finding) => string): GroupRow[] {
  const m = new Map<string, GroupRow>();
  for (const f of rows) {
    const key = dim(f) || "—";
    const g = m.get(key) ?? { key, ...emptyCounts() };
    g[f.status] += 1;
    g.total += 1;
    m.set(key, g);
  }
  return [...m.values()].sort((a, b) => b.defecto - a.defecto || b.total - a.total || a.key.localeCompare(b.key, "es"));
}

/** Primero lo dudoso (posibles falsos positivos): lo que no llegó a defecto y, dentro de cada grupo, lo de menor confianza. */
export const STATUS_ORDER: Record<Status, number> = { revisar: 0, defecto: 1, descartado: 2 };

export function sortFindings<T extends Finding>(rows: T[]): T[] {
  return [...rows].sort(
    (a, b) =>
      STATUS_ORDER[a.status] - STATUS_ORDER[b.status] ||
      a.confidence - b.confidence ||
      a.documento.localeCompare(b.documento, "es"),
  );
}

export function uniqueSorted(xs: (string | null | undefined)[]): string[] {
  return [...new Set(xs.filter((x): x is string => !!x))].sort((a, b) => a.localeCompare(b, "es"));
}

/** Texto en el que busca el filtro libre. */
export function searchableText(f: Finding): string {
  return [
    f.documento,
    f.ubicacion,
    f.tipo,
    f.clausula,
    f.justificacion,
    f.evidence_quote,
    f.source_rule ?? "",
    f.finding_id,
    ...f.norm_refs,
    ...f.related_docs,
    ...f.notes,
    ...f.match_keys,
  ]
    .join(" ")
    .toLowerCase();
}

export { STATUSES };
