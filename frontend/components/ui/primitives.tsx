/* Componentes base (patrón shadcn/ui, escritos localmente). */
import * as React from "react";
import { Slot } from "@radix-ui/react-slot";
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

export const buttonVariants = cva(
  "inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-[3px] text-[13.5px] font-medium cursor-pointer transition-colors duration-150 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-45 [&_svg]:size-4 [&_svg]:shrink-0",
  {
    variants: {
      variant: {
        /** Acción principal: una por zona. */
        default: "bg-primary text-primary-foreground shadow-[0_1px_0_rgba(0,32,91,0.25)] hover:bg-primary-deep",
        /** Acción secundaria: borde visible, nunca se confunde con texto. */
        outline: "border border-border-strong bg-card text-primary hover:border-primary/40 hover:bg-accent-soft",
        ghost: "text-muted-foreground hover:bg-muted hover:text-foreground",
        link: "h-auto px-0 text-accent underline-offset-2 hover:underline",
      },
      size: { default: "h-9 px-3.5", sm: "h-8 px-3 text-[13px]", lg: "h-10 px-5 text-[14px]", icon: "size-9" },
    },
    defaultVariants: { variant: "default", size: "default" },
  },
);

export function Button({
  className,
  variant,
  size,
  asChild = false,
  ...props
}: React.ComponentProps<"button"> & VariantProps<typeof buttonVariants> & { asChild?: boolean }) {
  const Comp = asChild ? Slot : "button";
  return <Comp className={cn(buttonVariants({ variant, size, className }))} {...props} />;
}

/** Superficie con borde fino. */
export function Panel({ className, ...props }: React.ComponentProps<"section">) {
  return <section className={cn("rounded-[3px] border border-border bg-card", className)} {...props} />;
}

export function PanelHeader({
  title,
  description,
  actions,
  className,
}: {
  title: React.ReactNode;
  description?: React.ReactNode;
  actions?: React.ReactNode;
  className?: string;
}) {
  return (
    <header className={cn("flex flex-wrap items-start justify-between gap-x-4 gap-y-2 border-b border-border px-5 py-3.5", className)}>
      <div className="min-w-0">
        <h2 className="text-[14.5px] font-semibold text-foreground">{title}</h2>
        {description && <p className="mt-0.5 text-[13px] text-muted-foreground">{description}</p>}
      </div>
      {actions && <div className="flex flex-wrap items-center gap-2">{actions}</div>}
    </header>
  );
}

/**
 * Etiquetas. ok / warn / bad: texto oscuro accesible + icono en el color highlight oficial
 * (el significado nunca depende solo del color).
 */
export const badgeVariants = cva(
  "inline-flex items-center gap-1.5 rounded-[3px] border px-2 py-0.5 text-[12.5px] font-medium whitespace-nowrap leading-[18px] [&_svg]:size-3.5",
  {
    variants: {
      variant: {
        outline: "border-border-strong bg-card text-foreground",
        /* Estados positivos o neutros: solo texto + icono pequeño (sin fondo ni borde) */
        muted: "border-transparent bg-transparent px-0 text-muted-foreground [&_svg]:text-subtle",
        ok: "border-transparent bg-transparent px-0 text-foreground [&_svg]:text-[#5a8a00]",
        navy: "border-transparent bg-transparent px-0 text-foreground [&_svg]:text-accent",
        /* Estados que requieren atención: conservan fondo de color */
        warn: "border-ind-warn/30 bg-warn-bg text-warn [&_svg]:text-ind-warn",
        bad: "border-ind-bad/25 bg-bad-bg text-bad [&_svg]:text-ind-bad",
        /* Etiqueta informativa con fondo (p. ej. «Demostración») */
        info: "border-primary/15 bg-accent-soft text-primary",
      },
    },
    defaultVariants: { variant: "outline" },
  },
);
export function Badge({ className, variant, ...props }: React.ComponentProps<"span"> & VariantProps<typeof badgeVariants>) {
  return <span className={cn(badgeVariants({ variant }), className)} {...props} />;
}

const field =
  "h-9 w-full rounded-[3px] border border-border-strong bg-card px-3 text-[13.5px] text-foreground transition-colors placeholder:text-subtle hover:border-steel focus-visible:border-ring focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring/30";

export function Input({ className, ...props }: React.ComponentProps<"input">) {
  return <input className={cn(field, className)} {...props} />;
}

export function NativeSelect({ className, ...props }: React.ComponentProps<"select">) {
  return <select className={cn(field, "cursor-pointer pr-8", className)} {...props} />;
}

export function Label({ className, ...props }: React.ComponentProps<"label">) {
  return <label className={cn("mb-1.5 block text-[12.5px] font-medium text-muted-foreground", className)} {...props} />;
}

export function Checkbox({ label, hint, className, ...props }: React.ComponentProps<"input"> & { label: React.ReactNode; hint?: React.ReactNode }) {
  return (
    <label className={cn("flex cursor-pointer items-start gap-2.5 text-[13.5px]", className)}>
      <input type="checkbox" className="mt-0.5 size-4 accent-[#00205b]" {...props} />
      <span>
        {label}
        {hint && <span className="block text-[12.5px] text-muted-foreground">{hint}</span>}
      </span>
    </label>
  );
}

/** Pares clave-valor en rejilla; omite los vacíos. */
export function DefinitionList({ items, className, labelWidth = 160 }: { items: [string, React.ReactNode][]; className?: string; labelWidth?: number }) {
  const shown = items.filter(([, v]) => v !== null && v !== undefined && v !== "" && !(Array.isArray(v) && !v.length));
  return (
    <dl className={cn("divide-y divide-border", className)}>
      {shown.map(([k, v]) => (
        <div
          key={k}
          className="grid gap-0.5 py-2 sm:gap-4 sm:[grid-template-columns:var(--lw)_minmax(0,1fr)]"
          style={{ ["--lw" as string]: `${labelWidth}px` }}
        >
          <dt className="text-[12.5px] text-muted-foreground sm:pt-px">{k}</dt>
          <dd className="min-w-0 break-words text-[13.5px]">{v}</dd>
        </div>
      ))}
    </dl>
  );
}

/** Etiqueta de sección corta (≤ 3 palabras: única situación en la que se usan mayúsculas). */
export function Eyebrow({ children, className }: { children: React.ReactNode; className?: string }) {
  return <p className={cn("text-[12.5px] font-semibold uppercase tracking-[0.08em] text-accent", className)}>{children}</p>;
}
