/**
 * Espejo en TypeScript de shared/schemas.py (SCHEMA_VERSION 1.0).
 * Solo se validan los campos que consume el frontend; los extra se toleran.
 * El backend es la fuente de verdad: si cambia SCHEMA_VERSION, revisar este fichero.
 */
import { z } from "zod";

export const SUPPORTED_SCHEMA_VERSION = "1.0";

export const CANALES = ["prosa", "tabla", "cruzado", "figura"] as const;
export const TIPOS = [
  "No cumple",
  "Inconsistencia",
  "Cobertura faltante",
  "Trazabilidad incorrecta",
  "No verificable",
] as const;
export const STATUSES = ["defecto", "revisar", "descartado"] as const;
export const VERDICTS = ["confirmado", "refutado", "no_verificado"] as const;
export const SOURCES = ["rule", "llm", "vision"] as const;

const strList = z.array(z.string()).default([]);

export const FindingSchema = z.object({
  documento: z.string(),
  ubicacion: z.string(),
  tipo: z.enum(TIPOS),
  clausula: z.string(),
  justificacion: z.string(),
  finding_id: z.string().default(""),
  canal: z.enum(CANALES),
  source: z.enum(SOURCES),
  source_rule: z.string().nullable().default(null),
  evidence_quote: z.string().default(""),
  evidence_page: z.number().int().nullable().default(null),
  norm_refs: strList,
  related_docs: strList,
  figure_png: z.string().nullable().default(null),
  confidence: z.number().min(0).max(1),
  auditor_model: z.string().nullable().default(null),
  verifier_model: z.string().nullable().default(null),
  verifier_verdict: z.enum(VERDICTS).default("no_verificado"),
  status: z.enum(STATUSES).default("revisar"),
  match_keys: strList,
  notes: strList,
});

export const DocRunSchema = z.object({
  doc_code: z.string(),
  family: z.string(),
  seconds: z.number(),
  n_defecto: z.number().int().default(0),
  n_revisar: z.number().int().default(0),
  error: z.string().nullable().default(null),
});

const StdParamSchema = z.object({
  key: z.string(),
  label: z.string(),
  value: z.number(),
  unit: z.string(),
  direction: z.enum(["max", "min", "eq"]),
  scope: z.string().nullable().default(null),
  source_ref: z.string(),
});

const DocVersionSchema = z.object({
  doc_code: z.string(),
  version: z.string(),
  status: z.string(),
  in_force: z.boolean(),
});

export const CorpusRulesSchema = z.object({
  std_code: z.string().default("STD-SEC-001"),
  std_version: z.string().default(""),
  std_params: z.record(z.string(), StdParamSchema).default({}),
  master_list: z.record(z.string(), DocVersionSchema).default({}),
  warnings: strList,
});

export const AuditTraceSchema = z.object({
  schema_version: z.string().default(SUPPORTED_SCHEMA_VERSION),
  run_id: z.string(),
  started_at: z.string(),
  input_dir: z.string(),
  total_seconds: z.number().default(0),
  corpus_rules: CorpusRulesSchema,
  docs: z.array(DocRunSchema).default([]),
  findings: z.array(FindingSchema).default([]),
});

export type Finding = z.infer<typeof FindingSchema>;
export type DocRun = z.infer<typeof DocRunSchema>;
export type CorpusRules = z.infer<typeof CorpusRulesSchema>;
export type AuditTrace = z.infer<typeof AuditTraceSchema>;
export type Status = (typeof STATUSES)[number];
export type Canal = (typeof CANALES)[number];

export type ParseResult =
  | { ok: true; trace: AuditTrace; warnings: string[] }
  | { ok: false; error: string; notFound?: boolean };

export function parseTrace(raw: unknown): ParseResult {
  const r = AuditTraceSchema.safeParse(raw);
  if (!r.success) {
    const issues = r.error.issues
      .slice(0, 6)
      .map((i) => `• ${i.path.join(".") || "(raíz)"}: ${i.message}`)
      .join("\n");
    return { ok: false, error: `El JSON no cumple el contrato AuditTrace:\n${issues}` };
  }
  const warnings: string[] = [];
  if (r.data.schema_version !== SUPPORTED_SCHEMA_VERSION) {
    warnings.push(
      `schema_version ${r.data.schema_version} distinta de la soportada (${SUPPORTED_SCHEMA_VERSION}); algunos campos pueden no mostrarse.`,
    );
  }
  return { ok: true, trace: r.data, warnings };
}

/** Respuesta de GET /api/status (lib/server/runner.ts) */
export const RunStatusSchema = z.object({
  running: z.boolean(),
  log: z.string().default(""),
  rc: z.number().nullable().default(null),
  started: z.number().nullable().default(null),
  cmd: z.string().default(""),
  elapsed: z.number().nullable().default(null),
});
export type RunStatus = z.infer<typeof RunStatusSchema>;

export const STATUS_LABEL: Record<Status, string> = {
  defecto: "Defecto",
  revisar: "A revisar",
  descartado: "Descartado",
};

export const CANAL_LABEL: Record<Canal, string> = {
  prosa: "Prosa",
  tabla: "Tabla",
  cruzado: "Cruzado",
  figura: "Figura",
};

export const SOURCE_LABEL: Record<(typeof SOURCES)[number], string> = {
  rule: "Regla determinista",
  llm: "Modelo LLM",
  vision: "Modelo de visión",
};

export const VERDICT_LABEL: Record<(typeof VERDICTS)[number], string> = {
  confirmado: "Confirmado",
  refutado: "Refutado",
  no_verificado: "No verificado",
};
