"use client";

import Link from "next/link";
import type { ReactNode } from "react";
import { FileQuestion, Info, Loader2, PlugZap, TriangleAlert } from "lucide-react";
import { useData } from "@/lib/data-context";
import type { AuditTrace } from "@/lib/schema";
import { Button, Panel } from "@/components/ui/primitives";
import { UNREACHABLE } from "@/lib/api";
import { cn } from "@/lib/utils";

/** Cabecera editorial de sección (patrón de airbus.com: etiqueta corta, titular grande, entradilla). */
export function PageHeader({
  eyebrow,
  title,
  description,
  actions,
}: {
  eyebrow?: string;
  title: string;
  description?: ReactNode;
  actions?: ReactNode;
}) {
  return (
    <div className="mb-10 flex flex-col gap-5 border-b border-border pb-8 md:flex-row md:items-end md:justify-between">
      <div className="min-w-0 max-w-3xl">
        {eyebrow && <p className="mb-3 text-[13px] font-semibold uppercase tracking-[0.12em] text-accent">{eyebrow}</p>}
        <h1 className="text-[32px] font-semibold leading-[1.1] tracking-[-0.025em] text-primary sm:text-[40px]">{title}</h1>
        {description && <p className="mt-4 text-[16px] leading-relaxed text-muted-foreground">{description}</p>}
      </div>
      {actions && <div className="flex shrink-0 flex-wrap gap-2">{actions}</div>}
    </div>
  );
}

/** Aviso discreto: borde izquierdo + fondo muy suave. */
export function Notice({
  tone = "info",
  title,
  children,
  className,
}: {
  tone?: "info" | "warn" | "error";
  title?: string;
  children: ReactNode;
  className?: string;
}) {
  const cls = {
    info: "border-l-ring bg-accent-soft/60",
    warn: "border-l-ind-warn bg-warn-bg",
    error: "border-l-ind-bad bg-bad-bg",
  }[tone];
  const Icon = tone === "info" ? Info : TriangleAlert;
  return (
    <div
      role={tone === "error" ? "alert" : "status"}
      className={cn("flex gap-3 rounded-[3px] border border-border border-l-[3px] px-4 py-2.5 text-[13.5px]", cls, className)}
    >
      <Icon className={cn("mt-0.5 size-4 shrink-0", tone === "error" ? "text-ind-bad" : tone === "warn" ? "text-ind-warn" : "text-ring")} aria-hidden />
      <div className="min-w-0 leading-relaxed [&_code]:font-mono [&_code]:text-[12.5px]">
        {title && <span className="font-semibold">{title}. </span>}
        {children}
      </div>
    </div>
  );
}

/** Estado vacío / error a pantalla de sección. */
export function EmptyState({ icon, title, children, actions }: { icon?: ReactNode; title: string; children?: ReactNode; actions?: ReactNode }) {
  return (
    <Panel className="px-6 py-14">
      <div className="mx-auto flex max-w-xl flex-col items-center text-center">
        <div className="mb-4 grid size-12 place-items-center rounded-full bg-accent-soft text-primary">{icon ?? <FileQuestion className="size-6" aria-hidden />}</div>
        <h2 className="text-[16px] font-semibold text-primary">{title}</h2>
        {children && <div className="mt-2 text-[14px] leading-relaxed text-muted-foreground [&_code]:font-mono [&_code]:text-[12.5px] [&_pre]:mt-3">{children}</div>}
        {actions && <div className="mt-5 flex flex-wrap justify-center gap-2">{actions}</div>}
      </div>
    </Panel>
  );
}

/** Gestiona carga, errores y vacío antes de renderizar una vista basada en el trace. */
export function DataGate({ children, frame }: { children: (trace: AuditTrace) => ReactNode; /** contenedor para carga/error/avisos (p. ej. en Inicio) */ frame?: string }) {
  const wrap = (node: ReactNode) => (frame ? <div className={frame}>{node}</div> : node);
  const { trace, loading, error, notFound, warnings, source, setSource } = useData();

  if (loading && !trace) {
    return wrap(
      <Panel className="flex items-center gap-2 px-5 py-8 text-[14px] text-muted-foreground">
        <Loader2 className="size-4 animate-spin" aria-hidden /> Cargando resultados…
      </Panel>
    );
  }
  if (error || !trace) {
    const unreachable = error === UNREACHABLE;
    return wrap(
      <EmptyState
        icon={unreachable ? <PlugZap className="size-6" aria-hidden /> : undefined}
        title={unreachable ? "Servidor local no disponible" : notFound ? "Todavía no hay ninguna ejecución" : "No se pudieron cargar los resultados"}
        actions={
          <>
            {source !== "demo" && (
              <Button variant="outline" onClick={() => setSource("demo")}>
                Ver datos de demostración
              </Button>
            )}
            {notFound && (
              <Button asChild>
                <Link href="/auditoria">Nueva auditoría</Link>
              </Button>
            )}
          </>
        }
      >
        {notFound ? (
          <p>Todavía no hay ninguna ejecución auditada en la base de datos. Lanza una auditoría o sube documentación.</p>
        ) : (
          <p className="whitespace-pre-line">{unreachable ? "El servidor de la plataforma no responde. Comprueba que `npm run dev` (o `npm run start`) sigue en marcha." : error}</p>
        )}
      </EmptyState>
    );
  }
  return (
    <div className="flex flex-col gap-4">
      {warnings.length > 0 &&
        wrap(
          warnings.map((w) => (
            <Notice key={w} tone="warn">
              {w}
            </Notice>
          )),
        )}
      {children(trace)}
    </div>
  );
}
