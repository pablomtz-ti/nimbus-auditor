"use client";

import { useState, type ReactNode } from "react";
import { Check, ChevronDown, ChevronLeft, ChevronRight, Copy, FileText, MessageSquareWarning, ThumbsDown, ThumbsUp } from "lucide-react";
import { Badge, Button } from "@/components/ui/primitives";
import { StatusBadge, VerdictBadge } from "./status";
import { EvidenceContext } from "./evidence-context";
import { ClauseReference } from "./clause-reference";
import { CANAL_LABEL, SOURCE_LABEL } from "@/lib/schema";
import type { FindingRow } from "@/lib/findings";
import { useData } from "@/lib/data-context";
import { highlightEvidence } from "@/lib/highlight";
import { MARK_LABEL, reviewKey, useReviews, type Mark } from "@/lib/review-store";
import { cn } from "@/lib/utils";

/** Lectura del estado según verify/validator.py (no se recalcula nada: se explica la decisión del backend). */
const STATUS_EXPLAIN = {
  defecto: "Superó el validador. Figura en respuestas.csv.",
  revisar: "No se promovió a defecto: sin confirmación del verificador, confianza por debajo del umbral τ o tope de puntos por documento.",
  descartado: "Descartado por el validador (motivo en las notas). No figura en respuestas.csv.",
} as const;

export type DetailNav = { pos: number; total: number; onPrev: () => void; onNext: () => void };

function Block({ title, children }: { title: string; children: ReactNode }) {
  return (
    <section className="border-t border-border px-5 py-4">
      <h3 className="mb-2.5 text-[13.5px] font-semibold text-primary">{title}</h3>
      {children}
    </section>
  );
}

function Chips({ items, mono = true }: { items: string[]; mono?: boolean }) {
  return (
    <div className="flex flex-wrap gap-1">
      {items.map((x) => (
        <Badge key={x} variant="outline" className={cn("font-normal", mono && "font-mono")}>
          {x}
        </Badge>
      ))}
    </div>
  );
}

function Row({ k, children }: { k: string; children: ReactNode }) {
  return (
    <div className="grid grid-cols-[120px_minmax(0,1fr)] gap-3 py-1.5 text-[13px]">
      <div className="text-[12.5px] text-muted-foreground">{k}</div>
      <div className="min-w-0 break-words">{children}</div>
    </div>
  );
}

/** Fila exacta en respuestas.csv (igualdad de las cinco columnas oficiales), en una línea. */
function CsvLine({ f }: { f: FindingRow }) {
  const { source, csv } = useData();
  if (source === "demo" || !csv?.ok) return null;
  const idx = csv.rows.findIndex(
    (r) => r.documento === f.documento && r.ubicacion === f.ubicacion && r.tipo === f.tipo && r.clausula === f.clausula && r.justificacion === f.justificacion,
  );
  const expected = f.status === "defecto";
  if (idx >= 0 === expected)
    return <span className="text-[12.5px] text-muted-foreground">{idx >= 0 ? `Fila ${idx + 1} de respuestas.csv` : "No figura en respuestas.csv"}</span>;
  return (
    <span className="text-[12.5px] font-medium text-warn">
      {expected ? "Es un defecto pero no está en respuestas.csv" : "No es un defecto pero aparece en respuestas.csv"}
    </span>
  );
}

export function Evidence({ f }: { f: FindingRow }) {
  return (
    <blockquote className="border border-border border-l-[3px] border-l-primary bg-[#fafbfc] px-3.5 py-3 font-mono text-[13.5px] leading-relaxed text-foreground">
      {highlightEvidence(f.evidence_quote, f).map((s, i) =>
        s.mark ? (
          <mark key={i} className={cn("rounded-[2px] px-0.5", s.mark === "id" ? "bg-accent-soft font-semibold text-primary" : "bg-[#fff1c2] font-semibold text-foreground")}>
            {s.text}
          </mark>
        ) : (
          <span key={i}>{s.text}</span>
        ),
      )}
    </blockquote>
  );
}

