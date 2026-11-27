"use client";

import { useRef, useState } from "react";
import { EyeOff, FileUp, FileText, Trash2 } from "lucide-react";
import { Badge, Button, Panel, PanelHeader } from "@/components/ui/primitives";
import { cn } from "@/lib/utils";
import { usePdfs } from "@/lib/pdf-store";

/**
 * PDF LOCALES: se quedan en el navegador (object URL, lib/pdf-store). No existe endpoint de subida
 * en el backend; nada se envía al servidor. Los mismos PDF sirven para abrir la página citada
 * desde el detalle de un hallazgo.
 */
export function PdfDropzone() {
  const { pdfs: items, add: addPdfs, remove } = usePdfs();
  const [active, setActive] = useState<string | null>(null);
  const [drag, setDrag] = useState(false);
  const [rejected, setRejected] = useState<string[]>([]);
  const inputRef = useRef<HTMLInputElement>(null);

  const add = (files: FileList | null) => {
    if (!files) return;
    const { rejected: bad } = addPdfs(Array.from(files));
    setRejected(bad);
  };

  const current = items.find((i) => i.id === active) ?? items[0];

  return (
    <Panel id="pdf" className="scroll-mt-32">
      <PanelHeader
        title={
          <span className="flex flex-wrap items-center gap-2">
            Vista previa de PDF
            <Badge variant="warn">
              <EyeOff aria-hidden /> Vista previa local / no enviada al backend
            </Badge>
          </span>
        }
        description="Para consultar los PDF durante la revisión; desde el detalle de un punto se abre la página citada. No se suben ni se auditan: el backend no tiene endpoint de subida."
        actions={
          <Button variant="outline" size="sm" onClick={() => inputRef.current?.click()}>
            <FileUp aria-hidden /> Seleccionar PDF
          </Button>
        }
      />
      <div className="space-y-3 p-4">
        <div
          role="button"
          tabIndex={0}
          aria-label="Seleccionar o arrastrar PDF para vista previa local"
          onClick={() => inputRef.current?.click()}
          onKeyDown={(e) => (e.key === "Enter" || e.key === " ") && inputRef.current?.click()}
          onDragOver={(e) => {
            e.preventDefault();
            setDrag(true);
          }}
          onDragLeave={() => setDrag(false)}
          onDrop={(e) => {
            e.preventDefault();
            setDrag(false);
            add(e.dataTransfer.files);
          }}
          className={cn(
            "cursor-pointer rounded-[4px] border border-dashed px-4 py-3 text-center text-xs text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring",
            drag ? "border-accent bg-[#f5f8fc]" : "border-border-strong hover:bg-muted/50",
          )}
        >
          Arrastra PDF aquí. Se muestran solo en este navegador.
          <input ref={inputRef} type="file" accept="application/pdf,.pdf" multiple hidden onChange={(e) => add(e.target.files)} />
        </div>
        {rejected.length > 0 && <p className="text-xs text-bad">Ignorados (no son PDF): {rejected.join(", ")}</p>}
        {items.length > 0 && (
          <div className="grid gap-3 lg:grid-cols-[220px_minmax(0,1fr)]">
            <ul className="flex flex-col gap-0.5">
              {items.map((i) => (
                <li key={i.id} className="flex items-center gap-1">
                  <button
                    onClick={() => setActive(i.id)}
                    aria-current={current?.id === i.id}
                    className={cn(
                      "flex min-w-0 flex-1 cursor-pointer items-center gap-2 rounded-[4px] px-2 py-1.5 text-left text-[13px]",
                      current?.id === i.id ? "bg-muted font-medium" : "hover:bg-muted/60",
                    )}
                  >
                    <FileText className="size-3.5 shrink-0 text-muted-foreground" aria-hidden />
                    <span className="min-w-0 flex-1 truncate">{i.file.name}</span>
                    <span className="shrink-0 text-[12px] text-subtle tabular">{(i.file.size / 1024).toFixed(0)} KB</span>
                  </button>
                  <Button variant="ghost" size="icon" onClick={() => remove(i.id)} aria-label={`Quitar ${i.file.name}`}>
                    <Trash2 aria-hidden />
                  </Button>
                </li>
              ))}
            </ul>
            {current && (
              <iframe src={current.url} title={`Vista previa local de ${current.file.name}`} className="h-[520px] w-full rounded-[4px] border border-border bg-muted" />
            )}
          </div>
        )}
      </div>
    </Panel>
  );
}
