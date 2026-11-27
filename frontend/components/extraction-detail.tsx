"use client";

import type { ReactNode } from "react";
import { CheckCircle2, ScanLine, TriangleAlert } from "lucide-react";
import { Sheet, SheetContent, SheetDescription, SheetTitle } from "@/components/ui/sheet";
import { Badge, DefinitionList } from "@/components/ui/primitives";
import { VigenciaBadge } from "./status";
import { rowCheckProblems, splitList, type DocumentRecord, type IndexRow } from "@/lib/extraction-schema";
import { formatDate, formatSeconds } from "@/lib/utils";

export { VigenciaBadge };

/** extraction/models.py · DocumentRecord.rango_jerarquia (= jerarquía normativa de la guía del reto). */
export const RANGO_LABEL: Record<number, string> = {
  1: "1 · Part-IS",
  2: "2 · Estándar (STD)",
  3: "3 · LISTA-DOC",
  4: "4 · Políticas / SRS / procedimientos",
  5: "5 · Registros / informes",
};

function Block({ title, children }: { title: string; children: ReactNode }) {
  return (
    <section className="border-t border-border px-5 py-4">
      <h3 className="mb-2.5 text-[13.5px] font-semibold text-primary">{title}</h3>
      {children}
    </section>
  );
}

function RowCheck({ value }: { value: string | null | undefined }) {
  if (!value) return <span className="text-subtle">—</span>;
  const ok = /^ok/i.test(value);
  return (
    <span className={`inline-flex items-center gap-1 ${ok ? "text-ok" : "text-bad"}`}>
      {ok ? <CheckCircle2 className="size-3.5" aria-hidden /> : <TriangleAlert className="size-3.5" aria-hidden />} {value}
    </span>
  );
}

