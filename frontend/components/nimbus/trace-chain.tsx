"use client";

/**
 * Detalle de un hallazgo como cadena de trazabilidad: del PDF a la fila de respuestas.csv.
 * Cada eslabón muestra un campo real de AuditTrace; si falta, se dice. Nada se recalcula.
 */
import { useState, type ReactNode } from "react";
import { Bot, Check, ChevronLeft, ChevronRight, Copy, FileSpreadsheet, FileText, Gavel, Link2, Quote, ScanSearch, ShieldCheck } from "lucide-react";
import type { LucideIcon } from "lucide-react";
import { ClauseReference } from "@/components/clause-reference";
import { EvidenceContext } from "@/components/evidence-context";
import { Evidence, ReviewBox, csvLine } from "@/components/finding-detail";
import { useData } from "@/lib/data-context";
import type { CsvParse } from "@/lib/csv";
import type { FindingRow } from "@/lib/findings";
import { CANAL_LABEL, SOURCE_LABEL, STATUS_LABEL, VERDICT_LABEL, type Finding } from "@/lib/schema";
import { cn } from "@/lib/utils";
import { Tag, familyName, ghostBtn } from "./ui";

/** Índice (base 0) de la fila de respuestas.csv con las cinco columnas idénticas, o -1. */
export function csvIndexOf(f: Finding, csv: CsvParse | null): number {
  if (!csv?.ok) return -1;
  return csv.rows.findIndex(
    (r) => r.documento === f.documento && r.ubicacion === f.ubicacion && r.tipo === f.tipo && r.clausula === f.clausula && r.justificacion === f.justificacion,
  );
}

const DECISION: Record<Finding["status"], string> = {
  defecto: "Superó el validador: es un defecto y se escribe en respuestas.csv.",
  revisar: "No llegó a defecto (sin confirmación del verificador, confianza baja o tope por documento). Necesita una persona.",
  descartado: "El validador lo descartó. No se escribe en respuestas.csv.",
};

const STATUS_CHIP: Record<Finding["status"], string> = {
  defecto: "bg-ind-bad text-white",
  revisar: "bg-ind-warn text-white",
  descartado: "bg-white/20 text-white",
};

type Tone = "ok" | "warn" | "muted";

function Step({ n, icon: Icon, title, meta, tone = "ok", last, children }: { n: number; icon: LucideIcon; title: string; meta?: ReactNode; tone?: Tone; last?: boolean; children?: ReactNode }) {
  return (
    <li className="relative pb-8 pl-14 last:pb-0">
      {!last && <span className="absolute bottom-0 left-[19px] top-11 w-0.5 bg-border" aria-hidden />}
      <span
        className={cn(
          "absolute left-0 top-0 grid size-10 place-items-center rounded-full",
          tone === "ok" && "bg-primary text-white",
          tone === "warn" && "bg-warn-bg text-warn ring-2 ring-ind-warn/40",
          tone === "muted" && "bg-surface text-subtle",
        )}
        aria-hidden
      >
        <Icon className="size-[18px]" />
      </span>
      <div className="flex flex-wrap items-baseline justify-between gap-x-3 gap-y-0.5 pt-1.5">
        <h3 className="text-[17px] font-semibold text-primary">
          <span className="mr-2 font-mono text-[13px] font-normal text-subtle">{String(n).padStart(2, "0")}</span>
          {title}
        </h3>
        {meta && <span className="text-[14px] text-muted-foreground">{meta}</span>}
      </div>
      {children && <div className="mt-3 text-[15px] leading-relaxed">{children}</div>}
    </li>
  );
}

function useCopy() {
  const [done, setDone] = useState<string | null>(null);
  const copy = async (key: string, text: string) => {
    try {
      await navigator.clipboard.writeText(text);
      setDone(key);
      setTimeout(() => setDone(null), 1400);
    } catch {
      /* portapapeles no disponible */
    }
  };
  return { done, copy };
}

export type TraceNav = { pos: number; total: number; onPrev: () => void; onNext: () => void };

