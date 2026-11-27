"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState, type ReactNode } from "react";
import { Database, FlaskConical, HardDrive, Loader2, Menu, RefreshCw, X } from "lucide-react";
import { useData, type DataSource } from "@/lib/data-context";
import { cn, formatDate } from "@/lib/utils";
import { preloadDocVersions } from "@/lib/use-doc-versions";
import { preloadPartIs } from "@/lib/part-is";
import { NimbusShell, isNimbusRoute } from "@/components/nimbus/shell";
import { AdminShell } from "@/components/admin/admin-shell";

/** Cinco secciones: estado · lanzar una auditoría · revisar resultados · consultar documentación · entender el proceso. */
const NAV = [
  { href: "/", label: "Inicio" },
  { href: "/auditoria", label: "Auditoría" },
  { href: "/resultados", label: "Resultados" },
  { href: "/documentacion", label: "Documentación" },
  { href: "/proceso", label: "Proceso" },
];
const isActive = (pathname: string, href: string) => (href === "/" ? pathname === "/" : pathname.startsWith(href));

/** Identidad tipográfica propia de NIMBUS Aerospace (no es un logotipo de Airbus). */
export function Wordmark({ inverse = false, compact = false }: { inverse?: boolean; compact?: boolean }) {
  return (
    <span className="inline-flex items-center gap-3">
      <span className={cn("text-[19px] font-bold leading-none tracking-[0.2em]", inverse ? "text-white" : "text-primary")}>NIMBUS</span>
      <span className={cn("h-5 w-px", inverse ? "bg-white/40" : "bg-border-strong")} aria-hidden />
      <span className={cn("leading-tight", inverse ? "text-mist" : "text-muted-foreground")}>
        <span className="block text-[13px] font-semibold tracking-[0.04em]">Aerospace</span>
        {!compact && <span className="hidden text-[11.5px] xl:block">Document Intelligence Platform</span>}
      </span>
    </span>
  );
}

/** Selector de origen de los datos. Es una opción de demostración: vive en el pie y en el menú móvil. */
function SourceSwitch({ dark = false }: { dark?: boolean }) {
  const { source, setSource } = useData();
  const opts: { v: DataSource; label: string; icon: typeof HardDrive }[] = [
    { v: "local", label: "Datos reales", icon: HardDrive },
    { v: "prueba", label: "Datos prueba", icon: Database },
    { v: "demo", label: "Demostración", icon: FlaskConical },
  ];
  const TITLE: Record<DataSource, string> = {
    local: "Última ejecución local (out/audit_traces.json)",
    prueba: "Corpus oculto: carpeta 04 de Databricks (out/oculto/)",
    demo: "frontend/mock_data.json",
  };
  return (
    <div role="radiogroup" aria-label="Origen de los datos" className={cn("inline-flex flex-wrap rounded-[3px] border p-0.5", dark ? "border-white/30" : "border-border-strong")}>
      {opts.map(({ v, label, icon: Icon }) => (
        <button
          key={v}
          role="radio"
          aria-checked={source === v}
          onClick={() => setSource(v)}
          title={TITLE[v]}
          className={cn(
            "inline-flex cursor-pointer items-center gap-1.5 rounded-[2px] px-3 py-1 text-[13px] font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring",
            dark
              ? source === v
                ? "bg-white text-primary"
                : "text-mist hover:text-white"
              : source === v
                ? "bg-primary text-white"
                : "text-muted-foreground hover:text-primary",
          )}
        >
          <Icon className="size-3.5" aria-hidden />
          <span>{label}</span>
        </button>
      ))}
    </div>
  );
}

