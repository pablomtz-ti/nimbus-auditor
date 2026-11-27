"use client";

import { useState } from "react";
import { Check, ChevronDown, Loader2, Minus, X } from "lucide-react";
import { LevelBadge, PhaseBadge } from "@/components/status";
import { RunStatusBadge } from "@/components/run-status";
import { Badge, Panel, PanelHeader } from "@/components/ui/primitives";
import { useData } from "@/lib/data-context";
import { deriveProgress, type PhaseState } from "@/lib/log-progress";
import { NEEDS_LABEL, RUN_PHASE_LABEL, STAGES, skippedBy, stageLevel, type Level } from "@/lib/pipeline-model";
import { cn } from "@/lib/utils";


/** Nodo del flujo: el relleno indica el código; el icono, la última ejecución. */
function Node({ n, level, run }: { n: number; level: Level; run: PhaseState | null }) {
  const Icon = run === "completada" ? Check : run === "en_curso" ? Loader2 : run === "error" ? X : run === "desconocido" ? Minus : null;
  return (
    <span
      className={cn(
        "relative z-[1] grid size-10 shrink-0 place-items-center rounded-full border-2 text-[14px] font-semibold",
        level === "implementado" && "border-primary bg-primary text-white",
        level === "parcial" && "border-primary bg-card text-primary",
        level === "no_conectado" && "border-steel bg-card text-accent",
        level === "pendiente" && "border-dashed border-border-strong bg-card text-subtle",
        run === "error" && "ring-2 ring-ind-bad ring-offset-2",
        run === "en_curso" && "ring-2 ring-ring ring-offset-2",
      )}
    >
      {Icon ? <Icon className={cn("size-4", run === "en_curso" && "animate-spin")} aria-hidden /> : n}
    </span>
  );
}

export function PipelineView() {
  const { status, statusError } = useData();
  const progress = deriveProgress(status);
  const skipped = skippedBy(status?.cmd);
  const [open, setOpen] = useState<Set<number>>(new Set());
  const toggle = (n: number, force?: boolean) =>
    setOpen((o) => {
      const x = new Set(o);
      if (force ?? !x.has(n)) x.add(n);
      else x.delete(n);
      return x;
    });

  return (
    <div className="flex flex-col gap-8">

      {/* ------------------------------------------------------------------ flujo */}
      <Panel>
        <PanelHeader title="Flujo de la auditoría" description="De la carpeta de PDF a respuestas.csv, en el orden en que se ejecuta." actions={<RunStatusBadge />} />
        <ol className="grid gap-x-4 gap-y-8 px-6 py-7 sm:grid-cols-3 lg:grid-cols-6" aria-label="Fases">
          {STAGES.map((s, i) => {
            const lv = stageLevel(s);
            const run = progress ? progress.phases[s.phase - 1] : null;
            return (
              <li key={s.n} className="relative">
                {i < STAGES.length - 1 && <span className="absolute left-12 right-2 top-5 hidden h-px bg-border-strong lg:block" aria-hidden />}
                <a href={`#fase-${s.n}`} onClick={() => toggle(s.n, true)} className="group flex flex-col gap-3 focus-visible:outline-none">
                  <Node n={s.n} level={lv} run={run} />
                  <span className="text-[15px] font-semibold leading-snug text-primary group-hover:underline group-focus-visible:underline">{s.title}</span>
                  <dl className="grid gap-1.5 text-[12.5px]" title="Código: implementación · Ejecución: última auditoría">
                    <div className="flex items-center gap-2">
                      <dt className="w-[68px] shrink-0 text-muted-foreground">Código</dt>
                      <dd>
                        <LevelBadge level={lv} />
                      </dd>
                    </div>
                    <div className="flex items-center gap-2">
                      <dt className="w-[68px] shrink-0 text-muted-foreground">Ejecución</dt>
                      <dd>{run ? <PhaseBadge state={run} /> : <span className="text-subtle">Sin datos</span>}</dd>
                    </div>
                  </dl>
                </a>
              </li>
            );
          })}
        </ol>
        {skipped.reason && (
          <p className="border-t border-border px-6 py-3 text-[13.5px] text-muted-foreground">
            En la última ejecución no corrieron los componentes que necesitan modelo: {skipped.reason}.
          </p>
        )}
        {!progress && (
          <p className="border-t border-border px-6 py-3 text-[13.5px] text-muted-foreground">
            {statusError ? "Servidor local no disponible." : "No hay ejecuciones desde que arrancó el servidor; el estado de ejecución no persiste entre reinicios."}
          </p>
        )}
      </Panel>

      {/* ------------------------------------------------------------------ detalle */}
      {STAGES.map((s) => {
        const run = progress ? progress.phases[s.phase - 1] : null;
        return (
          <Panel key={s.n} id={`fase-${s.n}`} className="scroll-mt-28 overflow-hidden">
            <button
              onClick={() => toggle(s.n)}
              aria-expanded={open.has(s.n)}
              className="flex w-full cursor-pointer flex-wrap items-center gap-x-4 gap-y-2 px-5 py-4 text-left transition-colors hover:bg-muted/40 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring"
            >
              <span className="min-w-0 flex-1">
                <span className="block text-[15px] font-semibold text-primary">
                  <span className="tabular text-subtle">{s.n} · </span>
                  {s.title}
                </span>
                <span className="block text-[13.5px] text-muted-foreground">{s.summary}</span>
              </span>
              <span className="flex items-center gap-3">
                <LevelBadge level={stageLevel(s)} />
                {run && <PhaseBadge state={run} />}
                <ChevronDown className={cn("size-4 text-muted-foreground transition-transform", open.has(s.n) && "rotate-180")} aria-hidden />
              </span>
            </button>
            {open.has(s.n) && (
              <div className="fade-in border-t border-border">
                <p className="px-5 pt-3 text-[12.5px] text-subtle">{RUN_PHASE_LABEL[s.phase]} de run_audit.py · {s.components.length} componentes</p>
                <ul className="divide-y divide-border">
                  {s.components.map((c) => {
                    const notRun = !!c.needs && skipped.llm && run === "completada";
                    return (
                      <li key={c.name} className="grid gap-2 px-5 py-3.5 md:grid-cols-[minmax(0,1.4fr)_minmax(0,1fr)_auto] md:items-start md:gap-6">
                        <div className="min-w-0">
                          <p className="text-[14px] font-medium">{c.name}</p>
                          <p className="mt-0.5 font-mono text-[12.5px] text-muted-foreground">{c.where}</p>
                        </div>
                        <p className="text-[13.5px] text-muted-foreground">{c.note || "—"}</p>
                        <div className="flex flex-wrap items-center gap-x-3 gap-y-1 md:justify-end">
                          <LevelBadge level={c.level} />
                          {c.needs && <Badge variant="muted">{NEEDS_LABEL[c.needs]}</Badge>}
                          {notRun && <Badge variant="outline">No se ejecutó en la última auditoría</Badge>}
                        </div>
                      </li>
                    );
                  })}
                </ul>
              </div>
            )}
          </Panel>
        );
      })}
    </div>
  );
}
