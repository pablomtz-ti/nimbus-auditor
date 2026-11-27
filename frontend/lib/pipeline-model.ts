/**
 * Modelo del proceso de auditoría, leído del CÓDIGO de la rama testing tras integrar origin/main (dc40d5d).
 * No es telemetría. ÚNICO sitio que hay que tocar cuando el backend complete o cambie una pieza.
 *
 * - `level`: estado de IMPLEMENTACIÓN en el código.
 * - `needs`: qué hace falta para que se EJECUTE (modelo LLM / embeddings). Con --mock o --no-llm no se ejecuta.
 * - `agent`: nombre con el que el componente escribe en el log (lib/log-progress.ts lo usa para la actividad real).
 * - `phase`: fase de run_audit.py en la que corre (su avance sí se ve en el log).
 */
export type Level = "implementado" | "parcial" | "no_conectado" | "pendiente";
export type AgentLog = "rules" | "std_comparator" | "doc_auditor" | "verifier";

export type Component = {
  name: string;
  where: string;
  level: Level;
  note: string;
  needs?: "llm" | "embeddings";
  agent?: AgentLog;
};

export type Stage = {
  n: number;
  title: string;
  summary: string;
  phase: 1 | 2 | 3 | 4;
  components: Component[];
};

export const LEVEL_LABEL: Record<Level, string> = {
  implementado: "Implementado",
  parcial: "Parcial",
  no_conectado: "Disponible fuera del pipeline",
  pendiente: "Pendiente",
};

export const RUN_PHASE_LABEL: Record<1 | 2 | 3 | 4, string> = {
  1: "Fase 1 · extracción",
  2: "Fase 2 · contexto del corpus",
  3: "Fase 3 · auditoría por documento",
  4: "Fase 4 · salida",
};

export const NEEDS_LABEL: Record<NonNullable<Component["needs"]>, string> = {
  llm: "Necesita modelo LLM",
  embeddings: "Necesita modelo de embeddings",
};

