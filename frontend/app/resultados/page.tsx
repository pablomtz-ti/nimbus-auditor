"use client";

import { Suspense, useEffect, useMemo, useState, type KeyboardEvent } from "react";
import { useSearchParams } from "next/navigation";
import { ChevronDown, Download, FileSpreadsheet, FolderTree, ListChecks, MessageSquareWarning, MousePointerClick, Rows3, Search, SlidersHorizontal, ThumbsDown, ThumbsUp, X } from "lucide-react";
import { SectionTabs } from "@/components/section-tabs";
import { CsvViewer } from "@/components/csv-viewer";
import { DataGate, PageHeader } from "@/components/data-gate";
import { Button, Input, Label, NativeSelect, Panel } from "@/components/ui/primitives";
import { Sheet, SheetContent, SheetTitle } from "@/components/ui/sheet";
import { StatusBadge } from "@/components/status";
import { FindingDetailBody } from "@/components/finding-detail";
import { CANAL_LABEL, STATUSES, type AuditTrace, type Status } from "@/lib/schema";
import { countStatuses, enrichFindings, searchableText, sortFindings, uniqueSorted, type FindingRow } from "@/lib/findings";
import { withSrc } from "@/lib/api";
import { useData } from "@/lib/data-context";
import { useMediaQuery } from "@/lib/use-media";
import { MARK_LABEL, exportReviews, reviewKey, useReviews, type Mark } from "@/lib/review-store";
import { cn } from "@/lib/utils";

type Filters = { status: "" | Status; documento: string; family: string; tipo: string; clausula: string; canal: string; review: string; q: string };
const EMPTY: Filters = { status: "", documento: "", family: "", tipo: "", clausula: "", canal: "", review: "", q: "" };

function exportCsv(rows: FindingRow[], name: string) {
  const cols = ["documento", "ubicacion", "tipo", "clausula", "justificacion", "status", "family", "canal", "confidence", "evidence_page", "evidence_quote", "finding_id"] as const;
  const esc = (v: unknown) => `"${String(v ?? "").replace(/"/g, '""')}"`;
  const BOM = String.fromCharCode(0xfeff); // Excel reconoce UTF-8
  const text = BOM + [cols.join(","), ...rows.map((r) => cols.map((c) => esc(r[c])).join(","))].join("\n");
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([text], { type: "text/csv;charset=utf-8" }));
  a.download = name;
  a.click();
  URL.revokeObjectURL(a.href);
}

function StatusTabs({ value, onChange, counts }: { value: Filters["status"]; onChange: (s: Filters["status"]) => void; counts: Record<Status | "total", number> }) {
  const tabs: { v: Filters["status"]; label: string; n: number }[] = [
    { v: "", label: "Todos", n: counts.total },
    ...STATUSES.map((s) => ({ v: s, label: s === "defecto" ? "Defectos" : s === "revisar" ? "A revisar" : "Descartados", n: counts[s] })),
  ];
  return (
    <div role="tablist" aria-label="Estado" className="flex gap-1 overflow-x-auto border-b border-border px-3">
      {tabs.map((t) => (
        <button
          key={t.v || "all"}
          role="tab"
          aria-selected={value === t.v}
          onClick={() => onChange(t.v)}
          className={cn(
            "-mb-px shrink-0 cursor-pointer border-b-2 px-3 py-3 text-[14px] transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring",
            value === t.v ? "border-b-primary font-semibold text-primary" : "border-b-transparent text-muted-foreground hover:text-foreground",
          )}
        >
          {t.label} <span className={cn("ml-1 rounded-full px-1.5 py-px text-[12px] tabular", value === t.v ? "bg-primary text-primary-foreground" : "bg-muted text-muted-foreground")}>{t.n}</span>
        </button>
      ))}
    </div>
  );
}

const MARK_ICON = { acuerdo: ThumbsUp, desacuerdo: ThumbsDown, duda: MessageSquareWarning } as const;

function ReviewIcon({ f }: { f: FindingRow }) {
  const { reviews } = useReviews();
  const r = reviews[reviewKey(f)];
  if (!r) return null;
  const Icon = MARK_ICON[r.mark];
  return <Icon className="ml-1.5 inline size-3.5 text-accent" aria-label={`Revisado: ${MARK_LABEL[r.mark]}`} />;
}

