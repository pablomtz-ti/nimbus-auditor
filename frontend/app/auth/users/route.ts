/**
 * Usuarios (solo el administrador general; proxy.ts y aquí):
 *  GET  /auth/users                                   → lista sin credenciales
 *  POST /auth/users {user, name, role, password}      → alta (contraseña con scrypt + sal aleatoria)
 */
import { createUser, listUsers, requireUser, userErrorResponse } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function GET() {
  const auth = await requireUser("manage");
  if ("error" in auth) return auth.error;
  return Response.json({ users: listUsers(), source: "db" }, { headers: { "Cache-Control": "no-store" } });
}

export async function POST(req: Request) {
  const auth = await requireUser("manage");
  if ("error" in auth) return auth.error;
  let b: Record<string, unknown>;
  try {
    b = await req.json();
  } catch {
    return Response.json({ error: "Petición no válida" }, { status: 400 });
  }
  try {
    return Response.json({ user: createUser(auth.user, b) }, { status: 201 });
  } catch (e) {
    return userErrorResponse(e);
  }
}
