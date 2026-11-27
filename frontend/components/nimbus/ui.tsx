"use client";

/** Piezas visuales de la interfaz de operario (NIMBUS). Sin lógica de auditoría. */
import type { ReactNode } from "react";
import { STATUS_LABEL, type Status } from "@/lib/schema";
import { cn } from "@/lib/utils";

/**
 * Cabecera de las páginas interiores: banda Airbus blue con la foto orbital muy tenue,
 * etiqueta corta, titular grande y, debajo, los controles principales de la página.
 */
export function PageBand({ eyebrow, title, subtitle, actions, children, image = "/images/orbital-sunrise-iss073e0028091.jpg" }: { eyebrow?: string; title: string; subtitle?: ReactNode; actions?: ReactNode; children?: ReactNode; image?: string }) {
  return (
    <section className="relative overflow-hidden rounded-[20px] bg-primary text-white">
      <img src={image} alt="" decoding="sync" className="absolute inset-0 size-full object-cover object-center opacity-40" aria-hidden />
      <div className="absolute inset-0 bg-gradient-to-b from-primary/30 via-primary/70 to-primary-deep" aria-hidden />
      <div className="relative mx-auto max-w-[1184px] px-8 pb-6 pt-[104px]">
        <div className="flex flex-wrap items-end justify-between gap-6">
          <div className="max-w-3xl">
            {eyebrow && <p className="eyebrow text-mist">{eyebrow}</p>}
            <h1 className={cn("font-display text-[34px] font-medium leading-[1.05] tracking-[-0.02em]", eyebrow && "mt-1.5")}>{title}</h1>
            {subtitle && <p className="mt-1.5 text-[15px] text-mist">{subtitle}</p>}
          </div>
          {actions && <div className="flex flex-wrap gap-2">{actions}</div>}
        </div>
        {children && <div className="mt-5">{children}</div>}
      </div>
    </section>
  );
}

/** Pestañas grandes sobre la banda azul (estado de los hallazgos, etc.). */
export function BandTabs<T extends string>({ value, onChange, items }: { value: T; onChange: (v: T) => void; items: { v: T; label: string; n?: number }[] }) {
  return (
    <div role="tablist" className="flex flex-wrap gap-2">
      {items.map((it) => (
        <button
          key={it.v || "all"}
          role="tab"
          aria-selected={value === it.v}
          onClick={() => onChange(it.v)}
          className={cn(
            "inline-flex cursor-pointer items-center gap-2 rounded-full px-4 py-2 text-[14.5px] font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white",
            value === it.v ? "bg-white text-primary" : "glass text-white hover:bg-white/20",
          )}
        >
          {it.label}
          {it.n != null && <span className={cn("tabular text-[14px]", value === it.v ? "text-accent" : "text-mist")}>{it.n}</span>}
        </button>
      ))}
    </div>
  );
}

/** Contenedor blanco de contenido bajo la banda. */
/** Zona de contenido de las páginas interiores: márgenes con fondo propio y el contenido en un recuadro blanco centrado.
 *  `toolbar` (buscador, filtros…) va encima del recuadro, sobre el fondo, separado del contenido. */
export function Card({ children, className, toolbar }: { children: ReactNode; className?: string; toolbar?: ReactNode }) {
  return (
    <div className={cn("rounded-[20px] bg-[#e7edf4] px-3 py-6 sm:px-6 sm:py-8", className)}>
      {toolbar && <div className="mx-auto mb-5 max-w-[1184px]">{toolbar}</div>}
      <div className="mx-auto max-w-[1184px] rounded-[18px] border border-[#d9e1ea] bg-white px-6 pb-8 pt-4 shadow-[0_1px_2px_rgba(0,32,91,0.06),0_14px_36px_-24px_rgba(0,32,91,0.35)] sm:px-10">
        {children}
      </div>
    </div>
  );
}

export function SectionTitle({ children, aside }: { children: ReactNode; aside?: ReactNode }) {
  return (
    <div className="mb-2 flex flex-wrap items-end justify-between gap-3 border-b border-border pb-3">
      <h2 className="font-display text-[22px] font-medium tracking-[-0.01em] text-primary">{children}</h2>
      {aside}
    </div>
  );
}

const STATUS_TEXT: Record<Status, string> = { defecto: "text-bad", revisar: "text-warn", descartado: "text-[#5b6675]" };
const MARK: Record<Status, string> = { defecto: "bg-ind-bad", revisar: "bg-ind-warn", descartado: "bg-steel" };

