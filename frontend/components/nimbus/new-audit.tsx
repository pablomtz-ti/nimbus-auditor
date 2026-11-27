"use client";

/**
 * Nueva auditoría. Capacidades reales del backend (app/api/run): POST /api/run con una carpeta YA presente
 * en el servidor (completa o --no-llm), o --mock. No hay subida de archivos.
 */
import { useEffect, useState } from "react";
import * as Dialog from "@radix-ui/react-dialog";
import { Check, Loader2, Play, X } from "lucide-react";
import { startRun, type RunOptions } from "@/lib/api";
import { useData } from "@/lib/data-context";
import { deriveProgress, type PhaseState } from "@/lib/log-progress";
import { cn } from "@/lib/utils";
import { fieldCls, ghostBtn, outlineBtn, primaryBtn } from "./ui";

export type AuditMode = "completa" | "reglas" | "prueba";

export const AUDIT_MODES: { id: AuditMode; title: string; short: string; text: string }[] = [
  { id: "completa", title: "Auditoría completa", short: "Completa", text: "Reglas, comparación con el estándar, modelos de lenguaje y verificador." },
  { id: "reglas", title: "Solo reglas", short: "Solo reglas", text: "Más rápida y determinista, sin modelos de lenguaje." },
  { id: "prueba", title: "Prueba rápida", short: "Prueba", text: "Dos documentos de ejemplo, sin servicios externos." },
];

export function runOptions(mode: AuditMode, path: string): RunOptions {
  return mode === "prueba" ? { mock: true } : { mock: false, input: path.trim(), no_llm: mode === "reglas" };
}

const PHASES = ["Lectura de los PDF", "Normativa Part-IS", "Revisión de cada documento", "Escritura de respuestas.csv"];

function PhaseIcon({ st, dark }: { st: PhaseState; dark?: boolean }) {
  if (st === "completada") return <Check className={cn("size-4", dark ? "text-[#7fd3ea]" : "text-accent")} aria-hidden />;
  if (st === "en_curso") return <Loader2 className={cn("size-4 animate-spin", dark ? "text-white" : "text-ring")} aria-hidden />;
  if (st === "error") return <X className="size-4 text-ind-bad" aria-hidden />;
  return <span className={cn("size-1.5 rounded-full", dark ? "bg-white/40" : "bg-border-strong")} aria-hidden />;
}

/** Progreso real, solo de las líneas del registro de run_audit.py. `dark` = sobre foto o azul. */
export function RunProgress({ dark = false, phases = true }: { dark?: boolean; phases?: boolean }) {
  const { status } = useData();
  const p = deriveProgress(status);
  if (!p) return null;
  const pct = p.finalDefects != null ? 100 : p.docsTotal ? Math.round((p.docsDone / p.docsTotal) * 100) : status?.running ? 5 : 0;
  const failed = !!status && !status.running && status.rc !== null && status.rc !== 0;
  return (
    <div>
      <div className="flex items-baseline justify-between gap-3">
        <span className={cn("text-[16px] font-semibold", dark ? "text-white" : "text-primary")}>
          {status?.running ? "Auditoría en curso" : failed ? "La auditoría se detuvo con error" : "Auditoría terminada"}
        </span>
        {p.docsTotal != null && (
          <span className={cn("text-[14px] tabular", dark ? "text-mist" : "text-muted-foreground")}>
            {p.docsDone} de {p.docsTotal} documentos
          </span>
        )}
      </div>
      <div className={cn("mt-3 h-2 overflow-hidden rounded-full", dark ? "bg-white/15" : "bg-surface")} aria-hidden>
        <div className={cn("h-full rounded-full transition-[width] duration-500", failed ? "bg-ind-bad" : dark ? "bg-[#7fd3ea]" : "bg-ring")} style={{ width: `${pct}%` }} />
      </div>
      {phases && (
        <ol className="mt-4 grid gap-2 sm:grid-cols-2">
          {PHASES.map((label, i) => (
            <li key={label} className={cn("flex items-center gap-2.5 text-[14px]", dark ? "text-mist" : "text-muted-foreground")}>
              <span className="grid size-5 place-items-center">
                <PhaseIcon st={p.phases[i]} dark={dark} />
              </span>
              {label}
            </li>
          ))}
        </ol>
      )}
      {p.lastDoc && status?.running && <p className={cn("mt-3 truncate font-mono text-[13px]", dark ? "text-mist" : "text-subtle")}>Ahora: {p.lastDoc}</p>}
    </div>
  );
}

