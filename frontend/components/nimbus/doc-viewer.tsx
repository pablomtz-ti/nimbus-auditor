"use client";

/**
 * Visor del documento junto a la trazabilidad (estilo «documento al lado» de los asistentes web).
 *  - Texto: la página extraída (out/extraction/docs/<doc>.json) con el error marcado: la fila de tabla cuyo ID
 *    está en match_keys, o la cita literal / el identificador dentro del texto. Misma lógica que lib/document-context.
 *  - PDF: el original dibujado con pdf.js y el recuadro de la evidencia según los polígonos de
 *    Document Intelligence (/local/boxes, lib/di-boxes.ts).
 * Todo se lee de /local/* (solo lectura). Si algo no se encuentra, se dice; nunca se inventa una posición.
 */
import { Fragment, useEffect, useMemo, useRef, useState } from "react";
import { ChevronLeft, ChevronRight, ExternalLink, FileText, Loader2, ScanText, TriangleAlert, ZoomIn, ZoomOut } from "lucide-react";
import { PdfMarked, usePdfPages, type Box } from "./pdf-marked";
import { DocumentRecordSchema, type DocumentRecord } from "@/lib/extraction-schema";
import { locateEvidence, locateRow, pagesOf } from "@/lib/document-context";
import type { Finding } from "@/lib/schema";
import { withSrc } from "@/lib/api";
import { useData } from "@/lib/data-context";
import { cn } from "@/lib/utils";

type Load = { status: "loading" } | { status: "missing"; reason: string } | { status: "ok"; rec: DocumentRecord };
const cache = new Map<string, Promise<Load>>();

function loadRecord(code: string, source: string): Promise<Load> {
  const url = withSrc(`/local/doc/${encodeURIComponent(code)}`, source);
  let p = cache.get(url);
  if (!p) {
    p = fetch(url, { cache: "no-store" })
      .then(async (r) => {
        if (!r.ok) return { status: "missing", reason: `No hay extracción de ${code} en ${source === "prueba" ? "out/oculto/extraction/docs/" : "out/extraction/docs/"}.` } as Load;
        const parsed = DocumentRecordSchema.safeParse(await r.json());
        return parsed.success ? ({ status: "ok", rec: parsed.data } as Load) : ({ status: "missing", reason: "El JSON de extracción no tiene el formato esperado." } as Load);
      })
      .catch(() => ({ status: "missing", reason: "No se pudo leer la extracción." }) as Load);
    cache.set(url, p);
  }
  return p;
}

function useRecord(code: string): Load {
  const { source } = useData();
  const [s, setS] = useState<Load>({ status: "loading" });
  useEffect(() => {
    let alive = true;
    setS({ status: "loading" });
    void loadRecord(code, source).then((v) => alive && setS(v));
    return () => {
      alive = false;
    };
  }, [code, source]);
  return s;
}

/* ------------------------------------------------------------------ render del texto de una página */

const clean = (s: string) =>
  s
    .replace(/<br\s*\/?>/gi, " ")
    .replace(/<[^>]+>/g, "")
    .replace(/&amp;/g, "&")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"')
    .replace(/\s+/g, " ")
    .trim();

type Block = { kind: "table"; rows: { cells: string[]; head: boolean }[] } | { kind: "h"; level: number; text: string } | { kind: "p"; text: string };

