/**
 * Cuentas de usuario en la BBDD (lib/server/db.ts).
 * Contraseñas: scrypt (N=16384, r=8, p=1, 32 bytes) con sal aleatoria de 16 bytes por usuario. Nunca se guardan ni se
 * devuelven en claro; la comparación es en tiempo constante.
 */
import { randomBytes, scryptSync, timingSafeEqual } from "node:crypto";
import { cookies } from "next/headers";
import { PERMISSIONS, ROLES, SESSION_COOKIE, needsMfa, readSession, type Permissions, type Role, type SessionUser } from "@/lib/auth";
import { SEED_USERS, db, logAction } from "./db";
import { newSecret, openSecret, otpauthUri, qrDataUrl, sealSecret, verifyTotp } from "./totp";

type Row = { id: number; username: string; name: string; role: Role; salt: string; hash: string; active: number; created_at: string; updated_at: string; last_login_at: string | null; pwd_changed_at: string | null; totp_secret: string | null; totp_pending: string | null; totp_last_step: number | null };
export type PublicUser = { id: number; user: string; name: string; role: Role; active: boolean; created_at: string; last_login_at: string | null; can: Permissions; totp: boolean };

const USERNAME = /^[a-z0-9][a-z0-9._-]{2,31}$/;
export const MIN_PASSWORD = 8;

const toSession = (r: Row): SessionUser => ({ id: r.id, user: r.username, name: r.name, role: r.role });
const toPublic = (r: Row): PublicUser => ({
  id: r.id,
  user: r.username,
  name: r.name,
  role: r.role,
  active: !!r.active,
  created_at: r.created_at,
  last_login_at: r.last_login_at,
  can: PERMISSIONS[r.role],
  totp: !!r.totp_secret,
});

function hashPassword(password: string, salt = randomBytes(16).toString("hex")) {
  return { salt, hash: scryptSync(password, salt, 32).toString("hex") };
}

export class UserError extends Error {
  constructor(
    message: string,
    public status = 400,
  ) {
    super(message);
  }
}

// ── Límite de intentos de inicio de sesión (en memoria del proceso) ────────────────────────────────────────────────
// Sin límite, una contraseña de 8 caracteres se puede adivinar por fuerza bruta online. Por clave (usuario o IP):
// LOGIN_MAX fallos en LOGIN_WINDOW_MS bloquean esa clave hasta que la ventana caduca.
const LOGIN_MAX_USER = 5;
const LOGIN_MAX_IP = 30;
const LOGIN_WINDOW_MS = 15 * 60_000;
const gl = globalThis as unknown as { __nimbusLoginFails?: Map<string, { n: number; until: number }> };
const fails = () => (gl.__nimbusLoginFails ??= new Map());

/** Segundos que faltan para poder reintentar, o 0 si la clave no está bloqueada. */
export function loginBlocked(keys: { key: string; max: number }[]): number {
  const now = Date.now();
  let wait = 0;
  for (const { key, max } of keys) {
    const f = fails().get(key);
    if (!f) continue;
    if (f.until <= now) fails().delete(key);
    else if (f.n >= max) wait = Math.max(wait, Math.ceil((f.until - now) / 1000));
  }
  return wait;
}
export function loginFailed(keys: string[]) {
  const now = Date.now();
  for (const key of keys) {
    const f = fails().get(key);
    if (!f || f.until <= now) fails().set(key, { n: 1, until: now + LOGIN_WINDOW_MS });
    else f.n += 1;
  }
  if (fails().size > 10_000) for (const [k, f] of fails()) if (f.until <= now) fails().delete(k);
}
export function loginSucceeded(key: string) {
  fails().delete(key);
}
export const LOGIN_LIMITS = { user: LOGIN_MAX_USER, ip: LOGIN_MAX_IP };

/** La contraseña de la cuenta sigue siendo la de demostración publicada en el README. */
function isSeedPassword(r: Row): boolean {
  return SEED_USERS.some((s) => s.username === r.username && s.hash === r.hash && s.salt === r.salt);
}

/** Comprueba usuario y contraseña (tiempo constante también si el usuario no existe). Registra el intento. */
export function checkCredentials(username: string, password: string): SessionUser | null {
  const name = username.trim().toLowerCase();
  const r = db().prepare("SELECT * FROM users WHERE username = ?").get(name) as Row | undefined;
  const salt = r?.salt ?? "0".repeat(32);
  const expected = Buffer.from(r?.hash ?? "0".repeat(64), "hex");
  const ok = timingSafeEqual(scryptSync(password, salt, 32), expected) && !!r && !!r.active;
  if (!ok || !r) {
    logAction(r?.id ?? null, "login_fallido", { user: name.slice(0, 64), motivo: r && !r.active ? "desactivado" : "credenciales" });
    return null;
  }
  // Las contraseñas de demostración son públicas (README): en producción no sirven salvo que se permita expresamente.
  if (process.env.NODE_ENV === "production" && process.env.NIMBUS_ALLOW_DEMO_PASSWORDS !== "1" && isSeedPassword(r)) {
    logAction(r.id, "login_fallido", { user: name.slice(0, 64), motivo: "contraseña_demo" });
    return null;
  }
  return toSession(r);
}

