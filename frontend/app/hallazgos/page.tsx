"use client";

/**
 * Hallazgos (operario): pestañas por estado, búsqueda y filtro de tipo; lista agrupada por documento.
 * ?estado= · ?tipo= · ?documento= filtran (?q= rellena la búsqueda); ?h=<finding_id> abre su trazabilidad.
 */
import { Suspense, useCallback, useEffect, useMemo, useState } from "react";
import { usePathname, useRouter, useSearchParams } from "next/navigation";
import { Check, ChevronDown, ChevronRight, CircleHelp, Search, X, type LucideIcon } from "lucide-react";
import { useData } from "@/lib/data-context";
import { countStatuses, enrichFindings, searchableText, sortFindings, type FindingRow } from "@/lib/findings";
import { useReviews, reviewKey, MARK_LABEL, type Mark } from "@/lib/review-store";
import { TIPOS, type Status } from "@/lib/schema";
import { cn } from "@/lib/utils";
import { FindingWorkspace } from "@/components/nimbus/finding-workspace";
import { ClauseLabel, Where } from "@/components/nimbus/location";
import { useDocVersions } from "@/lib/use-doc-versions";
import { BandTabs, Card, EmptyHint, PageBand, StatusPill, Tag, fieldCls } from "@/components/nimbus/ui";

const keyOf = (f: FindingRow) => f.finding_id || `i${f.idx}`;

/**
 * Dictamen humano en la fila: icono + nombre en texto de color, a la izquierda del estado, sin fondo ni
 * etiqueta. Mismos colores e iconos que los botones del popup (trace-compact.tsx).
 */
const MARK_ICON: Record<Mark, { Icon: LucideIcon; cls: string }> = {
  acuerdo: { Icon: Check, cls: "text-[#3f6600]" },
  desacuerdo: { Icon: X, cls: "text-[#c4001f]" },
  duda: { Icon: CircleHelp, cls: "text-accent" },
};

