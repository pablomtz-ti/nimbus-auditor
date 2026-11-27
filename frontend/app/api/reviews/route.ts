/**
 * Dictamen humano por hallazgo, guardado en la BBDD (antes: localStorage del navegador).
 *  GET    /api/reviews?run=<id>                          → { reviews: { [finding_key]: {mark, note, at, user} } }
 *  PUT    /api/reviews {run, key, mark, note}            → guarda o sustituye el PROPIO dictamen (solo rol con «review»)
 *  DELETE /api/reviews {run, key?}                       → borra el propio o, sin key, todos los PROPIOS de la ejecución
 * Nadie puede sobrescribir ni borrar el dictamen de otro auditor (403): evita una IDOR por run/key.
 */
import { db, logAction } from "@/lib/server/db";
import { runExists } from "@/lib/server/repo";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";
const MARKS = ["acuerdo", "desacuerdo", "duda"];

type Body = { run?: unknown; key?: unknown; mark?: unknown; note?: unknown };
async function body(req: Request): Promise<Body> {
  try {
    return (await req.json()) as Body;
  } catch {
    return {};
  }
}
const bad = (error: string, status = 400) => Response.json({ error }, { status });

export async function GET(req: Request) {
  const auth = await requireUser();
  if ("error" in auth) return auth.error;
  const run = new URL(req.url).searchParams.get("run");
  if (!run) return bad("Falta run");
  const rows = db()
    .prepare("SELECT r.finding_key, r.mark, r.note, r.at, u.username AS user FROM reviews r LEFT JOIN users u ON u.id = r.user_id WHERE r.run_id = ?")
    .all(run) as { finding_key: string; mark: string; note: string; at: string; user: string | null }[];
  const reviews = Object.fromEntries(rows.map((r) => [r.finding_key, { mark: r.mark, note: r.note, at: r.at, user: r.user }]));
  return Response.json({ reviews }, { headers: { "Cache-Control": "no-store" } });
}

export async function PUT(req: Request) {
  const auth = await requireUser("review");
  if ("error" in auth) return auth.error;
  const b = await body(req);
  if (typeof b.run !== "string" || !runExists(b.run)) return bad("Ejecución no válida");
  if (typeof b.key !== "string" || !b.key || b.key.length > 500) return bad("Hallazgo no válido");
  if (!MARKS.includes(b.mark as string)) return bad("Dictamen no válido");
  const note = typeof b.note === "string" ? b.note.slice(0, 4000) : "";
  const exists = db().prepare("SELECT 1 FROM findings WHERE run_id = ? AND finding_key = ?").get(b.run, b.key);
  if (!exists) return bad("El hallazgo no pertenece a esa ejecución", 404);
  const prev = db().prepare("SELECT user_id FROM reviews WHERE run_id = ? AND finding_key = ?").get(b.run, b.key) as { user_id: number | null } | undefined;
  if (prev && prev.user_id !== auth.user.id) return bad("Ese hallazgo ya lo ha dictaminado otro auditor", 403);
  const at = new Date().toISOString();
  db()
    .prepare(
      `INSERT INTO reviews (run_id, finding_key, mark, note, user_id, at) VALUES (?, ?, ?, ?, ?, ?)
       ON CONFLICT(run_id, finding_key) DO UPDATE SET mark = excluded.mark, note = excluded.note, at = excluded.at
       WHERE reviews.user_id = excluded.user_id`,
    )
    .run(b.run, b.key, b.mark as string, note, auth.user.id, at);
  logAction(auth.user.id, "dictamen", { run: b.run, key: b.key, mark: b.mark });
  return Response.json({ ok: true, review: { mark: b.mark, note, at, user: auth.user.user } });
}

export async function DELETE(req: Request) {
  const auth = await requireUser("review");
  if ("error" in auth) return auth.error;
  const b = await body(req);
  if (typeof b.run !== "string") return bad("Falta run");
  if (typeof b.key === "string") {
    const prev = db().prepare("SELECT user_id FROM reviews WHERE run_id = ? AND finding_key = ?").get(b.run, b.key) as { user_id: number | null } | undefined;
    if (prev && prev.user_id !== auth.user.id) return bad("No puedes borrar el dictamen de otro auditor", 403);
    db().prepare("DELETE FROM reviews WHERE run_id = ? AND finding_key = ? AND user_id = ?").run(b.run, b.key, auth.user.id);
  } else db().prepare("DELETE FROM reviews WHERE run_id = ? AND user_id = ?").run(b.run, auth.user.id);
  logAction(auth.user.id, "dictamen_borrado", { run: b.run, key: typeof b.key === "string" ? b.key : "(todos)" });
  return Response.json({ ok: true });
}
