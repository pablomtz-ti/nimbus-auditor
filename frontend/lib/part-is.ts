"use client";

/**
 * Texto de Part-IS generado por el backend (rag/easa_xml_parser.py → data/easa_clauses.json),
 * copiado a /reference/ por scripts/sync-reference.mjs. Solo lectura: no se usa para decidir nada.
 */
import { useEffect, useState } from "react";
import { z } from "zod";

const NormClauseSchema = z.object({
  clause_id: z.string(),
  point_id: z.string(),
  rule_type: z.enum(["IR", "AMC", "GM"]),
  title: z.string().default(""),
  text: z.string(),
  parent_id: z.string().nullable().optional(),
});
export type NormClause = z.infer<typeof NormClauseSchema>;

export type ClauseGroup = {
  clause_id: string;
  /** Texto del reglamento (IR) para ese punto. */
  ir: NormClause | null;
  /** Material de guía asociado (AMC / GM). */
  guidance: NormClause[];
};

export type PartIs = { status: "loading" } | { status: "missing"; reason: string } | { status: "ok"; byClause: Map<string, ClauseGroup>; total: number };

let cache: Promise<PartIs> | null = null;
let resolved: PartIs | null = null; // ya cargado: las páginas nuevas arrancan con el dato, sin parpadeo

/** Precarga (se llama al abrir la app). */
export function preloadPartIs() {
  cache ??= load().then((s) => (resolved = s));
  return cache;
}

async function load(): Promise<PartIs> {
  let r: Response;
  try {
    r = await fetch("/reference/easa_clauses.json", { cache: "no-store" });
  } catch {
    return { status: "missing", reason: "No se pudo leer /reference/easa_clauses.json." };
  }
  if (!r.ok) return { status: "missing", reason: "Falta la copia de data/easa_clauses.json (ejecuta npm run sync:reference)." };
  const parsed = z.array(NormClauseSchema).safeParse(await r.json().catch(() => null));
  if (!parsed.success) return { status: "missing", reason: "data/easa_clauses.json no tiene el formato NormClause esperado." };
  const byClause = new Map<string, ClauseGroup>();
  for (const c of parsed.data) {
    const g = byClause.get(c.clause_id) ?? { clause_id: c.clause_id, ir: null, guidance: [] };
    if (c.rule_type === "IR" && c.point_id === c.clause_id) g.ir = c;
    else g.guidance.push(c);
    byClause.set(c.clause_id, g);
  }
  return { status: "ok", byClause, total: parsed.data.length };
}

export function usePartIs(): PartIs {
  const [state, setState] = useState<PartIs>(resolved ?? { status: "loading" });
  useEffect(() => {
    let alive = true;
    void preloadPartIs().then((s) => alive && setState(s));
    return () => {
      alive = false;
    };
  }, []);
  return state;
}
