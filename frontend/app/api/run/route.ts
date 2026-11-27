/**
 * POST /api/run {mock?, input?, only?, no_llm?, no_vision?, no_verify?, workers?, queue?} → lanza run_audit.py (solo «launch»).
 * Con queue: si hay otra en curso, queda en cola y arranca sola (202 {queued: true}); sin queue, 409.
 */
import { RunError, startRun, type RunOptions } from "@/lib/server/runner";
import { requireUser } from "@/lib/server/users";

export const dynamic = "force-dynamic";

export async function POST(req: Request) {
  const auth = await requireUser("launch");
  if ("error" in auth) return auth.error;
  let opts: RunOptions;
  try {
    opts = (await req.json()) as RunOptions;
  } catch {
    opts = {};
  }
  try {
    const job = startRun(auth.user, opts ?? {});
    return Response.json({ ok: true, job, queued: job === null }, { status: 202 });
  } catch (e) {
    if (e instanceof RunError) return Response.json({ error: e.message }, { status: e.status });
    throw e;
  }
}
