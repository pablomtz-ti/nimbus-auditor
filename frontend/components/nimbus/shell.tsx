"use client";

import Link from "next/link";
import { createContext, useContext, useEffect, useLayoutEffect, useRef, useState, type ReactNode } from "react";
import { usePathname } from "next/navigation";
import { Menu, Plus, UserRound, X } from "lucide-react";
import { ROLE_LABEL, useSession } from "@/lib/session";
import { useData } from "@/lib/data-context";
import { useReviews } from "@/lib/review-store";
import { cn } from "@/lib/utils";
import { NewAuditDialog, type AuditMode } from "./new-audit";
import { ProfileDialog } from "./profile-dialog";

export const NAV: { href: string; label: string; admin?: boolean }[] = [
  { href: "/", label: "Inicio" },
  { href: "/hallazgos", label: "Revisión" },
  { href: "/documentos", label: "Documentos" },
  { href: "/admin", label: "Administración", admin: true },
];
export const isNimbusRoute = (p: string) => NAV.some((n) => (n.href === "/" ? p === "/" : p.startsWith(n.href)));
const isActive = (p: string, href: string) => (href === "/" ? p === "/" : p.startsWith(href));

const NewAuditCtx = createContext<(mode?: AuditMode) => void>(() => undefined);
/** Abre el diálogo «Nueva auditoría» desde cualquier página (opcionalmente con un modo elegido). */
export const useNewAudit = () => useContext(NewAuditCtx);

/** Logotipo tipográfico propio de NIMBUS (no es un logotipo de Airbus). */
function Wordmark() {
  return (
    <span className="flex items-center gap-2.5">
      <span className="text-[18px] font-bold tracking-[0.22em] text-white">NIMBUS</span>
    </span>
  );
}

/** Solo aparece cuando hay algo que contar: auditoría en curso o servidor sin conexión. */
function ServerDot() {
  const { status, statusError } = useData();
  if (!statusError && !status?.running) return null;
  return (
    <span className="hidden items-center gap-2 text-[14px] text-mist lg:inline-flex" role="status" aria-live="polite" title={statusError ?? undefined}>
      <span className={cn("size-2 rounded-full", statusError ? "bg-ind-warn" : "animate-pulse bg-[#7fd3ea]")} aria-hidden />
      {statusError ? "Servidor sin conexión" : "Auditando…"}
    </span>
  );
}

/** PRUEBA DE TIPOGRAFÍA (temporal): cambia la fuente de toda la interfaz para comparar. */
const FONTS = [
  ["inter", "Inter (actual, oficial Airbus)"],
  ["plex", "IBM Plex Sans"],
  ["archivo", "Archivo"],
  ["public", "Public Sans"],
  ["source", "Source Sans 3"],
] as const;
function FontTrial() {
  const [font, setFont] = useState("inter");
  useEffect(() => {
    try {
      const f = localStorage.getItem("nimbus.font");
      if (f) setFont(f);
    } catch {
      /* sin almacenamiento */
    }
  }, []);
  useEffect(() => {
    if (font === "inter") delete document.documentElement.dataset.font;
    else document.documentElement.dataset.font = font;
    try {
      localStorage.setItem("nimbus.font", font);
    } catch {
      /* sin almacenamiento */
    }
  }, [font]);
  return (
    <label className="flex items-center gap-2">
      Tipografía
      <select value={font} onChange={(e) => setFont(e.target.value)} className="cursor-pointer rounded-full border border-white/25 bg-transparent px-3 py-1 text-[13.5px] text-white outline-none [&>option]:text-foreground">
        {FONTS.map(([v, l]) => (
          <option key={v} value={v}>
            {l}
          </option>
        ))}
      </select>
    </label>
  );
}

function SourceSwitch() {
  const { source, setSource } = useData();
  return (
    <span className="inline-flex rounded-full border border-white/25 p-1" role="radiogroup" aria-label="Origen de los datos">
      {(
        [
          ["local", "Datos reales"],
          ["prueba", "Datos prueba"],
          ["demo", "Ejemplo"],
        ] as const
      ).map(([v, l]) => (
        <button
          key={v}
          role="radio"
          aria-checked={source === v}
          onClick={() => setSource(v)}
          className={cn("cursor-pointer rounded-full px-3.5 py-1 text-[13.5px] font-medium", source === v ? "bg-white text-primary" : "text-mist hover:text-white")}
        >
          {l}
        </button>
      ))}
    </span>
  );
}

/** «Mi perfil»: botón redondo con borde fino dentro de la barra, al final. Abre la ventana de perfil (profile-dialog.tsx). */
function ProfileButton({ onOpen }: { onOpen: () => void }) {
  const { user } = useSession();
  return (
    <button
      onClick={onOpen}
      disabled={!user}
      aria-haspopup="dialog"
      className="glass inline-flex h-11 shrink-0 cursor-pointer items-center gap-2 rounded-full px-4 text-[15px] font-medium text-white transition-colors hover:bg-white/20 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white disabled:cursor-default"
    >
      <UserRound className="size-[18px]" aria-hidden />
      <span className="max-sm:sr-only">Mi perfil</span>
    </button>
  );
}