/** Inicio de sesión completado (contraseña y, si el rol lo exige, segundo factor). */
export function recordLogin(id: number) {
  db().prepare("UPDATE users SET last_login_at = ? WHERE id = ?").run(new Date().toISOString(), id);
  logAction(id, "login");
}

export type MfaResult =
  | { ok: true }
  | { ok: false; mfa: "required"; error?: string }
  | { ok: false; mfa: "setup"; error?: string; secret: string; uri: string; qr: string };

/**
 * Segundo factor tras una contraseña correcta. Roles sin MFA: ok directo.
 *  - Con Authenticator dado de alta: exige el código (6 dígitos) y no admite repetir uno ya usado.
 *  - Sin alta: crea (o reutiliza) un secreto PENDIENTE y devuelve su QR; el alta se confirma con el primer código válido.
 */
export async function secondFactor(u: SessionUser, code: string | undefined): Promise<MfaResult> {
  if (!needsMfa(u.role)) return { ok: true };
  const r = db().prepare("SELECT * FROM users WHERE id = ?").get(u.id) as Row;
  const enrolled = r.totp_secret ? openSecret(r.totp_secret) : null;
  if (enrolled) {
    if (!code) return { ok: false, mfa: "required" };
    const step = verifyTotp(enrolled, code, r.totp_last_step);
    if (step === null) {
      logAction(r.id, "login_fallido", { user: r.username, motivo: "2fa" });
      return { ok: false, mfa: "required", error: "Código de verificación incorrecto o ya usado" };
    }
    db().prepare("UPDATE users SET totp_last_step = ? WHERE id = ?").run(step, r.id);
    return { ok: true };
  }
  // Alta: el secreto pendiente se mantiene entre intentos (recargar la página no obliga a volver a escanear).
  let pending = r.totp_pending ? openSecret(r.totp_pending) : null;
  if (!pending) {
    pending = newSecret();
    db().prepare("UPDATE users SET totp_pending = ? WHERE id = ?").run(sealSecret(pending), r.id);
  }
  const uri = otpauthUri(r.username, pending);
  const setup = { ok: false as const, mfa: "setup" as const, secret: pending, uri, qr: await qrDataUrl(uri) };
  if (!code) return setup;
  const step = verifyTotp(pending, code, null);
  if (step === null) {
    logAction(r.id, "login_fallido", { user: r.username, motivo: "2fa_alta" });
    return { ...setup, error: "Código incorrecto: comprueba que la hora del móvil es automática" };
  }
  db()
    .prepare("UPDATE users SET totp_secret = ?, totp_pending = NULL, totp_last_step = ?, updated_at = ? WHERE id = ?")
    .run(sealSecret(pending), step, new Date().toISOString(), r.id);
  logAction(r.id, "2fa_activado");
  return { ok: true };
}

/**
 * Usuario de la petición: cookie válida Y cuenta activa en la BBDD, con su rol ACTUAL (un cambio de rol o una baja
 * se aplican en la siguiente petición, sin esperar a que caduque la sesión).
 */
export async function currentUser(): Promise<SessionUser | null> {
  const s = readSession((await cookies()).get(SESSION_COOKIE)?.value);
  if (!s) return null;
  const r = db().prepare("SELECT * FROM users WHERE id = ? AND active = 1").get(s.id) as Row | undefined;
  if (!r) return null;
  // Tras un cambio de contraseña, las sesiones emitidas antes (p. ej. la de quien la robó) dejan de valer.
  // (también tras restablecer su 2FA: pwd_changed_at marca «sesiones válidas desde»).
  if (r.pwd_changed_at && s.iat < Date.parse(r.pwd_changed_at)) return null;
  // Rol con segundo factor obligatorio (p. ej. ascendido a admin con la sesión abierta): sin MFA no hay sesión.
  if (needsMfa(r.role) && !s.mfa) return null;
  return toSession(r);
}

/** currentUser() + permiso exigido. Devuelve el usuario o la respuesta de error lista para devolver. */
export async function requireUser(perm?: keyof Permissions): Promise<{ user: SessionUser; can: Permissions } | { error: Response }> {
  const user = await currentUser();
  if (!user) return { error: Response.json({ error: "Inicia sesión para continuar" }, { status: 401 }) };
  const can = PERMISSIONS[user.role];
  if (perm && !can[perm]) return { error: Response.json({ error: "Tu rol no tiene acceso a esta información" }, { status: 403 }) };
  return { user, can };
}

export function listUsers(): PublicUser[] {
  return (db().prepare("SELECT * FROM users ORDER BY role, username").all() as Row[]).map(toPublic);
}

function activeAdmins(exceptId?: number): number {
  const { n } = db().prepare("SELECT COUNT(*) AS n FROM users WHERE role = 'admin' AND active = 1 AND id != ?").get(exceptId ?? -1) as { n: number };
  return n;
}

