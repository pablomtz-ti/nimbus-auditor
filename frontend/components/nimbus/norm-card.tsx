"use client";

/**
 * Norma aplicada a un hallazgo (data/easa_clauses.json + norm_refs). Dos estados:
 *  - compacta (`open` = false): una fila de la tabla de datos; al pulsarla se amplía el panel del hallazgo (el PDF se estrecha);
 *  - ampliada (`open` = true): panel INDEPENDIENTE de la tabla, con el texto oficial a tamaño de lectura, guías AMC/GM y
 *    el requisito interno que se incumple. El padre debe colocarlo fuera de la tabla de datos.
 * Solo lectura.
 */
import { useEffect, useState } from "react";
import { ChevronLeft, ChevronRight, FileCheck2 } from "lucide-react";
import { usePartIs } from "@/lib/part-is";
import { cn } from "@/lib/utils";
import { DataRow, Panel, PanelHead } from "./panel";

export function NormCard({ clause, refs, open, onToggle }: { clause: string; refs: string[]; open: boolean; onToggle: () => void }) {
  const p = usePartIs();
  const [guide, setGuide] = useState<string | null>(null);
  const g = p.status === "ok" ? p.byClause.get(clause) : undefined;
  const text = (g?.ir?.text ?? "").trim();
  const guideText = guide ? g?.guidance.find((c) => c.point_id === guide)?.text : null;
  const none = clause === "—";

  useEffect(() => setGuide(null), [clause]);

  const chip = "rounded-lg bg-accent-soft font-mono font-semibold tracking-[0.02em] text-primary";

  if (!open) {
    return (
      <DataRow k="Norma" accent onClick={none ? undefined : onToggle} title="Leer la norma completa (el panel se amplía)">
        <span className="flex w-full flex-col gap-1.5">
          <span className="flex items-center justify-between gap-3">
            <span className="font-mono text-[14px] font-semibold text-primary">{none ? "Sin cláusula" : clause}</span>
            {!none && (
              <span className="inline-flex shrink-0 items-center gap-1 whitespace-nowrap rounded-full bg-primary px-3.5 py-1.5 text-[14px] font-semibold text-white shadow-sm transition-colors group-hover:bg-accent">
                Leer norma <ChevronRight className="size-4" aria-hidden />
              </span>
            )}
          </span>
        </span>
      </DataRow>
    );
  }

  return (
    <section aria-label="Norma aplicada">
      <Panel className="border-l-[4px] border-l-primary">
      <PanelHead
        label="Norma · Part-IS (EASA)"
        accent
        right={
          <button onClick={onToggle} aria-expanded className="inline-flex cursor-pointer items-center gap-1.5 rounded-full bg-primary px-4 py-1.5 text-[14px] font-semibold text-white shadow-[0_2px_6px_rgba(0,32,91,0.25)] transition-colors hover:bg-primary-deep focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring">
            <ChevronLeft className="size-4" aria-hidden /> Reducir
          </button>
        }
      />
      <div className="p-5">
      <p className="flex flex-wrap items-center gap-x-4 gap-y-2">
        <span className={cn(chip, "px-3.5 py-1.5 text-[22px]")}>{clause}</span>
        {g?.ir?.title && <span className="font-display text-[24px] font-medium leading-tight text-primary">{g.ir.title}</span>}
      </p>

      {p.status === "loading" && <p className="mt-4 text-[15px] text-subtle">Cargando el texto oficial…</p>}
      {p.status === "missing" && <p className="mt-4 text-[15px] text-subtle">Texto oficial no disponible: {p.reason}</p>}
      {p.status === "ok" && !g && <p className="mt-4 text-[15px] text-warn">La cláusula {clause} no figura en data/easa_clauses.json.</p>}

      {text && (
        <div lang="en" className="mt-5 space-y-2.5 text-[16px] leading-[1.65] text-foreground">
          {text
            .split("\n")
            .filter((l, i) => !(i === 0 && l.trim().startsWith(clause))) // el código y el título ya figuran arriba
            .map((l, i) => (
            <p key={i} className={cn("norm-line", /^\([a-z0-9]+\)/.test(l) && "pl-4")} style={{ animationDelay: `${120 + Math.min(i, 9) * 55}ms` }}>
              {l}
            </p>
          ))}
        </div>
      )}

      {g && g.guidance.length > 0 && (
        <div className="mt-5">
          <p className="text-[14px] font-medium text-primary">Material de guía EASA</p>
          <div className="mt-2 flex flex-wrap gap-2">
            {g.guidance.map((c) => (
              <button
                key={c.point_id}
                onClick={() => setGuide((x) => (x === c.point_id ? null : c.point_id))}
                aria-pressed={guide === c.point_id}
                className={cn(
                  "cursor-pointer rounded-lg border px-3 py-1.5 font-mono text-[13px] transition-colors",
                  guide === c.point_id ? "border-primary bg-primary text-white" : "border-border-strong bg-white text-foreground hover:border-primary/50",
                )}
              >
                {c.point_id}
              </button>
            ))}
          </div>
          {guideText && <p lang="en" className="mt-3 max-h-80 overflow-y-auto whitespace-pre-line rounded-xl bg-surface px-4 py-3 text-[14.5px] leading-relaxed">{guideText}</p>}
        </div>
      )}

      {refs.length > 0 && (
        <div className="mt-5 border-t border-border pt-4">
          <p className="text-[14px] font-medium text-primary">Requisito interno que se incumple</p>
          <ul className="mt-2 space-y-1.5">
            {refs.map((r) => (
              <li key={r} className="flex items-start gap-2 text-[15.5px] font-semibold text-primary">
                <FileCheck2 className="mt-0.5 size-4 shrink-0" aria-hidden /> {r}
              </li>
            ))}
          </ul>
        </div>
      )}
      </div>
      </Panel>
    </section>
  );
}