function parsePage(md: string): Block[] {
  const out: Block[] = [];
  for (const part of md.split(/(<table[\s\S]*?<\/table>)/i)) {
    if (/^<table/i.test(part)) {
      const rows = [...part.matchAll(/<tr[^>]*>([\s\S]*?)<\/tr>/gi)].map((m) => ({
        head: /<th/i.test(m[1]),
        cells: [...m[1].matchAll(/<t[dh][^>]*>([\s\S]*?)<\/t[dh]>/gi)].map((c) => clean(c[1])),
      }));
      if (rows.length) out.push({ kind: "table", rows });
      continue;
    }
    for (const raw of part.replace(/<!--[\s\S]*?-->/g, "").split(/\n\s*\n/)) {
      const t = raw.trim();
      if (!t) continue;
      const h = /^(#{1,6})\s+(.*)$/s.exec(t);
      if (h) out.push({ kind: "h", level: h[1].length, text: clean(h[2]) });
      else out.push({ kind: "p", text: clean(t.replace(/^[-*]\s+/gm, "• ")) });
    }
  }
  return out;
}

const WORD = /[A-Za-z0-9-]/;

/** Trozos de `text` con las coincidencias (sin distinguir mayúsculas) de las agujas marcadas. */
function marks(text: string, needles: string[]): { t: string; hit: boolean }[] {
  const ns = needles.filter((n) => n.length >= 3);
  if (!ns.length) return [{ t: text, hit: false }];
  const lower = text.toLowerCase();
  const ranges: [number, number][] = [];
  for (const n of ns) {
    const nl = n.toLowerCase();
    for (let i = lower.indexOf(nl); i >= 0; i = lower.indexOf(nl, i + nl.length)) {
      // Solo identificadores completos: «H-01-1» no marca «H-01-14».
      if (!WORD.test(text[i - 1] ?? "") && !WORD.test(text[i + nl.length] ?? "")) ranges.push([i, i + nl.length]);
    }
  }
  if (!ranges.length) return [{ t: text, hit: false }];
  ranges.sort((a, b) => a[0] - b[0]);
  const out: { t: string; hit: boolean }[] = [];
  let pos = 0;
  for (const [a, b] of ranges) {
    if (a < pos) continue;
    if (a > pos) out.push({ t: text.slice(pos, a), hit: false });
    out.push({ t: text.slice(a, b), hit: true });
    pos = b;
  }
  if (pos < text.length) out.push({ t: text.slice(pos), hit: false });
  return out;
}

function Marked({ text, needles }: { text: string; needles: string[] }) {
  return (
    <>
      {marks(text, needles).map((s, i) =>
        s.hit ? (
          <mark key={i} data-hit className="rounded-[3px] bg-bad-bg px-0.5 font-semibold text-bad ring-1 ring-ind-bad/50">
            {s.t}
          </mark>
        ) : (
          <Fragment key={i}>{s.t}</Fragment>
        ),
      )}
    </>
  );
}

function PageText({ md, ids, quote }: { md: string; ids: string[]; quote: string }) {
  const blocks = useMemo(() => parsePage(md), [md]);
  const needles = quote.length >= 8 ? [quote, ...ids] : ids;
  return (
    <div className="space-y-4 text-[15px] leading-relaxed text-foreground">
      {blocks.map((b, i) => {
        if (b.kind === "h") return <p key={i} className={cn("font-display font-medium text-primary", b.level <= 1 ? "text-[24px]" : "text-[19px]")}><Marked text={b.text} needles={needles} /></p>;
        if (b.kind === "p") return <p key={i}><Marked text={b.text} needles={needles} /></p>;
        return (
          <div key={i} className="overflow-x-auto rounded-xl border border-border">
            <table className="w-full text-[13.5px]">
              <tbody>
                {b.rows.map((r, j) => {
                  const rowText = r.cells.join(" | ");
                  const hit = r.cells.some((c) => ids.includes(c)) || (quote.length >= 8 && rowText.toLowerCase().includes(quote.toLowerCase()));
                  return (
                    <tr key={j} data-hit={hit || undefined} className={cn("border-b border-border last:border-0", r.head && "bg-surface font-semibold text-primary", hit && "bg-bad-bg outline outline-2 -outline-offset-2 outline-ind-bad")}>
                      {r.cells.map((c, k) => (
                        <td key={k} className={cn("px-3 py-2 align-top", c.length <= 28 && "whitespace-nowrap", hit && "font-semibold text-bad")}>
                          {c}
                        </td>
                      ))}
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        );
      })}
    </div>
  );
}

/* ------------------------------------------------------------------ recuadros de Document Intelligence */

export type BoxRes =
  | { status: "loading" }
  | { status: "none"; reason: string }
  | { status: "ok"; page: number; width: number; boxes: Box[]; method: string; detail: string };

const boxCache = new Map<string, Promise<BoxRes>>();

/** Posición de la evidencia en el PDF (GET /local/boxes). Compartida entre el visor y el panel del hallazgo. */
export function useBoxes(f: Finding): BoxRes {
  const [s, setS] = useState<BoxRes>({ status: "loading" });
  const q = new URLSearchParams({ page: String(f.evidence_page ?? ""), keys: f.match_keys.join(","), quote: f.evidence_quote.slice(0, 1500), canal: f.canal, ubicacion: f.ubicacion }).toString();
  const { source } = useData();
  const url = withSrc(`/local/boxes/${encodeURIComponent(f.documento)}?${q}`, source);
  useEffect(() => {
    let alive = true;
    setS({ status: "loading" });
    let p = boxCache.get(url);
    if (!p) {
      p = fetch(url, { cache: "no-store" })
        .then(async (r) => {
          const j = await r.json();
          return r.ok ? ({ status: "ok", page: j.page, width: j.width, boxes: j.boxes, method: j.method, detail: j.detail } as BoxRes) : ({ status: "none", reason: j.error ?? "Sin posición." } as BoxRes);
        })
        .catch(() => ({ status: "none", reason: "No se pudo consultar la posición." }) as BoxRes);
      boxCache.set(url, p);
    }
    void p.then((v) => alive && setS(v));
    return () => {
      alive = false;
    };
  }, [url]);
  return s;
}

/** «página 4 · fila VUL-2026-071» (o null si no hay posición). */
export function boxPlace(bx: BoxRes): string | null {
  if (bx.status !== "ok") return null;
  return bx.method === "tabla completa" ? `página ${bx.page} · falta en ${bx.detail}` : `página ${bx.page} · ${bx.detail}`;
}

/* ------------------------------------------------------------------ visor */

export function DocViewer({ f }: { f: Finding }) {
  const load = useRecord(f.documento);
  const rec = load.status === "ok" ? load.rec : null;
  const pages = useMemo(() => (rec ? pagesOf(rec) : []), [rec]);
  const loc = useMemo(() => (rec ? locateEvidence(rec, f) : null), [rec, f]);
  const row = useMemo(() => (rec ? locateRow(rec, f) : null), [rec, f]);
  const bx = useBoxes(f);
  const { source } = useData();
  const pdfUrl = withSrc(`/local/pdf/${encodeURIComponent(f.documento)}`, source);
  const nPdf = usePdfPages(pdfUrl);

  const hitPage = bx.status === "ok" ? bx.page : (loc?.page ?? f.evidence_page ?? row?.pages[0] ?? 1);
  const [tab, setTab] = useState<"pdf" | "texto">("pdf");
  // solo se anima el contenido cuando el usuario cambia de pestaña (no al abrir el visor)
  const [switched, setSwitched] = useState(false);
  const [page, setPage] = useState(hitPage);
  const [zoom, setZoom] = useState(1);
  const scroller = useRef<HTMLDivElement>(null);
  const ids = useMemo(() => {
    const k = f.match_keys.filter((x) => /\d/.test(x) && !/^(tabla|figura|§)/i.test(x));
    return row && !k.includes(row.rowId) ? [row.rowId, ...k] : k;
  }, [f, row]);
  const total = (tab === "pdf" ? nPdf : pages.length) || pages.length || nPdf || 0;

  useEffect(() => setPage(hitPage), [hitPage, f]);
  useEffect(() => {
    if (nPdf === 0) setTab("texto");
  }, [nPdf]);
  useEffect(() => {
    if (tab !== "texto") return;
    const el = scroller.current?.querySelector("[data-hit]");
    if (el) el.scrollIntoView({ block: "center" });
    else scroller.current?.scrollTo({ top: 0 });
  }, [tab, page, rec]);

  const tabBtn = (v: "pdf" | "texto", label: string, Icon: typeof FileText) => (
    <button
      role="tab"
      aria-selected={tab === v}
      onClick={() => {
        if (tab !== v) setSwitched(true);
        setTab(v);
      }}
      className={cn("inline-flex cursor-pointer items-center gap-2 rounded-full px-4 py-2 text-[14.5px] font-medium transition-colors duration-200", tab === v ? "bg-primary text-white" : "text-muted-foreground hover:bg-surface hover:text-foreground")}
    >
      <Icon className="size-4" aria-hidden /> {label}
    </button>
  );
  const iconBtn = "grid size-8 cursor-pointer place-items-center rounded-full hover:bg-white disabled:cursor-not-allowed disabled:opacity-35";

  return (
    <div className="flex h-full min-h-0 flex-col bg-white">
      {/* barra del documento */}
      <div className="flex flex-wrap items-center gap-3 border-b border-border py-3 pl-5 pr-16">
        <div className="min-w-0 flex-1">
          <p className="truncate text-[15px] font-semibold text-primary">{rec?.title || f.documento}</p>
          <p className="truncate text-[13px] text-muted-foreground">
            {f.documento}
            {rec?.version && ` · v${rec.version}`}
            {rec?.file_name && ` · ${rec.file_name}`}
          </p>
        </div>
        <div role="tablist" aria-label="Vista del documento" className="flex gap-1">
          {tabBtn("pdf", "PDF", FileText)}
          {tabBtn("texto", "Texto extraído", ScanText)}
        </div>
      </div>

      {/* barra de herramientas: ‹ › Página N de M, luego el zoom (solo PDF) y «Ir al error»; abrir aparte a la
          derecha. Las flechas y la página van primero para que no se desplacen al cambiar de pestaña. */}
      <div className="flex flex-wrap items-center gap-3 border-b border-border bg-surface px-5 py-2 text-[14px]">
        <span className="flex items-center gap-1 text-foreground">
          {total > 1 && (
            <>
              <button onClick={() => setPage((p) => Math.max(1, p - 1))} disabled={page <= 1} className={iconBtn} aria-label="Página anterior">
                <ChevronLeft className="size-4" />
              </button>
              <button onClick={() => setPage((p) => Math.min(total, p + 1))} disabled={page >= total} className={iconBtn} aria-label="Página siguiente">
                <ChevronRight className="size-4" />
              </button>
              <span className="ml-1 tabular">
                Página {page} de {total}
              </span>
            </>
          )}
          {tab === "pdf" && (
            <>
              {total > 1 && <span className="mx-2 h-5 w-px bg-current opacity-20" aria-hidden />}
              <button onClick={() => setZoom((z) => Math.max(0.5, +(z - 0.25).toFixed(2)))} className={iconBtn} aria-label="Alejar" disabled={zoom <= 0.5}>
                <ZoomOut className="size-4" />
              </button>
              <button onClick={() => setZoom(1)} className="cursor-pointer rounded-full px-2 py-1 text-[13px] tabular hover:bg-white" title="Ajustar al ancho">
                {Math.round(zoom * 100)} %
              </button>
              <button onClick={() => setZoom((z) => Math.min(3, +(z + 0.25).toFixed(2)))} className={iconBtn} aria-label="Acercar" disabled={zoom >= 3}>
                <ZoomIn className="size-4" />
              </button>
            </>
          )}
          {page !== hitPage && (
            <button onClick={() => setPage(hitPage)} className="ml-1 cursor-pointer rounded-full bg-bad px-3 py-1 text-[13px] font-medium text-white hover:bg-ind-bad">
              Ir al error
            </button>
          )}
        </span>
        {bx.status === "none" && !(loc || row) && load.status !== "loading" && <span className="text-muted-foreground">Sin posición exacta: revisa la página {hitPage}.</span>}
        {bx.status === "none" && (loc || row) && tab === "pdf" && <span className="text-muted-foreground">Sin recuadro en el PDF; el error está marcado en «Texto extraído».</span>}
        <a href={`${pdfUrl}#page=${page}`} target="_blank" rel="noreferrer" className="ml-auto inline-flex items-center gap-1.5 rounded-full px-3 py-1.5 font-medium text-primary hover:bg-white">
          <ExternalLink className="size-4" aria-hidden /> Abrir en otra pestaña
        </a>
      </div>

      {/* contenido */}
      <div className="min-h-0 flex-1">
        {tab === "pdf" ? (
          <div className={cn("h-full overflow-auto bg-[#e3e8ee] px-6 py-8 [scrollbar-gutter:stable]", switched && "tab-in-left")}>
            <PdfMarked
              url={pdfUrl}
              page={page}
              zoom={zoom}
              boxes={bx.status === "ok" && page === bx.page ? bx.boxes : []}
              pageWidth={bx.status === "ok" ? bx.width : null}
              label={bx.status === "ok" ? (bx.method === "tabla completa" ? `${f.tipo} · falta en ${bx.detail}` : `${f.tipo} · ${bx.detail}`) : ""}
            />
          </div>
        ) : (
          <div ref={scroller} className={cn("h-full overflow-y-auto bg-[#f6f8fa] px-4 py-6 [scrollbar-gutter:stable] sm:px-8", switched && "tab-in-right")}>
            <div className="mx-auto max-w-[1040px] rounded-2xl bg-white px-6 py-8 shadow-[0_1px_3px_rgba(0,32,91,0.08)] sm:px-10">
              {rec && pages[page - 1] ? (
                <PageText md={pages[page - 1]} ids={page === hitPage ? ids : []} quote={page === hitPage ? f.evidence_quote : ""} />
              ) : load.status === "loading" ? null : (
                <p className="text-[15px] text-muted-foreground">{load.status === "missing" ? load.reason : "Sin texto extraído para esta página."}</p>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