function validPassword(p: unknown, username?: string): string {
  if (typeof p !== "string" || p.length < MIN_PASSWORD) throw new UserError(`La contraseña debe tener al menos ${MIN_PASSWORD} caracteres`);
  if (p.length > 200) throw new UserError("Contraseña demasiado larga");
  if (username && p.toLowerCase().includes(username.toLowerCase())) throw new UserError("La contraseña no puede contener el nombre de usuario");
  if (new Set(p).size < 4) throw new UserError("La contraseña es demasiado simple");
  return p;
}
function validRole(r: unknown): Role {
  if (!ROLES.includes(r as Role)) throw new UserError("Rol no válido");
  return r as Role;
}
function validName(n: unknown): string {
  const s = typeof n === "string" ? n.trim() : "";
  if (!s || s.length > 80) throw new UserError("El nombre es obligatorio (máx. 80 caracteres)");
  return s;
}

export function createUser(by: SessionUser, input: { user?: unknown; name?: unknown; role?: unknown; password?: unknown }): PublicUser {
  const username = typeof input.user === "string" ? input.user.trim().toLowerCase() : "";
  if (!USERNAME.test(username)) throw new UserError("Usuario no válido: 3-32 caracteres, minúsculas, números, punto, guion o guion bajo");
  const name = validName(input.name);
  const role = validRole(input.role);
  const { salt, hash } = hashPassword(validPassword(input.password, username));
  if (db().prepare("SELECT 1 FROM users WHERE username = ?").get(username)) throw new UserError("Ya existe un usuario con ese nombre", 409);
  const { lastInsertRowid } = db().prepare("INSERT INTO users (username, name, role, salt, hash) VALUES (?, ?, ?, ?, ?)").run(username, name, role, salt, hash);
  logAction(by.id, "usuario_alta", { user: username, role });
  return toPublic(db().prepare("SELECT * FROM users WHERE id = ?").get(lastInsertRowid) as Row);
}

export function updateUser(by: SessionUser, username: string, input: { name?: unknown; role?: unknown; active?: unknown; password?: unknown; reset_totp?: unknown }): PublicUser {
  const r = db().prepare("SELECT * FROM users WHERE username = ?").get(username.toLowerCase()) as Row | undefined;
  if (!r) throw new UserError("Usuario no encontrado", 404);
  const sets: string[] = [];
  const vals: (string | number)[] = [];
  const changed: string[] = [];
  if (input.name !== undefined) {
    sets.push("name = ?");
    vals.push(validName(input.name));
    changed.push("nombre");
  }
  if (input.role !== undefined) {
    const role = validRole(input.role);
    if (r.role === "admin" && role !== "admin" && activeAdmins(r.id) === 0) throw new UserError("Debe quedar al menos un administrador activo");
    sets.push("role = ?");
    vals.push(role);
    changed.push(`rol→${role}`);
  }
  if (input.active !== undefined) {
    const active = input.active === true;
    if (!active && r.id === by.id) throw new UserError("No puedes desactivar tu propia cuenta");
    if (!active && r.role === "admin" && activeAdmins(r.id) === 0) throw new UserError("Debe quedar al menos un administrador activo");
    sets.push("active = ?");
    vals.push(active ? 1 : 0);
    changed.push(active ? "activado" : "desactivado");
  }
  if (input.password !== undefined) {
    const { salt, hash } = hashPassword(validPassword(input.password, r.username));
    sets.push("salt = ?", "hash = ?", "pwd_changed_at = ?");
    vals.push(salt, hash, new Date().toISOString());
    changed.push("contraseña");
  }
  if (input.reset_totp === true) {
    // Móvil perdido: el próximo inicio de sesión vuelve a pedir el alta del Authenticator. Uno mismo no puede (otro admin,
    // o scripts/reset-2fa.mjs en el servidor), y se cierran las sesiones abiertas de esa cuenta.
    if (r.id === by.id) throw new UserError("No puedes restablecer tu propia verificación en dos pasos; pídeselo a otro administrador");
    sets.push("totp_secret = NULL", "totp_pending = NULL", "totp_last_step = NULL");
    if (!sets.some((x) => x.startsWith("pwd_changed_at"))) {
      sets.push("pwd_changed_at = ?");
      vals.push(new Date().toISOString());
    }
    changed.push("2fa_restablecida");
  }
  if (!sets.length) throw new UserError("Nada que cambiar");
  sets.push("updated_at = ?");
  vals.push(new Date().toISOString());
  db().prepare(`UPDATE users SET ${sets.join(", ")} WHERE id = ?`).run(...vals, r.id);
  logAction(by.id, "usuario_cambio", { user: r.username, cambios: changed });
  return toPublic(db().prepare("SELECT * FROM users WHERE id = ?").get(r.id) as Row);
}

/** Respuesta uniforme para los errores de validación. */
export function userErrorResponse(e: unknown): Response {
  if (e instanceof UserError) return Response.json({ error: e.message }, { status: e.status });
  throw e;
}
