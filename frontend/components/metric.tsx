import Link from "next/link";
import type { ReactNode } from "react";
import { cn } from "@/lib/utils";

/** Cifra en una franja de métricas. Solo se usa con valores reales calculados de una fuente. */
export function Metric({
  label,
  value,
  hint,
  href,
  tone,
}: {
  label: string;
  value: number | string;
  hint?: ReactNode;
  href?: string;
  tone?: "bad" | "warn";
}) {
  const n = typeof value === "number" ? value : NaN;
  const body = (
    <>
      <div className="text-[13px] font-medium text-muted-foreground">{label}</div>
      <div className={cn("mt-2 text-[28px] font-semibold leading-none tracking-[-0.02em] tabular text-primary", tone === "bad" && n > 0 && "text-bad", tone === "warn" && n > 0 && "text-warn")}>
        {typeof value === "number" ? value.toLocaleString("es-ES") : value}
      </div>
      {hint && <div className="mt-1.5 text-[12.5px] text-subtle">{hint}</div>}
    </>
  );
  const cls = "block px-5 py-4";
  return href ? (
    <Link href={href} className={cn(cls, "transition-colors hover:bg-accent-soft/60 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring")}>
      {body}
    </Link>
  ) : (
    <div className={cls}>{body}</div>
  );
}

/** Franja de métricas con separadores finos (en lugar de una tarjeta por cifra). */
export function MetricStrip({ children, cols = 6, label }: { children: ReactNode; cols?: 4 | 6 | 8; label: string }) {
  const lg = { 4: "lg:grid-cols-4", 6: "lg:grid-cols-6", 8: "lg:grid-cols-8" }[cols];
  const sm = cols === 6 ? "sm:grid-cols-3" : "sm:grid-cols-4";
  return (
    <section aria-label={label} className="overflow-hidden rounded-[3px] border border-border bg-card">
      <div className={cn("grid grid-cols-2 [&>*]:border-border [&>*]:border-b [&>*]:border-r", sm, lg, "lg:[&>*]:border-b-0")}>{children}</div>
    </section>
  );
}
