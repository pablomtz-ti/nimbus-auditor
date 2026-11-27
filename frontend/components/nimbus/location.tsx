"use client";

/** Ubicación y cláusula de un hallazgo, en texto sencillo: el elemento en negrita y, aparte y más tenue, dónde está. */
import { parseUbicacion } from "@/lib/ubicacion";
import { usePartIs } from "@/lib/part-is";
import { cn } from "@/lib/utils";

/** «Tabla 3 (§4), H-01-14» → H-01-14 (negrita) · Tabla 3 · Apartado 4 (tenue). */
export function Where({ ubicacion, className, itemClass, inline = false }: { ubicacion: string; className?: string; itemClass?: string; inline?: boolean }) {
  const p = parseUbicacion(ubicacion);
  const where = [p.table, ...p.sections.map((s) => `Apartado ${s}`)].filter(Boolean).join(" · ");
  return (
    <span className={cn(inline ? "flex min-w-0 flex-wrap items-baseline gap-x-3" : "block", className)} title={`Ubicación en respuestas.csv: ${ubicacion}`}>
      <span className={cn("font-semibold text-foreground", !inline && "block truncate", itemClass)}>{p.item}</span>
      {where && <span className={cn("text-[14px] text-muted-foreground", !inline && "block")}>{where}</span>}
    </span>
  );
}

/** Código de la cláusula de Part-IS; el título oficial queda en el tooltip (en las listas se repite y no aporta). */
export function ClauseLabel({ code, className }: { code: string; className?: string }) {
  const p = usePartIs();
  const title = p.status === "ok" ? p.byClause.get(code)?.ir?.title : undefined;
  return (
    <span className={cn("block min-w-0 truncate font-mono text-[13.5px] font-semibold text-primary", className)} title={title ? `${code} · ${title}` : code}>
      {code === "—" ? "Sin cláusula" : code}
    </span>
  );
}