/** `split`: junto al visor de documento (sin navegación propia ni bloque de PDF, que ya están en el visor). */
export function TraceChain({ f, nav, split = false }: { f: FindingRow; nav?: TraceNav; split?: boolean }) {
  const { source, csv, trace } = useData();
  const { done, copy } = useCopy();
  const csvIdx = csvIndexOf(f, csv);
  const csvKnown = source !== "demo" && !!csv?.ok;
  const inCsvOk = csvKnown && (csvIdx >= 0) === (f.status === "defecto");
  const link = typeof window !== "undefined" && f.finding_id ? `${window.location.origin}/hallazgos?h=${f.finding_id}` : "";
  const navBtn = "grid size-10 cursor-pointer place-items-center rounded-full bg-white/10 text-white hover:bg-white/20 disabled:cursor-not-allowed disabled:opacity-35";

  return (
    <article aria-label={`Punto ${f.finding_id || f.idx}`}>
      {/* --------------------------------------------------------------- cabecera azul */}
      <header className={cn("bg-primary text-white", split ? "px-6 pb-6 pt-5" : "px-6 pb-7 pt-6 sm:px-8")}>
        <div className={cn("flex items-center gap-3", !split && "pr-14")}>
          <span className={cn("rounded-full px-3 py-1 text-[14px] font-semibold", STATUS_CHIP[f.status])}>{STATUS_LABEL[f.status]}</span>
          <span className="text-[15px] text-mist">{f.tipo}</span>
        </div>
        <h2 className={cn("font-display font-medium leading-tight tracking-[-0.015em]", split ? "mt-4 text-[24px]" : "mt-5 text-[30px]")}>{f.ubicacion}</h2>
        <p className="mt-2 text-[16px] text-mist">
          <span className="font-medium text-white">{f.documento}</span> · <span className="font-mono">{f.clausula}</span>
        </p>
        <p className={cn("leading-relaxed text-[#e3ecf3]", split ? "mt-4 text-[16px]" : "mt-5 text-[17px]")}>{f.justificacion}</p>
        {nav && !split && (
          <div className="mt-6 flex items-center gap-2">
            <button onClick={nav.onPrev} disabled={nav.pos <= 1} className={navBtn} aria-label="Punto anterior">
              <ChevronLeft className="size-5" />
            </button>
            <button onClick={nav.onNext} disabled={nav.pos >= nav.total} className={navBtn} aria-label="Punto siguiente">
              <ChevronRight className="size-5" />
            </button>
            <span className="ml-1 text-[14px] text-mist tabular">
              {nav.pos} de {nav.total}
            </span>
          </div>
        )}
      </header>

      {/* --------------------------------------------------------------- revisión humana */}
      <div className={cn("border-b border-border bg-surface px-6 py-5 [&_button]:text-[15px] [&_p]:text-[13px]", !split && "sm:px-8")}>
        <ReviewBox f={f} />
      </div>

      {/* --------------------------------------------------------------- cadena */}
      <section className={cn("px-6 py-8", !split && "sm:px-8")} aria-label="Cadena de trazabilidad">
        <div className="mb-7 flex flex-wrap items-center justify-between gap-3">
          <p className="eyebrow text-accent">Trazabilidad</p>
          {f.finding_id && (
            <span className="flex items-center gap-2">
              <span className="font-mono text-[13px] text-subtle">ID {f.finding_id}</span>
              {link && (
                <button onClick={() => void copy("link", link)} className={cn(ghostBtn, "border border-border-strong")} title="Copiar enlace a este punto">
                  {done === "link" ? <Check className="size-4" aria-hidden /> : <Link2 className="size-4" aria-hidden />}
                  {done === "link" ? "Copiado" : "Copiar enlace"}
                </button>
              )}
            </span>
          )}
        </div>

        <ol>
          <Step n={1} icon={FileText} title="Documento de origen" meta={f.evidence_page != null ? `página ${f.evidence_page}` : "sin página registrada"} tone={f.evidence_page != null ? "ok" : "warn"}>
            <p className="mb-3 text-muted-foreground">
              <span className="font-medium text-foreground">{f.documento}</span> · {familyName(f.family)}
              {trace && (
                <>
                  {" "}
                  · entrada <span className="font-mono text-[14px]">{trace.input_dir}</span>
                </>
              )}
            </p>
            {split ? <p className="text-[14px] text-muted-foreground">El documento está abierto a la derecha, en la página del error.</p> : <EvidenceContext f={f} />}
          </Step>

          <Step n={2} icon={Quote} title="Evidencia literal" meta={CANAL_LABEL[f.canal]} tone={f.evidence_quote ? "ok" : "warn"}>
            {f.evidence_quote ? <Evidence f={f} /> : <p className="text-warn">No hay cita literal registrada: compruébalo en el PDF.</p>}
            {f.figure_png && <p className="mt-2 font-mono text-[13px] text-subtle">Figura: {f.figure_png}</p>}
          </Step>

          <Step n={3} icon={f.source === "rule" ? ScanSearch : Bot} title="Detección" meta={`confianza ${Math.round(f.confidence * 100)} %`}>
            <p className="flex flex-wrap items-center gap-2">
              {SOURCE_LABEL[f.source]}
              {f.source_rule && <Tag mono>{f.source_rule}</Tag>}
              {f.auditor_model && <span className="text-muted-foreground">· {f.auditor_model}</span>}
            </p>
            {f.match_keys.length > 0 && (
              <p className="mt-2 flex flex-wrap items-center gap-1.5 text-[14px] text-muted-foreground">
                Claves de cruce:
                {f.match_keys.map((k) => (
                  <Tag key={k} mono>
                    {k}
                  </Tag>
                ))}
              </p>
            )}
          </Step>

          <Step n={4} icon={Gavel} title="Norma aplicada" meta={f.clausula}>
            <ClauseReference clause={f.clausula} />
            {(f.norm_refs.length > 0 || f.related_docs.length > 0) && (
              <p className="mt-3 flex flex-wrap items-center gap-1.5 text-[14px] text-muted-foreground">
                {f.norm_refs.length > 0 && "Fuente:"}
                {f.norm_refs.map((r) => (
                  <Tag key={r} tone="navy">
                    {r}
                  </Tag>
                ))}
                {f.related_docs.length > 0 && <span className="ml-1">Otros documentos:</span>}
                {f.related_docs.map((r) => (
                  <Tag key={r} mono>
                    {r}
                  </Tag>
                ))}
              </p>
            )}
          </Step>

          <Step
            n={5}
            icon={ShieldCheck}
            title="Verificación"
            meta={f.verifier_model ?? undefined}
            tone={f.verifier_verdict === "confirmado" ? "ok" : f.verifier_verdict === "refutado" ? "warn" : "muted"}
          >
            <p>
              {VERDICT_LABEL[f.verifier_verdict]}
              {f.verifier_verdict === "no_verificado" && <span className="text-muted-foreground"> · el verificador no revisó este punto</span>}
            </p>
          </Step>

          <Step n={6} icon={Check} title="Decisión del validador" tone={f.status === "defecto" ? "ok" : f.status === "revisar" ? "warn" : "muted"}>
            <p className="text-muted-foreground">{DECISION[f.status]}</p>
            {f.notes.length > 0 && (
              <ul className="mt-2 list-disc space-y-1 pl-5 text-[14px]">
                {f.notes.map((n, i) => (
                  <li key={i}>{n}</li>
                ))}
              </ul>
            )}
          </Step>

          <Step
            n={7}
            icon={FileSpreadsheet}
            title="Salida · respuestas.csv"
            meta={csvKnown ? (csvIdx >= 0 ? `fila ${csvIdx + 1}` : "no incluida") : source === "demo" ? "no disponible con datos de ejemplo" : "CSV no leído"}
            tone={!csvKnown ? "muted" : inCsvOk ? "ok" : "warn"}
            last
          >
            {csvKnown && !inCsvOk && (
              <p className="mb-2 font-medium text-warn">{f.status === "defecto" ? "Es un defecto pero no aparece en respuestas.csv." : "No es un defecto pero aparece en respuestas.csv."}</p>
            )}
            <div className="flex items-start gap-2 rounded-xl border border-border bg-surface px-4 py-3">
              <code className="min-w-0 flex-1 break-all font-mono text-[13px] leading-relaxed text-foreground/80">{csvLine(f)}</code>
              <button onClick={() => void copy("csv", csvLine(f))} className={cn(ghostBtn, "shrink-0 p-2")} aria-label="Copiar fila CSV" title="Copiar fila CSV">
                {done === "csv" ? <Check className="size-4" /> : <Copy className="size-4" />}
              </button>
            </div>
          </Step>
        </ol>
      </section>
    </article>
  );
}
