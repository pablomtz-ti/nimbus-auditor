"use client";

import { useState } from "react";
import { ChevronDown } from "lucide-react";
import { Badge } from "@/components/ui/primitives";
import { usePartIs } from "@/lib/part-is";
import { cn } from "@/lib/utils";

/** Texto oficial de la cláusula (Part-IS, data/easa_clauses.json) y su material de guía AMC/GM. */
export function ClauseReference({ clause }: { clause: string }) {
  const p = usePartIs();
  const [open, setOpen] = useState(false);
  const [guide, setGuide] = useState<string | null>(null);

  if (clause === "—") {
    return <p className="text-[13px] text-muted-foreground">«—»: referencia rota sin punto de Part-IS aplicable (formato de la guía del reto).</p>;
  }
  if (p.status === "loading") return <p className="text-[13px] text-subtle">Cargando Part-IS…</p>;
  if (p.status === "missing") return <p className="text-[13px] text-subtle">Texto de Part-IS no disponible: {p.reason}</p>;
  const g = p.byClause.get(clause);
  if (!g) {
    return <p className="text-[13px] text-warn">La cláusula {clause} no figura en data/easa_clauses.json (IS.I.OR.200–260).</p>;
  }
  const body = g.ir?.text ?? "";
  const lines = body.split("\n");
  return (
    <div className="space-y-2">
      <div className="rounded-[3px] border border-border">
        <button
          onClick={() => setOpen((o) => !o)}
          aria-expanded={open}
          className="flex w-full cursor-pointer items-start justify-between gap-3 px-3 py-2 text-left hover:bg-muted/50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring"
        >
          <span>
            <span className="flex items-center gap-2">
              <span className="font-mono text-[13px] font-semibold text-primary">{clause}</span>
              <Badge variant="navy">Reglamento (IR)</Badge>
            </span>
            {g.ir?.title && <span className="mt-0.5 block text-[13px] text-foreground">{g.ir.title}</span>}
          </span>
          <ChevronDown className={cn("mt-1 size-4 shrink-0 text-muted-foreground transition-transform", open && "rotate-180")} aria-hidden />
        </button>
        {open && (
          <div lang="en" className="max-h-72 overflow-y-auto border-t border-border px-3 py-2.5 text-[13px] leading-relaxed">
            {lines.map((l, i) => (
              <p key={i} className={cn(i > 0 && "mt-1", /^\([a-z0-9]+\)/.test(l) && "pl-3")}>
                {l}
              </p>
            ))}
          </div>
        )}
      </div>
      {g.guidance.length > 0 && (
        <div>
          <p className="mb-1 text-[12.5px] text-muted-foreground">Material de guía EASA ({g.guidance.length})</p>
          <div className="flex flex-wrap gap-1">
            {g.guidance.map((c) => (
              <button
                key={c.point_id}
                onClick={() => setGuide((x) => (x === c.point_id ? null : c.point_id))}
                aria-pressed={guide === c.point_id}
                className={cn(
                  "cursor-pointer rounded-[3px] border px-2 py-0.5 font-mono text-[12px] transition-colors",
                  guide === c.point_id ? "border-primary bg-primary text-white" : "border-border-strong bg-card text-foreground hover:border-primary/40",
                )}
              >
                {c.point_id}
              </button>
            ))}
          </div>
          {guide && (
            <div lang="en" className="mt-2 max-h-60 overflow-y-auto whitespace-pre-wrap rounded-[3px] border border-border bg-[#fafbfd] px-3 py-2 text-[12.5px] leading-relaxed">
              {g.guidance.find((c) => c.point_id === guide)?.text}
            </div>
          )}
        </div>
      )}
      <p className="text-[12px] text-subtle">Texto oficial en inglés (EASA Easy Access Rules, dic. 2025), según data/easa_clauses.json.</p>
    </div>
  );
}
