"use client";

/**
 * «Propuesta de corrección» en el detalle de un hallazgo (debajo del Dictamen). Igual que la norma (norm-card.tsx), tiene
 * dos formas: compacta (resumen y «Ver propuesta») y ampliada (el panel del hallazgo se ensancha y muestra solo la
 * propuesta, con más espacio; «Reducir» vuelve). Contenido: Bajo demanda: quien revisa la pide y
 * el backend (agents/propuesta.py) propone, según el documento, una nueva redacción, el texto que falta, la acción
 * correctiva (registros, informes, proveedores: la evidencia no se reescribe) o qué comprobar. Siempre como
 * propuesta para revisar: no modifica el documento ni respuestas.csv. Ver lib/propuesta.ts.
 */
import { useEffect, useLayoutEffect, useRef, useState } from "react";
import { Check, ChevronDown, ChevronLeft, ChevronRight, FileDown, ListChecks, Loader2, PenLine, RefreshCw, RotateCcw, Scale, TriangleAlert, X } from "lucide-react";
import type { FindingRow } from "@/lib/findings";
import { MODO_LABEL, diffWords, downloadInforme, isHole, tokenize, usePropuesta, type Propuesta, type Tok } from "@/lib/propuesta";
import { useReviews } from "@/lib/review-store";
import { ROLE_LABEL, useSession, type Role } from "@/lib/session";
import { cn } from "@/lib/utils";
import { LABEL, Panel, PanelHead } from "./panel";

const HOLE = "rounded bg-warn-bg px-1 font-semibold text-warn";

/** Texto con los huecos [… A DEFINIR] resaltados. */
function WithHoles({ text }: { text: string }) {
  return (
    <>
      {tokenize(text).map((t, i) =>
        isHole(t) ? (
          <span key={i} className={HOLE}>
            {t}
          </span>
        ) : (
          <span key={i}>{t}</span>
        ),
      )}
    </>
  );
}

function Diff({ toks, side }: { toks: Tok[]; side: "before" | "after" }) {
  return (
    <>
      {toks.map((x, i) =>
        isHole(x.t) ? (
          <span key={i} className={HOLE}>
            {x.t}
          </span>
        ) : x.kind === "same" ? (
          <span key={i}>{x.t}</span>
        ) : side === "before" ? (
          <del key={i} className="rounded bg-bad-bg px-0.5 text-bad decoration-bad/60">
            {x.t}
          </del>
        ) : (
          <ins key={i} className="rounded bg-ok-bg px-0.5 font-semibold text-[#3f6600] no-underline">
            {x.t}
          </ins>
        ),
      )}
    </>
  );
}

function Block({ label, children, tone }: { label: string; children: React.ReactNode; tone?: "new" }) {
  return (
    <div className={cn("rounded-xl border px-4 py-3.5", tone === "new" ? "border-[#3f6600]/30 bg-ok-bg/40" : "border-border bg-surface/60")}>
      <p className={LABEL}>{label}</p>
      <div className="mt-1.5 whitespace-pre-wrap break-words text-[16px] leading-[1.6] text-foreground">{children}</div>
    </div>
  );
}

/** Acciones o comprobaciones: el backend las devuelve como líneas que empiezan por «- ». */
function Steps({ text }: { text: string }) {
  const items = text
    .split(/\n+/)
    .map((l) => l.replace(/^\s*[-•]\s*/, "").trim())
    .filter(Boolean);
  if (items.length <= 1) return <WithHoles text={text} />;
  return (
    <ol className="list-decimal space-y-1.5 pl-5 marker:font-semibold marker:text-primary">
      {items.map((it, i) => (
        <li key={i}>
          <WithHoles text={it} />
        </li>
      ))}
    </ol>
  );
}

/** Despliegue con transición de altura (sin saltos): el contenido está siempre montado y se anima de 0 a su alto. */
function Reveal({ open, children }: { open: boolean; children: React.ReactNode }) {
  return (
    <div className={cn("grid transition-[grid-template-rows] duration-300 ease-out motion-reduce:transition-none", open ? "grid-rows-[1fr]" : "grid-rows-[0fr]")}>
      <div className="min-h-0 overflow-hidden" inert={!open}>
        {children}
      </div>
    </div>
  );
}