export function ReviewBox({ f }: { f: FindingRow }) {
  const { reviews, setMark, setNote } = useReviews();
  const r = reviews[reviewKey(f)];
  const opts: { m: Mark; Icon: typeof ThumbsUp }[] = [
    { m: "acuerdo", Icon: ThumbsUp },
    { m: "desacuerdo", Icon: ThumbsDown },
    { m: "duda", Icon: MessageSquareWarning },
  ];
  return (
    <div>
      <div className="flex flex-wrap items-center gap-1.5" role="group" aria-label="Tu revisión">
        <span className="mr-1 text-[12.5px] text-muted-foreground">Tu revisión:</span>
        {opts.map(({ m, Icon }) => (
          <button
            key={m}
            onClick={() => setMark(f, r?.mark === m ? null : m)}
            aria-pressed={r?.mark === m}
            className={cn(
              "inline-flex cursor-pointer items-center gap-1.5 rounded-[3px] border px-2.5 py-1 text-[13px] transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring",
              r?.mark === m ? "border-primary bg-primary text-white" : "border-border-strong text-foreground hover:border-primary/40",
            )}
          >
            <Icon className="size-3.5" aria-hidden /> {MARK_LABEL[m]}
          </button>
        ))}
      </div>
      {r && (
        <textarea
          value={r.note}
          onChange={(e) => setNote(f, e.target.value)}
          placeholder="Nota para el informe de revisión (opcional)"
          rows={2}
          aria-label="Nota de revisión"
          className="mt-2 w-full rounded-[3px] border border-border-strong px-3 py-2 text-[13px] placeholder:text-subtle focus-visible:border-ring focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring/30"
        />
      )}
      <p className="mt-1.5 text-[12px] text-subtle">Se guarda solo en este navegador. No cambia el resultado ni respuestas.csv.</p>
    </div>
  );
}

