/**
 * Progreso y actividad REALES derivados únicamente de las líneas que escribe el backend en el log:
 *   run_audit.py   "Fase 1: N documentos extraídos (Xs)"
 *                  "Fase 2: índice RAG de Part-IS {...}"            (solo si se usa el índice)
 *                  "[i/n] DOC · X defectos · Y revisar · Zs · total Ws"
 *                  "Fin: N defectos → ruta (Xs)"
 *   agentes        "doc_auditor DOC: N candidatos → M tras filtros (...)"
 *                  "std_comparator DOC: N requisitos con cifras → M menciones → K defectos (...)"
 *                  "verifier DOC: n/m confirmados" · "verifier DOC: sin respuesta (...)"
 *                  "Regla ID falló en DOC: ..." · "<paso> falló: ..."
 * Si una línea no aparece, no se deduce nada de ella.
 */
import type { RunStatus } from "./schema";
import type { AgentLog } from "./pipeline-model";

export type PhaseState = "pendiente" | "en_curso" | "completada" | "error" | "desconocido";

export type AgentEvent = { agent: AgentLog | "paso"; doc: string | null; text: string; level: "info" | "warning" };

export type RealProgress = {
  phases: [PhaseState, PhaseState, PhaseState, PhaseState];
  extractedDocs: number | null;
  ragIndex: string | null;
  docsDone: number;
  docsTotal: number | null;
  lastDoc: string | null;
  finalDefects: number | null;
  logHasErrors: boolean;
  agents: AgentEvent[];
};

const RE_F1 = /Fase 1: (\d+) documentos extra/;
const RE_F2 = /Fase 2: (índice RAG[^\n]*)/;
const RE_DOC = /\[(\d+)\/(\d+)\] (\S+)/g;
const RE_FIN = /Fin: (\d+) defectos/;
const RE_AGENT = /(INFO|WARNING) (?:[\w.]+ )?(doc_auditor|std_comparator|verifier) (?!falló:)(\S+): ([^\n]+)/g;
const RE_RULE = /WARNING (?:[\w.]+ )?Regla (\S+) falló en (\S+): ([^\n]+)/g;
const RE_STEP = /WARNING (?:[\w.]+ )?(\w+) falló: ([^\n]+)/g;

export function deriveAgents(log: string): AgentEvent[] {
  const out: AgentEvent[] = [];
  for (const m of log.matchAll(RE_AGENT)) {
    out.push({ agent: m[2] as AgentLog, doc: m[3], text: m[4].trim(), level: m[1] === "WARNING" ? "warning" : "info" });
  }
  for (const m of log.matchAll(RE_RULE)) out.push({ agent: "rules", doc: m[2].replace(/:$/, ""), text: `Regla ${m[1]} falló: ${m[3]}`, level: "warning" });
  for (const m of log.matchAll(RE_STEP)) if (m[1] !== "Regla") out.push({ agent: "paso", doc: null, text: `${m[1]} falló: ${m[2]}`, level: "warning" });
  return out;
}

export function deriveProgress(s: RunStatus | null): RealProgress | null {
  if (!s || (!s.running && !s.log && s.rc === null)) return null;
  const log = s.log ?? "";
  const f1 = RE_F1.exec(log);
  const f2 = RE_F2.exec(log);
  const fin = RE_FIN.exec(log);
  let docsDone = 0;
  let docsTotal: number | null = null;
  let lastDoc: string | null = null;
  for (const m of log.matchAll(RE_DOC)) {
    docsDone = Number(m[1]);
    docsTotal = Number(m[2]);
    lastDoc = m[3];
  }
  const failed = !s.running && s.rc !== null && s.rc !== 0;
  const open: PhaseState = s.running ? "en_curso" : failed ? "error" : "desconocido";

  const ph: PhaseState[] = ["pendiente", "pendiente", "pendiente", "pendiente"];
  ph[0] = f1 ? "completada" : open;
  if (f1) ph[1] = docsDone > 0 || fin || docsTotal === 0 ? "completada" : open;
  if (docsDone > 0 || fin) {
    ph[2] = fin || (docsTotal !== null && docsDone >= docsTotal) ? "completada" : open;
  }
  if (fin) ph[3] = "completada";
  else if (ph[2] === "completada") ph[3] = open;

  return {
    phases: ph as RealProgress["phases"],
    extractedDocs: f1 ? Number(f1[1]) : null,
    ragIndex: f2 ? f2[1] : null,
    docsDone,
    docsTotal,
    lastDoc,
    finalDefects: fin ? Number(fin[1]) : null,
    logHasErrors: /\b(ERROR|Traceback)\b/.test(log),
    agents: deriveAgents(log),
  };
}