function Findings({ trace }: { trace: AuditTrace }) {
  const params = useSearchParams();
  const { source, csv } = useData();
  const { reviews, setRun } = useReviews();
  const wide = useMediaQuery("(min-width: 1280px)");
  const all = useMemo(() => enrichFindings(trace), [trace]);
  useEffect(() => setRun(`${source}-${trace.run_id}`), [setRun, source, trace.run_id]);

  // Fila de respuestas.csv de cada hallazgo (igualdad exacta de las cinco columnas oficiales).
  const csvRow = useMemo(() => {
    const m = new Map<number, number>();
    if (source === "demo" || !csv?.ok) return null;
    const used = new Set<number>();
    for (const f of all) {
      const i = csv.rows.findIndex(
        (r, j) => !used.has(j) && r.documento === f.documento && r.ubicacion === f.ubicacion && r.tipo === f.tipo && r.clausula === f.clausula && r.justificacion === f.justificacion,
      );
      if (i >= 0) {
        used.add(i);
        m.set(f.idx, i + 1);
      }
    }
    return m;
  }, [all, csv, source]);

  const st = params.get("status");
  const [flt, setFlt] = useState<Filters>({
    ...EMPTY,
    status: STATUSES.includes(st as Status) ? (st as Status) : "",
    documento: params.get("documento") ?? "",
    tipo: params.get("tipo") ?? "",
    clausula: params.get("clausula") ?? "",
    family: params.get("familia") ?? "",
  });
  const [more, setMore] = useState(!!params.get("familia"));
  const [view, setView] = useState<"tabla" | "documentos">(params.get("vista") === "documentos" ? "documentos" : "tabla");
  const [openDocs, setOpenDocs] = useState<Set<string>>(new Set());
  const [selIdx, setSelIdx] = useState<number | null>(null);

  const opts = useMemo(
    () => ({
      documento: uniqueSorted(all.map((f) => f.documento)),
      family: uniqueSorted(all.map((f) => f.family)),
      tipo: uniqueSorted(all.map((f) => f.tipo)),
      clausula: uniqueSorted(all.map((f) => f.clausula)),
      canal: uniqueSorted(all.map((f) => f.canal)),
    }),
    [all],
  );

  // Filtros sin el de estado (las pestañas muestran recuentos sobre el resto de filtros).
  const base = useMemo(() => {
    const q = flt.q.trim().toLowerCase();
    return all.filter((f) => {
      const r = reviews[reviewKey(f)];
      return (
        (!flt.documento || f.documento === flt.documento) &&
        (!flt.family || f.family === flt.family) &&
        (!flt.tipo || f.tipo === flt.tipo) &&
        (!flt.clausula || f.clausula === flt.clausula) &&
        (!flt.canal || f.canal === flt.canal) &&
        (!flt.review || (flt.review === "sin" ? !r : r?.mark === flt.review)) &&
        (!q || searchableText(f).includes(q))
      );
    });
  }, [all, reviews, flt.documento, flt.family, flt.tipo, flt.clausula, flt.canal, flt.review, flt.q]);
  const counts = countStatuses(base);
  const list = useMemo(() => sortFindings(base.filter((f) => !flt.status || f.status === flt.status)), [base, flt.status]);
  const selected = list.find((f) => f.idx === selIdx) ?? null;
  const pos = selected ? list.indexOf(selected) : -1;
  const uniformConf = new Set(list.map((f) => f.confidence)).size <= 1;
  const reviewedCount = all.filter((f) => reviews[reviewKey(f)]).length;
  const byDoc = useMemo(() => {
    const m = new Map<string, FindingRow[]>();
    for (const f of list) m.set(f.documento, [...(m.get(f.documento) ?? []), f]);
    return [...m.entries()];
  }, [list]);

  // En escritorio, el panel de detalle siempre muestra algo si hay resultados.
  useEffect(() => {
    if (wide && list.length && !list.some((f) => f.idx === selIdx)) setSelIdx(list[0].idx);
  }, [wide, list, selIdx]);

  const go = (delta: number) => {
    const next = list[pos + delta];
    if (!next) return;
    setSelIdx(next.idx);
    if (view === "documentos") setOpenDocs((o) => new Set(o).add(next.documento));
    requestAnimationFrame(() => document.querySelector<HTMLElement>(`[data-idx="${next.idx}"]`)?.scrollIntoView({ block: "nearest" }));
  };
  const nav = selected ? { pos: pos + 1, total: list.length, onPrev: () => go(-1), onNext: () => go(1) } : undefined;

  const set = (k: keyof Filters) => (e: { target: { value: string } }) => setFlt((s) => ({ ...s, [k]: e.target.value }));
  const active = Object.entries(flt).some(([k, v]) => k !== "status" && v);

  const onKey = (e: KeyboardEvent) => {
    if (e.key !== "ArrowDown" && e.key !== "ArrowUp") return;
    e.preventDefault();
    go(e.key === "ArrowDown" ? 1 : -1);
  };

  type Sel = [keyof Filters, string, string[], (v: string) => string];
  const primary: Sel[] = [
    ["documento", "Documento", opts.documento, (v) => v],
    ["tipo", "Tipo de defecto", opts.tipo, (v) => v],
    ["clausula", "Cláusula", opts.clausula, (v) => v],
  ];
  const secondary: Sel[] = [
    ["family", "Familia documental", opts.family, (v) => v],
    ["canal", "Canal", opts.canal, (v) => CANAL_LABEL[v as keyof typeof CANAL_LABEL] ?? v],
    ["review", "Tu revisión", ["sin", "acuerdo", "desacuerdo", "duda"], (v) => (v === "sin" ? "Sin revisar" : MARK_LABEL[v as Mark])],
  ];
  const hiddenActive = secondary.filter(([k]) => flt[k]).length;
  const chips: [keyof Filters, string][] = [
    ...[...primary, ...secondary].filter(([k]) => flt[k]).map(([k, label, , fmt]) => [k, `${label}: ${fmt(flt[k])}`] as [keyof Filters, string]),
    ...(flt.q ? ([["q", `Texto: «${flt.q}»`]] as [keyof Filters, string][]) : []),
  ];

  const selectBox = ([k, label, values, fmt]: Sel) => (
    <div key={k}>
      <Label htmlFor={`f-${k}`}>{label}</Label>
      <NativeSelect id={`f-${k}`} value={flt[k]} onChange={set(k)}>
        <option value="">Todos</option>
        {values.map((v) => (
          <option key={v} value={v}>
            {fmt(v)}
          </option>
        ))}
      </NativeSelect>
    </div>
  );

  const row = (f: FindingRow) => (
    <tr key={f.idx} data-idx={f.idx} data-interactive aria-selected={f.idx === selIdx} onClick={() => setSelIdx(f.idx)}>
      {view === "tabla" && <td className="whitespace-nowrap font-medium">{f.documento}</td>}
      <td className="min-w-[130px] max-w-[280px] font-medium text-primary">
        {f.ubicacion}
        <ReviewIcon f={f} />
      </td>
      <td className="min-w-[110px]">{f.tipo}</td>
      <td className="whitespace-nowrap font-mono text-[12.5px]">{f.clausula}</td>
      <td className="whitespace-nowrap">
        <StatusBadge status={f.status} />
        {csvRow?.get(f.idx) && <div className="mt-1 text-[12px] text-muted-foreground">CSV · fila {csvRow.get(f.idx)}</div>}
      </td>
      {!uniformConf && <td className="num">{Math.round(f.confidence * 100)} %</td>}
    </tr>
  );

  const head = (
    <thead>
      <tr>
        {view === "tabla" && <th scope="col">Documento</th>}
        <th scope="col">Ubicación</th>
        <th scope="col">Tipo</th>
        <th scope="col">Cláusula</th>
        <th scope="col">Estado</th>
        {!uniformConf && (
          <th scope="col" className="num">
            Conf.
          </th>
        )}
      </tr>
    </thead>
  );

  const toggleDoc = (doc: string) =>
    setOpenDocs((o) => {
      const x = new Set(o);
      if (x.has(doc)) x.delete(doc);
      else x.add(doc);
      return x;
    });

  return (
    <>
      <Panel>
        <StatusTabs value={flt.status} onChange={(s) => setFlt((x) => ({ ...x, status: s }))} counts={counts} />
        <div className="grid grid-cols-2 gap-3 px-5 py-4 md:grid-cols-4 xl:grid-cols-[minmax(0,1.3fr)_repeat(3,minmax(0,1fr))_auto] xl:items-end">
          <div className="col-span-2 md:col-span-4 xl:col-span-1">
            <Label htmlFor="q">Buscar</Label>
            <div className="relative">
              <Search className="pointer-events-none absolute left-2.5 top-1/2 size-4 -translate-y-1/2 text-subtle" aria-hidden />
              <Input id="q" value={flt.q} onChange={set("q")} placeholder="ID, texto o cita" className="pl-8" />
            </div>
          </div>
          {primary.map(selectBox)}
          <Button variant="outline" onClick={() => setMore((m) => !m)} aria-expanded={more} className="col-span-2 self-end md:col-span-1">
            <SlidersHorizontal aria-hidden /> Más filtros{hiddenActive ? ` (${hiddenActive})` : ""}
          </Button>
          {more && <div className="col-span-2 grid gap-3 md:col-span-4 md:grid-cols-3 xl:col-span-5">{secondary.map(selectBox)}</div>}
        </div>
        <div className="flex flex-wrap items-center gap-2 border-t border-border px-5 py-2.5">
          <p className="mr-1 text-[13px] text-muted-foreground" aria-live="polite">
            <span className="font-semibold text-foreground">{list.length}</span> de {all.length} puntos
          </p>
          {chips.map(([k, text]) => (
            <button
              key={k}
              onClick={() => setFlt((x) => ({ ...x, [k]: "" }))}
              className="inline-flex cursor-pointer items-center gap-1 rounded-[3px] border border-primary/15 bg-accent-soft px-2.5 py-0.5 text-[12.5px] text-primary transition-colors hover:border-primary/40"
              aria-label={`Quitar filtro ${text}`}
            >
              {text}
              <X className="size-3" aria-hidden />
            </button>
          ))}
          {active && (
            <Button variant="ghost" size="sm" onClick={() => setFlt((s) => ({ ...EMPTY, status: s.status }))}>
              Limpiar filtros
            </Button>
          )}
          <div className="ml-auto flex flex-wrap items-center gap-2">
            <div role="radiogroup" aria-label="Vista" className="inline-flex rounded-[3px] border border-border-strong p-0.5">
              {(
                [
                  ["tabla", "Tabla", Rows3],
                  ["documentos", "Por documento", FolderTree],
                ] as const
              ).map(([v, label, Icon]) => (
                <button
                  key={v}
                  role="radio"
                  aria-checked={view === v}
                  onClick={() => setView(v)}
                  className={cn(
                    "inline-flex cursor-pointer items-center gap-1.5 rounded-[2px] px-2.5 py-1 text-[13px] transition-colors",
                    view === v ? "bg-primary text-white" : "text-muted-foreground hover:text-primary",
                  )}
                >
                  <Icon className="size-3.5" aria-hidden /> {label}
                </button>
              ))}
            </div>
            <Button
              variant="ghost"
              size="sm"
              disabled={!reviewedCount}
              onClick={() => exportReviews(all, reviews, trace.run_id)}
              title="CSV aparte con tus marcas de revisión. No modifica respuestas.csv."
            >
              <Download aria-hidden /> Exportar revisión ({reviewedCount})
            </Button>
            <Button
              variant="ghost"
              size="sm"
              disabled={!list.length}
              onClick={() => exportCsv(list, `puntos_${trace.run_id}${source === "demo" ? "_DEMO" : ""}.csv`)}
              title="Exporta la vista filtrada. No sustituye a respuestas.csv."
            >
              <Download aria-hidden /> Exportar vista
            </Button>
          </div>
        </div>
      </Panel>

      <div className="grid items-start gap-5 xl:grid-cols-[minmax(0,1fr)_420px] 2xl:grid-cols-[minmax(0,1fr)_480px]">
        <Panel className="overflow-hidden">
          {!all.length ? (
            <p className="px-4 py-10 text-center text-[13px] text-muted-foreground">Esta ejecución no contiene puntos.</p>
          ) : !list.length ? (
            <p className="px-4 py-10 text-center text-[13px] text-muted-foreground">Ningún punto coincide con los filtros.</p>
          ) : view === "tabla" ? (
            <>
              <div className="hidden max-h-[calc(100dvh-300px)] min-h-[320px] overflow-auto md:block" tabIndex={0} onKeyDown={onKey} aria-label="Tabla de puntos; flechas para navegar">
                <table className="data-table">
                  <caption className="sr-only">Puntos filtrados</caption>
                  {head}
                  <tbody>{list.map(row)}</tbody>
                </table>
              </div>
              <ul className="divide-y divide-border md:hidden">
                {list.map((f) => (
                  <li key={f.idx}>
                    <button onClick={() => setSelIdx(f.idx)} className="w-full cursor-pointer px-4 py-3 text-left focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring">
                      <div className="flex items-center justify-between gap-2">
                        <span className="font-medium">{f.documento}</span>
                        <StatusBadge status={f.status} />
                      </div>
                      <div className="mt-0.5 text-[13.5px] font-medium text-primary">
                        {f.ubicacion}
                        <ReviewIcon f={f} />
                      </div>
                      <div className="mt-1 text-[12.5px] text-muted-foreground">
                        {f.tipo} · <span className="font-mono">{f.clausula}</span>
                      </div>
                    </button>
                  </li>
                ))}
              </ul>
            </>
          ) : (
            <ul className="max-h-[calc(100dvh-300px)] min-h-[320px] divide-y divide-border overflow-auto" tabIndex={0} onKeyDown={onKey} aria-label="Puntos por documento">
              {byDoc.map(([doc, items]) => {
                const isOpen = openDocs.has(doc);
                const c = countStatuses(items);
                return (
                  <li key={doc}>
                    <button
                      onClick={() => toggleDoc(doc)}
                      aria-expanded={isOpen}
                      className="flex w-full cursor-pointer flex-wrap items-center gap-x-3 gap-y-1 px-5 py-3 text-left hover:bg-muted/40 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring"
                    >
                      <ChevronDown className={cn("size-4 shrink-0 text-muted-foreground transition-transform", !isOpen && "-rotate-90")} aria-hidden />
                      <span className="min-w-0 flex-1 font-semibold">{doc}</span>
                      <span className="flex gap-3 text-[13px] text-muted-foreground">
                        {c.defecto > 0 && <span className="font-medium text-bad">{c.defecto} defectos</span>}
                        {c.revisar > 0 && <span className="font-medium text-warn">{c.revisar} a revisar</span>}
                        {c.descartado > 0 && <span>{c.descartado} descartados</span>}
                      </span>
                    </button>
                    {isOpen && (
                      <div className="overflow-x-auto border-t border-border bg-[#fcfdfe]">
                        <table className="data-table">
                          {head}
                          <tbody>{items.map(row)}</tbody>
                        </table>
                      </div>
                    )}
                  </li>
                );
              })}
            </ul>
          )}
        </Panel>

        {wide && (
          <Panel className="sticky top-[110px] max-h-[calc(100dvh-130px)] overflow-y-auto">
            {selected ? (
              <FindingDetailBody f={selected} nav={nav} />
            ) : (
              <div className="flex flex-col items-center gap-2 px-6 py-16 text-center text-[13px] text-muted-foreground">
                <MousePointerClick className="size-5 text-subtle" aria-hidden />
                Selecciona un punto para ver su evidencia.
              </div>
            )}
          </Panel>
        )}
      </div>

      {!wide && (
        <Sheet open={!!selected} onOpenChange={(o) => !o && setSelIdx(null)}>
          <SheetContent aria-describedby={undefined} className="overflow-y-auto pt-8">
            <SheetTitle className="sr-only">Detalle del punto</SheetTitle>
            {selected && <FindingDetailBody f={selected} nav={nav} />}
          </SheetContent>
        </Sheet>
      )}
    </>
  );
}