/** Franja de contexto: qué datos se están viendo. Los mock nunca se confunden con resultados. */
function AuditContext({ showRun }: { showRun: boolean }) {
  const { source, trace, status } = useData();
  if (source === "demo") {
    return (
      <div role="status" className="border-b border-ind-warn/30 bg-warn-bg">
        <p className="mx-auto flex max-w-[1280px] items-center gap-2 px-5 py-2 text-[13px] text-warn sm:px-8">
          <FlaskConical className="size-4 shrink-0 text-ind-warn" aria-hidden />
          <span>
            <strong className="font-semibold">Datos de demostración</strong> (frontend/mock_data.json): 2 documentos y 2 puntos de ejemplo. No son resultados del corpus.
          </span>
        </p>
      </div>
    );
  }
  if (source === "prueba") {
    return (
      <div role="status" className="border-b border-accent/30 bg-accent/5">
        <p className="mx-auto flex max-w-[1280px] flex-wrap items-center gap-x-2 gap-y-1 px-5 py-2 text-[13px] text-foreground sm:px-8">
          <Database className="size-4 shrink-0 text-accent" aria-hidden />
          <span>
            <strong className="font-semibold">Datos prueba</strong>: corpus oculto (carpeta 04 de Databricks, data/corpus_oculto), leído de out/oculto/
            {trace && (
              <>
                {" "}· ejecución <span className="font-mono font-medium">{trace.run_id}</span> · {formatDate(trace.started_at)}
              </>
            )}
          </span>
        </p>
      </div>
    );
  }
  if (!trace || !showRun) return null;
  return (
    <div className="border-b border-border bg-[#f8fafc]">
      <p className="mx-auto flex max-w-[1280px] flex-wrap items-center gap-x-5 gap-y-1 px-5 py-2 text-[13px] text-muted-foreground sm:px-8">
        <span>
          Ejecución <span className="font-mono font-medium text-foreground">{trace.run_id}</span>
        </span>
        <span>{formatDate(trace.started_at)}</span>
        <span>
          Entrada <span className="font-mono text-foreground">{trace.input_dir}</span>
        </span>
        {trace.input_dir === "mock" && <span className="font-medium text-warn">Generada con --mock: no procede de PDF reales</span>}
        {status?.running && (
          <Link href="/auditoria" className="inline-flex items-center gap-1.5 font-medium text-accent hover:underline">
            <Loader2 className="size-3.5 animate-spin" aria-hidden /> Auditoría en curso
          </Link>
        )}
      </p>
    </div>
  );
}

function Footer() {
  return (
    <footer className="mt-auto bg-primary text-white">
      <div className="mx-auto grid max-w-[1280px] gap-10 px-5 py-14 sm:px-8 md:grid-cols-[1.4fr_1fr_1fr_1.2fr]">
        <div>
          <Wordmark inverse compact />
          <p className="mt-5 max-w-sm text-[14px] leading-relaxed text-mist">
            Plataforma inteligente de auditoría, trazabilidad y verificación normativa de documentación técnica aeroespacial.
          </p>
        </div>
        <nav aria-label="Secciones">
          <p className="mb-3 text-[13px] font-semibold text-white">Plataforma</p>
          <ul className="space-y-2 text-[14px] text-mist">
            {NAV.map((n) => (
              <li key={n.href}>
                <Link href={n.href} className="hover:text-white hover:underline">
                  {n.label}
                </Link>
              </li>
            ))}
          </ul>
        </nav>
        <div>
          <p className="mb-3 text-[13px] font-semibold text-white">Fuentes de datos</p>
          <ul className="space-y-2 font-mono text-[12.5px] text-mist">
            <li>out/audit_traces.json</li>
            <li>out/respuestas.csv</li>
            <li>data/easa_clauses.json</li>
            <li>out/extraction/ (local)</li>
            <li>out/oculto/ (datos prueba)</li>
          </ul>
        </div>
        <div>
          <p className="mb-3 text-[13px] font-semibold text-white">Origen de los datos</p>
          <SourceSwitch dark />
          <p className="mt-2 text-[12.5px] text-mist">Datos prueba: corpus oculto (carpeta 04 de Databricks). Demostración: ejemplo de frontend/mock_data.json.</p>
          <p className="mb-3 mt-6 text-[13px] font-semibold text-white">Referencias</p>
          <ul className="space-y-2 text-[14px] text-mist">
            <li>Part-IS (EASA) · IS.I.OR.200–260</li>
            <li>STD-SEC-001 · LISTA-DOC</li>
            <li>Imagen: NASA, ISS Expedition 73 (iss073e0028091)</li>
          </ul>
        </div>
      </div>
      <div className="border-t border-white/15">
        <p className="mx-auto max-w-[1280px] px-5 py-5 text-[12.5px] text-mist sm:px-8">
          Proyecto para el Reto Airbus · IndesIAhack 2026. NIMBUS Aerospace no es un producto de Airbus. La salida oficial de la auditoría es respuestas.csv; esta interfaz la
          presenta y no audita.
        </p>
      </div>
    </footer>
  );
}