/** Base normativa en una línea: la cláusula a la vista y su texto literal solo si se pide. */
function NormLine({ referencia, texto }: { referencia: string; texto: string }) {
  const [open, setOpen] = useState(false);
  return (
    <div className="px-1 text-[14px]">
      <p className="flex flex-wrap items-center gap-x-2 gap-y-1 text-muted-foreground">
        <Scale className="size-4 shrink-0 text-steel" aria-hidden />
        <span>Base normativa</span>
        {referencia && <span className="rounded-md bg-accent-soft px-2 py-0.5 font-mono text-[12.5px] font-semibold text-primary">{referencia}</span>}
        {texto && (
          <button
            onClick={() => setOpen((v) => !v)}
            aria-expanded={open}
            className="inline-flex cursor-pointer items-center gap-1 rounded font-semibold text-accent hover:underline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring"
          >
            Texto de la norma
            <ChevronDown className={cn("size-4 transition-transform duration-300", open && "rotate-180")} aria-hidden />
          </button>
        )}
      </p>
      {texto && (
        <Reveal open={open}>
          <p className="mt-2 border-l-2 border-primary/25 pl-3 text-[14px] italic leading-relaxed text-muted-foreground">«{texto}»</p>
        </Reveal>
      )}
    </div>
  );
}

/** Supuestos que hay que comprobar antes de aplicar la corrección: plegados, con el número a la vista. */
function Checks({ items }: { items: string[] }) {
  const [open, setOpen] = useState(false);
  return (
    <section className="rounded-xl border border-warn/25 bg-warn-bg/60">
      <button
        onClick={() => setOpen((v) => !v)}
        aria-expanded={open}
        title="Lo que el sistema ha tenido que suponer: compruébalo antes de aplicar la corrección"
        className="flex w-full cursor-pointer items-center gap-2 rounded-xl px-4 py-2.5 text-left hover:bg-warn-bg focus-visible:outline-2 focus-visible:-outline-offset-2 focus-visible:outline-ring"
      >
        <ListChecks className="size-4 shrink-0 text-warn" aria-hidden />
        <span className="text-[14px] font-semibold text-warn">
          {items.length} {items.length === 1 ? "punto a verificar" : "puntos a verificar"} antes de aplicarla
        </span>
        <ChevronDown className={cn("ml-auto size-4 text-warn transition-transform duration-300", open && "rotate-180")} aria-hidden />
      </button>
      <Reveal open={open}>
        <ol className="space-y-2.5 border-t border-warn/20 px-4 py-3">
          {items.map((it, i) => (
            <li key={it} className="flex gap-3 text-[14px] leading-relaxed text-foreground/85">
              <span className="mt-0.5 grid size-5 shrink-0 place-items-center rounded-full bg-white text-[11.5px] font-semibold text-warn tabular">{i + 1}</span>
              <span>{it}</span>
            </li>
          ))}
        </ol>
      </Reveal>
    </section>
  );
}

function Result({ p }: { p: Propuesta }) {
  const d = p.modo === "redaccion" && p.original ? diffWords(p.original, p.propuesta) : null;
  return (
    <div className="space-y-3">
      {d ? (
        <div className="grid gap-3 md:grid-cols-2">
          <Block label="Texto actual">
            <Diff toks={d.before} side="before" />
          </Block>
          <Block label="Propuesta" tone="new">
            <Diff toks={d.after} side="after" />
          </Block>
        </div>
      ) : p.modo === "anadir" ? (
        <>
          {p.donde && (
            <p className="text-[15px] text-muted-foreground">
              <span className="font-semibold text-foreground">Dónde: </span>
              {p.donde}
            </p>
          )}
          <Block label="Texto a añadir" tone="new">
            <WithHoles text={p.propuesta} />
          </Block>
        </>
      ) : (
        <Block label={MODO_LABEL[p.modo]} tone="new">
          <Steps text={p.propuesta} />
        </Block>
      )}

      {/* Bajo la propuesta, solo lo que ayuda a decidir: la norma en una línea (texto a petición) y lo que hay que
          comprobar, plegado. La explicación del modelo no se muestra aquí (repite el hallazgo); va en el informe PDF. */}
      {(p.referencia || p.fragmento_norma) && <NormLine referencia={p.referencia} texto={p.fragmento_norma} />}

      {p.avisos.length > 0 && (
        <ul className="space-y-1.5 rounded-xl bg-warn-bg px-4 py-3 text-[14px] leading-snug text-warn">
          {p.avisos.map((a) => (
            <li key={a} className="flex gap-2">
              <TriangleAlert className="mt-0.5 size-4 shrink-0" aria-hidden />
              <span>{a}</span>
            </li>
          ))}
        </ul>
      )}

      {p.supuestos.length > 0 && <Checks items={p.supuestos} />}
    </div>
  );
}

