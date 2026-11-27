"use client";

/**
 * Ficha de versiones de un documento: versión de la portada, vigente según la lista maestra, historial de
 * versiones, aprobaciones y documentos que referencia (con su propia vigencia). Solo muestra lo extraído.
 */
import Link from "next/link";
import * as Dialog from "@radix-ui/react-dialog";
import { ArrowRight, ExternalLink, X } from "lucide-react";
import { VERSION_LABEL, versionState, type DocVersion, type VersionState } from "@/lib/use-doc-versions";
import { withSrc } from "@/lib/api";
import { useData } from "@/lib/data-context";
import { cn } from "@/lib/utils";
import { familyName, ghostBtn, outlineBtn, primaryBtn } from "./ui";
import { InformeButton } from "./informe-button";

const STATE_CLS: Record<VersionState, string> = {
  vigente: "bg-ok-bg text-ok",
  no_vigente: "bg-warn-bg text-warn",
  fuera: "bg-[#eef2f5] text-[#4f5d6b]",
  sin_dato: "bg-[#eef2f5] text-[#4f5d6b]",
};

export function VersionPill({ d, className }: { d: DocVersion | undefined; className?: string }) {
  const st = versionState(d);
  const text = st === "no_vigente" && d?.vigencia.estado && d.vigencia.estado !== "Vigente" ? d.vigencia.estado : VERSION_LABEL[st];
  return <span className={cn("inline-flex items-center whitespace-nowrap rounded-full px-3 py-1 text-[13.5px] font-medium", STATE_CLS[st], className)}>{text}</span>;
}

