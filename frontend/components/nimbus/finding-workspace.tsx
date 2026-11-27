"use client";

/** Hallazgo en un popup grande y centrado: lo esencial a la izquierda, el PDF con el error a la derecha. */
import { useEffect, useRef, useState } from "react";
import * as Dialog from "@radix-ui/react-dialog";
import { ChevronLeft, ChevronRight, X } from "lucide-react";
import type { FindingRow } from "@/lib/findings";
import { DocViewer } from "./doc-viewer";
import { TraceCompact, type Expanded } from "./trace-compact";
import type { TraceNav } from "./trace-chain";

export function FindingWorkspace({ f, nav, onClose }: { f: FindingRow | null; nav?: TraceNav; onClose: () => void }) {
  // Panel ampliado (norma o propuesta de corrección): ancho objetivo (wide) y maquetación del contenido (layout). Al
  // cambiar, el contenido se oculta un instante, se recoloca ya con el ancho nuevo mientras nadie lo ve, y reaparece.
  // Así el texto no se reordena a la vista.
  const [wide, setWide] = useState<Expanded>(null);
  const [layout, setLayout] = useState<Expanded>(null);
  const [hidden, setHidden] = useState(false);
  const timer = useRef<ReturnType<typeof setTimeout> | undefined>(undefined);
  const scroller = useRef<HTMLDivElement>(null);
  const expand = (next: Expanded) => {
    setWide(next);
    setHidden(true);
    clearTimeout(timer.current);
    timer.current = setTimeout(() => {
      setLayout(next);
      scroller.current?.scrollTo({ top: 0 });
      setHidden(false);
    }, 210);
  };
  useEffect(() => {
    if (!f) {
      clearTimeout(timer.current);
      setWide(null);
      setLayout(null);
      setHidden(false);
    }
  }, [f]);
  useEffect(() => () => clearTimeout(timer.current), []);
  const btn = "grid size-10 cursor-pointer place-items-center rounded-full text-muted-foreground hover:bg-surface hover:text-primary disabled:cursor-not-allowed disabled:opacity-35";
  // dos tarjetas independientes (detalle | documento) separadas por un hueco
  const card = "min-h-0 overflow-hidden rounded-[24px] bg-white shadow-[0_40px_120px_-30px_rgba(0,0,0,0.6)]";
  return (
    <Dialog.Root open={!!f} onOpenChange={(o) => !o && onClose()}>
      <Dialog.Portal>
        <Dialog.Overlay className="fade-in fixed inset-0 z-50 bg-primary-deep/55 backdrop-blur-[6px]" />
        <Dialog.Content
          aria-describedby={undefined}
          onKeyDown={(e) => {
            if (!nav || (e.target as HTMLElement).closest("input,textarea,select")) return;
            if (e.key === "ArrowLeft" && nav.pos > 1) nav.onPrev();
            if (e.key === "ArrowRight" && nav.pos < nav.total) nav.onNext();
          }}
          className="workspace-in fixed left-1/2 top-1/2 z-50 flex h-[min(92dvh,1040px)] w-[min(94vw,1640px)] -translate-x-1/2 -translate-y-1/2 flex-col outline-none thin-scroll"
        >
          {f && (
            <>
              <Dialog.Close className="absolute right-3 top-3 z-20 grid size-10 cursor-pointer place-items-center rounded-full bg-white text-muted-foreground shadow-[0_2px_8px_rgba(0,32,91,0.15)] hover:text-primary" aria-label="Cerrar" title="Cerrar (Esc)">
                <X className="size-5" />
              </Dialog.Close>
              <Dialog.Title className="sr-only">
                {f.documento} · {f.ubicacion}
              </Dialog.Title>
              <div className="flex min-h-0 flex-1 gap-4">
                <div
                  className={`${card} flex shrink-0 flex-col transition-[width] duration-[620ms] ease-[cubic-bezier(0.32,0.72,0.2,1)] motion-reduce:transition-none`}
                  style={{ width: wide ? "min(50%, 780px)" : "440px" }}
                >
                  {/* navegación entre hallazgos */}
                  <div className="flex h-14 shrink-0 items-center gap-1 border-b border-border px-4">
                    {nav && (
                      <>
                        <button onClick={nav.onPrev} disabled={nav.pos <= 1} className={btn} aria-label="Punto anterior" title="Anterior (←)">
                          <ChevronLeft className="size-5" />
                        </button>
                        <button onClick={nav.onNext} disabled={nav.pos >= nav.total} className={btn} aria-label="Punto siguiente" title="Siguiente (→)">
                          <ChevronRight className="size-5" />
                        </button>
                        <span className="ml-1 text-[14px] text-muted-foreground tabular">
                          {nav.pos} de {nav.total}
                        </span>
                      </>
                    )}
                  </div>
                  <div ref={scroller} className={`min-h-0 flex-1 overflow-x-hidden overflow-y-auto [scrollbar-gutter:stable] transition-opacity duration-200 motion-reduce:transition-none ${hidden ? "opacity-0" : "opacity-100"}`}>
                    <TraceCompact key={f.idx} f={f} expanded={layout} onExpand={expand} />
                  </div>
                </div>
                <div className={`${card} min-w-0 flex-1`}>
                  <DocViewer f={f} />
                </div>
              </div>
            </>
          )}
        </Dialog.Content>
      </Dialog.Portal>
    </Dialog.Root>
  );
}