function RecordBody({ rec }: { rec: DocumentRecord }) {
  const content = rec.tables.filter((t) => t.kind === "contenido");
  const other = rec.tables.length - content.length;
  const vagos = rec.requirements.filter((r) => r.lenguaje_vago.length).length;
  const numeric = rec.requirements.filter((r) => r.valores_numericos.length).length;
  const dups = rec.requirements.filter((r) => r.duplicado).length;
  return (
    <>
      <Block title="Metadatos">
        <DefinitionList
          items={[
            ["Título", [rec.title, rec.subtitle].filter(Boolean).join(" — ")],
            ["Tipo", rec.tipo_documento],
            ["Versión", rec.version ?? ""],
            [
              "Vigencia (LISTA-DOC)",
              <span key="v" className="flex flex-wrap items-center gap-2">
                <VigenciaBadge vigente={rec.vigencia.vigente} estado={rec.vigencia.estado} />
                {!rec.vigencia.en_lista && <span className="text-xs text-muted-foreground">no figura en LISTA-DOC</span>}
                {rec.vigencia.version_vigente && rec.vigencia.version_vigente !== rec.version && (
                  <span className="text-xs text-muted-foreground">versión vigente: {rec.vigencia.version_vigente}</span>
                )}
              </span>,
            ],
            ["Jerarquía normativa", RANGO_LABEL[rec.rango_jerarquia] ?? String(rec.rango_jerarquia)],
            ["Papel", rec.es_referencia ? "Referencia (fuente normativa)" : "Documento auditado"],
            ["Subsistema", rec.subsistema ?? ""],
            ["Marco normativo", rec.marco_normativo],
            ["Cláusulas declaradas", rec.clausulas_declaradas.join(" · ")],
            ["Fecha del documento", rec.doc_date ?? ""],
            ["Fecha de corte", rec.cutoff_date ?? ""],
            ["Clasificación", rec.clasificacion],
            ["Origen del código", rec.doc_code_source],
            ["Fichero", rec.file_name],
            ["SHA-256", rec.sha256 ? <span key="s" className="font-mono text-xs">{rec.sha256.slice(0, 16)}…</span> : ""],
          ]}
        />
      </Block>

      <Block title="Extracción">
        <DefinitionList
          items={[
            ["Motor", rec.extraction?.engine ?? "—"],
            ["Versión del extractor", rec.extraction?.extraction_version ?? ""],
            ["Fecha", rec.extraction?.extracted_at ? formatDate(rec.extraction.extracted_at) : ""],
            ["Duración", rec.extraction ? formatSeconds(rec.extraction.seconds) : ""],
            ["Páginas", `${rec.n_pages}${rec.scanned_pages.length ? ` · escaneadas: ${rec.scanned_pages.join(", ")}` : ""}`],
            ["Confianza OCR", rec.extraction?.ocr_confidence != null ? `${Math.round(rec.extraction.ocr_confidence * 100)} %` : ""],
            ["Modelo de visión", rec.extraction?.vision_model ?? ""],
          ]}
        />
        {rec.extraction?.engine?.includes("pymupdf") && (
          <p className="mt-2 flex items-start gap-1.5 text-[13px] text-warn">
            <TriangleAlert className="mt-0.5 size-3.5 shrink-0" aria-hidden /> Extraído con el fallback PyMuPDF: sin tablas ni OCR de Document Intelligence.
          </p>
        )}
      </Block>

      {rec.warnings.length > 0 && (
        <Block title={`Avisos del extractor (${rec.warnings.length})`}>
          <ul className="list-disc space-y-1 pl-4 text-[13px]">
            {rec.warnings.map((w, i) => (
              <li key={i}>{w}</li>
            ))}
          </ul>
        </Block>
      )}

      <Block title={`Tablas de contenido (${content.length})${other ? ` · ${other} de portada / historial / aprobaciones` : ""}`}>
        {content.length ? (
          <div className="overflow-x-auto rounded-[4px] border border-border">
            <table className="data-table">
              <thead>
                <tr>
                  <th scope="col">Tabla</th>
                  <th scope="col">§</th>
                  <th scope="col">Págs.</th>
                  <th scope="col" className="num">Filas</th>
                  <th scope="col">Columna ID</th>
                  <th scope="col">Control de filas</th>
                </tr>
              </thead>
              <tbody>
                {content.map((t) => (
                  <tr key={t.table_ref}>
                    <td className="whitespace-nowrap font-medium">
                      {t.table_ref}
                      {t.merged_from > 1 && <span className="ml-1 text-xs font-normal text-muted-foreground">(unida de {t.merged_from})</span>}
                    </td>
                    <td>{t.section_ref ?? "—"}</td>
                    <td className="tabular">{t.pages.join(", ") || "—"}</td>
                    <td className="num">{t.rows.length}</td>
                    <td className="text-xs">{t.id_column ?? "—"}</td>
                    <td className="text-xs">
                      <RowCheck value={t.row_check} />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p className="text-[13px] text-subtle">Sin tablas de contenido.</p>
        )}
      </Block>

      <Block title={`Requisitos (${rec.requirements.length})`}>
        {rec.requirements.length ? (
          <>
            <p className="mb-2 text-xs text-muted-foreground">
              {numeric} con valores numéricos · {vagos} con lenguaje vago marcado · {dups} IDs duplicados
            </p>
            <ul className="max-h-80 divide-y divide-border overflow-y-auto rounded-[4px] border border-border">
              {rec.requirements.map((r, i) => (
                <li key={`${r.req_id}-${i}`} className="px-3 py-2 text-[13px]">
                  <div className="flex flex-wrap items-center gap-1">
                    <span className="mr-1 font-mono text-xs font-medium">{r.ubicacion || r.req_id}</span>
                    {r.clausula_declarada && (
                      <Badge variant="outline" className="font-mono">
                        {r.clausula_declarada}
                      </Badge>
                    )}
                    {r.duplicado && <Badge variant="warn">Duplicado</Badge>}
                    {r.lenguaje_vago.length > 0 && <Badge variant="warn">Vago: {r.lenguaje_vago.join(", ")}</Badge>}
                    {r.valores_numericos.map((v, j) => (
                      <Badge key={j} variant="muted">
                        {v.raw}
                      </Badge>
                    ))}
                  </div>
                  <p className="mt-0.5 line-clamp-2 text-muted-foreground">{r.enunciado || r.text}</p>
                </li>
              ))}
            </ul>
          </>
        ) : (
          <p className="text-[13px] text-subtle">Sin requisitos detectados.</p>
        )}
      </Block>

      <Block title={`Figuras (${rec.figures.length})`}>
        {rec.figures.length ? (
          <ul className="divide-y divide-border rounded-[4px] border border-border">
            {rec.figures.map((f) => (
              <li key={f.figure_ref} className="px-3 py-2 text-[13px]">
                <p className="font-medium">
                  {f.ubicacion || f.figure_ref} <span className="font-normal text-muted-foreground">· pág. {f.page}</span>
                </p>
                {f.caption && <p className="text-muted-foreground">{f.caption}</p>}
                {f.graph ? (
                  <div className="mt-1.5">
                    <p className="text-xs">
                      <Badge variant="navy">Grafo (visión)</Badge> {f.graph.tipo_diagrama && `${f.graph.tipo_diagrama} · `}
                      {f.graph.nodos.length} nodos · {f.graph.aristas.length} conexiones
                    </p>
                    {f.graph.descripcion && <p className="mt-1">{f.graph.descripcion}</p>}
                    {f.graph.aristas.length > 0 && (
                      <ul className="mt-1 space-y-0.5 font-mono text-[12.5px] text-muted-foreground">
                        {f.graph.aristas.slice(0, 12).map((a, i) => (
                          <li key={i}>
                            {a.origen} → {a.destino}
                            {a.protocolo && ` · ${a.protocolo}`}
                            {a.cifrado ? ` · cifrado: ${a.cifrado}` : " · cifrado no indicado"}
                          </li>
                        ))}
                      </ul>
                    )}
                  </div>
                ) : (
                  <p className="mt-0.5 text-xs text-subtle">
                    Sin grafo (solo con <code className="font-mono">--vision</code>).
                    {f.ocr_labels.length > 0 && ` Etiquetas OCR: ${f.ocr_labels.slice(0, 12).join(" · ")}`}
                  </p>
                )}
              </li>
            ))}
          </ul>
        ) : (
          <p className="text-[13px] text-subtle">Sin figuras.</p>
        )}
      </Block>

      {rec.docs_referenciados.length > 0 && (
        <Block title="Documentos referenciados">
          <div className="flex flex-wrap gap-1">
            {rec.docs_referenciados.map((d) => (
              <Badge key={d} variant="outline" className="font-mono font-normal">
                {d}
              </Badge>
            ))}
          </div>
        </Block>
      )}
    </>
  );
}

function IndexBody({ row }: { row: IndexRow }) {
  const warnings = splitList(row.warnings, "|");
  const problems = rowCheckProblems(row);
  return (
    <>
      <p className="mx-5 mb-4 rounded-[4px] border border-border bg-muted/60 px-3 py-2 text-[13px] text-muted-foreground">
        Solo hay datos de <code className="font-mono">index.json</code>. Carga también <code className="font-mono">docs/{row.doc_code}.json</code> para ver tablas,
        requisitos y figuras.
      </p>
      <Block title="Resumen">
        <DefinitionList
          items={[
            ["Tipo", row.tipo_documento],
            ["Versión", row.version ?? ""],
            ["Vigencia (LISTA-DOC)", <VigenciaBadge key="v" vigente={row.vigente} estado={row.estado_lista_doc} />],
            ["Jerarquía normativa", row.rango_jerarquia != null ? RANGO_LABEL[row.rango_jerarquia] ?? String(row.rango_jerarquia) : ""],
            ["Papel", row.es_referencia ? "Referencia (fuente normativa)" : "Documento auditado"],
            ["Subsistema", row.subsistema ?? ""],
            ["Cláusulas declaradas", row.clausulas_declaradas],
            ["Fecha del documento", row.doc_date],
            ["Fecha de corte", row.cutoff_date],
            ["Contenido", `${row.n_pages} págs. · ${row.n_secciones} § · ${row.n_requisitos} requisitos · ${row.n_tablas} tablas (${row.n_filas} filas) · ${row.n_figuras} figuras`],
            ["Control de filas", row.row_checks],
            ["Fichero", row.file_name],
          ]}
        />
      </Block>
      {(warnings.length > 0 || problems.length > 0) && (
        <Block title="Avisos">
          <ul className="list-disc space-y-1 pl-4 text-[13px]">
            {warnings.map((w, i) => (
              <li key={i}>{w}</li>
            ))}
          </ul>
        </Block>
      )}
    </>
  );
}

export function ExtractionDetail({ row, record, onClose }: { row: IndexRow | null; record: DocumentRecord | undefined; onClose: () => void }) {
  return (
    <Sheet open={!!row} onOpenChange={(o) => !o && onClose()}>
      <SheetContent aria-describedby="ext-desc" className="sm:max-w-2xl">
        {row && (
          <>
            <div className="px-5 pb-4 pt-5 pr-12">
              <div className="mb-2 flex flex-wrap items-center gap-1.5">
                <VigenciaBadge vigente={row.vigente} estado={row.estado_lista_doc} />
                {row.is_scanned && (
                  <Badge variant="outline">
                    <ScanLine aria-hidden /> Escaneado
                  </Badge>
                )}
                {row.es_referencia && <Badge variant="navy">Referencia</Badge>}
                <Badge variant="muted">Fuente: extracción cargada localmente</Badge>
              </div>
              <SheetTitle className="text-[16px] font-semibold">
                {row.doc_code}
                {row.version && <span className="font-normal text-muted-foreground"> v{row.version}</span>}
              </SheetTitle>
              <SheetDescription id="ext-desc" className="font-mono text-xs text-muted-foreground">
                {row.family}
              </SheetDescription>
            </div>
            <div className="flex-1 overflow-y-auto pb-8">{record ? <RecordBody rec={record} /> : <IndexBody row={row} />}</div>
          </>
        )}
      </SheetContent>
    </Sheet>
  );
}
