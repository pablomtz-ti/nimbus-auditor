"use client";

/**
 * Envoltorio del área del administrador general: barra lateral fija a la izquierda (siempre visible en escritorio,
 * cajón en móvil) y un contexto con los datos de uso (/local/admin/usage) y las tarifas, compartido por las páginas.
 */
import Link from "next/link";
import { usePathname } from "next/navigation";
import { createContext, useCallback, useContext, useEffect, useState, type ReactNode } from "react";
import { ExternalLink, FileUp, LayoutDashboard, LogOut, Menu, Search, Users, X, type LucideIcon } from "lucide-react";
import { ROLE_LABEL, useSession } from "@/lib/session";
import { cn } from "@/lib/utils";
import { DEFAULT_PRICES, type Price, type RunUsage } from "@/lib/admin-model";

/* ------------------------------------------------------------------ datos compartidos */

export type Score = { precision: number; recall: number; f1: number; pct_clausulas: number; presentados: number; aciertos: number; defectos_clave: number; canal: Record<string, [number, number]> };
export type Report = { at: string; completo?: Score; sin_nucleo?: Score } | null;

type AdminData = {
  runs: RunUsage[] | null;
  report: Report;
  error: string | null;
  reload: () => void;
  prices: Record<string, Price | null>;
  setPrice: (endpoint: string, p: Price | null) => void;
  resetPrices: () => void;
};

const Ctx = createContext<AdminData | null>(null);
export const useAdmin = () => {
  const c = useContext(Ctx);
  if (!c) throw new Error("useAdmin fuera de AdminShell");
  return c;
};

function AdminDataProvider({ children }: { children: ReactNode }) {
  const [runs, setRuns] = useState<RunUsage[] | null>(null);
  const [report, setReport] = useState<Report>(null);
  const [error, setError] = useState<string | null>(null);
  const [prices, setPrices] = useState<Record<string, Price | null>>(DEFAULT_PRICES);

  const reload = useCallback(() => {
    fetch("/local/admin/usage", { cache: "no-store" })
      .then(async (r) => {
        const j = await r.json();
        if (!r.ok) throw new Error(j.error ?? "No se pudo leer el uso de modelos");
        setRuns(j.runs ?? []);
        setReport(j.report ?? null);
        setError(null);
      })
      .catch((e: Error) => {
        setRuns([]);
        setError(e.message);
      });
  }, []);
  useEffect(() => reload(), [reload]);

  // Tarifas: en la BBDD del servidor (/local/admin/prices), compartidas por todos los administradores.
  const applyPrices = (r: Response) =>
    r.json().then((j: { prices?: Record<string, Price | null>; error?: string }) => {
      if (!r.ok || !j.prices) throw new Error(j.error ?? "No se pudieron guardar las tarifas");
      setPrices({ ...DEFAULT_PRICES, ...j.prices });
    });
  useEffect(() => {
    fetch("/local/admin/prices", { cache: "no-store" })
      .then(applyPrices)
      .catch(() => undefined); // sin respuesta: tarifas por defecto
  }, []);
  const setPrice = (endpoint: string, p: Price | null) => {
    setPrices((cur) => ({ ...cur, [endpoint]: p }));
    fetch("/local/admin/prices", { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ endpoint, price: p }) })
      .then(applyPrices)
      .catch((e: Error) => setError(e.message));
  };
  const resetPrices = () => {
    fetch("/local/admin/prices", { method: "DELETE" })
      .then(applyPrices)
      .catch((e: Error) => setError(e.message));
  };

  return <Ctx.Provider value={{ runs, report, error, reload, prices, setPrice, resetPrices }}>{children}</Ctx.Provider>;
}

/* ------------------------------------------------------------------ barra lateral */

const NAV: { href: string; label: string; icon: LucideIcon }[] = [
  { href: "/admin", label: "Panel", icon: LayoutDashboard },
  { href: "/admin/documentos", label: "Documentación", icon: FileUp },
  { href: "/admin/usuarios", label: "Usuarios", icon: Users },
];
const AUDITOR_VIEWS = [
  { href: "/hallazgos", label: "Revisión" },
  { href: "/documentos", label: "Documentos auditados" },
];

