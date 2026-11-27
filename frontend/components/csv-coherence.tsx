"use client";

import { CheckCircle2, MinusCircle, TriangleAlert } from "lucide-react";
import { checkCoherence } from "@/lib/csv";
import { useData } from "@/lib/data-context";
import type { AuditTrace } from "@/lib/schema";

/**
 * ¿Dice lo mismo respuestas.csv (salida oficial) que los defectos de audit_traces.json?
 * Ambos los escribe verify/writers.py a la vez; una discrepancia indica ficheros de ejecuciones distintas.
 */
export function CsvCoherence({ trace }: { trace: AuditTrace }) {
  const { source, csv, csvError } = useData();

  if (source === "demo") {
    return (
      <p className="flex items-start gap-2 text-[13px] text-muted-foreground">
        <MinusCircle className="mt-0.5 size-3.5 shrink-0" aria-hidden />
        No aplica en modo demostración: el mock no incluye respuestas.csv.
      </p>
    );
  }
  if (csvError || !csv) {
    return (
      <p className="flex items-start gap-2 text-[13px] text-muted-foreground">
        <MinusCircle className="mt-0.5 size-3.5 shrink-0" aria-hidden />
        No se pudo leer /api/csv{csvError ? `: ${csvError}` : "."}
      </p>
    );
  }
  if (!csv.ok) {
    return (
      <p className="flex items-start gap-2 text-[13px] text-warn">
        <TriangleAlert className="mt-0.5 size-3.5 shrink-0" aria-hidden /> {csv.error}
      </p>
    );
  }
  const c = checkCoherence(csv.rows, trace);
  const ok = csv.headerOk && !c.onlyInCsv.length && !c.onlyInTrace.length;
  return (
    <div className="text-[13px]">
      <p className={`flex items-start gap-2 ${ok ? "text-ok" : "text-warn"}`}>
        {ok ? <CheckCircle2 className="mt-0.5 size-3.5 shrink-0" aria-hidden /> : <TriangleAlert className="mt-0.5 size-3.5 shrink-0" aria-hidden />}
        <span>
          {ok
            ? `Coherente: las ${c.csvRows} filas de respuestas.csv coinciden con los ${c.traceDefects} defectos del trace.`
            : `Discrepancia: ${c.matched} filas coinciden; ${c.onlyInCsv.length} solo en el CSV y ${c.onlyInTrace.length} solo en el trace.`}
        </span>
      </p>
      {!csv.headerOk && (
        <p className="mt-1 text-xs text-warn">
          Cabecera inesperada: <span className="font-mono">{csv.header.join(",")}</span>
        </p>
      )}
      {!ok && <p className="mt-1 text-xs text-muted-foreground">Suele indicar que los ficheros proceden de ejecuciones distintas. Recarga o vuelve a ejecutar.</p>}
    </div>
  );
}
