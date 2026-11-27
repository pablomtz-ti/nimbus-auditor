/** GET /auth/me → usuario de la sesión (activo en la BBDD, rol actual) y sus permisos; 401 si no hay sesión válida. */
import { PERMISSIONS } from "@/lib/auth";
import { currentUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function GET() {
  const u = await currentUser();
  if (!u) return Response.json({ error: "Sin sesión" }, { status: 401 });
  return Response.json({ user: { user: u.user, name: u.name, role: u.role }, can: PERMISSIONS[u.role] }, { headers: { "Cache-Control": "no-store" } });
}
