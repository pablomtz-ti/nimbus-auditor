"use client";

/**
 * Piezas del área de administración. Gráficos sin librería, según la guía de visualización:
 * una serie = un color (azul de la paleta), barras finas (≤ 24 px) con extremo redondeado y base recta,
 * valor en la punta, rejilla mínima, tooltip al pasar el ratón o enfocar, y siempre una tabla o el valor como texto.
 */
import { useState, type CSSProperties, type ReactNode } from "react";
import type { LucideIcon } from "lucide-react";
import { cn } from "@/lib/utils";

export const SERIES = "#005587"; // Pantone 7692 C: la única serie de cada gráfico
export const SERIES_SOFT = "#b7c9d3"; // Pantone 5445 C: lo que no se destaca

export const delay = (ms: number) => ({ "--d": `${ms}ms` }) as CSSProperties;

export function PageHead({ eyebrow, title, subtitle, actions }: { eyebrow: string; title: string; subtitle?: ReactNode; actions?: ReactNode }) {
  return (
    <div className="mb-6 flex flex-wrap items-end justify-between gap-4">
      <div className="min-w-0">
        <p className="eyebrow text-subtle">{eyebrow}</p>
        <h1 className="font-display mt-1 text-[30px] font-medium leading-tight tracking-[-0.02em] text-primary sm:text-[34px]">{title}</h1>
        {subtitle && <p className="mt-1.5 max-w-3xl text-[15px] text-muted-foreground">{subtitle}</p>}
      </div>
      {actions && <div className="flex flex-wrap items-center gap-2">{actions}</div>}
    </div>
  );
}

export function Card({ title, eyebrow, icon: Icon, aside, children, className, style, id }: { title?: string; eyebrow?: string; icon?: LucideIcon; aside?: ReactNode; children: ReactNode; className?: string; style?: CSSProperties; id?: string }) {
  return (
    <section id={id} className={cn("rise min-w-0 rounded-[20px] bg-white p-6 shadow-[0_1px_2px_rgba(0,32,91,0.05),0_12px_32px_-22px_rgba(0,32,91,0.3)]", className)} style={style} aria-label={title}>
      {title && (
        <div className="mb-4 flex items-start justify-between gap-3">
          <div className="flex items-center gap-3">
            {Icon && (
              <span className="grid size-9 shrink-0 place-items-center rounded-xl bg-accent-soft text-primary" aria-hidden>
                <Icon className="size-[18px]" />
              </span>
            )}
            <div>
              {eyebrow && <p className="eyebrow text-[11px] text-subtle">{eyebrow}</p>}
              <h2 className="font-display text-[18px] font-medium tracking-[-0.01em] text-primary">{title}</h2>
            </div>
          </div>
          {aside}
        </div>
      )}
      {children}
    </section>
  );
}

/** Cifra destacada: cuando el dato es un número, el número es el gráfico. */
export function StatTile({ label, value, unit, note, icon: Icon, style, tone = "plain" }: { label: string; value: ReactNode; unit?: string; note?: ReactNode; icon?: LucideIcon; style?: CSSProperties; tone?: "plain" | "navy" }) {
  return (
    <div
      className={cn("rise rounded-[20px] p-5 shadow-[0_1px_2px_rgba(0,32,91,0.05),0_12px_32px_-22px_rgba(0,32,91,0.3)]", tone === "navy" ? "bg-primary text-white" : "bg-white")}
      style={style}
    >
      <p className={cn("flex items-center gap-2 text-[13.5px] font-medium", tone === "navy" ? "text-mist" : "text-muted-foreground")}>
        {Icon && <Icon className="size-4" aria-hidden />}
        {label}
      </p>
      <p className="font-display mt-2 text-[32px] font-medium leading-none tracking-[-0.02em] tabular">
        {value}
        {unit && <span className={cn("ml-1 text-[16px]", tone === "navy" ? "text-mist" : "text-subtle")}>{unit}</span>}
      </p>
      {note && <p className={cn("mt-2 text-[12.5px] leading-snug", tone === "navy" ? "text-mist" : "text-subtle")}>{note}</p>}
    </div>
  );
}

export type BarItem = { key: string; label: ReactNode; value: number; display: string; detail?: ReactNode; muted?: boolean };