const initials = (name: string) =>
  name
    .split(/\s+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((w) => w[0]?.toUpperCase())
    .join("");

function Sidebar({ onNavigate }: { onNavigate?: () => void }) {
  const pathname = usePathname();
  const { user, logout } = useSession();
  const active = (href: string) => (href === "/admin" ? pathname === "/admin" : pathname.startsWith(href));
  return (
    <div className="flex h-full flex-col">
      <div className="px-6 pb-6 pt-7">
        <span className="text-[18px] font-bold tracking-[0.22em] text-white">NIMBUS</span>
        <p className="mt-1 text-[12.5px] text-mist">Administración</p>
      </div>

      <nav aria-label="Administración" className="flex flex-col gap-1 px-3">
        {NAV.map(({ href, label, icon: Icon }) => (
          <Link
            key={href}
            href={href}
            onClick={onNavigate}
            aria-current={active(href) ? "page" : undefined}
            className={cn(
              "flex items-center gap-3 rounded-xl px-3 py-2.5 text-[15px] font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-white",
              active(href) ? "bg-white text-primary shadow-[0_6px_20px_-10px_rgba(0,0,0,0.6)]" : "text-mist hover:bg-white/10 hover:text-white",
            )}
          >
            <Icon className="size-[18px] shrink-0" aria-hidden />
            {label}
          </Link>
        ))}
      </nav>

      <div className="mt-8 px-6">
        <p className="eyebrow text-[11px] text-steel">Vistas del auditor</p>
      </div>
      <nav aria-label="Vistas del auditor" className="mt-2 flex flex-col gap-0.5 px-3">
        {AUDITOR_VIEWS.map(({ href, label }) => (
          <Link key={href} href={href} onClick={onNavigate} className="flex items-center gap-3 rounded-xl px-3 py-2 text-[14px] text-mist hover:bg-white/10 hover:text-white">
            <Search className="size-4 shrink-0" aria-hidden />
            {label}
            <ExternalLink className="ml-auto size-3.5 opacity-60" aria-hidden />
          </Link>
        ))}
      </nav>

      <div className="mt-auto space-y-3 p-3">
        {user && (
          <div className="flex items-center gap-3 rounded-2xl bg-white/[0.07] p-3 ring-1 ring-white/10">
            <span className="grid size-10 shrink-0 place-items-center rounded-full bg-white text-[14px] font-semibold text-primary" aria-hidden>
              {initials(user.name)}
            </span>
            <span className="min-w-0 flex-1 leading-tight">
              <span className="block truncate text-[14px] font-semibold text-white">{user.name}</span>
              <span className="block truncate text-[12.5px] text-mist">{ROLE_LABEL[user.role]}</span>
            </span>
            <button onClick={() => void logout()} className="grid size-9 shrink-0 cursor-pointer place-items-center rounded-full text-mist hover:bg-white/10 hover:text-white" aria-label="Cerrar sesión" title="Cerrar sesión">
              <LogOut className="size-4" />
            </button>
          </div>
        )}
      </div>
    </div>
  );
}

export function AdminShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  const [open, setOpen] = useState(false);
  useEffect(() => setOpen(false), [pathname]);
  return (
    <AdminDataProvider>
      <div className="min-h-dvh bg-surface">
        <a href="#contenido" className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-2 focus:z-[60] focus:rounded focus:bg-white focus:px-3 focus:py-2 focus:text-primary">
          Saltar al contenido
        </a>

        {/* barra lateral fija (escritorio) */}
        <aside className="fixed inset-y-0 left-0 z-40 hidden w-[264px] bg-primary-deep lg:block">
          <Sidebar />
        </aside>

        {/* barra superior y cajón (móvil) */}
        <header className="sticky top-0 z-40 flex h-14 items-center justify-between bg-primary-deep px-4 lg:hidden">
          <span className="text-[16px] font-bold tracking-[0.22em] text-white">NIMBUS</span>
          <button onClick={() => setOpen(true)} className="grid size-10 cursor-pointer place-items-center rounded-full text-white hover:bg-white/10" aria-label="Abrir menú" aria-expanded={open}>
            <Menu className="size-5" />
          </button>
        </header>
        {open && (
          <div className="fixed inset-0 z-50 lg:hidden" role="dialog" aria-modal="true" aria-label="Menú de administración">
            <div className="fade-in absolute inset-0 bg-primary-deep/60" onClick={() => setOpen(false)} aria-hidden />
            <aside className="sheet-in absolute inset-y-0 left-0 w-[284px] bg-primary-deep">
              <button onClick={() => setOpen(false)} className="absolute right-3 top-5 grid size-9 cursor-pointer place-items-center rounded-full text-white hover:bg-white/10" aria-label="Cerrar menú">
                <X className="size-5" />
              </button>
              <Sidebar onNavigate={() => setOpen(false)} />
            </aside>
          </div>
        )}

        <main id="contenido" className="lg:pl-[264px]">
          <div className="mx-auto max-w-[1280px] px-4 py-6 sm:px-8 sm:py-8">{children}</div>
        </main>
      </div>
    </AdminDataProvider>
  );
}
