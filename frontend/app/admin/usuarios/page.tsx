"use client";

/**
 * Usuarios (administrador general): alta, rol, activación y contraseña de cada cuenta, guardadas en la BBDD
 * (GET/POST /auth/users, PATCH /auth/users/<usuario>). Contraseñas con scrypt + sal; nunca viajan de vuelta.
 * En producción, Microsoft Entra ID con grupos del directorio como roles.
 */
import { useCallback, useEffect, useState, type FormEvent } from "react";
import { Check, KeyRound, Loader2, Minus, ShieldCheck, UserPlus, Users } from "lucide-react";
import { ROLE_LABEL, useSession, type Permissions, type Role } from "@/lib/session";
import { cn } from "@/lib/utils";
import { Card, Muted, PageHead, StatTile, delay } from "@/components/admin/ui";

type UserRow = { id: number; user: string; name: string; role: Role; active: boolean; created_at: string; last_login_at: string | null; can: Permissions; totp: boolean };

const ROLES = Object.keys(ROLE_LABEL) as Role[];
const fmtDate = (s: string | null) => (s ? new Date(s).toLocaleString("es-ES", { dateStyle: "short", timeStyle: "short" }) : "Nunca");
const field = "h-10 w-full rounded-lg border border-border-strong bg-white px-3 text-[14.5px] outline-none focus:border-ring focus:ring-2 focus:ring-ring/25";

