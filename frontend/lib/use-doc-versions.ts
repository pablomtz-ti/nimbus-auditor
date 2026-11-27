"use client";

/** Versiones de los documentos (GET /local/versions), cargadas una vez por sesión y origen de datos. */
import { useEffect, useState } from "react";
import { withSrc } from "./api";
import { useData } from "./data-context";
import type { DocVersion } from "./doc-versions";

export type { DocVersion };
export type VersionState = "vigente" | "no_vigente" | "fuera" | "sin_dato";

type Versions = Map<string, DocVersion> | null;
const cache = new Map<string, Promise<Versions>>();
const resolved = new Map<string, Versions>(); // ya cargado: las páginas nuevas arrancan con el dato, sin parpadeo

/** Precarga (se llama al abrir la app) para que el dato esté listo antes de entrar en cada página. */
export function preloadDocVersions(source = "local") {
  const key = source === "prueba" ? "prueba" : "local";
  let p = cache.get(key);
  if (!p) {
    p = fetch(withSrc("/local/versions", key), { cache: "no-store" })
      .then(async (r) => (r.ok ? new Map((await r.json() as DocVersion[]).map((d) => [d.doc_code, d])) : null))
      .catch(() => null)
      .then((v) => (resolved.set(key, v), v));
    cache.set(key, p);
  }
  return p;
}

export function useDocVersions(): Map<string, DocVersion> | null | undefined {
  const { source } = useData();
  const key = source === "prueba" ? "prueba" : "local";
  const [m, setM] = useState<{ key: string; v: Versions | undefined }>({ key, v: resolved.get(key) });
  useEffect(() => {
    let alive = true;
    void preloadDocVersions(key).then((v) => alive && setM({ key, v }));
    return () => {
      alive = false;
    };
  }, [key]);
  return m.key === key ? m.v : resolved.get(key);
}

/** Estado de vigencia tal como lo dejó extraction/ (no se recalcula). */
export function versionState(d: DocVersion | undefined): VersionState {
  if (!d) return "sin_dato";
  if (d.vigencia.en_lista === false) return "fuera";
  if (d.vigencia.vigente === true) return "vigente";
  if (d.vigencia.vigente === false) return "no_vigente";
  return "sin_dato";
}

export const VERSION_LABEL: Record<VersionState, string> = {
  vigente: "Vigente",
  no_vigente: "No vigente",
  fuera: "Fuera de la lista maestra",
  sin_dato: "Sin dato de vigencia",
};