/** Barras horizontales de una sola serie, ordenadas por quien llama. Hover/foco → detalle. */
export function HBars({ items, max, empty = "Sin datos", ariaLabel }: { items: BarItem[]; max?: number; empty?: string; ariaLabel: string }) {
  const [hover, setHover] = useState<string | null>(null);
  if (!items.length) return <p className="text-[14px] text-muted-foreground">{empty}</p>;
  const top = max ?? Math.max(...items.map((i) => i.value), 0) ?? 1;
  return (
    <ul className="space-y-3" aria-label={ariaLabel}>
      {items.map((it) => {
        const w = top > 0 ? Math.max(0.5, (it.value / top) * 100) : 0;
        const on = hover === it.key;
        return (
          <li
            key={it.key}
            tabIndex={0}
            onMouseEnter={() => setHover(it.key)}
            onMouseLeave={() => setHover(null)}
            onFocus={() => setHover(it.key)}
            onBlur={() => setHover(null)}
            className="relative rounded-lg outline-none focus-visible:ring-2 focus-visible:ring-ring"
          >
            <div className="flex items-baseline justify-between gap-3 text-[14px]">
              <span className="min-w-0 truncate text-foreground">{it.label}</span>
              <span className="shrink-0 font-medium text-foreground tabular">{it.display}</span>
            </div>
            <div className="mt-1.5 h-2.5 rounded-r-[4px] bg-transparent">
              <div
                className="bar-fill h-full rounded-r-[4px] transition-opacity"
                style={{ width: `${w}%`, background: it.muted ? SERIES_SOFT : SERIES, opacity: hover && !on ? 0.45 : 1 }}
              />
            </div>
            {on && it.detail && (
              <div role="tooltip" className="fade-in absolute right-0 top-full z-20 mt-1.5 w-max max-w-[300px] rounded-xl bg-primary-deep px-3.5 py-2.5 text-[13px] leading-relaxed text-white shadow-[0_12px_32px_-12px_rgba(0,0,0,0.5)]">
                {it.detail}
              </div>
            )}
          </li>
        );
      })}
    </ul>
  );
}

/** Columnas de una sola serie con eje base y etiqueta bajo cada columna (p. ej. coste por ejecución). */
export function Columns({ items, height = 160, ariaLabel, highlight }: { items: BarItem[]; height?: number; ariaLabel: string; highlight?: string }) {
  const [hover, setHover] = useState<string | null>(null);
  if (!items.length) return <p className="text-[14px] text-muted-foreground">Sin datos</p>;
  const top = Math.max(...items.map((i) => i.value), 0);
  return (
    <div aria-label={ariaLabel} role="list">
      <div className="relative flex items-end gap-2 border-b border-border" style={{ height }}>
        {items.map((it) => {
          const h = top > 0 ? Math.max(2, (it.value / top) * (height - 28)) : 2;
          const on = hover === it.key;
          const strong = highlight ? it.key === highlight : true;
          return (
            <div
              key={it.key}
              role="listitem"
              tabIndex={0}
              onMouseEnter={() => setHover(it.key)}
              onMouseLeave={() => setHover(null)}
              onFocus={() => setHover(it.key)}
              onBlur={() => setHover(null)}
              className="relative flex h-full min-w-0 flex-1 flex-col items-center justify-end outline-none focus-visible:ring-2 focus-visible:ring-ring"
            >
              {(on || it.key === highlight) && <span className="mb-1 whitespace-nowrap text-[12px] font-medium text-foreground tabular">{it.display}</span>}
              <div className="w-full max-w-[24px] rounded-t-[4px] transition-opacity" style={{ height: h, background: strong ? SERIES : SERIES_SOFT, opacity: hover && !on ? 0.5 : 1 }} />
              {on && it.detail && (
                <div role="tooltip" className="fade-in absolute bottom-full left-1/2 z-20 mb-2 w-max max-w-[240px] -translate-x-1/2 rounded-xl bg-primary-deep px-3.5 py-2.5 text-[13px] leading-relaxed text-white shadow-[0_12px_32px_-12px_rgba(0,0,0,0.5)]">
                  {it.detail}
                </div>
              )}
            </div>
          );
        })}
      </div>
      <div className="mt-2 flex gap-2">
        {items.map((it) => (
          <span key={it.key} className="min-w-0 flex-1 truncate text-center font-mono text-[11px] text-subtle">
            {it.label}
          </span>
        ))}
      </div>
    </div>
  );
}

export function Muted({ children }: { children: ReactNode }) {
  return <p className="text-[13px] leading-relaxed text-muted-foreground">{children}</p>;
}