export function csvLine(f: FindingRow) {
  const esc = (v: string) => (/[",\n]/.test(v) ? `"${v.replace(/"/g, '""')}"` : v);
  return [f.documento, f.ubicacion, f.tipo, f.clausula, f.justificacion].map(esc).join(",");
}

export function FindingDetailBody({ f, nav }: { f: FindingRow; nav?: DetailNav }) {
  const [copied, setCopied] = useState(false);
  const [tech, setTech] = useState(false);
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(csvLine(f));
      setCopied(true);
      setTimeout(() => setCopied(false), 1500);
    } catch {
      /* portapapeles no disponible */
    }
  };

  return (
    <article aria-label={`Punto ${f.finding_id || f.idx}`}>
      <header className="px-5 pb-4 pt-4">
        <div className="mb-2.5 flex flex-wrap items-center gap-x-3 gap-y-1.5">
          <StatusBadge status={f.status} />
          <span className="text-[13px] font-medium">{f.tipo}</span>
          <CsvLine f={f} />
          {nav && (
            <span className="ml-auto flex items-center gap-0.5">
              <span className="mr-1 text-[12.5px] tabular text-muted-foreground">
                {nav.pos} de {nav.total}
              </span>
              <Button variant="ghost" size="icon" onClick={nav.onPrev} disabled={nav.pos <= 1} aria-label="Punto anterior" title="Anterior">
                <ChevronLeft aria-hidden />
              </Button>
              <Button variant="ghost" size="icon" onClick={nav.onNext} disabled={nav.pos >= nav.total} aria-label="Punto siguiente" title="Siguiente">
                <ChevronRight aria-hidden />
              </Button>
            </span>
          )}
        </div>
        <h2 className="text-[17px] font-semibold leading-snug text-primary">{f.ubicacion}</h2>
        <p className="mt-0.5 text-[13.5px] text-muted-foreground">
          <span className="font-medium text-foreground">{f.documento}</span> · <span className="font-mono text-foreground">{f.clausula}</span>
        </p>
        <div className="mt-4">
          <ReviewBox f={f} />
        </div>
      </header>

      <Block title={`Evidencia${f.evidence_page != null ? ` · página ${f.evidence_page} del PDF` : ""}`}>
        {f.evidence_quote ? (
          <Evidence f={f} />
        ) : (
          <p className="border border-dashed border-border-strong px-3 py-2.5 text-[13px] text-warn">Sin cita literal registrada: no se puede comprobar contra el PDF desde aquí.</p>
        )}
        <div className="mt-3">
          <EvidenceContext f={f} />
        </div>
        {f.figure_png && (
          <p className="mt-2 flex items-center gap-1 text-[12.5px] text-muted-foreground">
            <FileText className="size-3" aria-hidden /> Figura: <span className="font-mono">{f.figure_png}</span> (el servidor no sirve la imagen)
          </p>
        )}
      </Block>

      <Block title="Justificación">
        <p className="text-[14px] leading-relaxed">{f.justificacion}</p>
      </Block>

      <Block title="Cláusula normativa">
        <ClauseReference clause={f.clausula} />
        {f.norm_refs.length > 0 && (
          <div className="mt-3">
            <Row k="Fuente citada">
              <Chips items={f.norm_refs} mono={false} />
            </Row>
          </div>
        )}
        {f.related_docs.length > 0 && (
          <Row k="Otros documentos">
            <Chips items={f.related_docs} />
          </Row>
        )}
      </Block>

      {f.notes.length > 0 && (
        <Block title="Notas del validador">
          <ul className="list-disc space-y-1 pl-4 text-[13.5px]">
            {f.notes.map((n, i) => (
              <li key={i}>{n}</li>
            ))}
          </ul>
        </Block>
      )}

      <section className="border-t border-border">
        <button
          onClick={() => setTech((t) => !t)}
          aria-expanded={tech}
          className="flex w-full cursor-pointer items-center justify-between px-5 py-3.5 text-left text-[13.5px] font-semibold text-primary hover:bg-muted/40 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring"
        >
          Detalles técnicos
          <ChevronDown className={cn("size-4 text-muted-foreground transition-transform", tech && "rotate-180")} aria-hidden />
        </button>
        {tech && (
          <div className="fade-in px-5 pb-4">
            <Row k="Estado">
              <span className="text-muted-foreground">{STATUS_EXPLAIN[f.status]}</span>
            </Row>
            <Row k="Verificador">
              <span className="flex flex-wrap items-center gap-2">
                <VerdictBadge verdict={f.verifier_verdict} />
                {f.verifier_model && <span className="text-[12.5px] text-muted-foreground">{f.verifier_model}</span>}
              </span>
            </Row>
            <Row k="Confianza">
              <span className="tabular">{Math.round(f.confidence * 100)} %</span>
            </Row>
            <Row k="Origen">
              {SOURCE_LABEL[f.source]}
              {f.source_rule && <span className="ml-1 font-mono text-[12.5px] text-muted-foreground">{f.source_rule}</span>}
              {f.auditor_model && <span className="ml-1 text-[12.5px] text-muted-foreground">· {f.auditor_model}</span>}
            </Row>
            <Row k="Canal">{CANAL_LABEL[f.canal]}</Row>
            {f.match_keys.length > 0 && (
              <Row k="Claves de cruce">
                <Chips items={f.match_keys} />
              </Row>
            )}
            {f.family && (
              <Row k="Familia">
                <span className="font-mono text-[12.5px]">{f.family}</span>
              </Row>
            )}
            {f.finding_id && (
              <Row k="ID">
                <span className="font-mono text-[12.5px]">{f.finding_id}</span>
              </Row>
            )}
            <div className="mt-3">
              <Button variant="outline" size="sm" onClick={copy}>
                {copied ? <Check aria-hidden /> : <Copy aria-hidden />}
                {copied ? "Copiada" : "Copiar fila en formato CSV"}
              </Button>
            </div>
          </div>
        )}
      </section>
    </article>
  );
}