const btn = "inline-flex cursor-pointer items-center justify-center gap-1.5 rounded-lg border px-3 py-1.5 text-[13.5px] font-medium transition-colors disabled:cursor-default disabled:opacity-50";
const fmtDate = (iso: string) => new Date(iso).toLocaleDateString("es-ES", { day: "numeric", month: "short" });
const roleName = (r: string) => ROLE_LABEL[r as Role] ?? r;

/** Área de texto que crece con el contenido (sin barra interna), con una altura mínima cómoda para editar. */
function AutoTextarea({ value, onChange, minHeight, className, ...rest }: { value: string; onChange: (v: string) => void; minHeight: number; className?: string; autoFocus?: boolean; "aria-label"?: string }) {
  const ref = useRef<HTMLTextAreaElement>(null);
  useLayoutEffect(() => {
    const el = ref.current;
    if (!el) return;
    el.style.height = "auto";
    el.style.height = `${Math.max(minHeight, el.scrollHeight + 2)}px`;
  }, [value, minHeight]);
  return (
    <textarea
      ref={ref}
      lang="es"
      value={value}
      onChange={(e) => onChange(e.target.value)}
      className={cn("block w-full resize-none overflow-hidden rounded-xl border border-border-strong bg-white outline-none focus:border-ring focus:ring-2 focus:ring-ring/20", className)}
      {...rest}
    />
  );
}

/** Editor del texto final antes de aceptarlo (p. ej. para completar los huecos [… A DEFINIR]). Grande y a tamaño de
 *  lectura: crece con el texto y, en una nueva redacción, muestra encima el texto actual como referencia. */
function Editor({ p, onSave, onCancel }: { p: Propuesta; onSave: (texto: string, donde: string) => Promise<void>; onCancel: () => void }) {
  const [texto, setTexto] = useState(p.revision?.texto ?? p.propuesta);
  const [donde, setDonde] = useState(p.revision?.donde ?? p.donde);
  const [busy, setBusy] = useState(false);
  const holes = (texto.match(/\[[^\]]*\]/g) ?? []).length;
  return (
    <div className="space-y-3 rounded-xl border border-border-strong bg-accent-soft/40 p-4">
      {p.modo === "redaccion" && p.original && (
        <div>
          <span className={LABEL}>Texto actual (referencia)</span>
          <p className="mt-1 whitespace-pre-wrap rounded-xl border border-border bg-surface/60 px-4 py-3 text-[15px] leading-[1.6] text-muted-foreground">{p.original}</p>
        </div>
      )}
      {p.modo === "anadir" && (
        <label className="block">
          <span className={LABEL}>Dónde</span>
          <AutoTextarea value={donde} onChange={setDonde} minHeight={56} aria-label="Dónde" className="mt-1 px-4 py-3 text-[16px] leading-[1.6]" />
        </label>
      )}
      <label className="block">
        <span className={LABEL}>{p.modo === "redaccion" ? "Texto corregido" : MODO_LABEL[p.modo]}</span>
        <AutoTextarea
          autoFocus
          value={texto}
          onChange={setTexto}
          minHeight={300}
          aria-label={p.modo === "redaccion" ? "Texto corregido" : MODO_LABEL[p.modo]}
          className="mt-1 px-4 py-3.5 text-[17px] leading-[1.7]"
        />
      </label>
      {holes > 0 && <p className="text-[14px] text-warn">Quedan {holes} hueco(s) [… A DEFINIR]: complétalos si ya conoces el dato.</p>}
      <div className="flex justify-end gap-2">
        <button onClick={onCancel} className={cn(btn, "border-border-strong bg-white px-4 py-2 text-[14.5px] hover:bg-accent-soft")}>
          Cancelar
        </button>
        <button
          disabled={busy || !texto.trim()}
          onClick={async () => {
            setBusy(true);
            await onSave(texto, donde);
            setBusy(false);
          }}
          className={cn(btn, "border-primary bg-primary px-4 py-2 text-[14.5px] font-semibold text-white hover:opacity-90")}
        >
          <Check className="size-4" aria-hidden /> Guardar y aceptar
        </button>
      </div>
    </div>
  );
}

