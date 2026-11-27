"use client";

import { useCallback, useEffect, useState } from "react";
import { Download, RefreshCw, TriangleAlert } from "lucide-react";
import { Button, Panel, PanelHeader } from "@/components/ui/primitives";
import { fetchCsv, withSrc } from "@/lib/api";
import { readResponses, type CsvParse } from "@/lib/csv";
import { useData } from "@/lib/data-context";

/** respuestas.csv tal cual lo sirve GET /api/csv (salida oficial, sin transformar). */
export function CsvViewer() {
  const { status, source } = useData();
  const [csv, setCsv] = useState<CsvParse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const load = useCallback(async () => {
    setLoading(true);
    const r = await fetchCsv(source);
    setLoading(false);
    if (r.ok) {
      setCsv(readResponses(r.text));
      setError(null);
    } else {
      setCsv(null);
      setError(r.error);
    }
  }, [source]);

  // Al cargar y cada vez que termina una ejecución (cambia rc / started).
  useEffect(() => {
    if (!status?.running) void load();
  }, [load, status?.running, status?.rc, status?.started]);

  return (
    <Panel>
      <PanelHeader
        title="respuestas.csv"
        description={`Salida oficial tal cual la escribe verify/writers.py (${source === "prueba" ? "out/oculto/respuestas.csv, corpus oculto" : "out/respuestas.csv"}). Solo contiene defectos.`}
        actions={
          <>
            <Button variant="ghost" size="sm" onClick={() => void load()} disabled={loading}>
              <RefreshCw aria-hidden className={loading ? "animate-spin" : ""} /> Recargar
            </Button>
            <Button asChild variant="outline" size="sm">
              <a href={withSrc("/api/csv", source)} download="respuestas.csv">
                <Download aria-hidden /> Descargar
              </a>
            </Button>
          </>
        }
      />
      {error ? (
        <p className="px-4 py-4 text-[13px] text-muted-foreground">{error}</p>
      ) : !csv ? (
        <p className="px-4 py-4 text-[13px] text-muted-foreground">Cargando…</p>
      ) : !csv.ok ? (
        <p className="px-4 py-4 text-[13px] text-muted-foreground">{csv.error}</p>
      ) : (
        <>
          {!csv.headerOk && (
            <p className="flex items-center gap-1.5 border-b border-border px-4 py-2 text-xs text-warn">
              <TriangleAlert className="size-3.5" aria-hidden /> Cabecera distinta de la oficial: <span className="font-mono">{csv.header.join(",")}</span>
            </p>
          )}
          {csv.rows.length ? (
            <div className="max-h-[420px] overflow-auto">
              <table className="data-table">
                <thead>
                  <tr>
                    <th scope="col" className="num">#</th>
                    <th scope="col">documento</th>
                    <th scope="col">ubicacion</th>
                    <th scope="col">tipo</th>
                    <th scope="col">clausula</th>
                    <th scope="col">justificacion</th>
                  </tr>
                </thead>
                <tbody>
                  {csv.rows.map((r, i) => (
                    <tr key={i}>
                      <td className="num text-subtle">{i + 1}</td>
                      <td className="whitespace-nowrap font-medium">{r.documento}</td>
                      <td className="font-mono text-[12px]">{r.ubicacion}</td>
                      <td className="whitespace-nowrap">{r.tipo}</td>
                      <td className="whitespace-nowrap font-mono text-[12px]">{r.clausula}</td>
                      <td className="min-w-[280px]">{r.justificacion}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : (
            <p className="px-4 py-4 text-[13px] text-muted-foreground">El CSV solo tiene cabecera: la ejecución no produjo defectos.</p>
          )}
          <p className="border-t border-border px-4 py-2 text-[12.5px] text-subtle">{csv.rows.length} filas.</p>
        </>
      )}
    </Panel>
  );
}
