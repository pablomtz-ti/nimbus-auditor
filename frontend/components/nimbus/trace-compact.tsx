"use client";

/**
 * Panel del hallazgo junto al PDF: lo esencial a la vista (qué, dónde, por qué) y la trazabilidad en
 * seis líneas que se despliegan una a una. Mismos datos que trace-chain.tsx; nada se recalcula.
 */
import { useEffect, useState, type ReactNode } from "react";
import { Check, ChevronDown, CircleHelp, Copy, FileSpreadsheet, Link2, Quote, ScanSearch, ShieldCheck, X } from "lucide-react";
import type { LucideIcon } from "lucide-react";
import { Evidence, csvLine } from "@/components/finding-detail";
import { useData } from "@/lib/data-context";
import type { FindingRow } from "@/lib/findings";
import { MARK_HINT, MARK_LABEL, MARK_SHORT, reviewKey, useReviews, type Mark } from "@/lib/review-store";
import { useDocVersions, versionState } from "@/lib/use-doc-versions";
import { CANAL_LABEL, SOURCE_LABEL, STATUS_LABEL, VERDICT_LABEL } from "@/lib/schema";
import { cn } from "@/lib/utils";
import { ROLE_LABEL, useSession } from "@/lib/session";
import { csvIndexOf } from "./trace-chain";
import { useBoxes } from "./doc-viewer";
import { NormCard } from "./norm-card";
import { CorrectionPanel } from "./correction-panel";
import { DataRow, Panel, PanelHead } from "./panel";
import { parseUbicacion } from "@/lib/ubicacion";
import { StatusPill, Tag } from "./ui";

const DECISION = {
  defecto: "Superó el validador: es un defecto y se escribe en respuestas.csv.",
  revisar: "No llegó a defecto (sin confirmación, confianza baja o tope por documento). Necesita una persona.",
  descartado: "El validador lo descartó. No se escribe en respuestas.csv.",
} as const;

const MAIN_MARKS: { m: Mark; Icon: LucideIcon; on: string; off: string }[] = [
  // Rellenos siempre: el elegido se oscurece y lleva anillo; el otro se atenúa (ver «faded»).
  { m: "acuerdo", Icon: Check, on: "border-[#2f4d00] bg-[#2f4d00] text-white ring-2 ring-[#3f6600]/45 ring-offset-2", off: "border-[#4d7c0f] bg-[#4d7c0f] text-white hover:border-[#3f6600] hover:bg-[#3f6600]" },
  { m: "desacuerdo", Icon: X, on: "border-[#9e0019] bg-[#9e0019] text-white ring-2 ring-[#c4001f]/45 ring-offset-2", off: "border-[#d6002a] bg-[#d6002a] text-white hover:border-[#c4001f] hover:bg-[#c4001f]" },
];