export function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  useEffect(() => {
    void preloadDocVersions();
    void preloadPartIs();
    // Fotos de las bandas: descargadas y decodificadas de antemano para que no «salten» al cambiar de página.
    for (const src of ["orbital-sunrise-iss073e0028091.jpg", "airborne-lab-sierra-nevada-ec98-44444-001.jpg"]) {
      const im = new Image();
      im.src = `/images/${src}`;
      void im.decode?.().catch(() => undefined);
    }
  }, []);
  // La pantalla de inicio de sesión no lleva barra ni pie (después de los hooks).
  if (pathname === "/login") return <>{children}</>;
  // Área del administrador general: barra lateral fija propia.
  if (pathname === "/admin" || pathname.startsWith("/admin/")) return <AdminShell>{children}</AdminShell>;
  // Interfaz de operario (Inicio, Hallazgos, Documentos). El resto es la vista técnica.
  if (isNimbusRoute(pathname)) return <NimbusShell>{children}</NimbusShell>;
  return <DetailShell pathname={pathname}>{children}</DetailShell>;
}

/** Vista detallada (rutas anteriores), accesible desde la pantalla única. */
function DetailShell({ children, pathname }: { children: ReactNode; pathname: string }) {
  const { reload, loading } = useData();
  const [open, setOpen] = useState(false);
  const home = false;
  useEffect(() => setOpen(false), [pathname]);

  return (
    <div className="flex min-h-dvh flex-col bg-card">
      <a href="#contenido" className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-2 focus:z-50 focus:rounded focus:bg-primary focus:px-3 focus:py-2 focus:text-white">
        Saltar al contenido
      </a>
      <header className="sticky top-0 z-40 border-b border-border bg-white/95 backdrop-blur-[2px]">
        <div className="mx-auto flex h-[72px] max-w-[1280px] items-center gap-6 px-5 sm:px-8">
          <Link href="/" aria-label="NIMBUS Aerospace, inicio" className="shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring">
            <Wordmark />
          </Link>
          <nav aria-label="Principal" className="ml-4 hidden h-full items-stretch gap-1 lg:flex">
            {NAV.map(({ href, label }) => {
              const active = isActive(pathname, href);
              return (
                <Link
                  key={href}
                  href={href}
                  aria-current={active ? "page" : undefined}
                  className={cn(
                    "flex items-center border-b-2 px-3 text-[15px] font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring",
                    active ? "border-b-primary text-primary" : "border-b-transparent text-foreground/80 hover:text-primary",
                  )}
                >
                  {label}
                </Link>
              );
            })}
          </nav>
          <div className="ml-auto flex items-center gap-2">
            <button
              onClick={() => void reload()}
              aria-label="Recargar datos"
              title="Recargar datos"
              className="grid size-9 cursor-pointer place-items-center rounded-[3px] text-muted-foreground transition-colors hover:bg-muted hover:text-primary focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
            >
              <RefreshCw className={cn("size-4", loading && "animate-spin")} aria-hidden />
            </button>
            <button
              onClick={() => setOpen(true)}
              className="inline-flex cursor-pointer items-center gap-2 rounded-[3px] px-3 py-2 text-[14px] font-medium text-primary hover:bg-muted lg:hidden"
              aria-expanded={open}
              aria-controls="menu-movil"
            >
              <Menu className="size-5" aria-hidden /> Menú
            </button>
          </div>
        </div>
        <AuditContext showRun={pathname.startsWith("/resultados") || pathname.startsWith("/auditoria")} />
      </header>

      {open && (
        <div id="menu-movil" className="fade-in fixed inset-0 z-50 flex flex-col bg-white lg:hidden" role="dialog" aria-modal="true" aria-label="Menú">
          <div className="flex h-[72px] items-center justify-between border-b border-border px-5">
            <Wordmark compact />
            <button onClick={() => setOpen(false)} className="inline-flex cursor-pointer items-center gap-2 rounded-[3px] px-3 py-2 text-[14px] font-medium text-primary hover:bg-muted">
              <X className="size-5" aria-hidden /> Cerrar
            </button>
          </div>
          <nav aria-label="Principal (móvil)" className="flex flex-col px-5 py-6">
            {NAV.map(({ href, label }) => (
              <Link
                key={href}
                href={href}
                aria-current={isActive(pathname, href) ? "page" : undefined}
                className={cn("border-b border-border py-4 text-[22px] font-semibold", isActive(pathname, href) ? "text-primary" : "text-foreground")}
              >
                {label}
              </Link>
            ))}
          </nav>
          <div className="mt-auto border-t border-border px-5 py-5">
            <p className="mb-2 text-[13px] font-semibold text-muted-foreground">Origen de los datos</p>
            <SourceSwitch />
          </div>
        </div>
      )}

      <main id="contenido" className={cn("flex-1", home ? "" : "mx-auto w-full max-w-[1280px] px-5 py-10 sm:px-8 sm:py-14")}>
        {children}
      </main>
      <Footer />
    </div>
  );
}
