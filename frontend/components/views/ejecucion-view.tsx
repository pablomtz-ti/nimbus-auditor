"use client";

import { useEffect, useState, type ReactNode } from "react";
import Link from "next/link";
import { ArrowRight, ChevronDown, Download, Loader2, Play, RotateCcw } from "lucide-react";
import { Notice } from "@/components/data-gate";
import { LogView } from "@/components/log-view";
import { RunPhases } from "@/components/run-phases";
import { RunStatusBadge } from "@/components/run-status";
import { AgentActivity } from "@/components/agent-activity";
import { Button, Checkbox, Input, Label, Panel, PanelHeader } from "@/components/ui/primitives";
import { startRun, type RunOptions } from "@/lib/api";
import { useSession } from "@/lib/session";
import { useData } from "@/lib/data-context";
import { deriveProgress } from "@/lib/log-progress";
import { skippedBy } from "@/lib/pipeline-model";
import { cn } from "@/lib/utils";

const LAST_KEY = "nimbus.lastRun";

function Step({ n, title, children }: { n: number; title: string; children: ReactNode }) {
  return (
    <li className="relative border-l-2 border-border pb-7 pl-7 last:pb-0">
      <span className="absolute -left-[13px] top-0 grid size-6 place-items-center rounded-full bg-primary text-[12.5px] font-semibold text-white">{n}</span>
      <h3 className="mb-3 text-[15px] font-semibold text-primary">{title}</h3>
      {children}
    </li>
  );
}

function Choice({ checked, onSelect, title, text, name }: { checked: boolean; onSelect: () => void; title: string; text: string; name: string }) {
  return (
    <label
      className={cn(
        "flex cursor-pointer gap-3 border px-4 py-3 transition-colors",
        checked ? "border-primary bg-accent-soft" : "border-border-strong hover:border-steel",
      )}
    >
      <input type="radio" name={name} checked={checked} onChange={onSelect} className="mt-1 size-4 accent-[#00205b]" />
      <span>
        <span className="block text-[14.5px] font-semibold text-foreground">{title}</span>
        <span className="block text-[13.5px] text-muted-foreground">{text}</span>
      </span>
    </label>
  );
}

/**
 * «Nueva auditoría»: usa POST /api/run (app/api/run → lib/server/runner.ts).
 * Opciones expuestas = las que lib/server/runner.ts traslada a run_audit.py (mock, input, only, no_llm, no_vision, no_verify, workers).
 */
