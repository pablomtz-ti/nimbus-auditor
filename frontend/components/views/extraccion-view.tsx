"use client";

import { useMemo, useRef, useState } from "react";
import { FileJson, FolderOpen, ScanLine, Search, Trash2, TriangleAlert } from "lucide-react";
import {EmptyState} from "@/components/data-gate";
import { Badge, Button, Checkbox, Input, Panel, PanelHeader } from "@/components/ui/primitives";
import { ExtractionDetail } from "@/components/extraction-detail";
import { VigenciaBadge } from "@/components/status";
import { Metric, MetricStrip } from "@/components/metric";
import { CorpusInventory } from "@/components/corpus-inventory";
import { useExtraction } from "@/lib/extraction-context";
import { rowCheckProblems, splitList, type IndexRow } from "@/lib/extraction-schema";
import { cn } from "@/lib/utils";

const issuesOf = (r: IndexRow) => splitList(r.warnings, "|").length + rowCheckProblems(r).length;

function Loader() {
  const { loadFiles, report, clear, rows } = useExtraction();
  const dirRef = useRef<HTMLInputElement>(null);
  const fileRef = useRef<HTMLInputElement>(null);
  const [drag, setDrag] = useState(false);
  const onFiles = (fl: FileList | null) => fl && void loadFiles(Array.from(fl));

  return (
    <Panel>
      <PanelHeader
        title="Origen de los datos de extracción"
        description={
          <>
            Carpeta de <code className="font-mono">python -m extraction --out out/extraction</code>. Se lee en este navegador; no se envía a ningún servidor
            (el backend no expone esa carpeta).
          </>
        }
        actions={
          <>
            <Button variant="outline" size="sm" onClick={() => dirRef.current?.click()}>
              <FolderOpen aria-hidden /> Seleccionar carpeta
            </Button>
            <Button variant="outline" size="sm" onClick={() => fileRef.current?.click()}>
              <FileJson aria-hidden /> Ficheros JSON
            </Button>
            {rows.length > 0 && (
              <Button variant="ghost" size="sm" onClick={clear}>
                <Trash2 aria-hidden /> Vaciar
              </Button>
            )}
          </>
        }
      />
      <div
        onDragOver={(e) => {
          e.preventDefault();
          setDrag(true);
        }}
        onDragLeave={() => setDrag(false)}
        onDrop={(e) => {
          e.preventDefault();
          setDrag(false);
          onFiles(e.dataTransfer.files);
        }}
        className={cn("mx-4 my-3 rounded-[4px] border border-dashed px-4 py-3 text-center text-xs text-muted-foreground", drag ? "border-accent bg-[#f5f8fc]" : "border-border-strong")}
      >
        También puedes arrastrar aquí <code className="font-mono">index.json</code> y ficheros <code className="font-mono">docs/*.json</code>.
        <input ref={dirRef} type="file" hidden multiple {...{ webkitdirectory: "" }} onChange={(e) => onFiles(e.target.files)} />
        <input ref={fileRef} type="file" hidden multiple accept=".json,application/json" onChange={(e) => onFiles(e.target.files)} />
      </div>
      {report && (
        <div className="border-t border-border px-4 py-2 text-xs">
          <p>
            {report.loaded.length} ficheros cargados{report.skipped.length > 0 && `, ${report.skipped.length} ignorados`}.
          </p>
          {report.skipped.length > 0 && (
            <ul className="mt-1 max-h-24 overflow-y-auto text-muted-foreground">
              {report.skipped.map((s) => (
                <li key={s.name}>
                  <span className="font-mono">{s.name}</span>: {s.reason}
                </li>
              ))}
            </ul>
          )}
        </div>
      )}
    </Panel>
  );
}

function Results() {
  const { rows, records, hasIndex } = useExtraction();
  const [q, setQ] = useState("");
  const [onlyIssues, setOnlyIssues] = useState(false);
  const [sel, setSel] = useState<IndexRow | null>(null);

  const list = rows
    .filter((r) => !q || `${r.doc_code} ${r.family} ${r.tipo_documento} ${r.file_name}`.toLowerCase().includes(q.toLowerCase()))
    .filter((r) => !onlyIssues || issuesOf(r) > 0)
    .sort((a, b) => a.family.localeCompare(b.family) || a.doc_code.localeCompare(b.doc_code));

  const sum = (k: keyof IndexRow) => rows.reduce((s, r) => s + (Number(r[k]) || 0), 0);
  const scanned = rows.filter((r) => r.is_scanned).length;
  const withIssues = rows.filter((r) => issuesOf(r) > 0).length;
  const rowProblems = rows.reduce((s, r) => s + rowCheckProblems(r).length, 0);
  const notInForce = rows.filter((r) => r.vigente === false).length;
  const detailCount = Object.keys(records).length;

  const engines = useMemo(() => {
    const m = new Map<string, number>();
    for (const r of Object.values(records)) {
      const e = r.extraction?.engine ?? "sin dato";
      m.set(e, (m.get(e) ?? 0) + 1);
    }
    return [...m.entries()].sort((a, b) => b[1] - a[1]);
  }, [records]);
  const ocr = Object.values(records)
    .map((r) => r.extraction?.ocr_confidence)
    .filter((x): x is number => typeof x === "number");

  const families = useMemo(() => {
    const m = new Map<string, { family: string; docs: number; scanned: number; pages: number; reqs: number; rows: number; figs: number }>();
    for (const r of rows) {
      const e = m.get(r.family) ?? { family: r.family, docs: 0, scanned: 0, pages: 0, reqs: 0, rows: 0, figs: 0 };
      e.docs++;
      if (r.is_scanned) e.scanned++;
      e.pages += r.n_pages;
      e.reqs += r.n_requisitos;
      e.rows += r.n_filas;
      e.figs += r.n_figuras;
      m.set(r.family, e);
    }
    return [...m.values()].sort((a, b) => a.family.localeCompare(b.family));
  }, [rows]);

  return (
    <>
      <MetricStrip label="Métricas de extracción" cols={8}>
        <Metric label="Documentos" value={rows.length} hint={hasIndex ? "según index.json" : "desde docs/*.json"} />
        <Metric label="Páginas" value={sum("n_pages")} />
        <Metric label="Escaneados" value={scanned} hint="leídos por OCR" />
        <Metric label="Requisitos" value={sum("n_requisitos")} />
        <Metric label="Tablas" value={sum("n_tablas")} hint={`${sum("n_filas").toLocaleString("es-ES")} filas`} />
        <Metric label="Figuras" value={sum("n_figuras")} />
        <Metric label="No vigentes" value={notInForce} hint="según LISTA-DOC" tone="warn" />
        <Metric label="Con avisos" value={withIssues} hint={`${rowProblems} controles de filas fallidos`} tone="warn" />
      </MetricStrip>

      <div className="grid gap-4 xl:grid-cols-[minmax(0,3fr)_minmax(0,2fr)]">
        <Panel>
          <PanelHeader title="Por familia documental" />
          <div className="overflow-x-auto">
            <table className="data-table">
              <thead>
                <tr>
                  <th scope="col">Familia</th>
                  <th scope="col" className="num">Docs.</th>
                  <th scope="col" className="num">Escaneados</th>
                  <th scope="col" className="num">Págs.</th>
                  <th scope="col" className="num">Req.</th>
                  <th scope="col" className="num">Filas</th>
                  <th scope="col" className="num">Fig.</th>
                </tr>
              </thead>
              <tbody>
                {families.map((f) => (
                  <tr key={f.family}>
                    <td className="font-mono text-[12px]">{f.family}</td>
                    <td className="num">{f.docs}</td>
                    <td className="num">{f.scanned || <span className="text-subtle">0</span>}</td>
                    <td className="num">{f.pages}</td>
                    <td className="num">{f.reqs}</td>
                    <td className="num">{f.rows}</td>
                    <td className="num">{f.figs}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </Panel>
        <Panel>
          <PanelHeader title="Motor y calidad de lectura" description={detailCount ? `Sobre ${detailCount} DocumentRecord cargados.` : "Requiere cargar docs/*.json."} />
          <div className="px-4 py-3 text-[13px]">
            {detailCount ? (
              <>
                <ul className="divide-y divide-border">
                  {engines.map(([e, n]) => (
                    <li key={e} className="flex items-baseline justify-between gap-3 py-1.5">
                      <span className="min-w-0 break-words font-mono text-[12px]">{e}</span>
                      <span className="shrink-0 tabular">{n}</span>
                    </li>
                  ))}
                </ul>
                <p className="mt-2 text-muted-foreground">
                  Confianza OCR media:{" "}
                  {ocr.length ? `${Math.round((ocr.reduce((a, b) => a + b, 0) / ocr.length) * 100)} % (${ocr.length} escaneados)` : "sin documentos escaneados con dato"}
                </p>
                {engines.some(([e]) => e.includes("pymupdf")) && (
                  <p className="mt-2 flex items-start gap-1.5 text-warn">
                    <TriangleAlert className="mt-0.5 size-3.5 shrink-0" aria-hidden /> Hay documentos extraídos con el fallback PyMuPDF (sin tablas ni OCR).
                  </p>
                )}
              </>
            ) : (
              <p className="text-muted-foreground">index.json no incluye el motor ni la confianza OCR.</p>
            )}
          </div>
        </Panel>
      </div>

      <Panel>
        <PanelHeader
          title="Inventario extraído"
          description={`${list.length} de ${rows.length} documentos`}
          actions={
            <>
              <Checkbox label="Solo con avisos" checked={onlyIssues} onChange={(e) => setOnlyIssues(e.target.checked)} />
              <div className="relative w-48">
                <Search className="pointer-events-none absolute left-2 top-1/2 size-3.5 -translate-y-1/2 text-subtle" aria-hidden />
                <Input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Buscar documento…" className="pl-7" aria-label="Buscar documento" />
              </div>
            </>
          }
        />
        <div className="max-h-[560px] overflow-auto">
          <table className="data-table">
            <thead>
              <tr>
                <th scope="col">Documento</th>
                <th scope="col">Versión</th>
                <th scope="col">Vigencia</th>
                <th scope="col">Lectura</th>
                <th scope="col" className="num">Págs.</th>
                <th scope="col" className="num">§</th>
                <th scope="col" className="num">Req.</th>
                <th scope="col" className="num">Tablas (filas)</th>
                <th scope="col" className="num">Fig.</th>
                <th scope="col" className="num">Avisos</th>
              </tr>
            </thead>
            <tbody>
              {list.map((r) => {
                const n = issuesOf(r);
                const rec = records[r.doc_code];
                return (
                  <tr key={r.doc_code} data-interactive onClick={() => setSel(r)}>
                    <td>
                      <button className="cursor-pointer text-left font-medium text-accent hover:underline" onClick={() => setSel(r)}>
                        {r.doc_code}
                      </button>
                      <div className="font-mono text-[12px] text-subtle">
                        {r.family}
                        {rec && <span className="font-sans"> · detalle completo</span>}
                      </div>
                    </td>
                    <td>{r.version ?? "—"}</td>
                    <td>
                      <VigenciaBadge vigente={r.vigente} estado={r.estado_lista_doc} />
                    </td>
                    <td className="whitespace-nowrap">
                      {r.is_scanned ? (
                        <span className="inline-flex items-center gap-1">
                          <ScanLine className="size-3.5" aria-hidden /> OCR
                          {rec?.extraction?.ocr_confidence != null && <span className="text-muted-foreground"> {Math.round(rec.extraction.ocr_confidence * 100)} %</span>}
                        </span>
                      ) : (
                        <span className="text-muted-foreground">Digital</span>
                      )}
                      {rec?.extraction?.engine?.includes("pymupdf") && (
                        <Badge variant="warn" className="ml-1">
                          fallback
                        </Badge>
                      )}
                    </td>
                    <td className="num">{r.n_pages}</td>
                    <td className="num">{r.n_secciones}</td>
                    <td className="num">{r.n_requisitos}</td>
                    <td className="num">
                      {r.n_tablas} ({r.n_filas})
                    </td>
                    <td className="num">{r.n_figuras}</td>
                    <td className="num">
                      {n ? (
                        <span className="inline-flex items-center gap-1 text-warn">
                          <TriangleAlert className="size-3.5" aria-hidden /> {n}
                        </span>
                      ) : (
                        <span className="text-subtle">—</span>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
          {!list.length && <p className="px-4 py-8 text-center text-[13px] text-muted-foreground">Ningún documento coincide.</p>}
        </div>
      </Panel>
      <ExtractionDetail row={sel} record={sel ? records[sel.doc_code] : undefined} onClose={() => setSel(null)} />
    </>
  );
}

export function ExtraccionView() {
  const { rows } = useExtraction();
  return (
    <>
      
      <div className="flex flex-col gap-4">
        <Loader />
        {rows.length ? (
          <Results />
        ) : (
          <EmptyState title="No se ha cargado ninguna extracción">
            <p>
              El extractor escribe en disco solo cuando se ejecuta su CLI (o <code>run_audit.py</code> con <code>EXTRACTION_OUT_DIR</code>). Usa Azure Document
              Intelligence configurado en el backend; sin él recurre a PyMuPDF. Este frontend no lo lanza.
            </p>
            <pre className="overflow-x-auto rounded bg-muted px-3 py-2 text-left text-xs">
              python -m extraction --input data/corpus --out out/extraction{"\n"}python -m extraction --input data/corpus --out out/extraction --vision
            </pre>
          </EmptyState>
        )}
        <CorpusInventory />
      </div>
    </>
  );
}
