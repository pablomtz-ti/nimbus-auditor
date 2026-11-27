"use client";

import { useMemo, useState } from "react";
import { TriangleAlert } from "lucide-react";
import type { AgentEvent } from "@/lib/log-progress";
import { cn } from "@/lib/utils";

const AGENT_LABEL: Record<AgentEvent["agent"], string> = {
  rules: "Reglas",
  std_comparator: "Comparador STD",
  doc_auditor: "Auditor de prosa",
  verifier: "Verificador",
  paso: "Paso del pipeline",
};

/**
 * Actividad de los agentes tal como la escriben en el log (lib/log-progress.ts).
 * Si un agente no escribe nada (p. ej. con --mock o --no-llm), no aparece: no se rellena nada.
 */
export function AgentActivity({ events, skippedReason }: { events: AgentEvent[]; skippedReason: string | null }) {
  const [all, setAll] = useState(false);
  const counts = useMemo(() => {
    const c = new Map<AgentEvent["agent"], number>();
    for (const e of events) c.set(e.agent, (c.get(e.agent) ?? 0) + 1);
    return c;
  }, [events]);
  const shown = all ? events : events.slice(-8);

  if (!events.length) {
    return (
      <p className="px-5 py-4 text-[14px] text-muted-foreground">
        {skippedReason
          ? `Los agentes con modelo no se ejecutan en esta auditoría: ${skippedReason}. Las reglas deterministas solo escriben en el log si fallan.`
          : "Todavía no hay actividad de agentes en el log."}
      </p>
    );
  }
  return (
    <div className="px-5 py-4">
      <ul className="mb-3 flex flex-wrap gap-x-5 gap-y-1 text-[13px] text-muted-foreground">
        {[...counts.entries()].map(([a, n]) => (
          <li key={a}>
            <span className="font-semibold text-foreground">{AGENT_LABEL[a]}</span> · {n}
          </li>
        ))}
      </ul>
      <ol className="divide-y divide-border border-y border-border">
        {shown.map((e, i) => (
          <li key={i} className={cn("grid gap-1 py-2 text-[13.5px] sm:grid-cols-[150px_150px_minmax(0,1fr)] sm:gap-3", e.level === "warning" && "text-warn")}>
            <span className="flex items-center gap-1.5 font-medium">
              {e.level === "warning" && <TriangleAlert className="size-3.5 text-ind-warn" aria-hidden />}
              {AGENT_LABEL[e.agent]}
            </span>
            <span className="font-mono text-[12.5px] text-muted-foreground">{e.doc ?? "—"}</span>
            <span className="min-w-0 break-words">{e.text}</span>
          </li>
        ))}
      </ol>
      {events.length > 8 && (
        <button onClick={() => setAll((a) => !a)} className="mt-2 cursor-pointer text-[13.5px] font-semibold text-accent hover:underline">
          {all ? "Mostrar solo lo más reciente" : `Ver las ${events.length} entradas`}
        </button>
      )}
    </div>
  );
}
