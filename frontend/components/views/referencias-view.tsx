"use client";

import { useMemo, useState } from "react";
import Link from "next/link";
import { ArrowRight, ChevronDown } from "lucide-react";
import { DataGate } from "@/components/data-gate";
import { Badge, Panel, PanelHeader } from "@/components/ui/primitives";
import { VigenciaBadge } from "@/components/status";
import { usePartIs } from "@/lib/part-is";
import { useData } from "@/lib/data-context";
import { cn } from "@/lib/utils";

/** Part-IS IS.I.OR.200–260 desde data/easa_clauses.json (copia en /reference). */
function PartIsBrowser() {
  const p = usePartIs();
  const { trace } = useData();
  const [open, setOpen] = useState<string | null>(null);
  const used = useMemo(() => {
    const m = new Map<string, number>();
    for (const f of trace?.findings ?? []) m.set(f.clausula, (m.get(f.clausula) ?? 0) + 1);
    return m;
  }, [trace]);

  return (
    <Panel>
      <PanelHeader
        title="Part-IS · IS.I.OR.200–260"
        description="Reglamento (IR) y material de guía EASA (AMC/GM), en inglés. Fuente: data/easa_clauses.json, generado por rag/easa_xml_parser.py."
      />
      {p.status === "loading" && <p className="px-5 py-6 text-[14px] text-muted-foreground">Cargando…</p>}
      {p.status === "missing" && <p className="px-5 py-6 text-[14px] text-muted-foreground">No disponible: {p.reason}</p>}
      {p.status === "ok" && (
        <ul className="divide-y divide-border">
          {[...p.byClause.values()]
            .sort((a, b) => a.clause_id.localeCompare(b.clause_id))
            .map((g) => {
              const n = used.get(g.clause_id) ?? 0;
              const isOpen = open === g.clause_id;
              return (
                <li key={g.clause_id}>
                  <button
                    onClick={() => setOpen(isOpen ? null : g.clause_id)}
                    aria-expanded={isOpen}
                    className="flex w-full cursor-pointer items-center gap-4 px-5 py-3.5 text-left transition-colors hover:bg-muted/50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring"
                  >
                    <span className="w-28 shrink-0 font-mono text-[13.5px] font-semibold text-primary">{g.clause_id}</span>
                    <span className="min-w-0 flex-1 text-[14px]">{g.ir?.title ?? "—"}</span>
                    <span className="hidden shrink-0 text-[12.5px] text-muted-foreground sm:inline">{g.guidance.length} AMC/GM</span>
                    {n > 0 && <Badge variant="navy">{n} puntos</Badge>}
                    <ChevronDown className={cn("size-4 shrink-0 text-muted-foreground transition-transform", isOpen && "rotate-180")} aria-hidden />
                  </button>
                  {isOpen && (
                    <div className="fade-in border-t border-border bg-[#fafbfd] px-5 py-4">
                      <div lang="en" className="max-h-80 overflow-y-auto whitespace-pre-wrap text-[13.5px] leading-relaxed">
                        {g.ir?.text ?? "Sin texto IR."}
                      </div>
                      {g.guidance.length > 0 && (
                        <p className="mt-3 text-[13px] text-muted-foreground">
                          Guía: <span className="font-mono">{g.guidance.map((c) => c.point_id).join(" · ")}</span>
                        </p>
                      )}
                      {n > 0 && (
                        <Link href={`/resultados?clausula=${encodeURIComponent(g.clause_id)}`} className="mt-3 inline-flex items-center gap-1.5 text-[14px] font-semibold text-accent hover:underline">
                          Ver los puntos de {g.clause_id} <ArrowRight className="size-4" aria-hidden />
                        </Link>
                      )}
                    </div>
                  )}
                </li>
              );
            })}
        </ul>
      )}
    </Panel>
  );
}

export function ReferenciasView() {
  return (
    <div className="flex flex-col gap-8">
      <PartIsBrowser />
      <DataGate>
        {(trace) => {
          const std = trace.corpus_rules;
          const params = Object.values(std.std_params);
          const master = Object.values(std.master_list).sort((a, b) => a.doc_code.localeCompare(b.doc_code));
          return (
            <div className="grid gap-8 xl:grid-cols-2">
              <Panel>
                <PanelHeader
                  title={`Estándar corporativo · ${std.std_code}${std.std_version ? ` v${std.std_version}` : ""}`}
                  description="Parámetros que rag/corpus_rules.py extrajo del STD vigente en esta ejecución."
                />
                {params.length ? (
                  <div className="max-h-[520px] overflow-auto">
                    <table className="data-table">
                      <thead>
                        <tr>
                          <th scope="col">Parámetro</th>
                          <th scope="col" className="num">
                            Valor
                          </th>
                          <th scope="col">Fuente</th>
                        </tr>
                      </thead>
                      <tbody>
                        {params.map((p) => (
                          <tr key={p.key}>
                            <td>
                              {p.label}
                              {p.scope && <span className="text-muted-foreground"> · {p.scope}</span>}
                            </td>
                            <td className="num font-semibold text-primary">
                              {p.direction === "max" ? "≤" : p.direction === "min" ? "≥" : "="} {p.value} {p.unit}
                            </td>
                            <td className="text-[12.5px] text-muted-foreground">{p.source_ref}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                ) : (
                  <p className="px-5 py-6 text-[14px] text-muted-foreground">La ejecución no incluye parámetros del estándar.</p>
                )}
                {std.warnings.length > 0 && (
                  <p className="border-t border-border px-5 py-3 text-[13px] text-warn">Avisos: {std.warnings.join(" · ")}</p>
                )}
              </Panel>
              <Panel>
                <PanelHeader title="Lista maestra (LISTA-DOC)" description="Versiones y vigencia de los documentos según corpus_rules.master_list." />
                {master.length ? (
                  <div className="max-h-[520px] overflow-auto">
                    <table className="data-table">
                      <thead>
                        <tr>
                          <th scope="col">Documento</th>
                          <th scope="col">Versión</th>
                          <th scope="col">Estado</th>
                        </tr>
                      </thead>
                      <tbody>
                        {master.map((m) => (
                          <tr key={m.doc_code}>
                            <td className="font-medium">{m.doc_code}</td>
                            <td className="tabular">{m.version}</td>
                            <td>
                              <VigenciaBadge vigente={m.in_force} estado={m.status} />
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                ) : (
                  <p className="px-5 py-6 text-[14px] text-muted-foreground">La ejecución no incluye lista maestra.</p>
                )}
              </Panel>
            </div>
          );
        }}
      </DataGate>
    </div>
  );
}
