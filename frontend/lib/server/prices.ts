/** Tarifas vigentes: las de la BBDD (tabla prices) sobre las de por defecto de lib/admin-model.ts. */
import { DEFAULT_PRICES, type Price } from "@/lib/admin-model";
import { db } from "./db";

export function currentPrices(): Record<string, Price | null> {
  const rows = db().prepare("SELECT endpoint, input, output FROM prices").all() as { endpoint: string; input: number | null; output: number | null }[];
  const out: Record<string, Price | null> = { ...DEFAULT_PRICES };
  for (const r of rows) out[r.endpoint] = r.input === null || r.output === null ? null : { input: r.input, output: r.output };
  return out;
}
