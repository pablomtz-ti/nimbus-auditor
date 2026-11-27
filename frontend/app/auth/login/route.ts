/**
 * POST /auth/login {user, password, code?} → cookie de sesión firmada. Las cuentas están en la BBDD (lib/server/users.ts).
 * Administrador: además, código de Google Authenticator (TOTP). Con la contraseña correcta y sin código responde 401
 * {mfa: "required"} o, si aún no tiene el Authenticator dado de alta, {mfa: "setup", qr, secret, uri}; el cliente
 * vuelve a enviar usuario + contraseña + código.
 */
import { createSession, needsMfa, sessionCookie } from "@/lib/auth";
import { LOGIN_LIMITS, checkCredentials, loginBlocked, loginFailed, loginSucceeded, recordLogin, secondFactor } from "@/lib/server/users";

export const dynamic = "force-dynamic";

/** IP del cliente (primera de X-Forwarded-For si hay proxy delante; el límite por usuario no depende de ella). */
function clientIp(req: Request): string {
  return (req.headers.get("x-forwarded-for")?.split(",")[0] || req.headers.get("x-real-ip") || "local").trim().slice(0, 64);
}

export async function POST(req: Request) {
  let body: { user?: unknown; password?: unknown; code?: unknown };
  try {
    body = await req.json();
  } catch {
    return Response.json({ error: "Petición no válida" }, { status: 400 });
  }
  const user = typeof body.user === "string" ? body.user.slice(0, 64) : "";
  const password = typeof body.password === "string" ? body.password.slice(0, 200) : "";
  const code = typeof body.code === "string" && body.code.trim() ? body.code.trim().slice(0, 12) : undefined;
  const userKey = `u:${user.trim().toLowerCase()}`;
  const ipKey = `ip:${clientIp(req)}`;
  const wait = loginBlocked([
    { key: userKey, max: LOGIN_LIMITS.user },
    { key: ipKey, max: LOGIN_LIMITS.ip },
  ]);
  if (wait) {
    return Response.json({ error: `Demasiados intentos. Vuelve a probar en ${Math.ceil(wait / 60)} min.` }, { status: 429, headers: { "Retry-After": String(wait) } });
  }
  const u = user && password ? checkCredentials(user, password) : null;
  if (!u) {
    loginFailed([userKey, ipKey]);
    return Response.json({ error: "Usuario o contraseña incorrectos" }, { status: 401 });
  }
  const mfa = await secondFactor(u, code);
  if (!mfa.ok) {
    // Un código erróneo cuenta como intento fallido (límite por usuario): impide probar los 10⁶ códigos.
    if (code) loginFailed([userKey, ipKey]);
    const { ok: _ok, ...rest } = mfa;
    return Response.json({ error: mfa.error ?? (mfa.mfa === "setup" ? "Configura Google Authenticator para continuar" : "Introduce el código de Google Authenticator"), ...rest }, { status: 401, headers: { "Cache-Control": "no-store" } });
  }
  loginSucceeded(userKey);
  recordLogin(u.id);
  const res = Response.json({ user: { user: u.user, name: u.name, role: u.role } });
  res.headers.append("Set-Cookie", sessionCookie(createSession(u, { mfa: needsMfa(u.role) }), req));
  return res;
}
