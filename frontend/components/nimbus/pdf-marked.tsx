"use client";

/**
 * Página del PDF original dibujada con pdf.js y, encima, los recuadros de la evidencia
 * (coordenadas de Document Intelligence, ver lib/di-boxes.ts). Las cajas se escalan con la relación
 * ancho en pantalla / ancho de página de DI, así que no dependen de la unidad.
 */
import { useEffect, useRef, useState } from "react";
import { Loader2 } from "lucide-react";
import type { PDFDocumentProxy, RenderTask } from "pdfjs-dist";

export type Box = { x0: number; y0: number; x1: number; y1: number; poly?: number[] };

const docs = new Map<string, Promise<PDFDocumentProxy>>();

async function openPdf(url: string): Promise<PDFDocumentProxy> {
  let p = docs.get(url);
  if (!p) {
    p = import("pdfjs-dist").then((pdfjs) => {
      pdfjs.GlobalWorkerOptions.workerSrc = "/pdfjs/pdf.worker.min.mjs"; // copiado por scripts/sync-reference.mjs
      return pdfjs.getDocument({ url }).promise;
    });
    p.catch(() => docs.delete(url));
    docs.set(url, p);
  }
  return p;
}

export function usePdfPages(url: string): number | null {
  const [n, setN] = useState<number | null>(null);
  useEffect(() => {
    let alive = true;
    setN(null);
    openPdf(url)
      .then((d) => alive && setN(d.numPages))
      .catch(() => alive && setN(0));
    return () => {
      alive = false;
    };
  }, [url]);
  return n;
}

const ptsOf = (b: Box): number[] => b.poly ?? [b.x0, b.y0, b.x1, b.y0, b.x1, b.y1, b.x0, b.y1];

/** Contorno del recuadro en px, ensanchado `pad` px hacia fuera; sigue la inclinación del escaneo. */
function outline(b: Box, k: number, pad: number): string {
  const p = ptsOf(b);
  const n = p.length / 2;
  const cx = p.filter((_, i) => i % 2 === 0).reduce((a, v) => a + v, 0) / n;
  const cy = p.filter((_, i) => i % 2 === 1).reduce((a, v) => a + v, 0) / n;
  const out: string[] = [];
  for (let i = 0; i < n; i++) {
    const dx = p[2 * i] - cx;
    const dy = p[2 * i + 1] - cy;
    const d = Math.hypot(dx, dy) || 1;
    out.push(`${(p[2 * i] * k + (dx / d) * pad).toFixed(1)},${(p[2 * i + 1] * k + (dy / d) * pad).toFixed(1)}`);
  }
  return out.join(" ");
}

/** Esquina superior izquierda real del recuadro (el punto más alto-izquierdo del contorno). */
function labelPos(b: Box, k: number, pad: number): { x: number; y: number } {
  const p = ptsOf(b);
  let bi = 0;
  for (let i = 1; i < p.length / 2; i++) if (p[2 * i] + p[2 * i + 1] < p[2 * bi] + p[2 * bi + 1]) bi = i;
  return { x: p[2 * bi] * k - pad, y: p[2 * bi + 1] * k - pad };
}