export function EjecucionView() {
  const { status, statusError, watchRun, setSource, source, trace } = useData();
  const [mode, setMode] = useState<"mock" | "real">("mock");
  const [kind, setKind] = useState<"completa" | "reglas">("completa");
  const [input, setInput] = useState("data/corpus");
  const [only, setOnly] = useState("");
  const [noVision, setNoVision] = useState(false);
  const [noVerify, setNoVerify] = useState(false);
  const [workers, setWorkers] = useState(1);
  const isAdmin = useSession().can.launch;
  const [advanced, setAdvanced] = useState(false);
  const [confirmReal, setConfirmReal] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const [last, setLast] = useState<RunOptions | null>(null);
  const [showLog, setShowLog] = useState(false);

  useEffect(() => {
    try {
      const raw = sessionStorage.getItem(LAST_KEY);
      if (raw) setLast(JSON.parse(raw));
    } catch {
      /* sin sessionStorage */
    }
  }, []);

  const running = !!status?.running;
  const progress = deriveProgress(status);
  const finished = !running && !!status && status.rc !== null;
  const failed = finished && status.rc !== 0;
  const skipped = skippedBy(status?.cmd);
  // ¿El trace cargado procede de la ejecución de este panel? (inicio del proceso ↔ started_at del trace, mismo modo)
  const traceStart = trace ? Date.parse(trace.started_at) / 1000 : NaN;
  const sameRun =
    !!trace && !!status?.started && Math.abs(traceStart - status.started) < 300 && (trace.input_dir === "mock") === /\s--mock(\s|$)/.test(status.cmd);
  const canRun = !running && !submitting && !statusError && (mode === "mock" || (confirmReal && input.trim().length > 0));

  const launch = async (opts: RunOptions) => {
    setErr(null);
    setSubmitting(true);
    const r = await startRun(opts);
    setSubmitting(false);
    if (!r.ok) return setErr(r.error);
    setLast(opts);
    try {
      sessionStorage.setItem(LAST_KEY, JSON.stringify(opts));
    } catch {
      /* sin sessionStorage */
    }
    setConfirmReal(false);
    watchRun();
  };

  const build = (): RunOptions =>
    mode === "mock"
      ? { mock: true, only: only.trim() || undefined }
      : {
          mock: false,
          input: input.trim(),
          only: only.trim() || undefined,
          no_llm: kind === "reglas",
          no_vision: noVision,
          no_verify: noVerify,
          workers: Math.max(1, Math.floor(workers || 1)),
        };

  return (
    <div className="flex flex-col gap-8">
      {statusError && <Notice tone="error">{statusError}</Notice>}

      <div className={cn("grid items-start gap-8", isAdmin && "xl:grid-cols-[420px_minmax(0,1fr)]")}>
        {/* ---------------------------------------------------------------- nueva auditoría */}
        {isAdmin && (
        <Panel>
          <PanelHeader title="Nueva auditoría" description="Se ejecuta en el servidor local y sobrescribe los resultados anteriores." />
          <ol className="px-6 py-6">
            <Step n={1} title="Documentación a auditar">
              <div className="grid gap-2">
                <Choice name="mode" checked={mode === "mock"} onSelect={() => setMode("mock")} title="Prueba rápida" text="Dos documentos de ejemplo, sin servicios externos (--mock)." />
                <Choice name="mode" checked={mode === "real"} onSelect={() => setMode("real")} title="Carpeta de PDF" text="Una carpeta accesible por el servidor, por ejemplo el corpus del proyecto." />
              </div>
              {mode === "real" && (
                <div className="mt-3">
                  <Label htmlFor="input">Ruta de la carpeta (relativa a la raíz del proyecto o absoluta)</Label>
                  <Input id="input" value={input} onChange={(e) => setInput(e.target.value)} className="font-mono" />
                  <p className="mt-1.5 text-[12.5px] text-subtle">El servidor no admite subir archivos: los PDF deben estar ya en esa carpeta.</p>
                </div>
              )}
            </Step>

            {mode === "real" && (
              <Step n={2} title="Tipo de auditoría">
                <div className="grid gap-2">
                  <Choice name="kind" checked={kind === "completa"} onSelect={() => setKind("completa")} title="Completa" text="Reglas deterministas, comparador del estándar, auditor de prosa y verificador." />
                  <Choice name="kind" checked={kind === "reglas"} onSelect={() => setKind("reglas")} title="Solo reglas" text="Sin modelos de lenguaje: más rápida y totalmente determinista (--no-llm)." />
                </div>
                <button onClick={() => setAdvanced((a) => !a)} aria-expanded={advanced} className="mt-3 inline-flex cursor-pointer items-center gap-1 text-[13.5px] font-semibold text-accent hover:underline">
                  Opciones avanzadas <ChevronDown className={cn("size-4 transition-transform", advanced && "rotate-180")} aria-hidden />
                </button>
                {advanced && (
                  <div className="mt-3 grid gap-3">
                    <Checkbox label="Sin auditor de figuras (--no-vision)" checked={noVision} onChange={(e) => setNoVision(e.target.checked)} />
                    <Checkbox label="Sin verificador (--no-verify)" hint="Los candidatos del modelo quedarán a revisar" checked={noVerify} onChange={(e) => setNoVerify(e.target.checked)} />
                    <div className="w-36">
                      <Label htmlFor="workers">Documentos en paralelo</Label>
                      <Input id="workers" type="number" min={1} max={16} value={workers} onChange={(e) => setWorkers(Number(e.target.value))} />
                    </div>
                  </div>
                )}
              </Step>
            )}

            <Step n={mode === "real" ? 3 : 2} title="Alcance y confirmación">
              <Label htmlFor="only">Solo estos documentos (opcional)</Label>
              <Input id="only" value={only} onChange={(e) => setOnly(e.target.value)} placeholder="REG-VUL-2026 SRS-SEC-C2L" className="font-mono" />
              {mode === "real" && (
                <>
                  <Notice tone="warn" className="mt-3">
                    Usa la configuración y las credenciales del servidor; esta interfaz no las lee ni las envía. Puede tardar minutos.
                  </Notice>
                  <Checkbox className="mt-3" label="Confirmo que quiero auditar esta carpeta" checked={confirmReal} onChange={(e) => setConfirmReal(e.target.checked)} />
                </>
              )}
              {err && <Notice tone="error" className="mt-3">{err}</Notice>}
              <Button onClick={() => void launch(build())} disabled={!canRun} size="lg" className="mt-4 w-full">
                {running || submitting ? <Loader2 className="animate-spin" aria-hidden /> : <Play aria-hidden />}
                {running ? "Auditoría en curso" : "Iniciar auditoría"}
              </Button>
            </Step>
          </ol>
        </Panel>
        )}

        {/* ---------------------------------------------------------------- estado */}
        <div className="flex min-w-0 flex-col gap-8">
          <Panel className="overflow-hidden">
            <PanelHeader title="Estado de la auditoría" description="Progreso real según el registro del servidor." actions={<RunStatusBadge />} />
            {progress ? (
              <RunPhases progress={progress} />
            ) : (
              <p className="px-5 py-5 text-[14px] text-muted-foreground">
                {statusError ? "Servidor local no disponible." : "No se ha lanzado ninguna auditoría desde que arrancó el servidor."}
              </p>
            )}
            {finished && (
              <div className="flex flex-wrap items-center gap-3 border-t border-border px-5 py-4">
                {failed ? (
                  <>
                    <p className="mr-auto text-[14px] text-bad">La ejecución terminó con código {status.rc}. Revisa el registro técnico.</p>
                    {last && (
                      <Button onClick={() => void launch(last)} disabled={submitting}>
                        <RotateCcw aria-hidden /> Reintentar ejecución
                      </Button>
                    )}
                  </>
                ) : (
                  <>
                    <Button asChild>
                      <Link href="/resultados" onClick={() => source !== "local" && setSource("local")}>
                        Consultar resultados <ArrowRight aria-hidden />
                      </Link>
                    </Button>
                    <Button asChild variant="outline">
                      <a href="/api/csv" download="respuestas.csv">
                        <Download aria-hidden /> Descargar CSV
                      </a>
                    </Button>
                    {source === "local" && trace && !sameRun && (
                      <p className="basis-full text-[13px] text-muted-foreground">
                        Los resultados cargados (ejecución <span className="font-mono">{trace.run_id}</span>, entrada <span className="font-mono">{trace.input_dir}</span>) no
                        proceden de esta ejecución. Recarga para ver lo que hay ahora en out/.
                      </p>
                    )}
                  </>
                )}
              </div>
            )}
          </Panel>

          <Panel>
            <PanelHeader title="Actividad de los agentes" description="Lo que cada agente ha escrito en el registro, documento a documento." />
            <AgentActivity events={progress?.agents ?? []} skippedReason={skipped.llm ? skipped.reason : null} />
          </Panel>

          <Panel className="overflow-hidden">
            <button
              onClick={() => setShowLog((v) => !v)}
              aria-expanded={showLog}
              className="flex w-full cursor-pointer items-center justify-between gap-3 px-5 py-4 text-left hover:bg-muted/50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring"
            >
              <span>
                <span className="block text-[14.5px] font-semibold text-foreground">Registro técnico</span>
                {status?.cmd && <span className="block break-all font-mono text-[12.5px] text-muted-foreground">$ {status.cmd}</span>}
              </span>
              <ChevronDown className={cn("size-4 shrink-0 text-muted-foreground transition-transform", showLog && "rotate-180")} aria-hidden />
            </button>
            {showLog && (
              <div className="border-t border-border">
                <LogView log={status?.log ?? ""} placeholder={statusError ? "Servidor local no disponible." : "Sin ejecución desde que se arrancó el servidor."} />
              </div>
            )}
          </Panel>
        </div>
      </div>
    </div>
  );
}