export const STAGES: Stage[] = [
  {
    n: 1,
    title: "Extracción",
    summary: "Cada PDF se convierte en datos estructurados; un PDF que falla no detiene el resto.",
    phase: 1,
    components: [
      { name: "Lectura de la carpeta de PDF, deduplicación por SHA-256 y caché", where: "run_audit.py --input · extraction/", level: "implementado", note: "También --mock (datos de prueba) y --parsed (JSON ya extraídos; solo desde la línea de comandos)." },
      { name: "Azure Document Intelligence con fallback PyMuPDF", where: "extraction/doc_intelligence.py", level: "implementado", note: "Sin Document Intelligence: texto sin tablas ni OCR, con aviso." },
      { name: "Metadatos de portada y vigencia según LISTA-DOC", where: "extraction/doc_metadata.py", level: "implementado", note: "" },
      { name: "Recorte de figuras", where: "extraction/figures.py", level: "implementado", note: "La descripción con visión solo existe en el CLI python -m extraction --vision." },
    ],
  },
  {
    n: 2,
    title: "Identificación de requisitos",
    summary: "Secciones, requisitos, tablas e identificadores de cada documento, base de la ubicación exacta.",
    phase: 1,
    components: [
      { name: "Requisitos, secciones y tablas unidas entre páginas, con control de filas", where: "extraction/structure.py · table_parser.py", level: "implementado", note: "EXTRACTION_VERSION 1.2." },
      { name: "Índice de identificadores del corpus (incluye IDs partidos por la extracción)", where: "agents/context.py", level: "implementado", note: "El validador lo usa para rechazar IDs inexistentes." },
    ],
  },
  {
    n: 3,
    title: "Recuperación de normativa",
    summary: "Estándar vigente, lista maestra y Part-IS como referencia contra la que se compara.",
    phase: 2,
    components: [
      { name: "Reglas del corpus: LISTA-DOC → versiones vigentes; STD-SEC-001 vigente → parámetros", where: "rag/corpus_rules.py", level: "implementado", note: "Determinista. Si no encuentra el STD o LISTA-DOC, lo deja en los avisos." },
      { name: "Texto de Part-IS IS.I.OR.200–260 (IR, AMC, GM)", where: "rag/easa_xml_parser.py → data/easa_clauses.json", level: "implementado", note: "101 entradas versionadas en el repositorio." },
      { name: "Índice semántico de Part-IS (fragmentos + embeddings en caché)", where: "rag/indexer.py · ensure_norm_index", level: "implementado", note: "Se construye o reutiliza en la fase 2; si falla, el verificador trabaja solo con el texto IR.", needs: "embeddings" },
      { name: "Índice en Azure AI Search y búsqueda híbrida con rerank", where: "python -m rag.indexer · rag/retriever.py", level: "no_conectado", note: "Herramienta de línea de comandos; run_audit.py no la consulta." },
    ],
  },
  {
    n: 4,
    title: "Comparación",
    summary: "Cada documento se contrasta con el estándar y la normativa: reglas con código y agentes con modelo.",
    phase: 3,
    components: [
      { name: "Reglas deterministas (28: registros, accesos, copias, formación, riesgos, especificaciones, requisitos, verificación…)", where: "agents/rules/", level: "implementado", note: "Plazos y cruces calculados con código.", agent: "rules" },
      { name: "Comparador de parámetros con STD-SEC-001", where: "agents/std_comparator.py", level: "implementado", note: "El modelo extrae la cifra; la comparación es determinista.", needs: "llm", agent: "std_comparator" },
      { name: "Auditor de prosa por documento", where: "agents/doc_auditor.py", level: "implementado", note: "Exige cita literal presente en el documento.", needs: "llm", agent: "doc_auditor" },
      { name: "Auditor de figuras (visión)", where: "agents/vision_auditor.py", level: "pendiente", note: "Sin implementar; el pipeline lo omite." },
    ],
  },
  {
    n: 5,
    title: "Verificación",
    summary: "Un segundo modelo revisa los candidatos del auditor y el validador comprueba cada punto.",
    phase: 3,
    components: [
      { name: "Verificador multi-modelo (otra familia de modelo que el auditor)", where: "agents/verifier.py", level: "implementado", note: "Refutado ⇒ descartado; sin respuesta ⇒ a revisar. Con índice RAG añade AMC/GM.", needs: "llm", agent: "verifier" },
      { name: "Validación de ubicación, IDs, tablas, figuras y cláusula", where: "verify/validator.py", level: "implementado", note: "Si falla, el punto se descarta con el motivo en sus notas." },
    ],
  },
  {
    n: 6,
    title: "Generación de resultados",
    summary: "Decide defecto, a revisar o descartado y escribe respuestas.csv y el registro completo.",
    phase: 4,
    components: [
      { name: "Promoción por confianza y veredicto, deduplicación y tope por documento", where: "verify/validator.py", level: "implementado", note: "Las reglas pasan directamente; los candidatos del modelo necesitan confirmación y confianza ≥ τ." },
      { name: "respuestas.csv (solo defectos) y audit_traces.json (todo, con evidencia)", where: "verify/writers.py", level: "implementado", note: "Escritura progresiva y atómica. Contrato AuditTrace v1.0." },
    ],
  },
];

export function stageLevel(s: Stage): Level {
  const ls = s.components.map((c) => c.level);
  if (ls.every((l) => l === "implementado")) return "implementado";
  if (ls.every((l) => l === "pendiente")) return "pendiente";
  return "parcial";
}

/** ¿Qué componentes NO se ejecutaron en una ejecución concreta, según los argumentos reales del comando? */
export function skippedBy(cmd: string | null | undefined): { llm: boolean; reason: string | null } {
  if (!cmd) return { llm: false, reason: null };
  if (/\s--mock(\s|$)/.test(cmd)) return { llm: true, reason: "--mock (sin servicios externos)" };
  if (/\s--no-llm(\s|$)/.test(cmd)) return { llm: true, reason: "--no-llm (solo reglas)" };
  return { llm: false, reason: null };
}