/**
 * `open` = false: forma compacta (resumen y «Ver propuesta»); `onToggle` amplía. `onStart`: «Generar propuesta» desde la
 * forma compacta (el padre amplía y pasa `autostart`, y la ampliada la pide al montarse: así el progreso se ve ya en grande).
 * `open` = true: forma ampliada con todo; `onToggle` reduce.
 */
export function CorrectionPanel({ f, open, onToggle, onStart, autostart }: { f: FindingRow; open: boolean; onToggle: () => void; onStart?: () => void; autostart?: boolean }) {
  const { can } = useSession();
  const { state, request, revise } = usePropuesta(f.finding_id || undefined);
  const [editing, setEditing] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const [started, setStarted] = useState(false);
  const { reviews } = useReviews();
  const [pdfBusy, setPdfBusy] = useState(false);
  useEffect(() => {
    if (open && autostart && can.review && !started && state.estado === "ninguna") {
      setStarted(true);
      void request();
    }
  }, [open, autostart, can.review, started, state.estado, request]);
  if (!f.finding_id || f.status === "descartado") return null;

  const raw = state.estado === "lista" ? state.propuesta : null;
  const rv = raw?.revision;
  // Lo que se muestra y se copia es el texto final: el aceptado (editado o no) o el del modelo si está pendiente.
  const p = raw && rv?.estado === "aceptada" ? { ...raw, propuesta: rv.texto, donde: rv.donde } : raw;
  const act = async (estado: "aceptada" | "descartada" | "pendiente", texto?: string, donde?: string) => {
    setErr(await revise(estado, texto, donde));
    setEditing(false);
  };

  const estado = p ? (
    <span className={cn("font-semibold", rv?.estado === "aceptada" ? "text-[#3f6600]" : rv ? "text-subtle" : "text-warn")}>
      {rv?.estado === "aceptada" ? "Aceptada" : rv ? "Descartada" : "Sin validar"}
    </span>
  ) : undefined;
  const pill = "inline-flex shrink-0 cursor-pointer items-center gap-1 whitespace-nowrap rounded-full bg-primary px-3.5 py-1.5 text-[14px] font-semibold text-white shadow-sm transition-colors hover:bg-accent focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring";

  // ---------------------------------------------------------------- forma compacta
  if (!open) {
    return (
      <Panel>
        <PanelHead label="Propuesta de corrección" right={estado} />
        <div className="p-4" aria-live="polite">
          {state.estado === "cargando" && <p className="text-[14px] text-muted-foreground">Comprobando…</p>}
          {state.estado === "ninguna" &&
            (can.review ? (
              <div className="flex items-center justify-between gap-3">
                <p className="text-[14px] leading-snug text-muted-foreground">Nueva redacción o acción correctiva para que cumpla la norma.</p>
                <button onClick={onStart ?? onToggle} className={pill}>
                  <PenLine className="size-4" aria-hidden /> Generar propuesta
                </button>
              </div>
            ) : (
              <p className="text-[14px] text-muted-foreground">Todavía no hay propuesta de corrección para este punto.</p>
            ))}
          {state.estado === "generando" && (
            <div className="flex items-center justify-between gap-3">
              <p role="status" className="flex items-center gap-2 text-[14px] text-muted-foreground">
                <Loader2 className="size-4 shrink-0 animate-spin text-primary" aria-hidden /> Preparando la propuesta…
              </p>
              <button onClick={onToggle} className={pill}>
                Ver <ChevronRight className="size-4" aria-hidden />
              </button>
            </div>
          )}
          {state.estado === "error" && (
            <div className="flex flex-wrap items-center justify-between gap-2">
              <p className="text-[14px] font-medium text-bad">{state.error}</p>
              {can.review && (
                <button onClick={() => void request()} className={cn(btn, "border-border-strong bg-white hover:bg-accent-soft")}>
                  Reintentar
                </button>
              )}
            </div>
          )}
          {p && (
            <div className="flex items-center justify-between gap-3">
              <div className="min-w-0">
                <p className="text-[12.5px] font-semibold text-primary">{MODO_LABEL[p.modo]}</p>
                <p className={cn("line-clamp-2 text-[14px] leading-snug", rv?.estado === "descartada" ? "text-subtle line-through" : "text-foreground")}>
                  <WithHoles text={p.propuesta.replace(/^\s*[-•]\s*/gm, "").replace(/\n+/g, " · ")} />
                </p>
              </div>
              <button onClick={onToggle} className={pill} title="Ver la propuesta completa (el panel se amplía)">
                Ver propuesta <ChevronRight className="size-4" aria-hidden />
              </button>
            </div>
          )}
        </div>
      </Panel>
    );
  }

  // ---------------------------------------------------------------- forma ampliada
  return (
    <section aria-label="Propuesta de corrección">
    <Panel className="border-l-[4px] border-l-primary">
      <PanelHead
        label="Propuesta de corrección"
        accent
        right={
          <>
            <button onClick={onToggle} aria-expanded className="inline-flex cursor-pointer items-center gap-1.5 rounded-full bg-primary px-4 py-1.5 text-[14px] font-semibold text-white shadow-[0_2px_6px_rgba(0,32,91,0.25)] transition-colors hover:bg-primary-deep focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring">
              <ChevronLeft className="size-4" aria-hidden /> Reducir
            </button>
          </>
        }
      />
      <div className="p-5" aria-live="polite">
        <div className="mb-4 flex items-start justify-between gap-3">
          <p className="min-w-0 pt-1 text-[14px] text-muted-foreground">
            <span className="font-semibold text-primary">{f.documento}</span> · {f.ubicacion} · {f.tipo}
            {f.clausula && f.clausula !== "—" ? ` · ${f.clausula}` : ""}
          </p>
          {/* Regenerar: solo sin validar (con una validación hecha, primero «Deshacer»). */}
          {p && can.review && !rv && !editing && (
            <button onClick={() => void request(true)} title="Pedir una propuesta nueva al modelo" className={cn(btn, "shrink-0 border-border-strong bg-white hover:bg-accent-soft")}>
              <RefreshCw className="size-3.5" aria-hidden /> Regenerar
            </button>
          )}
          {/* Ya validada: editarla (si está aceptada) o deshacer la validación, aquí arriba junto al documento. */}
          {p && can.review && rv && !editing && (
            <span className="flex shrink-0 gap-2">
              {rv.estado === "aceptada" && (
                <button onClick={() => setEditing(true)} className={cn(btn, "border-border-strong bg-white hover:bg-accent-soft")}>
                  <PenLine className="size-3.5" aria-hidden /> Editar
                </button>
              )}
              <button onClick={() => void act("pendiente")} title="Volver a dejarla sin validar" className={cn(btn, "border-border-strong bg-white hover:bg-accent-soft")}>
                <RotateCcw className="size-3.5" aria-hidden /> Deshacer
              </button>
            </span>
          )}
        </div>
        {state.estado === "cargando" && <p className="text-[14px] text-muted-foreground">Comprobando…</p>}

        {state.estado === "ninguna" &&
          (can.review ? (
            <>
              <p className="text-[14px] leading-relaxed text-muted-foreground">
                Propone cómo corregirlo para que cumpla la norma: una nueva redacción del punto o, si el documento es un registro, un informe o la respuesta de un proveedor, la acción correctiva (esa evidencia no se reescribe).
              </p>
              <button
                onClick={() => void request()}
                className="mt-3 flex w-full cursor-pointer items-center justify-center gap-2 rounded-xl border-2 border-primary/45 bg-white px-3 py-2.5 text-[14.5px] font-semibold text-primary transition-colors hover:bg-accent-soft focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
              >
                <PenLine className="size-4 shrink-0" strokeWidth={2.5} aria-hidden /> Generar propuesta
              </button>
            </>
          ) : (
            <p className="text-[14px] text-muted-foreground">Todavía no hay propuesta de corrección para este punto.</p>
          ))}

        {state.estado === "generando" && (
          <p role="status" className="flex items-start gap-2.5 text-[14px] text-muted-foreground">
            <Loader2 className="mt-0.5 size-4 shrink-0 animate-spin text-primary" aria-hidden />
            <span>
              <span className="font-medium text-foreground">Preparando la propuesta…</span> Puede tardar hasta un minuto; puedes seguir revisando y volver luego.
            </span>
          </p>
        )}

        {state.estado === "error" && (
          <div className="flex flex-wrap items-center justify-between gap-2">
            <p className="text-[14px] font-medium text-bad">{state.error}</p>
            {can.review && (
              <button onClick={() => void request()} className="cursor-pointer rounded-lg border border-border-strong bg-white px-3 py-1.5 text-[14px] font-medium hover:bg-accent-soft">
                Reintentar
              </button>
            )}
          </div>
        )}

        {p && rv?.estado === "descartada" && (
          <p className="text-[14px] text-muted-foreground">
            Descartada por {roleName(rv.rol)} el {fmtDate(rv.fecha)}. No saldrá en el informe de correcciones.
          </p>
        )}

        {p && rv?.estado !== "descartada" && (
          <>
            {editing ? <Editor p={p} onSave={(t, d) => act("aceptada", t, d)} onCancel={() => setEditing(false)} /> : <Result p={p} />}

            {rv?.estado === "aceptada" && !editing && (
              <p className="mt-3 flex items-center gap-2 rounded-xl bg-ok-bg px-3 py-2 text-[14px] font-medium text-[#3f6600]">
                <Check className="size-4 shrink-0" strokeWidth={2.5} aria-hidden />
                Aceptada{rv.editada ? " con cambios" : ""} por {roleName(rv.rol)} el {fmtDate(rv.fecha)}: sale en el informe de correcciones.
              </p>
            )}

            {can.review && !editing && !rv && (
              <div className="mt-3 flex flex-wrap gap-2">
                <button onClick={() => void act("aceptada")} className={cn(btn, "flex-1 border-[#3f6600] bg-[#3f6600] font-semibold text-white hover:opacity-90")}>
                  <Check className="size-4" strokeWidth={2.5} aria-hidden /> Aceptar
                </button>
                <button onClick={() => setEditing(true)} className={cn(btn, "flex-1 border-primary/45 bg-white font-semibold text-primary hover:bg-accent-soft")}>
                  <PenLine className="size-4" aria-hidden /> Editar
                </button>
                <button onClick={() => void act("descartada")} className={cn(btn, "flex-1 border-[#c4001f]/45 bg-white font-semibold text-[#c4001f] hover:bg-bad-bg")}>
                  <X className="size-4" strokeWidth={2.5} aria-hidden /> Descartar
                </button>
              </div>
            )}
            {err && <p className="mt-2 text-[14px] font-medium text-bad">{err}</p>}

            {rv?.estado === "aceptada" && (
              <div className="mt-4 flex justify-end border-t border-border pt-3">
                <button
                  disabled={pdfBusy}
                  onClick={async () => {
                    setPdfBusy(true);
                    setErr(await downloadInforme(reviews, f.documento, f.finding_id));
                    setPdfBusy(false);
                  }}
                  title="PDF solo con esta propuesta"
                  className={cn(btn, "border-primary/45 bg-white font-semibold text-primary hover:bg-accent-soft")}
                >
                  {pdfBusy ? <Loader2 className="size-3.5 animate-spin" aria-hidden /> : <FileDown className="size-3.5" aria-hidden />} Descargar propuesta
                </button>
              </div>
            )}
          </>
        )}
      </div>
    </Panel>
    </section>
  );
}
