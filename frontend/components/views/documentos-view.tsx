"use client";

import Link from "next/link";
import { useMemo, useState } from "react";
import { CheckCircle2, ScanLine, TriangleAlert } from "lucide-react";
import { DataGate } from "@/components/data-gate";
import { Button, Panel, PanelHeader } from "@/components/ui/primitives";
import { VigenciaBadge } from "@/components/status";
import { ExtractionDetail } from "@/components/extraction-detail";
import { useExtraction } from "@/lib/extraction-context";
import type { IndexRow } from "@/lib/extraction-schema";
import type { AuditTrace } from "@/lib/schema";
import { formatSeconds } from "@/lib/utils";

/** Cabecera de grupo: deja claro de qué fichero sale cada columna. */
function GroupTh({ span, children, last }: { span: number; children: string; last?: boolean }) {
  return (
    <th colSpan={span} scope="colgroup" className={`!border-b-0 !bg-card !pb-0 !text-[12.5px] !font-semibold !text-primary ${last ? "" : "border-r border-border"}`}>
      {children}
    </th>
  );
}

function Docs({ trace }: { trace: AuditTrace }) {
  const { rows: extRows, records } = useExtraction();
  const [sel, setSel] = useState<IndexRow | null>(null);
  const ext = useMemo(() => new Map(extRows.map((r) => [r.doc_code, r])), [extRows]);
  const hasExt = extRows.length > 0;
  const master = trace.corpus_rules.master_list;
  const descartados = useMemo(() => {
    const m = new Map<string, number>();
    for (const f of trace.findings) if (f.status === "descartado") m.set(f.documento, (m.get(f.documento) ?? 0) + 1);
    return m;
  }, [trace]);
  const docs = [...trace.docs].sort((a, b) => a.family.localeCompare(b.family) || a.doc_code.localeCompare(b.doc_code));
  const auditedCodes = new Set(docs.map((d) => d.doc_code));
  const extOnly = extRows.filter((r) => !auditedCodes.has(r.doc_code)).length;
  const total = docs.reduce((s, d) => s + d.seconds, 0);

  return (
    <>
      <Panel>
        <PanelHeader
          title="Inventario documental de la ejecución"
          description={`${docs.length} documentos auditados · ${formatSeconds(total)} de auditoría · ${docs.filter((d) => d.error).length} con error`}
          actions={
            !hasExt && (
              <Button asChild variant="outline" size="sm">
                <Link href="/documentacion?tab=extraccion">Añadir datos de extracción</Link>
              </Button>
            )
          }
        />
        {!docs.length ? (
          <p className="px-4 py-10 text-center text-[13px] text-muted-foreground">La ejecución no contiene documentos procesados.</p>
        ) : (
          <div className="overflow-x-auto">
            <table className="data-table">
              <thead>
                <tr>
                  <GroupTh span={7}>Auditoría · audit_traces.json</GroupTh>
                  <GroupTh span={2} last={!hasExt}>
                    Lista maestra · corpus_rules
                  </GroupTh>
                  {hasExt && (
                    <GroupTh span={5} last>
                      Extracción · cargada localmente
                    </GroupTh>
                  )}
                </tr>
                <tr>
                  <th scope="col">Código</th>
                  <th scope="col">Familia</th>
                  <th scope="col">Procesamiento</th>
                  <th scope="col" className="num">Duración</th>
                  <th scope="col" className="num">Defectos</th>
                  <th scope="col" className="num">Revisar</th>
                  <th scope="col" className="num border-r border-border">Descart.</th>
                  <th scope="col">Versión</th>
                  <th scope="col" className={hasExt ? "border-r border-border" : ""}>Vigencia</th>
                  {hasExt && (
                    <>
                      <th scope="col">Nombre</th>
                      <th scope="col" className="num">Págs.</th>
                      <th scope="col">OCR</th>
                      <th scope="col" className="num">Req. · Tablas (filas) · Fig.</th>
                      <th scope="col">
                        <span className="sr-only">Detalle</span>
                      </th>
                    </>
                  )}
                </tr>
              </thead>
              <tbody>
                {docs.map((d) => {
                  const m = master[d.doc_code];
                  const e = ext.get(d.doc_code);
                  const rec = records[d.doc_code];
                  return (
                    <tr key={d.doc_code}>
                      <td className="whitespace-nowrap font-medium">
                        <Link href={`/resultados?documento=${encodeURIComponent(d.doc_code)}`} className="text-accent hover:underline">
                          {d.doc_code}
                        </Link>
                      </td>
                      <td className="whitespace-nowrap font-mono text-[12.5px] text-muted-foreground">{d.family}</td>
                      <td className="min-w-[120px]">
                        {d.error ? (
                          <span className="inline-flex items-start gap-1 text-bad">
                            <TriangleAlert className="mt-0.5 size-3.5 shrink-0" aria-hidden />
                            <span className="break-all font-mono text-[12.5px]">{d.error}</span>
                          </span>
                        ) : (
                          <span className="inline-flex items-center gap-1 text-ok">
                            <CheckCircle2 className="size-3.5" aria-hidden /> Auditado
                          </span>
                        )}
                      </td>
                      <td className="num">{formatSeconds(d.seconds)}</td>
                      <td className="num font-medium">{d.n_defecto}</td>
                      <td className="num">{d.n_revisar}</td>
                      <td className="num border-r border-border text-muted-foreground">{descartados.get(d.doc_code) ?? 0}</td>
                      <td>{m?.version ?? <span className="text-subtle">—</span>}</td>
                      <td className={hasExt ? "border-r border-border" : ""}>
                        {m ? <VigenciaBadge vigente={m.in_force} estado={m.status} /> : <span className="text-xs text-subtle">No figura</span>}
                      </td>
                      {hasExt && (
                        <>
                          <td className="min-w-[180px] max-w-[260px] text-muted-foreground">{rec ? [rec.title, rec.subtitle].filter(Boolean).join(" — ") || "—" : e ? e.tipo_documento || "—" : "—"}</td>
                          <td className="num">{e ? e.n_pages : "—"}</td>
                          <td className="whitespace-nowrap">
                            {!e ? (
                              "—"
                            ) : e.is_scanned ? (
                              <span className="inline-flex items-center gap-1">
                                <ScanLine className="size-3.5" aria-hidden /> Escaneado
                                {rec?.extraction?.ocr_confidence != null && <span className="text-muted-foreground"> · {Math.round(rec.extraction.ocr_confidence * 100)} %</span>}
                              </span>
                            ) : (
                              <span className="text-muted-foreground">Digital</span>
                            )}
                          </td>
                          <td className="num">{e ? `${e.n_requisitos} · ${e.n_tablas} (${e.n_filas}) · ${e.n_figuras}` : "—"}</td>
                          <td>
                            {e && (
                              <Button variant="link" size="sm" onClick={() => setSel(e)}>
                                Extracción
                              </Button>
                            )}
                          </td>
                        </>
                      )}
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}
        <p className="border-t border-border px-4 py-2 text-[12.5px] text-subtle">
          Defectos y revisar proceden de DocRun; descartados se cuentan sobre los puntos del trace.
          {hasExt && ` Datos de extracción unidos por código de documento${extOnly ? `; ${extOnly} documentos extraídos no aparecen en esta ejecución` : ""}.`}
        </p>
      </Panel>

      <ExtractionDetail row={sel} record={sel ? records[sel.doc_code] : undefined} onClose={() => setSel(null)} />
    </>
  );
}

export function DocumentosView() {
  return <DataGate>{(t) => <Docs trace={t} />}</DataGate>;
}
