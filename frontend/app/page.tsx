"use client";

/**
 * Inicio = espacio de trabajo del trabajador: qué le queda por hacer y cuánto ha avanzado.
 *  · Banda: cuántos puntos quedan, barra de avance, acceso directo y buscador.
 *  · Avisos (solo si los hay): puntos pendientes de aclarar y documentos no vigentes.
 *  · «Siguientes puntos» (lo dudoso primero) y «Por documento»: cuánto queda en cada uno.
 * Datos: audit_traces.json y la revisión guardada en este navegador. Nada se inventa.
 */
import Link from "next/link";
import { useRouter } from "next/navigation";
import {
  useEffect,
  useMemo,
  useState,
  type CSSProperties,
  type ReactNode,
} from "react";
import {
  ArrowRight,
  Check,
  CircleHelp,
  FileSpreadsheet,
  Search,
  TriangleAlert,
} from "lucide-react";
import { useData } from "@/lib/data-context";
import {
  enrichFindings,
  searchableText,
  sortFindings,
  type FindingRow,
} from "@/lib/findings";
import { exportReviews, reviewKey, useReviews } from "@/lib/review-store";
import { useSession } from "@/lib/session";
import { cn } from "@/lib/utils";
import { useDocVersions, versionState } from "@/lib/use-doc-versions";
import {
  EmptyHint,
  StatusPill,
  familyName,
  lightBtn,
  outlineBtn,
} from "@/components/nimbus/ui";
import { Where } from "@/components/nimbus/location";

const keyOf = (f: FindingRow) => f.finding_id || `i${f.idx}`;
const card =
  "rise rounded-[22px] bg-white p-6 shadow-[0_1px_2px_rgba(0,32,91,0.05),0_12px_32px_-20px_rgba(0,32,91,0.25)]";
const delay = (ms: number) => ({ "--d": `${ms}ms` }) as CSSProperties;
const QUEUE_PREVIEW = 6;
/** Enlace «Ver todos» de las cabeceras de tarjeta: botón con borde, visible a primera vista. */
const seeAll =
  "inline-flex items-center gap-1 rounded-full border border-primary/25 bg-white px-3 py-1 text-[13.5px] font-semibold text-primary transition-colors hover:border-primary hover:bg-accent-soft";
/** Tarjeta de lista: solo las filas (el encabezado va fuera, con CardHead). */
const listCard = cn(card.replace("rise ", ""), "overflow-hidden p-0");

/* ------------------------------------------------------------------ piezas */

/** Fecha calculada en el cliente (evita desajustes de hidratación). */
function useGreeting() {
  const [g, setG] = useState<{ date: string } | null>(null);
  useEffect(() => {
    const now = new Date();
    const date = now.toLocaleDateString("es-ES", {
      weekday: "long",
      day: "numeric",
      month: "long",
    });
    setG({
      date: date.charAt(0).toUpperCase() + date.slice(1),
    });
  }, []);
  return g;
}

function Bar({
  done,
  total,
  className,
}: {
  done: number;
  total: number;
  className?: string;
}) {
  return (
    <span
      className={cn(
        "block h-1.5 overflow-hidden rounded-full bg-muted",
        className,
      )}
      aria-hidden
    >
      <span
        className="bar-fill block h-full rounded-full bg-gradient-to-r from-accent to-ring"
        style={{ width: `${total ? (done / total) * 100 : 0}%` }}
      />
    </span>
  );
}

/** Anillo de avance (revisados / total) con el porcentaje en el centro. */
function Ring({ done, total }: { done: number; total: number }) {
  const r = 28;
  const c = 2 * Math.PI * r;
  const pct = total ? done / total : 0;
  return (
    <span className="relative grid size-[72px] shrink-0 place-items-center" role="img" aria-label={`${done} de ${total} revisados`}>
      <svg viewBox="0 0 72 72" className="absolute inset-0 -rotate-90" aria-hidden>
        <circle cx="36" cy="36" r={r} fill="none" stroke="rgba(255,255,255,0.18)" strokeWidth="6" />
        <circle cx="36" cy="36" r={r} fill="none" stroke="#7fd3ea" strokeWidth="6" strokeLinecap="round" strokeDasharray={c} strokeDashoffset={c * (1 - pct)} className="ring-progress" />
      </svg>
      <span className="text-[15px] font-medium tabular">{Math.round(pct * 100)}%</span>
    </span>
  );
}