export function NimbusShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  const { source, trace } = useData();
  const { setRun } = useReviews();
  const [audit, setAudit] = useState<{ open: boolean; mode?: AuditMode }>({ open: false });
  const [menu, setMenu] = useState(false);
  const [profile, setProfile] = useState(false);
  const { can } = useSession();
  const nav = NAV.filter((n) => !n.admin || can.manage);
  useEffect(() => setMenu(false), [pathname]);

  // La revisión humana se guarda por ejecución.
  useEffect(() => {
    if (trace) setRun(`${source}-${trace.run_id}`);
  }, [trace, source, setRun]);

  // En Inicio el panel de lanzar ya está en el hero: el botón lleva a él en lugar de abrir otro diálogo.
  const openAudit = (mode?: AuditMode) => {
    const pane = pathname === "/" ? document.getElementById("lanzar") : null;
    if (pane) {
      pane.scrollIntoView({ behavior: "smooth", block: "center" });
      pane.classList.remove("pane-flash");
      void pane.offsetWidth;
      pane.classList.add("pane-flash");
      pane.querySelector<HTMLElement>("[role=radio][aria-checked=true]")?.focus({ preventScroll: true });
    } else setAudit({ open: true, mode });
  };

  // Indicador de la sección activa que se desliza entre enlaces.
  const navRef = useRef<HTMLElement>(null);
  const [pill, setPill] = useState<{ left: number; width: number } | null>(null);
  useLayoutEffect(() => {
    const measure = () => {
      const el = navRef.current?.querySelector<HTMLElement>("[aria-current=page]");
      setPill(el ? { left: el.offsetLeft, width: el.offsetWidth } : null);
    };
    measure();
    window.addEventListener("resize", measure);
    return () => window.removeEventListener("resize", measure);
  }, [pathname]);

  return (
    <NewAuditCtx.Provider value={openAudit}>
      <div className="flex min-h-dvh flex-col bg-surface">
        <a href="#contenido" className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-2 focus:z-[60] focus:rounded focus:bg-white focus:px-3 focus:py-2 focus:text-primary">
          Saltar al contenido
        </a>

        {/* Barra flotante: siempre visible, también al hacer scroll */}
        <header className="fixed inset-x-6 top-4 z-40">
          <div className="nav-glass mx-auto flex h-16 max-w-[1320px] items-center gap-4 rounded-2xl pl-5 pr-2.5">
            <Link href="/" aria-label="NIMBUS, inicio" className="shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white">
              <Wordmark />
            </Link>
            <nav ref={navRef} aria-label="Principal" className="relative ml-auto hidden items-center gap-1 md:flex">
              {pill && (
                <span
                  className="nav-pill pointer-events-none absolute inset-y-0 rounded-full bg-white/15"
                  style={{ transform: `translateX(${pill.left}px)`, width: pill.width }}
                  aria-hidden
                />
              )}
              {nav.map(({ href, label }) => (
                <Link
                  key={href}
                  href={href}
                  aria-current={isActive(pathname, href) ? "page" : undefined}
                  className={cn(
                    "relative rounded-full px-4 py-2 text-[15.5px] font-medium transition-colors duration-300 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white",
                    isActive(pathname, href) ? "text-white" : "text-mist hover:text-white",
                  )}
                >
                  {label}
                </Link>
              ))}
            </nav>
            <div className="ml-auto flex items-center gap-2.5 md:ml-0">
              <ServerDot />
              <ProfileButton onOpen={() => setProfile(true)} />
              <button onClick={() => setMenu(true)} className="grid size-11 cursor-pointer place-items-center rounded-full text-white hover:bg-white/10 md:hidden" aria-label="Abrir menú" aria-expanded={menu}>
                <Menu className="size-5" />
              </button>
            </div>
          </div>
        </header>

        {menu && (
          <div className="fade-in fixed inset-0 z-50 flex flex-col bg-primary-deep text-white md:hidden" role="dialog" aria-modal="true" aria-label="Menú">
            <div className="flex h-[88px] items-center justify-between px-6">
              <Wordmark />
              <button onClick={() => setMenu(false)} className="grid size-11 cursor-pointer place-items-center rounded-full hover:bg-white/10" aria-label="Cerrar menú">
                <X className="size-5" />
              </button>
            </div>
            <nav aria-label="Principal (móvil)" className="flex flex-col px-6">
              {nav.map(({ href, label }) => (
                <Link
                  key={href}
                  href={href}
                  aria-current={isActive(pathname, href) ? "page" : undefined}
                  className={cn("font-display border-b border-white/10 py-5 text-[30px] font-medium", isActive(pathname, href) ? "text-white" : "text-mist")}
                >
                  {label}
                </Link>
              ))}
            </nav>
            <div className="mt-auto px-6 pb-8">
              <SourceSwitch />
            </div>
          </div>
        )}

        {source === "demo" && (
          <p className="fixed bottom-4 left-1/2 z-30 -translate-x-1/2 rounded-full bg-warn px-5 py-2 text-[14px] font-medium text-white shadow-lg" role="status">
            Datos de ejemplo: no son el resultado de una auditoría
          </p>
        )}

        <main id="contenido" className="flex-1 p-1.5">
          {children}
        </main>

        <footer className="mx-1.5 mb-1.5 flex items-center gap-6 rounded-[20px] bg-primary px-8 py-4 text-[13.5px] text-mist">
          <span className="font-bold tracking-[0.22em] text-white">NIMBUS</span>
          <span>NIMBUS Aerospace es una empresa ficticia; no es un producto de Airbus. Fotografías: NASA.</span>
          <span className="ml-auto flex items-center gap-5">
            <FontTrial />
            <SourceSwitch />
            {can.technical && (
              <Link href="/resultados" className="hover:text-white hover:underline">
                Vista técnica
              </Link>
            )}
          </span>
        </footer>
      </div>
      <ProfileDialog open={profile} onOpenChange={setProfile} />
      <NewAuditDialog open={audit.open} initialMode={audit.mode} onOpenChange={(o) => setAudit((a) => ({ ...a, open: o }))} />
    </NewAuditCtx.Provider>
  );
}