export function DocVersionDialog({
  doc,
  versions,
  findings,
  onClose,
  onOpenDoc,
}: {
  doc: DocVersion | null;
  versions: Map<string, DocVersion>;
  findings: { defecto: number; revisar: number } | null;
  onClose: () => void;
  onOpenDoc: (code: string) => void;
}) {
  const d = doc;
  const { source } = useData();
  const vig = d?.vigencia.version_vigente ?? null;
  const hist = d ? [...d.historial].reverse() : [];
  const inHist = !!d?.version && d.historial.some((h) => h.version === d.version);

  return (
    <Dialog.Root open={!!d} onOpenChange={(o) => !o && onClose()}>
      <Dialog.Portal>
        <Dialog.Overlay className="fade-in fixed inset-0 z-50 bg-primary-deep/55 backdrop-blur-[6px]" />
        <Dialog.Content
          aria-describedby={undefined}
          className="workspace-in fixed left-1/2 top-1/2 z-50 flex max-h-[88dvh] w-[min(92vw,1040px)] -translate-x-1/2 -translate-y-1/2 flex-col overflow-hidden rounded-[24px] bg-white shadow-[0_40px_120px_-30px_rgba(0,0,0,0.6)] outline-none"
        >
          {d && (
            <>
              <div className="flex items-start gap-4 border-b border-border px-8 pb-6 pt-7">
                <div className="min-w-0 flex-1">
                  <p className="eyebrow text-accent">{familyName(d.family)}</p>
                  <Dialog.Title className="font-display mt-2 text-[28px] font-medium leading-tight tracking-[-0.015em] text-primary">{d.doc_code}</Dialog.Title>
                  <p className="mt-1 text-[15px] text-muted-foreground">{d.title}</p>
                  <div className="mt-4 flex flex-wrap items-center gap-2.5 text-[14px]">
                    <span className="rounded-full bg-primary px-3 py-1 font-semibold text-white">v{d.version ?? "—"}</span>
                    <VersionPill d={d} />
                    {vig && vig !== d.version && <span className="text-warn">La lista maestra tiene vigente la v{vig}</span>}
                    {d.doc_date && <span className="text-muted-foreground">· fecha {d.doc_date}</span>}
                    {d.cutoff_date && <span className="text-muted-foreground">· corte {d.cutoff_date}</span>}
                  </div>
                </div>
                <Dialog.Close className={cn(ghostBtn, "p-2")} aria-label="Cerrar">
                  <X className="size-5" />
                </Dialog.Close>
              </div>

              <div className="grid min-h-0 flex-1 grid-cols-[minmax(0,1.2fr)_minmax(0,1fr)] overflow-y-auto">
                {/* historial */}
                <section className="border-r border-border px-8 py-6" aria-label="Historial de versiones">
                  <h3 className="text-[16px] font-semibold text-primary">Historial de versiones</h3>
                  {!hist.length && <p className="mt-3 text-[15px] text-muted-foreground">El documento no incluye tabla de historial.</p>}
                  <ol className="mt-4">
                    {d.version && !inHist && hist.length > 0 && (
                      <li className="relative pb-5 pl-8">
                        <span className="absolute left-[7px] top-6 h-[calc(100%-12px)] w-0.5 bg-border" aria-hidden />
                        <span className="absolute left-0 top-1.5 size-4 rounded-full border-2 border-ind-warn bg-warn-bg" aria-hidden />
                        <p className="text-[15px] font-semibold text-warn">v{d.version} · versión de la portada</p>
                        <p className="text-[14px] text-warn">No figura en el historial del propio documento.</p>
                      </li>
                    )}
                    {hist.map((h, i) => {
                      const isDoc = h.version === d.version;
                      const isVig = h.version === vig;
                      return (
                        <li key={`${h.version}-${i}`} className="relative pb-5 pl-8 last:pb-0">
                          {i < hist.length - 1 && <span className="absolute left-[7px] top-6 h-[calc(100%-12px)] w-0.5 bg-border" aria-hidden />}
                          <span className={cn("absolute left-0 top-1.5 size-4 rounded-full border-2", isDoc ? "border-primary bg-primary" : "border-border-strong bg-white")} aria-hidden />
                          <p className="flex flex-wrap items-center gap-2 text-[15px]">
                            <span className="font-semibold text-primary">v{h.version}</span>
                            {h.fecha && <span className="text-muted-foreground">{h.fecha}</span>}
                            {isDoc && <span className="rounded-md bg-accent-soft px-2 py-0.5 text-[12.5px] font-medium text-primary">este documento</span>}
                            {isVig && <span className="rounded-md bg-ok-bg px-2 py-0.5 text-[12.5px] font-medium text-ok">vigente en la lista maestra</span>}
                          </p>
                          <p className="mt-0.5 text-[14.5px] text-foreground">{h.cambios ?? "—"}</p>
                          {h.autor && <p className="text-[13.5px] text-muted-foreground">{h.autor}</p>}
                        </li>
                      );
                    })}
                  </ol>
                </section>

                <div className="space-y-7 px-8 py-6">
                  <section aria-label="Aprobaciones">
                    <h3 className="text-[16px] font-semibold text-primary">Aprobaciones</h3>
                    {d.aprobaciones.length ? (
                      <dl className="mt-3 divide-y divide-border text-[14.5px]">
                        {d.aprobaciones.map((a, i) => (
                          <div key={i} className="grid grid-cols-[100px_minmax(0,1fr)_auto] gap-3 py-2.5">
                            <dt className="text-muted-foreground">{a.rol}</dt>
                            <dd className="truncate">{a.nombre ?? "—"}</dd>
                            <dd className="text-muted-foreground tabular">{a.fecha ?? "—"}</dd>
                          </div>
                        ))}
                      </dl>
                    ) : (
                      <p className="mt-3 text-[15px] text-muted-foreground">Sin tabla de aprobaciones.</p>
                    )}
                  </section>

                  <section aria-label="Documentos referenciados">
                    <h3 className="text-[16px] font-semibold text-primary">Documentos que referencia</h3>
                    {d.docs_referenciados.length ? (
                      <ul className="mt-3 divide-y divide-border">
                        {d.docs_referenciados.map((code) => {
                          const r = versions.get(code);
                          return (
                            <li key={code}>
                              {r ? (
                                <button onClick={() => onOpenDoc(code)} className="flex w-full cursor-pointer items-center justify-between gap-3 py-2.5 text-left hover:bg-surface/60">
                                  <span className="text-[14.5px] font-medium">
                                    {code} <span className="font-normal text-muted-foreground">v{r.version ?? "—"}</span>
                                  </span>
                                  <VersionPill d={r} className="text-[12.5px]" />
                                </button>
                              ) : (
                                <p className="flex items-center justify-between gap-3 py-2.5 text-[14.5px]">
                                  <span className="font-medium">{code}</span>
                                  <span className="text-[13px] text-warn">no está en la documentación</span>
                                </p>
                              )}
                            </li>
                          );
                        })}
                      </ul>
                    ) : (
                      <p className="mt-3 text-[15px] text-muted-foreground">No referencia otros documentos.</p>
                    )}
                  </section>
                </div>
              </div>

              <div className="flex items-center gap-3 border-t border-border px-8 py-4">
                {findings && (
                  <span className="text-[14.5px] text-muted-foreground">
                    {findings.defecto} defectos{findings.revisar ? ` · ${findings.revisar} a revisar` : ""}
                  </span>
                )}
                <span className="ml-auto flex items-start gap-2">
                  {findings && findings.defecto + findings.revisar > 0 && <InformeButton doc={d.doc_code} />}
                  <a href={withSrc(`/local/pdf/${encodeURIComponent(d.doc_code)}`, source)} target="_blank" rel="noreferrer" className={outlineBtn}>
                    <ExternalLink aria-hidden /> Abrir PDF
                  </a>
                  <Link href={`/hallazgos?documento=${encodeURIComponent(d.doc_code)}`} className={primaryBtn}>
                    Ver puntos <ArrowRight aria-hidden />
                  </Link>
                </span>
              </div>
            </>
          )}
        </Dialog.Content>
      </Dialog.Portal>
    </Dialog.Root>
  );
}