export function PdfMarked({
  url,
  page,
  zoom,
  boxes,
  pageWidth,
  label,
}: {
  url: string;
  page: number;
  zoom: number;
  /** Recuadros en las unidades de DI (pulgadas) para esta página; vacío si el error está en otra. */
  boxes: Box[];
  pageWidth: number | null;
  label: string;
}) {
  const wrap = useRef<HTMLDivElement>(null);
  const canvas = useRef<HTMLCanvasElement>(null);
  const firstBox = useRef<HTMLDivElement>(null);
  const keyRef = useRef("");
  const [state, setState] = useState<"loading" | "ok" | "error">("loading");
  const [live, setLive] = useState(0); // ancho disponible en cada fotograma: el PDF se escala con él
  const [avail, setAvail] = useState(0); // ancho con el que se repinta (tras asentarse)

  useEffect(() => {
    const el = wrap.current?.parentElement;
    if (!el) return;
    let t: ReturnType<typeof setTimeout> | undefined;
    const ro = new ResizeObserver(() => {
      setLive(el.clientWidth);
      clearTimeout(t);
      t = setTimeout(() => setAvail(el.clientWidth), 160);
    });
    ro.observe(el);
    setLive(el.clientWidth);
    setAvail(el.clientWidth);
    return () => {
      clearTimeout(t);
      ro.disconnect();
    };
  }, []);

  useEffect(() => {
    if (!avail) return;
    let task: RenderTask | null = null;
    let alive = true;
    const key = `${url}|${page}`;
    if (keyRef.current !== key) {
      keyRef.current = key;
      setState("loading");
    }
    (async () => {
      try {
        const doc = await openPdf(url);
        const pg = await doc.getPage(Math.min(Math.max(1, page), doc.numPages));
        const base = pg.getViewport({ scale: 1 });
        const width = Math.max(320, (avail - 48) * zoom);
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        const vp = pg.getViewport({ scale: (width / base.width) * dpr });
        // Se pinta fuera de pantalla y se copia de golpe: nunca se ve el lienzo en blanco al repintar.
        const off = document.createElement("canvas");
        off.width = Math.floor(vp.width);
        off.height = Math.floor(vp.height);
        task = pg.render({ canvas: off, viewport: vp });
        await task.promise;
        const c = canvas.current;
        if (!alive || !c) return;
        c.width = off.width;
        c.height = off.height;
        c.getContext("2d")?.drawImage(off, 0, 0);
        setState("ok");
      } catch (e) {
        if (alive && (e as { name?: string })?.name !== "RenderingCancelledException") setState("error");
      }
    })();
    return () => {
      alive = false;
      task?.cancel();
    };
  }, [url, page, zoom, avail]);

  useEffect(() => {
    if (state === "ok") firstBox.current?.scrollIntoView({ block: "center", inline: "nearest", behavior: "smooth" });
  }, [state, boxes, avail]);

  const cssWidth = live ? Math.max(320, (live - 48) * zoom) : 0;
  const k = pageWidth && cssWidth ? cssWidth / pageWidth : 0;
  const pad = 3;

  return (
    <div ref={wrap} className="relative mx-auto" style={{ width: cssWidth || undefined, minHeight: state === "loading" ? 300 : undefined }}>
      <canvas ref={canvas} className="block h-auto w-full rounded-md bg-white shadow-[0_2px_12px_rgba(0,32,91,0.18)]" aria-label={`Página ${page} del PDF`} />
      {state === "ok" && k > 0 && (
        <>
          <svg className="pointer-events-none absolute left-0 top-0 size-full" style={{ overflow: "visible" }} aria-hidden>
            {boxes.map((b, i) => (
              <polygon key={i} points={outline(b, k, pad)} className="pdf-hit fill-ind-bad/15 stroke-ind-bad" strokeWidth={2} strokeLinejoin="round" />
            ))}
          </svg>
          {boxes[0] && (
            <div ref={firstBox} className="pointer-events-none absolute" style={{ left: labelPos(boxes[0], k, pad).x, top: labelPos(boxes[0], k, pad).y }}>
              <span className="absolute -top-7 left-0 whitespace-nowrap rounded-md bg-ind-bad px-2 py-0.5 text-[12.5px] font-semibold text-white shadow">{label}</span>
            </div>
          )}
        </>
      )}
      {state === "loading" && (
        <div className="absolute inset-0 grid min-h-[300px] min-w-[300px] place-items-center text-muted-foreground">
          <Loader2 className="size-6 animate-spin" aria-hidden />
        </div>
      )}
      {state === "error" && <p className="rounded-lg bg-white px-5 py-4 text-[15px] text-bad">No se pudo dibujar el PDF.</p>}
    </div>
  );
}