/** Dictamen del auditor: queda registrado por ejecución en este navegador y se exporta aparte; no modifica respuestas.csv. */
function Review({ f }: { f: FindingRow }) {
  const { reviews, setMark, setNote, setReview } = useReviews();
  const { user, can } = useSession();
  const key = reviewKey(f);
  const r = reviews[key];
  // Decisión pendiente de confirmar (aceptar / rechazar / aclarar) y borrador de la nota.
  const [pending, setPending] = useState<Mark | null>(null);
  const [draft, setDraft] = useState("");
  const [done, setDone] = useState<string | null>(null);
  useEffect(() => {
    setPending(null);
    setDraft("");
    setDone(null);
  }, [key]);
  useEffect(() => {
    if (!done) return;
    const t = setTimeout(() => setDone(null), 3500);
    return () => clearTimeout(t);
  }, [done]);

  const choose = (m: Mark) => {
    setDone(null);
    if (r?.mark === m) return setMark(f, null); // pulsar de nuevo deshace el dictamen
    setPending(m);
    setDraft("");
  };
  const confirm = () => {
    if (!pending) return;
    setReview(f, pending, draft.trim());
    setDone(pending === "acuerdo" ? "Punto aceptado." : pending === "desacuerdo" ? "Punto rechazado." : "Aclaración registrada.");
    setPending(null);
    setDraft("");
  };
  const cancel = () => {
    setPending(null);
    setDraft("");
  };

  // Roles que no revisan (lib/session.tsx): solo ven el dictamen registrado. Va después de los hooks.
  if (!can.review) {
    return (
      <p className="rounded-2xl bg-surface px-4 py-3 text-[14px] text-muted-foreground">
        {r ? <>Revisión: <span className="font-semibold text-foreground">{MARK_LABEL[r.mark]}</span></> : "Pendiente de revisión por un auditor de calidad."}
        {user && <span className="block text-[12.5px]">Tu rol ({ROLE_LABEL[user.role].toLowerCase()}) no decide sobre los puntos.</span>}
      </p>
    );
  }
  const clarify = r?.mark === "duda";
  const showConfirm = pending && (pending !== "duda" || draft.trim().length > 0);
  const question =
    pending === "acuerdo" ? "¿Aceptar este punto como defecto?" : pending === "desacuerdo" ? "¿Rechazar este punto como falso positivo?" : "¿Registrar esta aclaración?";

  return (
    <Panel>
      <PanelHead label="Dictamen" right={r ? `Registrado el ${new Date(r.at).toLocaleDateString("es-ES", { day: "numeric", month: "short" })}` : "Pendiente"} />
      <div className="p-4">
        <div role="radiogroup" aria-label="Dictamen" className="grid grid-cols-2 gap-2">
          {MAIN_MARKS.map(({ m, Icon, on, off }) => {
            const sel = r?.mark === m;
            const arm = pending === m;
            const faded = !!r && !sel && !arm; // ya hay otro dictamen: este queda en segundo plano
            return (
              <button
                key={m}
                role="radio"
                aria-checked={sel}
                onClick={() => choose(m)}
                title={MARK_HINT[m]}
                className={cn("inline-flex cursor-pointer items-center justify-center gap-2 whitespace-nowrap rounded-xl border-2 px-3 py-2.5 text-[14.5px] font-semibold transition-colors", sel ? on : cn(off, arm && "ring-2 ring-ring ring-offset-2", faded && "opacity-50 hover:opacity-100"))}
              >
                <Icon className="size-4 shrink-0" strokeWidth={2.5} aria-hidden /> {MARK_SHORT[m]}
              </button>
            );
          })}
        </div>
        <button
          role="radio"
          aria-checked={clarify}
          onClick={() => choose("duda")}
          title={MARK_HINT.duda}
          className={cn(
            "mt-2 flex w-full cursor-pointer items-center justify-center gap-2 rounded-xl border-2 px-3 py-2.5 text-[14.5px] font-semibold transition-colors",
            clarify ? "border-accent bg-accent text-white" : cn("border-accent/45 bg-white text-accent hover:bg-accent-soft", pending === "duda" && "ring-2 ring-ring"),
          )}
        >
          <CircleHelp className="size-4 shrink-0" strokeWidth={2.5} aria-hidden /> {MARK_SHORT.duda}
        </button>

        {pending && (
          <div className="fade-in mt-3 rounded-xl border border-border-strong bg-accent-soft/40 p-3">
            {pending !== "acuerdo" && (
              <textarea
                autoFocus
                value={draft}
                onChange={(e) => setDraft(e.target.value)}
                placeholder={pending === "duda" ? "¿Qué dato o evidencia falta para decidir?" : "Motivo del rechazo (opcional)"}
                rows={2}
                aria-label={pending === "duda" ? "Aclaración" : "Motivo del rechazo"}
                className="mb-3 w-full rounded-xl border border-border-strong bg-white px-3 py-2 text-[14px] outline-none focus:border-ring"
              />
            )}
            {showConfirm && (
              <div role="alertdialog" aria-label="Confirmar dictamen" className="flex flex-wrap items-center justify-between gap-2">
                <span className="text-[14px] font-medium text-foreground">{question}</span>
                <span className="flex gap-2">
                  <button onClick={cancel} className="cursor-pointer rounded-lg border border-border-strong bg-white px-3 py-1.5 text-[14px] font-medium hover:bg-accent-soft">
                    Cancelar
                  </button>
                  <button onClick={confirm} className="cursor-pointer rounded-lg border border-primary bg-primary px-3 py-1.5 text-[14px] font-semibold text-white hover:opacity-90">
                    Confirmar
                  </button>
                </span>
              </div>
            )}
            {!showConfirm && (
              <button onClick={cancel} className="cursor-pointer text-[13px] text-muted-foreground underline">
                Cancelar
              </button>
            )}
          </div>
        )}

        {done && (
          <p role="status" className="fade-in mt-3 flex items-center gap-2 rounded-xl bg-ok-bg px-3 py-2 text-[14px] font-medium text-[#3f6600]">
            <Check className="size-4 shrink-0" strokeWidth={2.5} aria-hidden /> {done}
          </p>
        )}

        {r && !pending && (
          <textarea
            value={r.note}
            onChange={(e) => setNote(f, e.target.value)}
            placeholder="Motivo o aclaración (consta en el informe)"
            rows={2}
            aria-label="Motivo del dictamen"
            className="mt-3 w-full rounded-xl border border-border-strong px-3 py-2 text-[14px] outline-none focus:border-ring"
          />
        )}
      </div>
    </Panel>
  );
}

