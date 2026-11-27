"use client";

/**
 * Sesión en el navegador: quién ha entrado y qué permite su rol (GET /auth/me). La cookie es httpOnly, así que el
 * navegador no la lee: solo pregunta al servidor. Las restricciones reales las aplica proxy.ts; aquí solo se adapta
 * la interfaz (ocultar lo que el rol no puede hacer).
 */
import { createContext, useCallback, useContext, useEffect, useState, type ReactNode } from "react";

export type Role = "calidad" | "tecnico" | "admin";
/** review: dictaminar · technical: análisis técnico · launch: subir documentación (se procesa automáticamente) · manage: área de administración. */
export type Permissions = { review: boolean; technical: boolean; launch: boolean; manage: boolean };
export type SessionUser = { user: string; name: string; role: Role };

export const ROLE_LABEL: Record<Role, string> = {
  calidad: "Auditor de calidad",
  tecnico: "Auditor de análisis técnico",
  admin: "Administrador general",
};

const NONE: Permissions = { review: false, technical: false, launch: false, manage: false };
type State = { user: SessionUser | null; can: Permissions; loading: boolean; logout: () => Promise<void> };
const Ctx = createContext<State>({ user: null, can: NONE, loading: true, logout: async () => undefined });

export function SessionProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<SessionUser | null>(null);
  const [can, setCan] = useState<Permissions>(NONE);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let alive = true;
    fetch("/auth/me", { cache: "no-store" })
      .then(async (r) => (r.ok ? ((await r.json()) as { user: SessionUser; can: Permissions }) : null))
      .catch(() => null)
      .then((s) => {
        if (!alive) return;
        setUser(s?.user ?? null);
        setCan(s?.can ?? NONE);
        setLoading(false);
      });
    return () => {
      alive = false;
    };
  }, []);

  const logout = useCallback(async () => {
    await fetch("/auth/logout", { method: "POST" }).catch(() => undefined);
    window.location.assign("/login");
  }, []);

  return <Ctx.Provider value={{ user, can, loading, logout }}>{children}</Ctx.Provider>;
}

export const useSession = () => useContext(Ctx);
