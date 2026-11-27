/**
 * Sesión y permisos por rol (servidor de Next). Sin base de datos: proxy.ts lo importa y debe ser ligero.
 *  - Sesión: cookie httpOnly «nimbus_session» = carga en base64url + firma HMAC-SHA256, con caducidad.
 *  - Secreto: NIMBUS_AUTH_SECRET o, si no existe, uno aleatorio guardado en frontend/.auth-secret (ignorado en git).
 * Las cuentas (alta, contraseñas con scrypt, desactivación) viven en la BBDD: lib/server/users.ts. Las rutas de datos
 * vuelven a comprobar en la BBDD que el usuario sigue activo y cuál es su rol actual (currentUser()).
 * En producción: Microsoft Entra ID (OIDC) y grupos del directorio como roles.
 */
import { createHmac, randomBytes, timingSafeEqual } from "node:crypto";
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";

export type Role = "calidad" | "tecnico" | "admin";
export const ROLES: Role[] = ["calidad", "tecnico", "admin"];
export type SessionUser = { id: number; user: string; name: string; role: Role };

export const ROLE_LABEL: Record<Role, string> = {
  calidad: "Auditor de calidad",
  tecnico: "Auditor de análisis técnico",
  admin: "Administrador general",
};

/** Qué permite cada rol. La interfaz lo usa para mostrar u ocultar; el servidor lo aplica (proxy.ts y lib/server/*). */
/** review: dictaminar · technical: análisis técnico · launch: subir documentación (se procesa automáticamente) · manage: área de administración. */
export type Permissions = { review: boolean; technical: boolean; launch: boolean; manage: boolean };
export const PERMISSIONS: Record<Role, Permissions> = {
  calidad: { review: true, technical: false, launch: false, manage: false },
  tecnico: { review: false, technical: true, launch: false, manage: false },
  // El administrador general no dictamina: sube documentación (que se procesa sola), gestiona usuarios y supervisa.
  admin: { review: false, technical: true, launch: true, manage: true },
};

export const SESSION_COOKIE = "nimbus_session";
export const SESSION_HOURS = 8;

let cachedSecret: Buffer | null = null;
function secret(): Buffer {
  if (cachedSecret) return cachedSecret;
  if (process.env.NIMBUS_AUTH_SECRET) {
    // Un secreto corto permite forjar cookies por fuerza bruta offline (HMAC conocido + carga conocida).
    if (process.env.NIMBUS_AUTH_SECRET.length < 32) throw new Error("NIMBUS_AUTH_SECRET debe tener al menos 32 caracteres");
    return (cachedSecret = Buffer.from(process.env.NIMBUS_AUTH_SECRET));
  }
  // Mismo secreto para proxy.ts y las rutas (se compilan por separado): se guarda en un fichero local.
  const file = path.join(process.cwd(), ".auth-secret");
  if (!existsSync(file)) writeFileSync(file, randomBytes(32).toString("hex"), { mode: 0o600 });
  return (cachedSecret = Buffer.from(readFileSync(file, "utf-8").trim()));
}

const b64 = (s: string) => Buffer.from(s).toString("base64url");
const sign = (data: string) => createHmac("sha256", secret()).update(data).digest("base64url");

/** Clave derivada del secreto de sesión para otro uso (p. ej. cifrar los secretos TOTP en la BBDD). */
export function deriveKey(label: string): Buffer {
  return createHmac("sha256", secret()).update(`nimbus:${label}`).digest();
}

/** Roles que deben entrar con segundo factor (Google Authenticator u otra app TOTP). */
export const MFA_ROLES: Role[] = ["admin"];
export const needsMfa = (role: Role) => MFA_ROLES.includes(role);

/** mfa: la sesión se abrió con contraseña + código TOTP. Sin ella, una sesión de un rol de MFA_ROLES no vale. */
export function createSession(u: SessionUser, opts: { mfa?: boolean } = {}): string {
  const now = Date.now();
  const payload = b64(JSON.stringify({ id: u.id, user: u.user, name: u.name, role: u.role, mfa: !!opts.mfa, iat: now, exp: now + SESSION_HOURS * 3600_000 }));
  return `${payload}.${sign(payload)}`;
}

/**
 * Valida firma y caducidad. No consulta la BBDD (para eso, currentUser() en lib/server/users.ts, que además invalida
 * las sesiones emitidas antes del último cambio de contraseña con «iat»).
 */
export function readSession(token: string | undefined | null): (SessionUser & { iat: number; mfa: boolean }) | null {
  if (!token) return null;
  const parts = token.split(".");
  if (parts.length !== 2) return null;
  const [payload, mac] = parts;
  if (!payload || !mac) return null;
  const a = Buffer.from(mac);
  const b = Buffer.from(sign(payload));
  if (a.length !== b.length || !timingSafeEqual(a, b)) return null;
  try {
    const s = JSON.parse(Buffer.from(payload, "base64url").toString()) as SessionUser & { exp: number; iat?: number; mfa?: boolean };
    if (!s.exp || s.exp < Date.now() || !Object.hasOwn(PERMISSIONS, s.role) || typeof s.id !== "number") return null;
    // Sesión de administrador sin segundo factor (anterior a la 2FA o forjada a medias): no vale.
    if (needsMfa(s.role) && s.mfa !== true) return null;
    return { id: s.id, user: s.user, name: s.name, role: s.role, iat: typeof s.iat === "number" ? s.iat : 0, mfa: s.mfa === true };
  } catch {
    return null;
  }
}

/** Cabecera Set-Cookie de la sesión (Secure si la petición llega por HTTPS, también tras un proxy). */
export function sessionCookie(token: string, req: Request): string {
  const secure = new URL(req.url).protocol === "https:" || req.headers.get("x-forwarded-proto") === "https" ? "; Secure" : "";
  return `${SESSION_COOKIE}=${token}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${SESSION_HOURS * 3600}${secure}`;
}
