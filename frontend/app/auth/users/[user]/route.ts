/** PATCH /auth/users/<usuario> {name?, role?, active?, password?, reset_totp?} → cambios de cuenta (solo el administrador general). */
import { createSession, needsMfa, sessionCookie } from "@/lib/auth";
import { requireUser, updateUser, userErrorResponse } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function PATCH(req: Request, ctx: { params: Promise<{ user: string }> }) {
  const auth = await requireUser("manage");
  if ("error" in auth) return auth.error;
  const { user } = await ctx.params;
  let b: Record<string, unknown>;
  try {
    b = await req.json();
  } catch {
    return Response.json({ error: "Petición no válida" }, { status: 400 });
  }
  try {
    const updated = updateUser(auth.user, decodeURIComponent(user), b);
    const res = Response.json({ user: updated });
    // Cambiar la contraseña invalida las sesiones anteriores: si es la propia, se emite una nueva para no echar al admin.
    if (b.password !== undefined && updated.id === auth.user.id) {
      res.headers.append("Set-Cookie", sessionCookie(createSession({ id: updated.id, user: updated.user, name: updated.name, role: updated.role }, { mfa: needsMfa(updated.role) }), req));
    }
    return res;
  } catch (e) {
    return userErrorResponse(e);
  }
}