/** Pendientes por tipo de hallazgo: barras horizontales de una sola serie (un color), ordenadas de mayor a menor, con
 *  etiqueta y cifra al lado de cada barra. Cada fila lleva a Revisión filtrada por ese tipo. */
function TypeChart({ rows, total }: { rows: [string, number][]; total: number }) {
  const max = Math.max(...rows.map(([, n]) => n), 1);
  return (
    <section className="rise" style={delay(180)} aria-label="Pendientes por tipo">
      <CardHead title="Pendientes por tipo" count={total} />
      <div className={cn(listCard, "p-5")}>
      <ul className="space-y-2.5">
        {rows.map(([tipo, n]) => (
          <li key={tipo}>
            <Link
              href={`/hallazgos?tipo=${encodeURIComponent(tipo)}`}
              title={`${tipo}: ${n} de ${total} (${Math.round((n / total) * 100)} %). Ver en Revisión`}
              className="group block rounded-lg px-1.5 py-1 -mx-1.5 transition-colors hover:bg-accent-soft/50"
            >
              <span className="flex items-baseline justify-between gap-3 text-[13.5px]">
                <span className="truncate text-foreground">{tipo}</span>
                <span className="font-medium text-primary tabular">{n}</span>
              </span>
              <span className="mt-1 block h-2 overflow-hidden rounded-full bg-muted" aria-hidden>
                <span className="bar-fill block h-full rounded-full bg-gradient-to-r from-accent to-ring" style={{ width: `${(n / max) * 100}%` }} />
              </span>
            </Link>
          </li>
        ))}
      </ul>
      </div>
    </section>
  );
}

/** Encabezado de sección: va fuera de la tarjeta, sobre el fondo de la página; la tarjeta solo lleva las filas. */
function CardHead({
  title,
  count,
  aside,
}: {
  title: string;
  count?: number;
  aside?: ReactNode;
}) {
  return (
    <div className="mb-2.5 flex items-center justify-between gap-3 px-1">
      <h2 className="flex items-baseline gap-2.5">
        <span className="font-display text-[19px] font-medium tracking-[-0.01em] text-primary">{title}</span>
        {count !== undefined && (
          <span className="text-[14px] text-muted-foreground tabular">{count}</span>
        )}
      </h2>
      {aside}
    </div>
  );
}

