"use client";

import { Check, Loader2, Minus, X } from "lucide-react";
import type { PhaseState, RealProgress } from "@/lib/log-progress";
import { RUN_PHASE_LABEL } from "@/lib/pipeline-model";
import { cn } from "@/lib/utils";
import { PhaseBadge } from "./status";

const NODE: Record<PhaseState, { cls: string; Icon: typeof Check | null }> = {
  completada: { cls: "border-primary bg-primary text-white", Icon: Check },
  en_curso: { cls: "border-ring bg-card text-ring", Icon: Loader2 },
  error: { cls: "border-ind-bad bg-bad-bg text-bad", Icon: X },
  pendiente: { cls: "border-border-strong bg-card text-subtle", Icon: null },
  desconocido: { cls: "border-border-strong bg-muted text-subtle", Icon: Minus },
};

/** Progreso real por fase de run_audit.py, derivado de las líneas del log. */
export function RunPhases({ progress }: { progress: RealProgress }) {
  const detail: Record<1 | 2 | 3 | 4, string | null> = {
    1: progress.extractedDocs != null ? `${progress.extractedDocs} documentos extraídos` : null,
    2: null,
    3: progress.docsTotal != null ? `${progress.docsDone} de ${progress.docsTotal} documentos${progress.lastDoc ? ` · último: ${progress.lastDoc}` : ""}` : null,
    4: progress.finalDefects != null ? `${progress.finalDefects} defectos escritos en respuestas.csv` : null,
  };
  const name = (p: 1 | 2 | 3 | 4) => RUN_PHASE_LABEL[p].split(" · ")[1];
  return (
    <ol className="grid gap-y-4 px-5 py-4 sm:grid-cols-2 lg:grid-cols-4" aria-label="Fases de la ejecución">
      {([1, 2, 3, 4] as const).map((p) => {
        const st = progress.phases[p - 1];
        const { cls, Icon } = NODE[st];
        return (
          <li key={p} className="relative flex gap-3 lg:flex-col lg:gap-2">
            {/* conector hacia la siguiente fase (solo en fila) */}
            {p < 4 && <span className={cn("absolute left-8 right-0 top-3.5 hidden h-px lg:block", st === "completada" ? "bg-primary" : "bg-border-strong")} aria-hidden />}
            <span className={cn("relative z-[1] grid size-7 shrink-0 place-items-center rounded-full border-2 text-[12.5px] font-semibold", cls)}>
              {Icon ? <Icon className={cn("size-3.5", st === "en_curso" && "animate-spin")} aria-hidden /> : p}
            </span>
            <div className="min-w-0 lg:pr-4">
              <p className="text-[13.5px] font-medium first-letter:uppercase">
                <span className="text-subtle">Fase {p} · </span>
                {name(p)}
              </p>
              <div className="mt-1">
                <PhaseBadge state={st} />
              </div>
              {detail[p] && <p className="mt-1 text-[12.5px] text-muted-foreground">{detail[p]}</p>}
              {p === 3 && progress.docsTotal ? (
                <div className="mt-2 h-1 max-w-[220px] rounded-full bg-muted" aria-hidden>
                  <div className="h-full rounded-full bg-ring transition-[width] duration-300" style={{ width: `${(progress.docsDone / progress.docsTotal) * 100}%` }} />
                </div>
              ) : null}
            </div>
          </li>
        );
      })}
    </ol>
  );
}
