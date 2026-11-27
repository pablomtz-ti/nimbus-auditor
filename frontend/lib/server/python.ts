/**
 * Ejecución de Python desde el servidor de Next (sin shell, con argumentos): el intérprete de ../.venv o NIMBUS_PYTHON.
 * La usan el lanzador de auditorías (runner.ts) y el puente de agentes bajo demanda (tools/web_bridge.py).
 */
import { spawn } from "node:child_process";
import { existsSync } from "node:fs";
import path from "node:path";
import { ROOT } from "@/lib/local-files";

export function python(): string {
  if (process.env.NIMBUS_PYTHON) return process.env.NIMBUS_PYTHON;
  const venv = process.platform === "win32" ? path.join(ROOT, ".venv", "Scripts", "python.exe") : path.join(ROOT, ".venv", "bin", "python");
  return existsSync(venv) ? venv : process.platform === "win32" ? "python" : "python3";
}

export const PY_ENV = { ...process.env, PYTHONIOENCODING: "utf-8", PYTHONUTF8: "1" };

/** Ejecuta tools/web_bridge.py con los argumentos dados y devuelve código de salida, stdout y stderr. */
export function runBridge(args: string[], timeoutMs = 10 * 60_000): Promise<{ code: number; stdout: string; stderr: string }> {
  return new Promise((resolve) => {
    let stdout = "";
    let stderr = "";
    let settled = false;
    const done = (code: number) => {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      resolve({ code, stdout, stderr: stderr.slice(-4000) });
    };
    const p = spawn(python(), [path.join("tools", "web_bridge.py"), ...args], { cwd: ROOT, env: PY_ENV, windowsHide: true });
    const timer = setTimeout(() => {
      stderr += "\n[servidor] tiempo agotado";
      p.kill();
    }, timeoutMs);
    p.stdout.setEncoding("utf-8").on("data", (s: string) => (stdout += s));
    p.stderr.setEncoding("utf-8").on("data", (s: string) => {
      stderr += s;
      if (stderr.length > 200_000) stderr = stderr.slice(-100_000);
    });
    p.on("error", (e) => {
      stderr += `\n[servidor] ${e.message}`;
      done(-1);
    });
    p.on("close", (code) => done(code ?? -1));
  });
}
