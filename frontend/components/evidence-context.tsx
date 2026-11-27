"use client";

import Link from "next/link";
import { useMemo } from "react";
import { ExternalLink, FileSearch, FileUp, Search } from "lucide-react";
import { Button } from "@/components/ui/primitives";
import { useExtraction } from "@/lib/extraction-context";
import { usePdfs } from "@/lib/pdf-store";
import { locateEvidence, locateRow } from "@/lib/document-context";
import type { Finding } from "@/lib/schema";

/**
 * Contexto del documento para verificar un hallazgo:
 *  - texto extraído alrededor de la cita (DocumentRecord.markdown, cargado en Extracción);
 *  - fila de la tabla cuyo ID es la ubicación (TableRecord.row_ids);
 *  - el PDF original abierto en la página citada (PDF elegido localmente).
 * Todo procede de ficheros reales del backend; nada cambia el estado del hallazgo.
 */
export function EvidenceContext({ f }: { f: Finding }) {
  const { records } = useExtraction();
  const { findFor, pdfs, assign } = usePdfs();
  const rec = records[f.documento];
  const pdf = findFor(f.documento, rec?.file_name);
  const text = useMemo(() => (rec ? locateEvidence(rec, f) : null), [rec, f]);
  const row = useMemo(() => (rec ? locateRow(rec, f) : null), [rec, f]);
  const page = f.evidence_page ?? text?.page ?? row?.pages[0] ?? null;

  return (
    <div className="space-y-3">
      {/* Abrir el PDF original en la página */}
      <div className="flex flex-wrap items-center gap-2">
        {pdf ? (
          <Button asChild variant="outline" size="sm">
            <a href={`${pdf.url}${page ? `#page=${page}` : ""}`} target="_blank" rel="noreferrer">
              <ExternalLink aria-hidden /> Abrir PDF{page ? ` en la página ${page}` : ""}
            </a>
          </Button>
        ) : pdfs.length > 0 ? (
          <label className="flex items-center gap-2 text-[13px] text-muted-foreground">
            PDF de {f.documento}:
            <select
              className="h-8 max-w-[220px] cursor-pointer rounded-[3px] border border-border-strong bg-card px-2 text-[13px] text-foreground"
              value=""
              onChange={(e) => assign(f.documento, e.target.value || null)}
            >
              <option value="">Asociar un PDF cargado…</option>
              {pdfs.map((p) => (
                <option key={p.id} value={p.id}>
                  {p.file.name}
                </option>
              ))}
            </select>
          </label>
        ) : (
          <Button asChild variant="outline" size="sm">
            <Link href="/documentos">
              <FileUp aria-hidden /> Vincular el PDF para abrirlo en la página
            </Link>
          </Button>
        )}
        {pdf && (
          <span className="text-[12.5px] text-subtle" title={pdf.file.name}>
            {pdf.file.name.length > 42 ? pdf.file.name.slice(0, 40) + "…" : pdf.file.name}
          </span>
        )}
        {!rec && pdf && (
          <Button asChild variant="ghost" size="sm">
            <Link href="/documentos">
              <FileSearch aria-hidden /> Cargar el texto extraído
            </Link>
          </Button>
        )}
      </div>

      {rec && row && (
        <figure className="overflow-hidden rounded-[3px] border border-border">
          <figcaption className="flex flex-wrap items-center justify-between gap-2 border-b border-border bg-[#f8fafc] px-3 py-1.5 text-[12.5px] text-muted-foreground">
            <span>
              Fila <span className="font-mono font-medium text-foreground">{row.rowId}</span> de {row.tableRef}
              {row.sectionRef && ` (${row.sectionRef})`}
            </span>
            {row.pages.length > 0 && <span>pág. {row.pages.join(", ")}</span>}
          </figcaption>
          <dl className="divide-y divide-border text-[13px]">
            {row.columns.map((c) => (
              <div key={c} className="grid grid-cols-[minmax(90px,38%)_minmax(0,1fr)] gap-3 px-3 py-1.5">
                <dt className="text-muted-foreground">{c}</dt>
                <dd className="break-words font-medium">{row.row[c] || "—"}</dd>
              </div>
            ))}
          </dl>
        </figure>
      )}

      {rec && text && (
        <figure className="rounded-[3px] border border-border">
          <figcaption className="flex flex-wrap items-center justify-between gap-2 border-b border-border bg-[#f8fafc] px-3 py-1.5 text-[12.5px] text-muted-foreground">
            <span className="flex items-center gap-1.5">
              <Search className="size-3.5" aria-hidden />
              {text.method === "cita literal" ? "Cita localizada en el texto extraído" : `Identificador ${text.key} localizado en el texto extraído`}
            </span>
            {text.page && <span>pág. {text.page}</span>}
          </figcaption>
          <p className="max-h-56 overflow-y-auto whitespace-pre-wrap px-3 py-2.5 text-[13px] leading-relaxed text-muted-foreground">
            {text.before}
            <mark className="rounded-[2px] bg-[#fff1c2] px-0.5 font-medium text-foreground">{text.match}</mark>
            {text.after}
          </p>
        </figure>
      )}

      {rec && !text && !row && (
        <p className="text-[13px] text-muted-foreground">
          Ni la cita ni los identificadores de la ubicación aparecen en el texto extraído de {f.documento}
          {rec.markdown ? "." : " (el DocumentRecord cargado no incluye markdown)."} Compruébalo en el PDF.
        </p>
      )}
      {!rec && (
        <p className="text-[12.5px] text-subtle">
          En Documentos → «Vincular PDF», elige la carpeta del corpus (y out/extraction para ver también el texto alrededor de la cita). No se sube nada.
        </p>
      )}
    </div>
  );
}
