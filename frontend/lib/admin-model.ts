/**
 * Modelo del área de administración: endpoints de modelos, tarifas y agentes.
 * Es DOCUMENTACIÓN leída de config.yaml y agents/ (26-nov-2026), no telemetría: actualízalo si cambian los pools.
 * Los datos de uso reales salen de eval/usage.jsonl (GET /local/admin/usage).
 */

export type Endpoint = { id: string; label: string; family: "Anthropic" | "OpenAI"; model: string };

/** endpoints de config.yaml (Microsoft Foundry / Azure OpenAI). */
export const ENDPOINTS: Record<string, Endpoint> = {
  "az-opus": { id: "az-opus", label: "Claude Opus 5.5", family: "Anthropic", model: "claude-opus-5-5" },
  "az-sonnet": { id: "az-sonnet", label: "Claude Sonnet 5.5", family: "Anthropic", model: "claude-sonnet-5-5" },
  "az-haiku": { id: "az-haiku", label: "Claude Haiku 5.5", family: "Anthropic", model: "claude-haiku-5-5" },
  "az-gpt-sol": { id: "az-gpt-sol", label: "GPT-6.1 «sol»", family: "OpenAI", model: "gpt-6.1-sol" },
  "az-gpt-luna": { id: "az-gpt-luna", label: "GPT-6 «luna»", family: "OpenAI", model: "gpt-6-luna" },
  "az-embed": { id: "az-embed", label: "text-embedding-3-large", family: "OpenAI", model: "text-embedding-3-large" },
};

export type Price = { input: number; output: number };

/**
 * Tarifas por defecto en USD por millón de tokens. Claude: tarifa oficial de Anthropic, que es la que aplica también
 * en Microsoft Foundry. GPT y embeddings: sin tarifa conocida → null (el administrador puede introducirla en el panel).
 */
export const DEFAULT_PRICES: Record<string, Price | null> = {
  "az-opus": { input: 4, output: 20 },
  "az-sonnet": { input: 2, output: 10 },
  "az-haiku": { input: 0.1, output: 0.5 },
  "az-gpt-sol": null,
  "az-gpt-luna": null,
  "az-embed": null,
};

/** Pools de config.yaml → agente que los usa. */
export const POOLS: Record<string, { agent: string; stage: string }> = {
  REASONING: { agent: "Auditor de prosa", stage: "Agentes expertos" },
  FAST: { agent: "Comparador del estándar", stage: "Agentes expertos" },
  VISION: { agent: "Auditor de figuras", stage: "Agentes expertos" },
  VERIFY: { agent: "Verificador", stage: "Verificación" },
  VERIFY_VISION: { agent: "Verificador de figuras (con imagen)", stage: "Verificación" },
  SCAN_CLAUDE: { agent: "Lector de escaneados · Claude", stage: "Extracción" },
  SCAN_GPT: { agent: "Lector de escaneados · GPT", stage: "Extracción" },
  COMITE_GPT_SOL: { agent: "Comité · experto GPT «sol»", stage: "Verificación" },
  COMITE_GPT_LUNA: { agent: "Comité · experto GPT «luna»", stage: "Verificación" },
  COMITE_SONNET: { agent: "Comité · experto Sonnet", stage: "Verificación" },
};

export const poolLabel = (p: string) => POOLS[p]?.agent ?? p;

/* ------------------------------------------------------------------ uso y coste */

export type UsageRow = { pool: string; endpoint: string; calls: number; cached: number; tokens_in: number; tokens_out: number; latency_ms: number };
export type RunUsage = { run_id: string; first: string; last: string; rows: UsageRow[] };

/** Coste en USD de una fila. Las llamadas servidas desde la caché local no llegan al proveedor: no se facturan. */
export function rowCost(r: UsageRow, prices: Record<string, Price | null>): number | null {
  const p = prices[r.endpoint];
  if (!p) return null;
  const billed = r.calls ? (r.calls - r.cached) / r.calls : 0;
  return ((r.tokens_in * p.input + r.tokens_out * p.output) / 1e6) * billed;
}

export function runCost(run: RunUsage, prices: Record<string, Price | null>) {
  let usd = 0;
  let unpricedCalls = 0;
  let calls = 0;
  for (const r of run.rows) {
    calls += r.calls;
    const c = rowCost(r, prices);
    if (c === null) unpricedCalls += r.calls - r.cached;
    else usd += c;
  }
  return { usd, unpricedCalls, calls };
}

export const fmtUsd = (n: number) => (n < 0.01 && n > 0 ? "< $0,01" : n.toLocaleString("es-ES", { style: "currency", currency: "USD", maximumFractionDigits: 2 }));
export const fmtTokens = (n: number) => (n >= 1e6 ? `${(n / 1e6).toLocaleString("es-ES", { maximumFractionDigits: 2 })} M` : n >= 1e3 ? `${Math.round(n / 1e3).toLocaleString("es-ES")} k` : String(n));