function Step({ id, open, onToggle, icon: Icon, title, value, warn, children }: { id: string; open: boolean; onToggle: (id: string) => void; icon: LucideIcon; title: string; value: ReactNode; warn?: boolean; children: ReactNode }) {
  return (
    <li className="border-b border-border last:border-b-0">
      <button onClick={() => onToggle(id)} aria-expanded={open} className="flex w-full cursor-pointer items-center gap-3 px-4 py-3 text-left hover:bg-accent-soft/50">
        <span className={cn("grid size-8 shrink-0 place-items-center rounded-full", warn ? "bg-warn-bg text-warn" : "bg-accent-soft text-primary")} aria-hidden>
          <Icon className="size-4" />
        </span>
        <span className="w-[108px] shrink-0 text-[14px] font-medium text-foreground">{title}</span>
        <span className={cn("min-w-0 flex-1 truncate text-right text-[14px]", warn ? "text-warn" : "text-muted-foreground")}>{value}</span>
        <ChevronDown className={cn("size-4 shrink-0 text-subtle transition-transform", open && "rotate-180")} aria-hidden />
      </button>
      {open && <div className="fade-in px-4 pb-4 pl-[60px] text-[14px] leading-relaxed">{children}</div>}
    </li>
  );
}

/** Qué ocupa el panel ampliado (el padre lo ensancha): la norma o la propuesta de corrección; null = vista normal. */
export type Expanded = "norma" | "propuesta" | null;