function Hallazgos() {
  const { trace, loading } = useData();
  const { reviews } = useReviews();
  const versions = useDocVersions();
  const params = useSearchParams();
  const router = useRouter();
  const pathname = usePathname();
  const estado = (params.get("estado") ?? "") as Status | "";
  const tipo = params.get("tipo") ?? "";
  const documento = params.get("documento") ?? "";
  const [q, setQ] = useState(params.get("q") ?? "");
  const h = params.get("h");

  const set = useCallback(
    (patch: Record<string, string | null>) => {
      const next = new URLSearchParams(params.toString());
      for (const [k, v] of Object.entries(patch)) {
        if (v) next.set(k, v);
        else next.delete(k);
      }
      const s = next.toString();
      router.replace(s ? `${pathname}?${s}` : pathname, { scroll: false });
    },
    [params, router, pathname],
  );

  const all = useMemo(() => (trace ? sortFindings(enrichFindings(trace)) : []), [trace]);
  const base = useMemo(() => {
    const t = q.trim().toLowerCase();
    return all.filter((f) => (!documento || f.documento === documento) && (!tipo || f.tipo === tipo) && (!t || searchableText(f).includes(t)));
  }, [all, documento, tipo, q]);
  const counts = countStatuses(base);
  const list = useMemo(() => base.filter((f) => !estado || f.status === estado), [base, estado]);
  const groups = useMemo(() => {
    const m = new Map<string, FindingRow[]>();
    for (const f of [...list].sort((a, b) => a.documento.localeCompare(b.documento, "es"))) m.set(f.documento, [...(m.get(f.documento) ?? []), f]);
    return [...m.entries()];
  }, [list]);
  const flat = useMemo(() => groups.flatMap(([, fs]) => fs), [groups]);
  const selected = h ? (all.find((f) => keyOf(f) === h) ?? null) : null;
  // Documentos desplegados. Al buscar o filtrar por documento se despliegan los que tienen resultados; el documento del
  // hallazgo abierto también (para que al cerrar el popup siga visible).
  const [openDocs, setOpenDocs] = useState<Set<string>>(new Set());
  const searching = !!documento || q.trim().length >= 2;
  useEffect(() => {
    if (searching) setOpenDocs(new Set(groups.map(([d]) => d)));
  }, [searching, groups]);
  useEffect(() => {
    const d = selected?.documento;
    if (d) setOpenDocs((prev) => (prev.has(d) ? prev : new Set(prev).add(d)));
  }, [selected?.documento]);
  const toggleDoc = (d: string) =>
    setOpenDocs((prev) => {
      const n = new Set(prev);
      if (n.has(d)) n.delete(d);
      else n.add(d);
      return n;
    });
  const allOpen = groups.length > 0 && groups.every(([d]) => openDocs.has(d));
  // Rendimiento: las filas de un documento solo se montan cuando se despliega por primera vez (con 277 hallazgos, montarlos
  // todos plegados retrasaba cada entrada en la página). Después siguen montadas para que el plegado se anime. La primera
  // vez se pinta plegado y, en el siguiente fotograma, se despliega: así también se anima.
  const [mounted, setMounted] = useState<Set<string>>(new Set());
  useEffect(() => {
    setMounted((prev) => {
      const missing = [...openDocs].filter((d) => !prev.has(d));
      return missing.length ? new Set([...prev, ...missing]) : prev;
    });
  }, [openDocs]);
  const pos = selected ? flat.indexOf(selected) : -1;

  return (
    <>
      <PageBand
        title={documento ? documento : "Revisión"}
        subtitle={trace ? ((n) => `${n} ${n === 1 ? "documento" : "documentos"}`)(new Set(base.map((f) => f.documento)).size) : loading ? "Cargando…" : "Sin resultados todavía"}
      >
        {trace && (
          <BandTabs<Status | "">
            value={estado}
            onChange={(v) => set({ estado: v || null })}
            items={[
              { v: "", label: "Todos", n: counts.total },
              { v: "defecto", label: "Defectos", n: counts.defecto },
              { v: "revisar", label: "A revisar", n: counts.revisar },
              { v: "descartado", label: "Descartados", n: counts.descartado },
            ]}
          />
        )}
      </PageBand>

      <div className="mt-1.5">
        <Card
          toolbar={
            trace && (
              <>
              <div className="flex flex-col gap-3 sm:flex-row">
                <label className="relative flex-1">
                  <Search className="pointer-events-none absolute left-4 top-1/2 size-4 -translate-y-1/2 text-subtle" aria-hidden />
                  <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Buscar documento, ubicación, cláusula o texto" aria-label="Buscar puntos" className={cn(fieldCls, "w-full pl-11")} />
                </label>
                <select value={tipo} onChange={(e) => set({ tipo: e.target.value || null })} aria-label="Tipo de punto" className={cn(fieldCls, "cursor-pointer sm:w-[260px]")}>
                  <option value="">Todos los tipos</option>
                  {TIPOS.map((t) => (
                    <option key={t} value={t}>
                      {t}
                    </option>
                  ))}
                </select>
              </div>
              {documento && (
                <button onClick={() => set({ documento: null })} className="mt-3 inline-flex cursor-pointer items-center gap-2 rounded-full bg-white px-4 py-2 text-[14px] font-medium text-primary shadow-[0_1px_2px_rgba(0,32,91,0.08)] hover:bg-accent-soft">
                  Solo {documento} <X className="size-4" aria-label="Quitar filtro" />
                </button>
              )}
              </>
            )
          }
        >
          {!trace ? (
            <EmptyHint title={loading ? "Cargando…" : "Sin resultados"}>{loading ? null : "Cuando termine una auditoría, sus puntos aparecerán aquí."}</EmptyHint>
          ) : (
            <>
              <div>
                {!groups.length && <p className="py-14 text-center text-[16px] text-muted-foreground">Ningún punto coincide.</p>}
                {groups.length > 0 && (
                  <div className="mb-1 flex items-center justify-between text-[14px] text-muted-foreground">
                    <span>
                      {groups.length} {groups.length === 1 ? "documento" : "documentos"}
                    </span>
                    <button onClick={() => setOpenDocs(allOpen ? new Set() : new Set(groups.map(([d]) => d)))} className="cursor-pointer rounded-full px-3 py-1.5 font-medium text-primary hover:bg-surface">
                      {allOpen ? "Plegar todo" : "Desplegar todo"}
                    </button>
                  </div>
                )}
                <div className="border-t border-border">
                  {groups.map(([doc, fs]) => {
                    const open = openDocs.has(doc);
                    const rows = open || mounted.has(doc); // filas en el DOM
                    const shown = open && mounted.has(doc); // desplegado (un fotograma después de montarlas)
                    const n = countStatuses(fs);
                    const title = versions?.get(doc)?.title;
                    return (
                      <section key={doc} className={cn("transition-all duration-300", open ? "my-3 overflow-hidden rounded-2xl border border-primary/20 bg-card shadow-[0_6px_24px_-12px_rgba(10,35,90,0.35)]" : "border-b border-border")} aria-label={doc}>
                        <h2>
                          <button
                            onClick={() => toggleDoc(doc)}
                            aria-expanded={open}
                            aria-controls={`docs-${doc}`}
                            className={cn("flex w-full cursor-pointer items-center gap-3 py-3.5 text-left transition-colors", open ? "bg-primary/[0.06] px-4 hover:bg-primary/[0.09]" : "px-1 hover:bg-surface/60")}
                          >
                            <ChevronDown className={cn("size-[18px] shrink-0 text-primary transition-transform duration-300", !open && "-rotate-90")} aria-hidden />
                            <span className="shrink-0 text-[17px] font-semibold text-primary">{doc}</span>
                            {title && <span className="min-w-0 flex-1 truncate text-[14.5px] font-normal text-muted-foreground">{title}</span>}
                            {!title && <span className="flex-1" />}
                            <span className="flex shrink-0 items-center gap-2 text-[13.5px]">
                              {n.defecto > 0 && <span className="rounded-full bg-bad/10 px-3 py-1 font-semibold text-bad">{n.defecto} {n.defecto === 1 ? "defecto" : "defectos"}</span>}
                              {n.revisar > 0 && <span className="rounded-full bg-warn/10 px-3 py-1 font-semibold text-warn">{n.revisar} a revisar</span>}
                              {n.descartado > 0 && <span className="rounded-full bg-muted px-3 py-1 text-muted-foreground">{n.descartado} {n.descartado === 1 ? "descartado" : "descartados"}</span>}
                            </span>
                          </button>
                        </h2>
                        <div id={`docs-${doc}`} className={cn("grid transition-[grid-template-rows] duration-300 ease-out motion-reduce:transition-none", shown ? "grid-rows-[1fr]" : "grid-rows-[0fr]")}>
                          <div className="min-h-0 overflow-hidden" inert={!open}>
                            {rows && (
                            <ul className="px-4">
                              {fs.map((f) => {
                                const r = reviews[reviewKey(f)];
                                const m = r ? MARK_ICON[r.mark] : null;
                                return (
                                  <li key={f.idx}>
                                    <button
                                      onClick={() => set({ h: keyOf(f) })}
                                      className="group grid w-full cursor-pointer grid-cols-[minmax(0,1.6fr)_minmax(0,1fr)_130px_170px_110px_20px] items-center gap-x-5 border-t border-border/70 py-3 pl-[30px] text-left transition-colors hover:bg-surface/60"
                                    >
                                      <Where ubicacion={f.ubicacion} inline itemClass="text-[16px]" />
                                      <span className="min-w-0 text-[14.5px] text-foreground/80">{f.tipo}</span>
                                      <ClauseLabel code={f.clausula} />
                                      <span className="min-w-0">
                                        {r && m && (
                                          <span className={cn("inline-flex items-center gap-1.5 whitespace-nowrap text-[14px] font-medium", m.cls)}>
                                            <m.Icon className="size-4 shrink-0" strokeWidth={2.5} aria-hidden />
                                            <span className="sr-only">Dictamen: </span>
                                            {MARK_LABEL[r.mark]}
                                          </span>
                                        )}
                                      </span>
                                      <StatusPill status={f.status} />
                                      <ChevronRight className="size-5 text-steel transition-transform group-hover:translate-x-0.5 group-hover:text-primary" aria-hidden />
                                    </button>
                                  </li>
                                );
                              })}
                            </ul>
                            )}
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

      <FindingWorkspace
        f={selected}
        onClose={() => set({ h: null })}
        nav={
          pos >= 0
            ? {
                pos: pos + 1,
                total: flat.length,
                onPrev: () => flat[pos - 1] && set({ h: keyOf(flat[pos - 1]) }),
                onNext: () => flat[pos + 1] && set({ h: keyOf(flat[pos + 1]) }),
              }
            : undefined
        }
      />
    </>
  );
}

export default function Page() {
  return (
    <Suspense>
      <Hallazgos />
    </Suspense>
  );
}