async function send(url: string, method: string, body: unknown) {
  const r = await fetch(url, { method, headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.error ?? `HTTP ${r.status}`);
  return j;
}

const PERM_COLS: { k: keyof Permissions; label: string; text: string }[] = [
  { k: "review", label: "Dictaminar", text: "Confirma o descarta cada punto" },
  { k: "technical", label: "Análisis técnico", text: "Ve cómo se detectó y verificó cada punto" },
  { k: "launch", label: "Subir documentación", text: "Sube PDF, que se procesan automáticamente" },
  { k: "manage", label: "Administrar", text: "Panel, documentación y usuarios" },
];

const ROLE_TEXT: Record<Role, string> = {
  calidad: "Revisa los puntos y decide si cada uno es un defecto real. Su dictamen se exporta aparte.",
  tecnico: "Analiza la trazabilidad: evidencia, norma, agente que lo detectó y veredicto del verificador.",
  admin: "Sube la documentación, gestiona los accesos y supervisa coste, calidad y estado de la plataforma. No dictamina.",
};

const initials = (name: string) =>
  name
    .split(/\s+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((w) => w[0]?.toUpperCase())
    .join("");

export default function Page() {
  const { user } = useSession();
  const [rows, setRows] = useState<UserRow[] | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const [msg, setMsg] = useState<{ ok: boolean; text: string } | null>(null);
  const [busy, setBusy] = useState(false);
  const [form, setForm] = useState({ user: "", name: "", role: "calidad" as Role, password: "" });

  const load = useCallback(() => {
    fetch("/auth/users", { cache: "no-store" })
      .then(async (r) => {
        const j = await r.json();
        if (!r.ok) throw new Error(j.error ?? "No se pudieron cargar los usuarios");
        setRows(j.users);
      })
      .catch((e: Error) => setErr(e.message));
  }, []);
  useEffect(() => load(), [load]);

  const act = async (fn: () => Promise<unknown>, ok: string) => {
    setBusy(true);
    setMsg(null);
    try {
      await fn();
      setMsg({ ok: true, text: ok });
      load();
    } catch (e) {
      setMsg({ ok: false, text: (e as Error).message });
    } finally {
      setBusy(false);
    }
  };
  const patch = (u: UserRow, body: Record<string, unknown>, ok: string) => act(() => send(`/auth/users/${encodeURIComponent(u.user)}`, "PATCH", body), ok);
  const create = (e: FormEvent) => {
    e.preventDefault();
    void act(async () => {
      await send("/auth/users", "POST", form);
      setForm({ user: "", name: "", role: "calidad", password: "" });
    }, `Usuario ${form.user} creado`);
  };
  const resetPassword = (u: UserRow) => {
    const p = window.prompt(`Nueva contraseña para ${u.user} (mínimo 8 caracteres):`);
    if (p) void patch(u, { password: p }, `Contraseña de ${u.user} cambiada`);
  };

  const resetTotp = (u: UserRow) => {
    if (window.confirm(`¿Restablecer Google Authenticator de ${u.user}? Se cerrarán sus sesiones y en el próximo acceso tendrá que escanear un QR nuevo.`))
      void patch(u, { reset_totp: true }, `Verificación en dos pasos de ${u.user} restablecida`);
  };

  const byRole = (r: Role) => rows?.filter((u) => u.role === r && u.active).length ?? 0;

  return (
    <>
      <PageHead eyebrow="Accesos" title="Usuarios y permisos" subtitle="Quién entra en la plataforma y qué puede hacer cada rol." />

      <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
        <StatTile tone="navy" icon={Users} label="Usuarios" value={rows?.length ?? "—"} note={rows ? `${rows.filter((u) => u.active).length} activos · en la base de datos` : undefined} style={delay(0)} />
        <StatTile icon={ShieldCheck} label="Auditores" value={rows ? byRole("calidad") + byRole("tecnico") : "—"} note={rows ? `${byRole("calidad")} de calidad · ${byRole("tecnico")} técnicos` : undefined} style={delay(40)} />
        <StatTile icon={KeyRound} label="Sesión" value="8" unit="h" note="Cookie firmada (HMAC) y httpOnly" style={delay(80)} />
      </div>

      <div className="mt-5 grid items-start gap-5 xl:grid-cols-[minmax(0,1fr)_360px]">
        <Card title="Usuarios" icon={Users} style={delay(120)}>
          {err ? (
            <p className="text-[14.5px] text-bad">{err}</p>
          ) : !rows ? (
            <p className="flex items-center gap-2 text-[14.5px] text-muted-foreground">
              <Loader2 className="size-4 animate-spin" aria-hidden /> Cargando…
            </p>
          ) : (
            <div className="-mx-6 overflow-x-auto">
              <table className="data-table">
                <thead>
                  <tr>
                    <th scope="col" className="!pl-6">
                      Usuario
                    </th>
                    <th scope="col">Rol</th>
                    <th scope="col">Último acceso</th>
                    {PERM_COLS.map((c) => (
                      <th key={c.k} scope="col" className="!text-center" title={c.text}>
                        {c.label}
                      </th>
                    ))}
                    <th scope="col" className="!pr-6">
                      Cuenta
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {rows.map((u) => (
                    <tr key={u.user} className={cn(!u.active && "opacity-55")}>
                      <td className="!pl-6">
                        <span className="flex items-center gap-3">
                          <span className={cn("grid size-9 shrink-0 place-items-center rounded-full text-[13px] font-semibold", u.role === "admin" ? "bg-primary text-white" : "bg-accent-soft text-primary")} aria-hidden>
                            {initials(u.name)}
                          </span>
                          <span>
                            <span className="block text-[14.5px] font-semibold text-foreground">
                              {u.name}
                              {u.user === user?.user && <span className="ml-2 rounded-full bg-accent-soft px-2 py-0.5 text-[11.5px] font-semibold text-primary">Tú</span>}
                            </span>
                            <span className="block font-mono text-[12.5px] text-subtle">{u.user}</span>
                            {u.role === "admin" && (
                              <span className={cn("mt-0.5 block text-[11.5px] font-medium", u.totp ? "text-ok" : "text-warn")} title="Google Authenticator obligatorio para administradores">
                                {u.totp ? "2FA activa" : "2FA pendiente de alta"}
                              </span>
                            )}
                          </span>
                        </span>
                      </td>
                      <td className="whitespace-nowrap text-[14px]">
                        <select
                          aria-label={`Rol de ${u.user}`}
                          value={u.role}
                          disabled={busy}
                          onChange={(e) => void patch(u, { role: e.target.value }, `Rol de ${u.user}: ${ROLE_LABEL[e.target.value as Role]}`)}
                          className="h-9 rounded-lg border border-border-strong bg-white px-2 text-[13.5px]"
                        >
                          {ROLES.map((r) => (
                            <option key={r} value={r}>
                              {ROLE_LABEL[r]}
                            </option>
                          ))}
                        </select>
                      </td>
                      <td className="whitespace-nowrap text-[13px] text-muted-foreground">{fmtDate(u.last_login_at)}</td>
                      {PERM_COLS.map((c) => (
                        <td key={c.k} className="text-center">
                          {u.can[c.k] ? <Check className="mx-auto size-4 text-ok" strokeWidth={2.5} aria-label="Sí" /> : <Minus className="mx-auto size-4 text-border-strong" aria-label="No" />}
                        </td>
                      ))}
                      <td className="!pr-6 whitespace-nowrap">
                        <span className="flex gap-1.5">
                          <button
                            type="button"
                            disabled={busy || u.user === user?.user}
                            onClick={() => void patch(u, { active: !u.active }, `${u.user} ${u.active ? "desactivado" : "activado"}`)}
                            className="cursor-pointer rounded-full px-3 py-1.5 text-[13px] font-medium text-accent hover:bg-accent-soft disabled:cursor-default disabled:opacity-40"
                          >
                            {u.active ? "Desactivar" : "Activar"}
                          </button>
                          <button
                            type="button"
                            disabled={busy}
                            onClick={() => resetPassword(u)}
                            className="cursor-pointer rounded-full px-3 py-1.5 text-[13px] font-medium text-accent hover:bg-accent-soft disabled:opacity-40"
                          >
                            Contraseña
                          </button>
                          {u.totp && (
                            <button
                              type="button"
                              disabled={busy || u.user === user?.user}
                              onClick={() => resetTotp(u)}
                              title={u.user === user?.user ? "Pídeselo a otro administrador" : "Móvil perdido o cambiado"}
                              className="cursor-pointer rounded-full px-3 py-1.5 text-[13px] font-medium text-accent hover:bg-accent-soft disabled:cursor-default disabled:opacity-40"
                            >
                              Restablecer 2FA
                            </button>
                          )}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
          {msg && (
            <p className={cn("mt-4 text-[14px]", msg.ok ? "text-ok" : "text-bad")} role="status">
              {msg.text}
            </p>
          )}
          <div className="mt-4">
            <Muted>
              Cuentas guardadas en la base de datos de la plataforma (SQLite). Las contraseñas se guardan con scrypt y sal aleatoria, nunca en claro. Un cambio de rol o una
              desactivación se aplica en la siguiente petición de ese usuario. En producción, las cuentas y los roles se gestionarían en Microsoft Entra ID.
            </Muted>
          </div>
        </Card>

        <aside className="flex flex-col gap-5">
          <Card title="Nuevo usuario" icon={UserPlus} style={delay(140)}>
            <form onSubmit={create} className="flex flex-col gap-3">
              <label className="text-[13.5px] font-medium">
                Usuario
                <input
                  required
                  pattern="[a-z0-9][a-z0-9._\-]{2,31}"
                  title="3-32 caracteres: minúsculas, números, punto, guion o guion bajo"
                  value={form.user}
                  onChange={(e) => setForm({ ...form, user: e.target.value.toLowerCase() })}
                  className={cn(field, "mt-1 font-mono")}
                  autoComplete="off"
                />
              </label>
              <label className="text-[13.5px] font-medium">
                Nombre
                <input required maxLength={80} value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} className={cn(field, "mt-1")} />
              </label>
              <label className="text-[13.5px] font-medium">
                Rol
                <select value={form.role} onChange={(e) => setForm({ ...form, role: e.target.value as Role })} className={cn(field, "mt-1")}>
                  {ROLES.map((r) => (
                    <option key={r} value={r}>
                      {ROLE_LABEL[r]}
                    </option>
                  ))}
                </select>
              </label>
              <label className="text-[13.5px] font-medium">
                Contraseña inicial
                <input required type="password" minLength={8} value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} className={cn(field, "mt-1")} autoComplete="new-password" />
              </label>
              <button type="submit" disabled={busy} className="mt-1 h-10 cursor-pointer rounded-full bg-primary px-5 text-[14.5px] font-semibold text-white hover:opacity-90 disabled:opacity-50">
                Dar de alta
              </button>
            </form>
          </Card>
          {(Object.keys(ROLE_LABEL) as Role[]).map((r, i) => (
            <Card key={r} title={ROLE_LABEL[r]} eyebrow="Rol" style={delay(160 + i * 40)}>
              <p className="text-[14px] leading-relaxed text-foreground">{ROLE_TEXT[r]}</p>
              <ul className="mt-3 flex flex-wrap gap-1.5">
                {PERM_COLS.filter((c) => rows?.find((u) => u.role === r)?.can[c.k]).map((c) => (
                  <li key={c.k} className="rounded-full bg-surface px-2.5 py-1 text-[12.5px] font-medium text-[#2d3a4d]">
                    {c.label}
                  </li>
                ))}
              </ul>
            </Card>
          ))}
        </aside>
      </div>
    </>
  );
}