/** Estado de un hallazgo: marcador cuadrado + texto, sin etiqueta con fondo (nunca solo color). */
export function StatusPill({ status, className }: { status: Status; className?: string }) {
  return (
    <span className={cn("inline-flex w-fit items-center justify-self-start gap-2 whitespace-nowrap text-[14.5px] font-semibold", STATUS_TEXT[status], className)}>
      <span className={cn("size-2 rounded-[2px]", MARK[status])} aria-hidden />
      {STATUS_LABEL[status]}
    </span>
  );
}

/** Etiqueta neutra (tipo, cláusula, familia). */
export function Tag({ children, mono, tone = "plain", className }: { children: ReactNode; mono?: boolean; tone?: "plain" | "navy" | "ok"; className?: string }) {
  return (
    <span
      className={cn(
        "inline-flex items-center gap-1 whitespace-nowrap rounded-md px-2 py-0.5 text-[13px] font-medium",
        tone === "plain" && "bg-surface text-[#2d3a4d]",
        tone === "navy" && "bg-accent-soft text-primary",
        tone === "ok" && "bg-ok-bg text-ok",
        mono && "font-mono text-[12.5px]",
        className,
      )}
    >
      {children}
    </span>
  );
}

const ACCENTS: Record<string, string> = { nucleo: "núcleo", politicas: "políticas", auditorias: "auditorías", revision: "revisión", verificacion: "verificación" };
/** «05_registros_operativos» → «Registros operativos». */
export function familyName(f: string | null | undefined): string {
  if (!f) return "Sin familia";
  const s = f
    .replace(/^\d+_/, "")
    .split("_")
    .map((w) => ACCENTS[w] ?? w)
    .join(" ");
  return s.charAt(0).toUpperCase() + s.slice(1);
}
export function familyNum(f: string | null | undefined): string {
  return f?.match(/^(\d+)_/)?.[1] ?? "··";
}

/** Distintivo de un documento: número de su familia en azules de la paleta. */
export function DocTile({ family, className }: { family: string | null | undefined; className?: string }) {
  const n = familyNum(family);
  const tones = ["bg-primary text-white", "bg-accent text-white", "bg-[#0085ad] text-white", "bg-mist text-primary", "bg-steel text-white", "bg-accent-soft text-primary"];
  return (
    <span className={cn("grid size-10 shrink-0 place-items-center rounded-xl font-mono text-[13px] font-semibold", tones[(Number(n) || 0) % tones.length], className)} aria-hidden>
      {n}
    </span>
  );
}

export function EmptyHint({ title, children, actions }: { title: string; children?: ReactNode; actions?: ReactNode }) {
  return (
    <div className="flex flex-col items-center px-6 py-16 text-center">
      <p className="font-display text-[22px] font-medium text-primary">{title}</p>
      {children && <div className="mt-2 max-w-md text-[15px] leading-relaxed text-muted-foreground">{children}</div>}
      {actions && <div className="mt-6 flex flex-wrap justify-center gap-3">{actions}</div>}
    </div>
  );
}

/** Botones: pill grande. primary = Airbus blue sobre claro; light = blanco sobre azul o foto. */
const btnBase =
  "inline-flex cursor-pointer items-center justify-center gap-2 rounded-full px-6 py-3 text-[15px] font-semibold transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-45 [&_svg]:size-4";
export const primaryBtn = cn(btnBase, "bg-primary text-white hover:bg-primary-deep");
export const lightBtn = cn(btnBase, "bg-white text-primary hover:bg-accent-soft");
export const glassBtn = cn(btnBase, "glass text-white hover:bg-white/20");
export const outlineBtn = cn(btnBase, "border border-border-strong bg-white text-primary hover:border-primary/50");
/** Botón compacto a la altura de los campos (fieldCls): acciones secundarias junto a un buscador. */
export const fieldBtn =
  "inline-flex h-12 shrink-0 cursor-pointer items-center justify-center gap-2 rounded-xl border border-border-strong bg-white px-4 text-[14px] font-medium text-primary transition-colors hover:border-primary/50 hover:bg-surface focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-45 [&_svg]:size-4";
export const ghostBtn =
  "inline-flex cursor-pointer items-center justify-center gap-1.5 rounded-full px-3 py-1.5 text-[14px] font-medium text-muted-foreground transition-colors hover:bg-surface hover:text-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring disabled:cursor-not-allowed disabled:opacity-40";

export const fieldCls =
  "h-12 rounded-xl border border-border-strong bg-white px-4 text-[15px] text-foreground outline-none transition-colors placeholder:text-[#7c8796] hover:border-steel focus:border-ring focus:ring-2 focus:ring-ring/25";