export function TraceCompact({ f, expanded, onExpand }: { f: FindingRow; expanded: Expanded; onExpand: (e: Expanded) => void }) {
  const normOpen = expanded === "norma";
  const onNormToggle = () => onExpand(normOpen ? null : "norma");
  // «Generar propuesta» desde la forma compacta: se amplía y la propuesta se pide al montarse la forma ampliada.
  const [autostart, setAutostart] = useState(false);
  const { source, csv } = useData();
  const versions = useDocVersions();
  const dv = versions?.get(f.documento);
  const vst = versionState(dv);
  const bx = useBoxes(f);
  const u = parseUbicacion(f.ubicacion);
  const [open, setOpen] = useState<string | null>(null);
  const [copied, setCopied] = useState<string | null>(null);
  const toggle = (id: string) => setOpen((o) => (o === id ? null : id));
  const csvIdx = csvIndexOf(f, csv);
  const csvKnown = source !== "demo" && !!csv?.ok;
  const csvOk = csvKnown && (csvIdx >= 0) === (f.status === "defecto");
  const copy = async (k: string, text: string) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(k);
      setTimeout(() => setCopied(null), 1400);
    } catch {
      /* portapapeles no disponible */
    }
  };
  const link = typeof window !== "undefined" && f.finding_id ? `${window.location.origin}/hallazgos?h=${f.finding_id}` : "";

  // Con la propuesta abierta, el panel muestra únicamente la propuesta (más espacio para leerla y validarla).
  if (expanded === "propuesta") {
    return (
      <div className="px-6 py-6">
        <CorrectionPanel f={f} open autostart={autostart} onToggle={() => { setAutostart(false); onExpand(null); }} />
      </div>
    );
  }

  // Con la norma abierta, el panel muestra únicamente la norma y sus materiales.
  if (normOpen) {
    return (
      <div className="px-6 py-6">
        <NormCard clause={f.clausula} refs={f.norm_refs} open onToggle={onNormToggle} />
      </div>
    );
  }

  return (
    <div className="flex min-h-full flex-col">
      <div className="space-y-4 px-6 pb-6 pt-6">
        <div>
          <div className="flex items-center gap-2.5">
            <StatusPill status={f.status} />
            <span className="text-[14px] text-muted-foreground">{f.tipo}</span>
          </div>
          <h2 className="font-display mt-3 text-[28px] font-medium leading-tight tracking-[-0.015em] text-primary" title={`Ubicación en respuestas.csv: ${f.ubicacion}`}>
            {u.item}
          </h2>
        </div>

        {/* datos del hallazgo */}
        <Panel>
          <dl>
            <DataRow k="Documento">
              <span className="font-semibold text-primary">{f.documento}</span>
              {dv?.version && <span className="font-mono text-[13.5px] font-normal text-muted-foreground">v{dv.version}</span>}
              {vst === "no_vigente" && (
                <span className="text-[13.5px] font-medium text-warn">
                  No vigente{dv?.vigencia.version_vigente && dv.vigencia.version_vigente !== dv.version ? ` · vigente v${dv.vigencia.version_vigente}` : ""}
                </span>
              )}
            </DataRow>
            {(u.table || u.sections.length > 0) && (
              <DataRow k="Ubicación">
                {[u.table, ...u.sections.map((x) => `Apartado ${x}`)].filter(Boolean).join(" · ")}
              </DataRow>
            )}
            <DataRow k="En el PDF">
              {bx.status === "ok" ? (
                <span>
                  <span className="font-semibold text-bad">Página {bx.page}</span>
                  <span className="text-bad"> · {bx.method === "tabla completa" ? `falta en ${bx.detail}` : bx.detail}</span>
                  {f.evidence_page != null && f.evidence_page !== bx.page && <span className="mt-0.5 block text-[13px] font-normal text-muted-foreground">El punto cita la página {f.evidence_page}</span>}
                </span>
              ) : (
                <span className="font-normal text-muted-foreground">{bx.status === "loading" ? "Buscando…" : "Sin posición exacta"}</span>
              )}
            </DataRow>
            <NormCard clause={f.clausula} refs={f.norm_refs} open={false} onToggle={onNormToggle} />
            <DataRow k="Por qué">
              <span className="text-[15px] font-normal leading-relaxed">{f.justificacion}</span>
            </DataRow>
          </dl>
        </Panel>

        <Review f={f} />

        <CorrectionPanel
          f={f}
          open={false}
          onToggle={() => onExpand("propuesta")}
          onStart={() => {
            setAutostart(true);
            onExpand("propuesta");
          }}
        />

        {/* trazabilidad */}
        <Panel>
          <PanelHead label="Trazabilidad" />
          <ul>
          <Step id="ev" open={open === "ev"} onToggle={toggle} icon={Quote} title="Evidencia" value={f.evidence_quote ? `cita literal · ${CANAL_LABEL[f.canal].toLowerCase()}` : "sin cita"} warn={!f.evidence_quote}>
            {f.evidence_quote ? <Evidence f={f} /> : <p className="text-warn">No hay cita literal registrada.</p>}
          </Step>
          <Step id="det" open={open === "det"} onToggle={toggle} icon={ScanSearch} title="Detección" value={`${f.source_rule ?? SOURCE_LABEL[f.source]} · ${Math.round(f.confidence * 100)} %`}>
            <p>
              {SOURCE_LABEL[f.source]}
              {f.auditor_model && <span className="text-muted-foreground"> · {f.auditor_model}</span>}
            </p>
            {f.match_keys.length > 0 && (
              <p className="mt-1.5 flex flex-wrap items-center gap-1.5 text-muted-foreground">
                Claves:
                {f.match_keys.map((k) => (
                  <Tag key={k} mono>
                    {k}
                  </Tag>
                ))}
              </p>
            )}
          </Step>
          <Step id="ver" open={open === "ver"} onToggle={toggle} icon={ShieldCheck} title="Verificación" value={VERDICT_LABEL[f.verifier_verdict]} warn={f.verifier_verdict === "refutado"}>
            <p className="text-muted-foreground">{f.verifier_model ? `Modelo ${f.verifier_model}.` : f.verifier_verdict === "no_verificado" ? "El verificador no revisó este punto." : ""}</p>
          </Step>
          <Step id="dec" open={open === "dec"} onToggle={toggle} icon={Check} title="Decisión" value={STATUS_LABEL[f.status]} warn={f.status === "revisar"}>
            <p className="text-muted-foreground">{DECISION[f.status]}</p>
            {f.notes.length > 0 && (
              <ul className="mt-1.5 list-disc space-y-0.5 pl-4">
                {f.notes.map((n, i) => (
                  <li key={i}>{n}</li>
                ))}
              </ul>
            )}
          </Step>
          <Step
            id="csv"
            open={open === "csv"}
            onToggle={toggle}
            icon={FileSpreadsheet}
            title="respuestas.csv"
            value={csvKnown ? (csvIdx >= 0 ? `fila ${csvIdx + 1}` : "no incluida") : source === "demo" ? "no aplica" : "sin leer"}
            warn={csvKnown && !csvOk}
          >
            {csvKnown && !csvOk && <p className="mb-2 font-medium text-warn">{f.status === "defecto" ? "Es un defecto pero no aparece en respuestas.csv." : "No es un defecto pero aparece en respuestas.csv."}</p>}
            <div className="flex items-start gap-2 rounded-xl bg-surface px-3 py-2.5">
              <code className="min-w-0 flex-1 break-all font-mono text-[12.5px] text-foreground/80">{csvLine(f)}</code>
              <button onClick={() => void copy("csv", csvLine(f))} className="shrink-0 cursor-pointer rounded-full p-1.5 text-muted-foreground hover:bg-white" aria-label="Copiar fila CSV">
                {copied === "csv" ? <Check className="size-4" /> : <Copy className="size-4" />}
              </button>
            </div>
          </Step>
          </ul>
        </Panel>
      </div>


      {link && (
        <div className="mt-auto border-t border-border px-6 py-3">
          <button onClick={() => void copy("link", link)} className="inline-flex cursor-pointer items-center gap-1.5 rounded-full px-3 py-1.5 text-[13.5px] font-medium text-primary hover:bg-surface">
            {copied === "link" ? <Check className="size-4" aria-hidden /> : <Link2 className="size-4" aria-hidden />}
            {copied === "link" ? "Copiado" : "Copiar enlace a este punto"}
          </button>
        </div>
      )}
    </div>
  );
}
