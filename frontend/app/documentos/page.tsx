"use client";

/**
 * Documentos con control de versiones: versión de cada documento, su vigencia frente a la lista maestra
 * (según extraction/) y, al pulsar, la ficha con historial, aprobaciones y documentos referenciados.
 * Agrupados por carpeta (familia) en desplegables, como «Revisión» agrupa por documento.
 */
import { Suspense, useEffect, useMemo, useState } from "react";
import { useSearchParams } from "next/navigation";
import { ChevronDown, ChevronRight, Download, Search, TriangleAlert } from "lucide-react";
import { useData } from "@/lib/data-context";
import { exportReviews, useReviews } from "@/lib/review-store";
import { useDocVersions, versionState, type VersionState } from "@/lib/use-doc-versions";
import { cn } from "@/lib/utils";
import { DocVersionDialog, VersionPill } from "@/components/nimbus/doc-version-dialog";
import { InformeButton } from "@/components/nimbus/informe-button";
import { BandTabs, Card, EmptyHint, PageBand, familyName, fieldBtn, fieldCls } from "@/components/nimbus/ui";

type Filter = "" | "vigente" | "no_vigente" | "fuera";

export default function Page() {
  return (
    <Suspense>
      <Documentos />
    </Suspense>
  );
}

function Documentos() {
  const { trace, loading } = useData();
  const { reviews, runId } = useReviews();
  const nReviews = Object.keys(reviews).length;
  const versions = useDocVersions();
  const params = useSearchParams();
  const [q, setQ] = useState("");
  const fromUrl = (): Filter => (["vigente", "no_vigente", "fuera"] as const).find((x) => x === params.get("vigencia")) ?? "";
  const [filter, setFilter] = useState<Filter>(fromUrl);
  // La página puede seguir montada entre navegaciones: si cambia ?vigencia= (p. ej. desde el aviso de Inicio), se aplica.
  const vigenciaParam = params.get("vigencia");
  useEffect(() => {
    setFilter(fromUrl());
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [vigenciaParam]);
  const [open, setOpen] = useState<string | null>(null);

  const stateOf = (code: string): VersionState => (versions ? versionState(versions.get(code)) : "sin_dato");
  const counts = useMemo(() => {
    const c = { vigente: 0, no_vigente: 0, fuera: 0 };
    for (const d of trace?.docs ?? []) {
      const s = versions ? versionState(versions.get(d.doc_code)) : "sin_dato";
      if (s === "vigente" || s === "no_vigente" || s === "fuera") c[s] += 1;
    }
    return c;
  }, [trace, versions]);

  const groups = useMemo(() => {
    if (!trace) return [];
    const t = q.trim().toLowerCase();
    const m = new Map<string, typeof trace.docs>();
    for (const d of trace.docs) {
      const v = versions?.get(d.doc_code);
      if (filter && (versions ? versionState(v) : "sin_dato") !== filter) continue;
      if (t && !`${d.doc_code} ${familyName(d.family)} ${v?.title ?? ""}`.toLowerCase().includes(t)) continue;
      m.set(d.family, [...(m.get(d.family) ?? []), d]);
    }
    return [...m.entries()].sort(([a], [b]) => a.localeCompare(b, "es")).map(([f, ds]) => [f, [...ds].sort((a, b) => a.doc_code.localeCompare(b.doc_code, "es"))] as const);
  }, [trace, q, filter, versions]);

  // Carpetas desplegadas: plegadas al entrar; al buscar o filtrar se despliegan las que tienen resultados.
  const [openFams, setOpenFams] = useState<Set<string>>(new Set());
  const searching = !!filter || q.trim().length >= 2;
  useEffect(() => {
    if (searching) setOpenFams(new Set(groups.map(([f]) => f)));
  }, [searching, groups]);
  const toggleFam = (f: string) =>
    setOpenFams((prev) => {
      const n = new Set(prev);
      if (n.has(f)) n.delete(f);
      else n.add(f);
      return n;
    });
  const allOpen = groups.length > 0 && groups.every(([f]) => openFams.has(f));

  const openDoc = open && versions ? (versions.get(open) ?? null) : null;
  const openRun = open ? trace?.docs.find((d) => d.doc_code === open) : undefined;

  return (
    <>
      <PageBand
        title="Documentos"
        subtitle={trace ? `${new Set(trace.docs.map((d) => d.family)).size} familias` : loading ? "Cargando…" : "Sin resultados todavía"}
        image="/images/airborne-lab-sierra-nevada-ec98-44444-001.jpg"
      >
        {trace && versions && (
          <BandTabs<Filter>
            value={filter}
            onChange={setFilter}
            items={[
              { v: "", label: "Todos", n: trace.docs.length },
              { v: "vigente", label: "Vigentes", n: counts.vigente },
              { v: "no_vigente", label: "No vigentes", n: counts.no_vigente },
              ...(counts.fuera ? [{ v: "fuera" as const, label: "Fuera de la lista maestra", n: counts.fuera }] : []),
            ]}
          />
        )}
      </PageBand>

      <div className="mt-1.5">
        <Card
          toolbar={
            trace && (
              <div className="flex flex-wrap items-start gap-2">
                <label className="relative block min-w-[240px] flex-1">
                  <Search className="pointer-events-none absolute left-4 top-1/2 size-4 -translate-y-1/2 text-subtle" aria-hidden />
                  <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Buscar código, título o familia" aria-label="Buscar documentos" className={cn(fieldCls, "w-full pl-11")} />
                </label>
                {runId && (
                  <>
                    <InformeButton tone="field" label="Informe" />
                    {/* Provisional: la exportación de la revisión humana vivía en la antigua página de Trazabilidad. */}
                    <button
                      onClick={() => exportReviews(trace.findings, reviews, runId)}
                      disabled={!nReviews}
                      title={nReviews ? "Descargar CSV aparte con la revisión humana (no modifica respuestas.csv)" : "Todavía no has revisado ningún punto"}
                      className={fieldBtn}
                    >
                      <Download aria-hidden /> Revisión humana ({nReviews})
                    </button>
                  </>
                )}
              </div>
            )
          }
        >
          {!trace ? (
            <EmptyHint title={loading ? "Cargando…" : "Sin resultados"}>{loading ? null : "Los documentos aparecen aquí cuando termina una auditoría."}</EmptyHint>
          ) : (
            <>
              {versions === null && <p className="mt-3 text-[14px] text-warn">No se pudieron leer las versiones (out/extraction/docs/).</p>}

              <div>
                {!groups.length && <p className="py-14 text-center text-[16px] text-muted-foreground">Ningún documento coincide.</p>}
                {groups.length > 0 && (
                  <div className="mb-1 flex items-center justify-between text-[14px] text-muted-foreground">
                    <span>
                      {groups.length} {groups.length === 1 ? "carpeta" : "carpetas"}
                    </span>
                    <button onClick={() => setOpenFams(allOpen ? new Set() : new Set(groups.map(([f]) => f)))} className="cursor-pointer rounded-full px-3 py-1.5 font-medium text-primary hover:bg-surface">
                      {allOpen ? "Plegar todo" : "Desplegar todo"}
                    </button>
                  </div>
                )}
                <div className="border-t border-border">
                  {groups.map(([family, docs]) => {
                    const isOpen = openFams.has(family);
                    const nDef = docs.reduce((a, d) => a + d.n_defecto, 0);
                    const nNoVig = docs.filter((d) => stateOf(d.doc_code) === "no_vigente").length;
                    return (
                      <section key={family} className={cn("overflow-hidden border transition-[border-color,box-shadow,border-radius] duration-300", isOpen ? "rounded-2xl border-primary/20 bg-card shadow-[0_6px_24px_-12px_rgba(10,35,90,0.35)]" : "border-transparent border-b-border")} aria-label={familyName(family)}>
                        <h2>
                          <button
                            onClick={() => toggleFam(family)}
                            aria-expanded={isOpen}
                            aria-controls={`fam-${family}`}
                            className={cn("flex w-full cursor-pointer items-center gap-3 px-5 py-3.5 text-left transition-colors focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-ring", isOpen ? "bg-primary/[0.06] hover:bg-primary/[0.09]" : "hover:bg-surface/60")}
                          >
                            <ChevronDown className={cn("size-[18px] shrink-0 text-primary transition-transform duration-300", !isOpen && "-rotate-90")} aria-hidden />
                            <span className="shrink-0 text-[17px] font-semibold text-primary">{familyName(family)}</span>
                            <span className="min-w-0 flex-1 truncate text-[14.5px] font-normal text-muted-foreground">
                              {docs.length} {docs.length === 1 ? "documento" : "documentos"}
                            </span>
                            <span className="flex shrink-0 items-center gap-2 pr-1 text-[14px] tabular">
                              {nDef > 0 && <span className="font-medium text-bad">{nDef} {nDef === 1 ? "defecto" : "defectos"}</span>}
                              {nDef > 0 && nNoVig > 0 && <span className="text-subtle" aria-hidden>·</span>}
                              {nNoVig > 0 && <span className="font-medium text-warn">{nNoVig} no {nNoVig === 1 ? "vigente" : "vigentes"}</span>}
                            </span>
                          </button>
                        </h2>
                        <div id={`fam-${family}`} className={cn("grid transition-[grid-template-rows] duration-300 ease-out motion-reduce:transition-none", isOpen ? "grid-rows-[1fr]" : "grid-rows-[0fr]")}>
                          <div className="min-h-0 overflow-hidden" inert={!isOpen}>
                            <ul className="px-5">
                              {docs.map((d) => {
                                const v = versions?.get(d.doc_code);
                                const vig = v?.vigencia.version_vigente;
                                const st = stateOf(d.doc_code);
                                return (
                                  <li key={d.doc_code}>
                                    <button
                                      onClick={() => setOpen(d.doc_code)}
                                      className="group grid w-full cursor-pointer grid-cols-[minmax(0,1fr)_90px_minmax(0,230px)_130px_24px] items-center gap-x-5 border-t border-border/70 py-3.5 pl-[30px] text-left transition-colors hover:bg-surface/60"
                                    >
                                      <span className="min-w-0">
                                        <span className="block truncate text-[16px] font-medium text-foreground">{d.doc_code}</span>
                                        {d.error ? (
                                          <span className="mt-1 flex items-center gap-1.5 text-[14px] text-warn" title={d.error}>
                                            <TriangleAlert className="size-4" aria-hidden /> Error al leer el documento
                                          </span>
                                        ) : (
                                          <span className="mt-1 block truncate text-[14px] text-muted-foreground">{v?.title || familyName(family)}</span>
                                        )}
                                      </span>
                                      <span className="text-[15px] font-semibold text-primary tabular">{v?.version ? `v${v.version}` : "—"}</span>
                                      <span className="flex min-w-0 flex-col items-start gap-1">
                                        <VersionPill d={v} />
                                        {st === "no_vigente" && vig && vig !== v?.version && <span className="truncate text-[13px] text-warn">vigente: v{vig}</span>}
                                      </span>
                                      <span className="text-[15px] tabular">
                                        {d.n_defecto > 0 ? (
                                          <span className="font-semibold text-bad">
                                            {d.n_defecto} {d.n_defecto === 1 ? "defecto" : "defectos"}
                                          </span>
                                        ) : (
                                          <span className="text-muted-foreground">Sin defectos</span>
                                        )}
                                      </span>
                                      <ChevronRight className="size-5 text-steel transition-transform group-hover:translate-x-0.5 group-hover:text-primary" aria-hidden />
                                    </button>
                                  </li>
                                );
                              })}
                            </ul>
                          </div>
                        </div>
                      </section>
                    );
                  })}
                </div>
              </div>
            </>
          )}
        </Card>
      </div>

      {versions && (
        <DocVersionDialog
          doc={openDoc}
          versions={versions}
          findings={openRun ? { defecto: openRun.n_defecto, revisar: openRun.n_revisar } : null}
          onClose={() => setOpen(null)}
          onOpenDoc={(code) => setOpen(code)}
        />
      )}
    </>
  );
}
