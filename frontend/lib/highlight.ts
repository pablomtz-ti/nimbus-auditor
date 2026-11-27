/**
 * Resaltado de lectura en la evidencia: identificadores de la ubicación (match_keys del validador)
 * y cifras con unidad. Solo marca texto; no interpreta ni cambia nada.
 */
import type { Finding } from "./schema";

export type Segment = { text: string; mark: "id" | "valor" | null };

const UNIT_VALUE =
  /\b(?:TLS\s?\d(?:\.\d)?|\d+(?:[.,]\d+)?\s?(?:%|días?|d\b|horas?|h\b|min(?:utos)?\b|segundos?|s\b|semanas?|meses|mes\b|años?|caracteres|bits?))/gi;

const escape = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

export function highlightEvidence(text: string, f: Pick<Finding, "match_keys">): Segment[] {
  if (!text) return [];
  const ids = f.match_keys.filter((k) => /\d/.test(k) && !/^(tabla|figura|§)/i.test(k)).sort((a, b) => b.length - a.length);
  const ranges: { start: number; end: number; mark: "id" | "valor" }[] = [];
  if (ids.length) {
    for (const m of text.matchAll(new RegExp(ids.map(escape).join("|"), "g"))) ranges.push({ start: m.index!, end: m.index! + m[0].length, mark: "id" });
  }
  for (const m of text.matchAll(UNIT_VALUE)) {
    const start = m.index!;
    const end = start + m[0].length;
    if (!ranges.some((r) => start < r.end && end > r.start)) ranges.push({ start, end, mark: "valor" });
  }
  ranges.sort((a, b) => a.start - b.start);
  const out: Segment[] = [];
  let pos = 0;
  for (const r of ranges) {
    if (r.start < pos) continue;
    if (r.start > pos) out.push({ text: text.slice(pos, r.start), mark: null });
    out.push({ text: text.slice(r.start, r.end), mark: r.mark });
    pos = r.end;
  }
  if (pos < text.length) out.push({ text: text.slice(pos), mark: null });
  return out;
}