function SearchBox({ rows }: { rows: FindingRow[] }) {
  const router = useRouter();
  const [q, setQ] = useState("");
  const t = q.trim().toLowerCase();
  const matches = useMemo(
    () =>
      t.length < 2
        ? []
        : sortFindings(rows.filter((f) => searchableText(f).includes(t))),
    [rows, t],
  );
  const hits = matches.slice(0, 6);
  return (
    <form
      role="search"
      className="relative"
      onSubmit={(e) => {
        e.preventDefault();
        if (t) router.push(`/hallazgos?q=${encodeURIComponent(q.trim())}`);
      }}
    >
      <Search
        className="pointer-events-none absolute left-5 top-1/2 size-5 -translate-y-1/2 text-subtle"
        aria-hidden
      />
      <input
        value={q}
        onChange={(e) => setQ(e.target.value)}
        placeholder="Buscar punto, documento, cláusula o ID"
        aria-label="Buscar puntos"
        className="h-14 w-full rounded-2xl bg-white py-3.5 pl-14 pr-5 text-[16px] text-foreground shadow-[0_12px_32px_-14px_rgba(0,0,0,0.5)] outline-none placeholder:text-subtle focus:ring-2 focus:ring-white/60"
      />
      {hits.length > 0 && (
        <div className="fade-in absolute inset-x-0 top-[calc(100%+8px)] z-20 overflow-hidden rounded-2xl bg-white text-foreground shadow-[0_24px_60px_-16px_rgba(0,0,0,0.55)]">
          <ul>
            {hits.map((f) => (
              <li key={f.idx}>
                <Link
                  href={`/hallazgos?h=${keyOf(f)}`}
                  className="flex items-center gap-4 border-b border-border px-5 py-3 hover:bg-surface"
                >
                  <span className="min-w-0 flex-1">
                    <Where
                      ubicacion={f.ubicacion}
                      inline
                      itemClass="text-[15px]"
                    />
                    <span className="mt-1 block truncate text-[13.5px] text-muted-foreground">
                      {f.documento} ·{" "}
                      <span className="font-mono">{f.clausula}</span> · {f.tipo}
                    </span>
                  </span>
                  <StatusPill status={f.status} />
                </Link>
              </li>
            ))}
          </ul>
          <button
            type="submit"
            className="flex w-full cursor-pointer items-center justify-between px-5 py-3 text-[14.5px] font-semibold text-primary hover:bg-surface"
          >
            Ver los {matches.length} resultados en Revisión{" "}
            <ArrowRight className="size-4" aria-hidden />
          </button>
        </div>
      )}
    </form>
  );
}

/* ------------------------------------------------------------------ página */

