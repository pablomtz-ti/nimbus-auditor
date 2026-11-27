"use client";

/**
 * Revisión humana («human in the loop»): marcas del auditor sobre cada hallazgo.
 * Se guardan en la BBDD del servidor (/api/reviews), por ejecución (run_id), con quién y cuándo dictaminó.
 * Solo el rol con permiso «review» puede escribir; el servidor lo comprueba. No modifican respuestas.csv: se exportan
 * en un CSV aparte.
 */
import { createContext, useCallback, useContext, useEffect, useRef, useState, type ReactNode } from "react";
import type { Finding } from "./schema";
import { MODO_LABEL, fetchPropuestas } from "./propuesta";

export type Mark = "acuerdo" | "desacuerdo" | "duda";
export type Review = { mark: Mark; note: string; at: string; user?: string | null };

/** Dictamen del auditor sobre un hallazgo. Las claves internas se conservan para no perder revisiones ya guardadas. */
export const MARK_LABEL: Record<Mark, string> = { acuerdo: "Confirmado", desacuerdo: "Falso positivo", duda: "Requiere aclaración" };
export const MARK_SHORT: Record<Mark, string> = { acuerdo: "Aceptar", desacuerdo: "Rechazar", duda: "Aclarar" };
export const MARK_HINT: Record<Mark, string> = {
  acuerdo: "El defecto es correcto y debe figurar en respuestas.csv.",
  desacuerdo: "El punto no es un defecto real. Indica el motivo.",
  duda: "No se puede decidir con la información disponible. Indica qué falta.",
};

/** Clave estable de un hallazgo: finding_id del validador; si falta, las columnas del CSV. */
export function reviewKey(f: Finding): string {
  return f.finding_id || [f.documento, f.ubicacion, f.tipo, f.clausula].join("|");
}

type State = {
  runId: string | null;
  reviews: Record<string, Review>;
  setRun: (runId: string | null) => void;
  setMark: (f: Finding, mark: Mark | null) => void;
  setNote: (f: Finding, note: string) => void;
  setReview: (f: Finding, mark: Mark, note: string) => void;
  clearAll: () => void;
};

const Ctx = createContext<State | null>(null);

export function ReviewProvider({ children }: { children: ReactNode }) {
  const [runId, setRunId] = useState<string | null>(null);
  const [reviews, setReviews] = useState<Record<string, Review>>({});

  useEffect(() => {
    if (!runId) return setReviews({});
    let alive = true;
    fetch(`/api/reviews?run=${encodeURIComponent(runId)}`, { cache: "no-store" })
      .then(async (r) => (r.ok ? ((await r.json()) as { reviews: Record<string, Review> }).reviews : {}))
      .catch(() => ({}))
      .then((v) => alive && setReviews(v));
    return () => {
      alive = false;
    };
  }, [runId]);

  /** Escribe en el servidor; la interfaz se actualiza al momento y se revierte si el servidor lo rechaza. */
  const save = useCallback(
    (key: string, review: Review | null) => {
      if (!runId) return;
      const prev = reviews;
      const next = { ...reviews };
      if (review) next[key] = review;
      else delete next[key];
      setReviews(next);
      const req = review
        ? fetch("/api/reviews", { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ run: runId, key, mark: review.mark, note: review.note }) })
        : fetch("/api/reviews", { method: "DELETE", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ run: runId, key }) });
      req
        .then(async (r) => {
          if (!r.ok) throw new Error();
          const j = (await r.json()) as { review?: Review };
          if (j.review) setReviews((cur) => ({ ...cur, [key]: j.review! }));
        })
        .catch(() => setReviews(prev));
    },
    [runId, reviews],
  );

  const setMark = useCallback(
    (f: Finding, mark: Mark | null) => {
      const k = reviewKey(f);
      save(k, mark ? { mark, note: reviews[k]?.note ?? "", at: new Date().toISOString() } : null);
    },
    [reviews, save],
  );

  // La nota se escribe tecla a tecla: se actualiza al momento en pantalla y se guarda 600 ms después de la última.
  const noteTimers = useRef<Record<string, ReturnType<typeof setTimeout>>>({});
  const setNote = useCallback(
    (f: Finding, note: string) => {
      const k = reviewKey(f);
      const cur = reviews[k];
      if (!cur || !runId) return;
      setReviews((r) => ({ ...r, [k]: { ...cur, note } }));
      clearTimeout(noteTimers.current[k]);
      const run = runId;
      noteTimers.current[k] = setTimeout(() => {
        void fetch("/api/reviews", { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ run, key: k, mark: cur.mark, note }) });
      }, 600);
    },
    [reviews, runId],
  );

  const setReview = useCallback((f: Finding, mark: Mark, note: string) => save(reviewKey(f), { mark, note, at: new Date().toISOString() }), [save]);

  const clearAll = useCallback(() => {
    if (!runId) return;
    const prev = reviews;
    setReviews({});
    fetch("/api/reviews", { method: "DELETE", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ run: runId }) })
      .then(async (r) => {
        if (!r.ok) throw new Error();
        // El servidor solo borra los dictámenes propios: se recargan los de otros auditores.
        const g = await fetch(`/api/reviews?run=${encodeURIComponent(runId)}`, { cache: "no-store" });
        if (g.ok) setReviews(((await g.json()) as { reviews: Record<string, Review> }).reviews);
      })
      .catch(() => setReviews(prev));
  }, [runId, reviews]);

  return <Ctx.Provider value={{ runId, reviews, setRun: setRunId, setMark, setNote, setReview, clearAll }}>{children}</Ctx.Provider>;
}

export function useReviews() {
  const v = useContext(Ctx);
  if (!v) throw new Error("useReviews fuera de ReviewProvider");
  return v;
}

/** CSV aparte con la revisión humana (no sustituye ni modifica respuestas.csv). Incluye la propuesta de corrección
 *  de cada hallazgo revisado, si se pidió (lib/propuesta.ts); si el servidor no responde, sale sin ella. */
export async function exportReviews(findings: Finding[], reviews: Record<string, Review>, runId: string) {
  const props = await fetchPropuestas();
  const cols = ["documento", "ubicacion", "tipo", "clausula", "status", "revision", "nota", "fecha_revision", "finding_id", "propuesta_tipo", "propuesta_estado", "propuesta"];
  const esc = (v: unknown) => `"${String(v ?? "").replace(/"/g, '""')}"`;
  const rows = findings
    .filter((f) => reviews[reviewKey(f)])
    .map((f) => {
      const r = reviews[reviewKey(f)];
      const pr = f.finding_id ? props[f.finding_id] : undefined;
      const prText = pr && pr.estado !== "descartada" ? (pr.donde ? `${pr.propuesta} (${pr.donde})` : pr.propuesta) : "";
      const prEstado = pr ? { aceptada: "Aceptada", descartada: "Descartada", pendiente: "Sin validar" }[pr.estado] : "";
      return [f.documento, f.ubicacion, f.tipo, f.clausula, f.status, MARK_LABEL[r.mark], r.note, r.at, f.finding_id, pr ? MODO_LABEL[pr.modo] : "", prEstado, prText].map(esc).join(",");
    });
  const text = String.fromCharCode(0xfeff) + [cols.join(","), ...rows].join("\n");
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([text], { type: "text/csv;charset=utf-8" }));
  a.download = `revision_humana_${runId}.csv`;
  a.click();
  URL.revokeObjectURL(a.href);
}