export function NewAuditDialog({ open, onOpenChange, initialMode }: { open: boolean; onOpenChange: (o: boolean) => void; initialMode?: AuditMode }) {
  const { status, statusError, watchRun, source, setSource } = useData();
  const [mode, setMode] = useState<AuditMode>(initialMode ?? "completa");
  const [path, setPath] = useState("data/corpus");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const [started, setStarted] = useState(false);
  const running = !!status?.running;

  useEffect(() => {
    if (open) {
      setMode(initialMode ?? "completa");
      setErr(null);
    } else setStarted(false);
  }, [open, initialMode]);

  const start = async () => {
    setErr(null);
    setBusy(true);
    const r = await startRun(runOptions(mode, path));
    setBusy(false);
    if (!r.ok) return setErr(r.error);
    if (source !== "local") setSource("local");
    setStarted(true);
    watchRun();
  };

  return (
    <Dialog.Root open={open} onOpenChange={onOpenChange}>
      <Dialog.Portal>
        <Dialog.Overlay className="fade-in fixed inset-0 z-50 bg-primary-deep/50 backdrop-blur-[2px]" />
        <Dialog.Content
          aria-describedby={undefined}
          className="fade-in fixed left-1/2 top-1/2 z-50 max-h-[92dvh] w-[calc(100%-24px)] max-w-[560px] -translate-x-1/2 -translate-y-1/2 overflow-y-auto rounded-[28px] bg-white p-6 shadow-[0_30px_80px_-20px_rgba(0,32,91,0.5)] outline-none sm:p-8"
        >
          <div className="mb-6 flex items-start justify-between gap-4">
            <div>
              <p className="eyebrow text-accent">Nueva auditoría</p>
              <Dialog.Title className="font-display mt-2 text-[28px] font-medium leading-tight text-primary">
                {started || running ? "En marcha" : "¿Qué quieres auditar?"}
              </Dialog.Title>
            </div>
            <Dialog.Close className={cn(ghostBtn, "p-2")} aria-label="Cerrar">
              <X className="size-5" />
            </Dialog.Close>
          </div>

          {started || running ? (
            <>
              <RunProgress />
              <p className="mt-5 text-[15px] leading-relaxed text-muted-foreground">
                Puedes cerrar esta ventana: la auditoría sigue en el servidor y los resultados aparecen solos al terminar.
              </p>
              <div className="mt-7 flex justify-end">
                <Dialog.Close className={primaryBtn}>Entendido</Dialog.Close>
              </div>
            </>
          ) : (
            <>
              <div role="radiogroup" aria-label="Tipo de auditoría" className="space-y-2.5">
                {AUDIT_MODES.map(({ id, title, text }) => (
                  <button
                    key={id}
                    role="radio"
                    aria-checked={mode === id}
                    onClick={() => setMode(id)}
                    className={cn(
                      "flex w-full cursor-pointer items-start gap-4 rounded-2xl border-2 px-5 py-4 text-left transition-colors",
                      mode === id ? "border-primary bg-accent-soft" : "border-border hover:border-border-strong",
                    )}
                  >
                    <span className={cn("mt-1 grid size-5 shrink-0 place-items-center rounded-full border-2", mode === id ? "border-primary" : "border-border-strong")} aria-hidden>
                      {mode === id && <span className="size-2.5 rounded-full bg-primary" />}
                    </span>
                    <span>
                      <span className="block text-[17px] font-semibold text-primary">{title}</span>
                      <span className="mt-0.5 block text-[15px] text-muted-foreground">{text}</span>
                    </span>
                  </button>
                ))}
              </div>

              {mode !== "prueba" && (
                <label className="mt-5 block">
                  <span className="mb-1.5 block text-[14px] font-medium text-muted-foreground">Carpeta con los PDF (en el servidor)</span>
                  <input value={path} onChange={(e) => setPath(e.target.value)} className={cn(fieldCls, "w-full font-mono")} />
                </label>
              )}

              <p className="mt-5 text-[14px] text-muted-foreground">Los resultados actuales se sustituyen por los de esta auditoría.</p>
              {statusError && <p className="mt-2 text-[14px] text-warn">{statusError}</p>}
              {err && <p className="mt-2 text-[14px] text-bad">{err}</p>}

              <div className="mt-7 flex flex-wrap justify-end gap-3">
                <Dialog.Close className={outlineBtn}>Cancelar</Dialog.Close>
                <button onClick={() => void start()} disabled={busy || !!statusError || (mode !== "prueba" && !path.trim())} className={primaryBtn}>
                  {busy ? <Loader2 className="animate-spin" aria-hidden /> : <Play aria-hidden />}
                  Empezar auditoría
                </button>
              </div>
            </>
          )}
        </Dialog.Content>
      </Dialog.Portal>
    </Dialog.Root>
  );
}
