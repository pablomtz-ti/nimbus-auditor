"use client";

/**
 * PDF seleccionados por el usuario en ESTE navegador (object URL). No se suben a ningún sitio:
 * Este visor no los envía al servidor. Sirven para abrir la página citada en un hallazgo.
 */
import { createContext, useCallback, useContext, useEffect, useRef, useState, type ReactNode } from "react";
import { pdfMatchesDoc } from "./pdf-match";

export type LocalPdf = { id: string; file: File; url: string };

type State = {
  pdfs: LocalPdf[];
  add: (files: File[]) => { rejected: string[] };
  remove: (id: string) => void;
  /** PDF local de un documento: por nombre de fichero conocido o porque el nombre contiene el código. */
  findFor: (docCode: string, fileName?: string | null) => LocalPdf | null;
  /** Asociación manual documento → PDF (para nombres sin el código, p. ej. 00_nucleo). */
  assign: (docCode: string, pdfId: string | null) => void;
};

const Ctx = createContext<State | null>(null);
export { pdfMatchesDoc };

export function PdfProvider({ children }: { children: ReactNode }) {
  const [pdfs, setPdfs] = useState<LocalPdf[]>([]);
  const [assigned, setAssigned] = useState<Record<string, string>>({});
  const ref = useRef(pdfs);
  ref.current = pdfs;
  useEffect(() => () => ref.current.forEach((p) => URL.revokeObjectURL(p.url)), []);

  const add = useCallback((files: File[]) => {
    const rejected: string[] = [];
    const ok: LocalPdf[] = [];
    for (const f of files) {
      if (f.type === "application/pdf" || f.name.toLowerCase().endsWith(".pdf")) {
        ok.push({ id: `${f.name}-${f.size}-${f.lastModified}`, file: f, url: URL.createObjectURL(f) });
      } else rejected.push(f.name);
    }
    setPdfs((prev) => {
      const seen = new Set(prev.map((p) => p.id));
      return [...prev, ...ok.filter((o) => !seen.has(o.id))];
    });
    return { rejected };
  }, []);

  const remove = useCallback((id: string) => {
    setPdfs((prev) => {
      const it = prev.find((p) => p.id === id);
      if (it) URL.revokeObjectURL(it.url);
      return prev.filter((p) => p.id !== id);
    });
  }, []);

  const findFor = useCallback(
    (docCode: string, fileName?: string | null) => {
      const manual = assigned[docCode] && pdfs.find((p) => p.id === assigned[docCode]);
      if (manual) return manual;
      if (fileName) {
        const exact = pdfs.find((p) => p.file.name === fileName);
        if (exact) return exact;
      }
      return pdfs.find((p) => pdfMatchesDoc(p.file.name, docCode)) ?? null;
    },
    [pdfs, assigned],
  );

  const assign = useCallback((docCode: string, pdfId: string | null) => {
    setAssigned((a) => {
      const n = { ...a };
      if (pdfId) n[docCode] = pdfId;
      else delete n[docCode];
      return n;
    });
  }, []);

  return <Ctx.Provider value={{ pdfs, add, remove, findFor, assign }}>{children}</Ctx.Provider>;
}

export function usePdfs() {
  const v = useContext(Ctx);
  if (!v) throw new Error("usePdfs fuera de PdfProvider");
  return v;
}
