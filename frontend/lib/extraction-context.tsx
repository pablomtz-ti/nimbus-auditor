"use client";

/**
 * Estado de la salida de extracción cargada por el usuario DESDE SU DISCO (File API del navegador).
 * No hay endpoint que sirva out/extraction/: nada se envía a ningún servidor.
 * Se mantiene en memoria mientras la pestaña esté abierta.
 */
import { createContext, useCallback, useContext, useState, type ReactNode } from "react";
import { DocumentRecordSchema, IndexSchema, recordToIndexRow, type DocumentRecord, type IndexRow } from "./extraction-schema";

type LoadReport = { loaded: string[]; skipped: { name: string; reason: string }[] };

type State = {
  rows: IndexRow[];
  records: Record<string, DocumentRecord>;
  hasIndex: boolean;
  report: LoadReport | null;
  loadFiles: (files: File[]) => Promise<void>;
  clear: () => void;
};

const Ctx = createContext<State | null>(null);
const RECORD_KEYS = ["doc_code_source", "rango_jerarquia", "extraction", "vigencia"];

export function ExtractionProvider({ children }: { children: ReactNode }) {
  const [indexRows, setIndexRows] = useState<IndexRow[] | null>(null);
  const [records, setRecords] = useState<Record<string, DocumentRecord>>({});
  const [report, setReport] = useState<LoadReport | null>(null);

  const loadFiles = useCallback(async (files: File[]) => {
    const rep: LoadReport = { loaded: [], skipped: [] };
    const newRecords: Record<string, DocumentRecord> = {};
    let newIndex: IndexRow[] | null = null;
    for (const f of files) {
      const path = (f as File & { webkitRelativePath?: string }).webkitRelativePath || f.name;
      if (!f.name.toLowerCase().endsWith(".json")) continue; // .md, .csv, .png: no se usan aquí
      let data: unknown;
      try {
        data = JSON.parse(await f.text());
      } catch {
        rep.skipped.push({ name: path, reason: "JSON no válido" });
        continue;
      }
      if (Array.isArray(data)) {
        const r = IndexSchema.safeParse(data);
        if (r.success) {
          newIndex = r.data;
          rep.loaded.push(path);
        } else rep.skipped.push({ name: path, reason: "no tiene la forma de index.json" });
        continue;
      }
      const r = DocumentRecordSchema.safeParse(data);
      // Mismo criterio que rag/chunker.py::is_document_record
      const isRecord = !!data && typeof data === "object" && RECORD_KEYS.some((k) => k in (data as object));
      if (r.success && isRecord) {
        newRecords[r.data.doc_code] = r.data;
        rep.loaded.push(path);
      } else {
        rep.skipped.push({
          name: path,
          reason: r.success ? "parece un ParsedDocument (sin metadatos del extractor)" : "no es un DocumentRecord",
        });
      }
    }
    if (newIndex) setIndexRows(newIndex);
    setRecords((prev) => ({ ...prev, ...newRecords }));
    setReport(rep);
  }, []);

  const clear = useCallback(() => {
    setIndexRows(null);
    setRecords({});
    setReport(null);
  }, []);

  // Sin index.json, el resumen se calcula desde los DocumentRecord cargados (mismo criterio que writer.py).
  const rows = indexRows ?? Object.values(records).map(recordToIndexRow);

  return (
    <Ctx.Provider value={{ rows, records, hasIndex: !!indexRows, report, loadFiles, clear }}>{children}</Ctx.Provider>
  );
}

export function useExtraction() {
  const v = useContext(Ctx);
  if (!v) throw new Error("useExtraction fuera de ExtractionProvider");
  return v;
}