function HallazgosTab() {
  return (
    <DataGate>
      {(t) => (
        <Suspense>
          <Findings key={t.run_id} trace={t} />
        </Suspense>
      )}
    </DataGate>
  );
}

export default function Page() {
  const { source } = useData();
  return (
    <>
      <PageHeader
        eyebrow="Resultados"
        title="Puntos y evidencia"
        description="Cada punto con su veredicto, el documento y la ubicación exacta, la evidencia citada y la cláusula de Part-IS. Solo los defectos figuran en respuestas.csv; los casos a revisar necesitan criterio humano."
        actions={
          source !== "demo" && (
            <Button asChild variant="outline">
              <a href={withSrc("/api/csv", source)} download={source === "prueba" ? "respuestas_prueba.csv" : "respuestas.csv"}>
                <Download aria-hidden /> Descargar CSV
              </a>
            </Button>
          )
        }
      />
      <Suspense>
        <SectionTabs
          base="/resultados"
          tabs={[
            { id: "hallazgos", label: "Puntos", hint: "Revisión con evidencia y contexto", icon: ListChecks, render: () => <HallazgosTab /> },
            { id: "csv", label: "respuestas.csv", hint: "Salida oficial que se entrega", icon: FileSpreadsheet, render: () => <CsvViewer /> },
          ]}
        />
      </Suspense>
    </>
  );
}
