"use client";

/**
 * Sistema de paneles del detalle de un hallazgo: todo el panel izquierdo usa el mismo recipiente (borde fino,
 * esquinas de 12 px) y la misma etiqueta (mayúsculas pequeñas sobre fondo gris), tanto en filas de datos
 * como en cabeceras de sección. Así la etiqueta (qué es) siempre se distingue del dato (lo que cambia).
 */
import type { ReactNode } from "react";
import { cn } from "@/lib/utils";

export const LABEL = "text-[11.5px] font-semibold uppercase tracking-[0.09em] text-subtle";

export function Panel({ children, className }: { children: ReactNode; className?: string }) {
  return <div className={cn("overflow-hidden rounded-xl border border-border bg-white", className)}>{children}</div>;
}

/** Cabecera de sección: etiqueta a la izquierda y, opcionalmente, un dato o acción a la derecha. */
export function PanelHead({ label, right, className, accent }: { label: string; right?: ReactNode; className?: string; accent?: boolean }) {
  return (
    <div className={cn("flex min-h-[44px] items-center justify-between gap-3 border-b px-4 py-2", accent ? "border-primary/15 bg-accent-soft" : "border-border bg-surface", className)}>
      <h3 className={cn(LABEL, accent && "text-primary")}>{label}</h3>
      {right && <div className="flex items-center gap-2 text-[13px] text-muted-foreground">{right}</div>}
    </div>
  );
}

/** Fila etiqueta | dato. Con `onClick` toda la fila es un botón. */
export function DataRow({ k, children, onClick, title, accent }: { k: string; children: ReactNode; onClick?: () => void; title?: string; accent?: boolean }) {
  const body = (
    <>
      <span className={cn("flex items-center px-4 py-3", LABEL, accent ? "bg-accent-soft text-primary" : "bg-surface")}>{k}</span>
      <span className="flex min-w-0 flex-wrap items-center gap-x-2 gap-y-1 px-4 py-3 text-[15px] font-medium text-foreground">{children}</span>
    </>
  );
  const cls = cn("grid grid-cols-[112px_minmax(0,1fr)] border-b border-border last:border-b-0", accent && "shadow-[inset_3px_0_0_var(--color-primary)]");
  return onClick ? (
    <button onClick={onClick} title={title} className={cn(cls, "group w-full cursor-pointer text-left transition-colors hover:bg-accent-soft/50")}>
      {body}
    </button>
  ) : (
    <div className={cls} title={title}>
      {body}
    </div>
  );
}
