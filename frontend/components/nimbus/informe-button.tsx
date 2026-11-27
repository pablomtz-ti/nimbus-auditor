"use client";

/**
 * «Informe de correcciones»: descarga el PDF con las propuestas de corrección ACEPTADAS (agents/informe_correcciones.py)
 * de toda la auditoría o de un documento. Envía los dictámenes de este navegador para que figuren junto a cada una.
 * Antes de mostrarse comprueba si hay correcciones aceptadas: en un documento sin ninguna no aparece; en el informe
 * global se muestra desactivado con la explicación en el título (sin avisos sueltos).
 */
import { useEffect, useState } from "react";
import { FileText, Loader2 } from "lucide-react";
import { useData } from "@/lib/data-context";
import { downloadInforme, fetchPropuestas } from "@/lib/propuesta";
import { useReviews } from "@/lib/review-store";
import { cn } from "@/lib/utils";
import { fieldBtn, glassBtn, outlineBtn } from "./ui";

export function InformeButton({ doc, tone = "outline", label = "Informe de correcciones" }: { doc?: string; tone?: "glass" | "outline" | "field"; label?: string }) {
  const { trace } = useData();
  const { reviews } = useReviews();
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  // Correcciones aceptadas (de este documento o de toda la auditoría); null mientras se consulta.
  const [accepted, setAccepted] = useState<number | null>(null);

  useEffect(() => {
    let alive = true;
    void fetchPropuestas().then((ps) => {
      if (!alive) return;
      const ids = doc ? new Set((trace?.findings ?? []).filter((f) => f.documento === doc).map((f) => f.finding_id)) : null;
      setAccepted(Object.entries(ps).filter(([fid, p]) => p.estado === "aceptada" && (!ids || ids.has(fid))).length);
    });
    return () => {
      alive = false;
    };
  }, [doc, trace]);

  // En un documento, el botón solo existe si hay algo que incluir en el informe.
  if (doc && !accepted) return null;

  const none = accepted === 0;
  const run = async () => {
    setBusy(true);
    setErr(null);
    setErr(await downloadInforme(reviews, doc));
    setBusy(false);
  };
  return (
    <span className="inline-flex flex-col items-end gap-1">
      <button
        onClick={() => void run()}
        disabled={busy || none}
        title={
          none
            ? "Todavía no hay correcciones aceptadas"
            : doc
              ? `PDF con ${accepted === 1 ? "la corrección aceptada" : `las ${accepted} correcciones aceptadas`} de ${doc}`
              : "PDF con las correcciones aceptadas de toda la auditoría"
        }
        className={cn(tone === "glass" ? glassBtn : tone === "field" ? fieldBtn : outlineBtn, "disabled:cursor-not-allowed disabled:opacity-50")}
      >
        {busy ? <Loader2 className="animate-spin" aria-hidden /> : <FileText aria-hidden />} {label}
      </button>
      {err && (
        <span role="alert" className={cn("max-w-[320px] text-right text-[13px]", tone === "glass" ? "text-white/75" : "text-muted-foreground")}>
          {err}
        </span>
      )}
    </span>
  );
}
