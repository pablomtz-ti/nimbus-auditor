"use client";

import { createContext, useCallback, useContext, useEffect, useRef, useState, type ReactNode } from "react";
import mockData from "@/mock_data.json";
import { fetchCsv, fetchStatus, fetchTraces } from "./api";
import { readResponses, type CsvParse } from "./csv";
import { parseTrace, type AuditTrace, type RunStatus } from "./schema";

/** local = out/ (última ejecución local) · prueba = out/oculto/ (corpus oculto, carpeta 04 de Databricks) · demo = mock_data.json */
export type DataSource = "demo" | "local" | "prueba";

type State = {
  source: DataSource;
  setSource: (s: DataSource) => void;
  trace: AuditTrace | null;
  warnings: string[];
  loading: boolean;
  error: string | null;
  notFound: boolean;
  status: RunStatus | null;
  statusError: string | null;
  /** respuestas.csv oficial (en modo local o prueba; null = no consultado). */
  csv: CsvParse | null;
  csvError: string | null;
  reload: () => Promise<void>;
  /** Fuerza el sondeo de /api/status (tras lanzar POST /api/run). */
  watchRun: () => void;
};

const Ctx = createContext<State | null>(null);
const STORAGE_KEY = "auditor.source";
const mockParsed = parseTrace(mockData);

export function DataProvider({ children }: { children: ReactNode }) {
  const [source, setSourceState] = useState<DataSource>("local");
  const [trace, setTrace] = useState<AuditTrace | null>(null);
  const [warnings, setWarnings] = useState<string[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [notFound, setNotFound] = useState(false);
  const [status, setStatus] = useState<RunStatus | null>(null);
  const [statusError, setStatusError] = useState<string | null>(null);
  const pollRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const wasRunning = useRef(false);
  const awaitingStart = useRef<number | null | undefined>(undefined);
  const graceRef = useRef(0);
  const sourceRef = useRef<DataSource>("local");
  const [csv, setCsv] = useState<CsvParse | null>(null);
  const [csvError, setCsvError] = useState<string | null>(null);

  useEffect(() => {
    const saved = typeof window !== "undefined" ? window.localStorage.getItem(STORAGE_KEY) : null;
    if (saved === "local" || saved === "demo" || saved === "prueba") {
      sourceRef.current = saved;
      setSourceState(saved);
    }
  }, []);

  const setSource = useCallback((s: DataSource) => {
    sourceRef.current = s;
    setSourceState(s);
    window.localStorage.setItem(STORAGE_KEY, s);
  }, []);

  const loadTraces = useCallback(async (src: DataSource) => {
    setLoading(true);
    setError(null);
    setNotFound(false);
    if (src === "demo") {
      setCsv(null);
      setCsvError(null);
      if (mockParsed.ok) {
        setTrace(mockParsed.trace);
        setWarnings(mockParsed.warnings);
      } else {
        setTrace(null);
        setError(mockParsed.error);
      }
      setLoading(false);
      return;
    }
    const [r, c] = await Promise.all([fetchTraces(src), fetchCsv(src)]);
    if (sourceRef.current !== src) return; // el usuario cambió de fuente mientras cargaba
    if (c.ok) {
      setCsv(readResponses(c.text));
      setCsvError(null);
    } else {
      setCsv(null);
      setCsvError(c.error);
    }
    if (r.ok) {
      setTrace(r.trace);
      setWarnings(r.warnings);
    } else {
      setTrace(null);
      setWarnings([]);
      setError(r.error);
      setNotFound(!!r.notFound);
    }
    setLoading(false);
  }, []);

  const pollStatus = useCallback(async () => {
    if (pollRef.current) clearTimeout(pollRef.current);
    const r = await fetchStatus();
    if (!r.ok) {
      setStatusError(r.error);
      if (wasRunning.current) pollRef.current = setTimeout(pollStatus, 2000);
      return;
    }
    setStatusError(null);
    setStatus(r.status);
    // Tras POST /api/run el hilo del servidor puede tardar en marcar running: esperar a ver un "started" nuevo.
    if (awaitingStart.current !== undefined && !r.status.running && r.status.started === awaitingStart.current && graceRef.current > 0) {
      graceRef.current -= 1;
      pollRef.current = setTimeout(pollStatus, 300);
      return;
    }
    awaitingStart.current = undefined;
    if (r.status.running) {
      wasRunning.current = true;
      pollRef.current = setTimeout(pollStatus, 800);
    } else if (wasRunning.current) {
      wasRunning.current = false;
      // Al terminar se recarga la fuente seleccionada; en modo demostración los datos mock no cambian.
      void loadTraces(sourceRef.current);
    }
  }, [loadTraces]);

  const reload = useCallback(async () => {
    await loadTraces(source);
    await pollStatus();
  }, [loadTraces, pollStatus, source]);

  const watchRun = useCallback(() => {
    wasRunning.current = true;
    awaitingStart.current = status?.started ?? null;
    graceRef.current = 10;
    void pollStatus();
  }, [pollStatus, status?.started]);

  useEffect(() => {
    void loadTraces(source);
  }, [source, loadTraces]);

  // El estado de ejecución siempre es del servidor local, sea cual sea la fuente de datos.
  useEffect(() => {
    void pollStatus();
    return () => {
      if (pollRef.current) clearTimeout(pollRef.current);
    };
  }, [pollStatus]);

  return (
    <Ctx.Provider
      value={{ source, setSource, trace, warnings, loading, error, notFound, status, statusError, csv, csvError, reload, watchRun }}
    >
      {children}
    </Ctx.Provider>
  );
}

export function useData() {
  const v = useContext(Ctx);
  if (!v) throw new Error("useData fuera de DataProvider");
  return v;
}