export default function Page() {
  const { trace, status, loading, error } = useData();
  const { reviews, runId } = useReviews();
  const { user, can } = useSession();
  const versions = useDocVersions();
  const greeting = useGreeting();

  const rows = useMemo(() => (trace ? enrichFindings(trace) : []), [trace]);
  const work = useMemo(
    () => sortFindings(rows.filter((f) => f.status !== "descartado")),
    [rows],
  );
  const todo = useMemo(
    () => work.filter((f) => !reviews[reviewKey(f)]),
    [work, reviews],
  );
  const marks = useMemo(() => {
    const m = { acuerdo: 0, desacuerdo: 0, duda: 0 };
    for (const f of work) {
      const r = reviews[reviewKey(f)];
      if (r) m[r.mark] += 1;
    }
    return m;
  }, [work, reviews]);
  const notInForce = useMemo(
    () =>
      trace && versions
        ? trace.docs.filter(
            (d) => versionState(versions.get(d.doc_code)) === "no_vigente",
          ).length
        : 0,
    [trace, versions],
  );

  // Cola por documento: primero los que tienen hallazgos dudosos, luego los que más trabajo acumulan.
  const queue = useMemo(() => {
    const m = new Map<
      string,
      {
        code: string;
        family: string | null;
        total: number;
        left: number;
        doubtful: number;
      }
    >();
    for (const f of work) {
      const g = m.get(f.documento) ?? {
        code: f.documento,
        family: f.family,
        total: 0,
        left: 0,
        doubtful: 0,
      };
      g.total += 1;
      if (!reviews[reviewKey(f)]) {
        g.left += 1;
        if (f.status === "revisar") g.doubtful += 1;
      }
      m.set(f.documento, g);
    }
    return [...m.values()]
      .filter((g) => g.left > 0)
      .sort(
        (a, b) =>
          b.doubtful - a.doubtful ||
          b.left - a.left ||
          a.code.localeCompare(b.code, "es"),
      );
  }, [work, reviews]);

  const byType = useMemo(() => {
    const m = new Map<string, number>();
    for (const f of can.review ? todo : work) m.set(f.tipo, (m.get(f.tipo) ?? 0) + 1);
    return [...m.entries()].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], "es"));
  }, [todo, work, can.review]);
  const next = can.review ? todo[0] : work[0];
  const upcoming = (can.review ? todo : work).slice(0, 5);
  const done = work.length - todo.length;
  const shownQueue = queue.slice(0, QUEUE_PREVIEW);
  const pending = (can.review ? todo : work).length;
  const doubtful = (can.review ? todo : work).filter((f) => f.status === "revisar").length;

  return (
    <>
      {/* ================================================================ hero */}
      <section className="relative rounded-[20px] bg-primary-deep text-white">
        {/* fondo: foto con degradado (recortada en su propia capa para que el desplegable del buscador no se corte) */}
        <div className="absolute inset-0 overflow-hidden rounded-[20px]" aria-hidden>
          <img
            src="/images/above-clouds-afrc2026-0240-026.jpg"
            alt=""
            decoding="sync"
            className="size-full object-cover object-center opacity-45"
          />
          <div className="absolute inset-0 bg-gradient-to-br from-primary-deep/95 via-primary/70 to-primary-deep/90" />
        </div>

        <div className="relative mx-auto max-w-[1184px] px-8 pb-8 pt-[112px]">
          <div className="grid items-start gap-8 lg:grid-cols-[minmax(0,1fr)_380px]">
            {/* ---- izquierda: saludo + buscador */}
            <div className="min-w-0">
              <p className="eyebrow text-mist">
                {greeting ? greeting.date : "\u00a0"}
              </p>
              <h1 className="font-display mt-3 text-[40px] font-medium leading-[1.05] tracking-[-0.025em] sm:text-[52px]">
                {/* Solo la cuenta de una persona (admin) se saluda por su nombre; calidad/técnico son cuentas de rol. */}
                {user?.role === "admin" && user.name
                  ? `Hola, ${user.name.split(" ")[0]}`
                  : user?.name || "Bienvenido"}
              </h1>
              <p className="mt-3 max-w-xl text-[17px] leading-snug text-mist">
                {!trace
                  ? (error?.split("\n")[0] ?? (loading ? "Cargando tu auditoría…" : "Cuando haya una auditoría, tus puntos aparecerán aquí."))
                  : pending === 0
                    ? work.length
                      ? "Has revisado todos los puntos. Ya puedes exportar tus dictámenes."
                      : "Esta auditoría no tiene puntos pendientes."
                    : can.review
                      ? `Quedan ${pending} ${pending === 1 ? "punto" : "puntos"} por revisar en ${queue.length} ${queue.length === 1 ? "documento" : "documentos"}${doubtful > 0 ? `, ${doubtful} de ellos dudosos` : ""}.`
                      : `Esta auditoría tiene ${pending} ${pending === 1 ? "punto" : "puntos"} en ${queue.length} ${queue.length === 1 ? "documento" : "documentos"}.`}
              </p>
              <div className="mt-6 max-w-xl">
                <SearchBox rows={rows} />
              </div>
            </div>

            {/* ---- derecha: siguiente punto y avance */}
            {trace && work.length > 0 && (
              <aside className="glass-strong rise rounded-[22px] p-5" aria-label="Siguiente punto">
                <div className="flex items-center gap-4">
                  {can.review && <Ring done={done} total={work.length} />}
                  <div className="min-w-0">
                    <p className="text-[13.5px] text-mist">{can.review ? (done > 0 ? "Sigue por aquí" : "Empieza por aquí") : "Primer punto"}</p>
                    {next ? (
                      <p className="mt-0.5 truncate text-[16px] font-medium text-white" title={next.ubicacion}>{next.ubicacion}</p>
                    ) : (
                      <p className="mt-0.5 text-[16px] font-medium text-white">Todo revisado</p>
                    )}
                    {next && (
                      <p className="truncate text-[13.5px] text-mist">
                        {next.documento} · <span className="font-mono">{next.clausula}</span>
                      </p>
                    )}
                  </div>
                </div>
                {next && (
                  <Link href={`/hallazgos?h=${keyOf(next)}`} className={cn(lightBtn, "mt-4 w-full justify-center")}>
                    {!can.review ? "Ver los puntos" : done > 0 ? "Continuar donde lo dejé" : "Empezar a revisar"} <ArrowRight aria-hidden />
                  </Link>
                )}
              </aside>
            )}
          </div>

          {/* ---- indicadores */}
          {trace && work.length > 0 && (
            <dl className="mt-8 grid grid-cols-2 gap-3 lg:grid-cols-4">
              {[
                { label: can.review ? "Por revisar" : "Puntos", value: pending, href: "/hallazgos" },
                { label: "Dudosos", value: doubtful, href: "/hallazgos?estado=revisar" },
                { label: "Documentos", value: queue.length, href: "/documentos" },
                { label: can.review ? "Revisados" : "Descartados", value: can.review ? `${Math.round((done / work.length) * 100)} %` : rows.length - work.length, href: "/hallazgos" },
              ].map((k) => (
                <Link key={k.label} href={k.href} className="glass group rounded-2xl px-5 py-4 transition-colors hover:bg-white/20">
                  <dd className="font-display text-[30px] font-medium leading-none tracking-[-0.02em] tabular">{k.value}</dd>
                  <dt className="mt-1.5 text-[14px] text-mist group-hover:text-white">{k.label}</dt>
                </Link>
              ))}
            </dl>
          )}
        </div>
      </section>

      {/* ================================================================ espacio de trabajo */}
      {!trace ? (
        <div className="mt-1.5 rounded-[20px] bg-white">
          <EmptyHint
            title={loading ? "Cargando…" : "No hay ninguna auditoría cargada"}
          >
            Cuando el administrador suba documentación y se procese, tus puntos aparecerán aquí.
          </EmptyHint>
        </div>
      ) : (
        <div className="mt-1.5 rounded-[20px] bg-[#e7edf4] px-3 py-6 sm:px-6 sm:py-8">
        <div className="mx-auto flex max-w-[1184px] flex-col gap-5">
          {/* ---------------- avisos: solo si hay algo que atender */}
          {(marks.duda > 0 || notInForce > 0) && (
            <div
              className="rise flex flex-wrap items-center gap-x-6 gap-y-2 rounded-2xl bg-white px-5 py-3 text-[14.5px] shadow-[0_1px_2px_rgba(0,32,91,0.05)]"
              role="status"
            >
              {marks.duda > 0 && (
                <span className="inline-flex items-center gap-2 text-foreground">
                  <CircleHelp className="size-4 shrink-0 text-accent" aria-hidden />
                  {marks.duda} {marks.duda === 1 ? "punto espera" : "puntos esperan"} aclaración
                </span>
              )}
              {notInForce > 0 && (
                <Link
                  href="/documentos?vigencia=no_vigente"
                  className="inline-flex items-center gap-2 font-medium text-warn hover:underline"
                >
                  <TriangleAlert className="size-4 shrink-0" aria-hidden />
                  {notInForce} {notInForce === 1 ? "documento no vigente" : "documentos no vigentes"} según la lista maestra
                </Link>
              )}
            </div>
          )}

          {/* ---------------- puntos por revisar */}
          {next ? (
            <section className="rise" style={delay(60)} aria-label="Puntos por revisar">
              <CardHead
                title="Puntos por revisar"
                count={(can.review ? todo : work).length}
                aside={
                  <span className="flex items-center gap-4 text-[13.5px] font-medium">
                    {can.review && done > 0 && runId && (
                      <button
                        onClick={() => exportReviews(trace.findings, reviews, runId)}
                        className="inline-flex cursor-pointer items-center gap-1.5 text-muted-foreground hover:text-primary"
                      >
                        <FileSpreadsheet className="size-4" aria-hidden /> Exportar
                      </button>
                    )}
                    <Link href="/hallazgos" className={seeAll}>
                      Ver todos <ArrowRight className="size-4" aria-hidden />
                    </Link>
                  </span>
                }
              />
              <ul className={cn(listCard, "divide-y divide-border px-4 py-1")}>
                {upcoming.map((f) => (
                  <li key={f.idx}>
                    <Link
                      href={`/hallazgos?h=${keyOf(f)}`}
                      className="group flex items-center gap-4 rounded-xl px-2 py-3 transition-colors hover:bg-accent-soft/50"
                    >
                      <span className="min-w-0 flex-1 truncate text-[15px] font-medium text-foreground">
                        {f.ubicacion}
                      </span>
                      <span className="hidden w-44 shrink-0 truncate text-[14px] text-muted-foreground sm:block">
                        {f.documento}
                      </span>
                      <span className="hidden w-40 shrink-0 truncate text-[14px] text-muted-foreground md:block">
                        {f.tipo}
                      </span>
                      <span className="hidden w-28 shrink-0 font-mono text-[13px] text-muted-foreground lg:block">
                        {f.clausula}
                      </span>
                      <span className="w-24 shrink-0 text-right">
                        {f.status === "revisar" && (
                          <StatusPill status={f.status} className="text-[13px]" />
                        )}
                      </span>
                      <ArrowRight
                        className="size-4 shrink-0 text-subtle transition-transform group-hover:translate-x-0.5 group-hover:text-primary"
                        aria-hidden
                      />
                    </Link>
                  </li>
                ))}
              </ul>
            </section>
          ) : (
            <section
              className={cn(card, "flex flex-wrap items-center gap-5 p-7")}
              style={delay(60)}
              aria-label="Todo revisado"
            >
              <span
                className="grid size-14 shrink-0 place-items-center rounded-full bg-ok-bg text-ok"
                aria-hidden
              >
                <Check className="size-7" strokeWidth={2.5} />
              </span>
              <div className="mr-auto">
                <h2 className="font-display text-[22px] font-medium text-primary">
                  {work.length ? "Todo revisado" : "Nada que revisar"}
                </h2>
                <p className="text-[15px] text-muted-foreground">
                  {work.length
                    ? "Ya puedes exportar tus dictámenes."
                    : "Esta auditoría no tiene puntos pendientes."}
                </p>
              </div>
              {work.length > 0 && runId && (
                <button
                  onClick={() => exportReviews(trace.findings, reviews, runId)}
                  className={outlineBtn}
                >
                  <FileSpreadsheet aria-hidden /> Exportar dictámenes
                </button>
              )}
            </section>
          )}

          {/* ---------------- por documento */}
          {queue.length > 0 && (
            <section className="rise" style={delay(120)} aria-label="Por documento">
              <CardHead
                title="Por documento"
                count={queue.length}
                aside={
                  <Link href="/documentos" className={seeAll}>
                    Ver todos <ArrowRight className="size-4" aria-hidden />
                  </Link>
                }
              />
              <ul className={cn(listCard, "divide-y divide-border px-4 py-1")}>
                {shownQueue.map((g) => (
                  <li key={g.code}>
                    <Link
                      href={`/hallazgos?documento=${encodeURIComponent(g.code)}`}
                      className="group flex items-center gap-4 rounded-xl px-2 py-3 transition-colors hover:bg-accent-soft/50"
                    >
                      <span className="min-w-0 flex-1 truncate text-[15px]">
                        <span className="font-medium text-foreground">{g.code}</span>
                        <span className="text-muted-foreground"> · {familyName(g.family)}</span>
                        {g.doubtful > 0 && (
                          <span className="text-accent">
                            {" "}
                            · {g.doubtful} {g.doubtful === 1 ? "dudoso" : "dudosos"}
                          </span>
                        )}
                      </span>
                      <Bar done={g.total - g.left} total={g.total} className="hidden w-32 shrink-0 sm:block" />
                      <span className="w-28 shrink-0 text-right text-[14px] text-muted-foreground tabular">
                        {g.left} {g.left === 1 ? "pendiente" : "pendientes"}
                      </span>
                      <ArrowRight
                        className="size-4 shrink-0 text-subtle transition-transform group-hover:translate-x-0.5 group-hover:text-primary"
                        aria-hidden
                      />
                    </Link>
                  </li>
                ))}
              </ul>
            </section>
          )}

          {/* ---------------- por tipo */}
          {byType.length > 0 && <TypeChart rows={byType} total={pending} />}
        </div>
        </div>
      )}
    </>
  );
}
