"use client";

/** Inicio de sesión (modo demostración): tres usuarios de prueba, uno por rol. Ver lib/auth.ts. */
import { Suspense, useState, type FormEvent } from "react";
import { useSearchParams } from "next/navigation";
import { ArrowLeft, Loader2, LogIn, ShieldCheck } from "lucide-react";
import { cn } from "@/lib/utils";
import { fieldCls, primaryBtn } from "@/components/nimbus/ui";

const DEMO = [
  { user: "calidad", password: "calidad2026", role: "Auditor de calidad", text: "Revisa los puntos y decide si son defectos" },
  { user: "tecnico", password: "tecnico2026", role: "Auditor de análisis técnico", text: "Analiza cómo se detectó y verificó cada punto" },
  { user: "admin", password: "admin2026", role: "Administrador general", text: "Sube documentación, lanza auditorías y gestiona usuarios" },
];

function LoginForm({ onLeave }: { onLeave: (name: string) => void }) {
  const params = useSearchParams();
  const next = params.get("next");
  const [user, setUser] = useState("");
  const [password, setPassword] = useState("");
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  // Segundo factor (administrador): «required» pide el código; «setup» muestra el QR para dar de alta Google Authenticator.
  const [mfa, setMfa] = useState<null | { mode: "required" } | { mode: "setup"; qr: string; secret: string }>(null);
  const [code, setCode] = useState("");

  const restart = () => {
    setMfa(null);
    setCode("");
    setPassword("");
    setErr(null);
  };

  const submit = async (e?: FormEvent, u = user, p = password) => {
    e?.preventDefault();
    setErr(null);
    setBusy(true);
    try {
      const r = await fetch("/auth/login", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ user: u, password: p, code: mfa ? code : undefined }) });
      if (!r.ok) {
        const j = (await r.json().catch(() => ({}))) as { error?: string; mfa?: "required" | "setup"; qr?: string; secret?: string };
        if (j.mfa === "setup" && j.qr && j.secret) setMfa({ mode: "setup", qr: j.qr, secret: j.secret });
        else if (j.mfa === "required") setMfa({ mode: "required" });
        // Primer paso superado: el aviso de «introduce el código» no es un error, solo se muestran los fallos de código.
        setErr(j.mfa && !mfa ? null : (j.error ?? (r.status >= 500 ? `Error del servidor (${r.status}). Revisa el log de next dev.` : "No se pudo iniciar sesión")));
        if (j.mfa) setCode("");
        setBusy(false);
        return;
      }
      // Salida suave (la tarjeta se desvanece sobre el mismo fondo que el Inicio) y recarga completa: la sesión
      // (cookie httpOnly) la leen el servidor y el contexto de la aplicación.
      // Solo el administrador prototipo tiene nombre de persona; los demás usuarios de prueba se llaman como su área.
      const me = ((await r.json().catch(() => ({}))) as { user?: { name?: string; role?: string } }).user;
      const who = me?.role === "admin" ? (me.name ?? "") : "";
      onLeave(who);
      // Solo rutas internas: «//evil.com» y «/\evil.com» (los navegadores tratan «\» como «/») serían una redirección abierta.
      const dest = next && /^\/(?![/\\])/.test(next) && !/[\\\u0000-\u001f]/.test(next) && new URL(next, location.origin).origin === location.origin ? next : "/";
      setTimeout(() => window.location.assign(dest), window.matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 420);
    } catch {
      setErr("No se pudo contactar con el servidor");
      setBusy(false);
    }
  };

  return (
    <div className="w-full max-w-[400px] rounded-[24px] bg-white p-7 text-foreground shadow-[0_40px_120px_-30px_rgba(0,0,0,0.6)]">
      <p className="eyebrow text-accent">Acceso</p>
      <h1 className="font-display mt-1.5 text-[28px] font-medium leading-tight tracking-[-0.02em] text-primary">{mfa ? "Verificación en dos pasos" : "Inicia sesión"}</h1>
      {mfa ? (
        <form onSubmit={(e) => void submit(e)} className="mt-4 space-y-3">
          {mfa.mode === "setup" ? (
            <div className="space-y-2 text-[13.5px] leading-snug text-muted-foreground">
              <p>
                La cuenta de administrador exige <b className="text-primary">Google Authenticator</b>. Ábrelo en el móvil, pulsa «+» → «Escanear código QR» y
                escribe el código de 6 dígitos que aparece.
              </p>
              <img src={mfa.qr} alt="Código QR para Google Authenticator" width={180} height={180} className="mx-auto rounded-lg border border-border" />
              <p className="text-[12px]">
                ¿No puedes escanearlo? Introduce esta clave: <code className="break-all font-mono text-[12px] text-primary select-all">{mfa.secret.match(/.{1,4}/g)?.join(" ")}</code>
              </p>
            </div>
          ) : (
            <p className="text-[13.5px] leading-snug text-muted-foreground">
              Escribe el código de 6 dígitos de <b className="text-primary">Google Authenticator</b> para <span className="font-mono">{user}</span>.
            </p>
          )}
          <label className="block">
            <span className="mb-1 block text-[13.5px] font-medium text-muted-foreground">Código</span>
            <input
              value={code}
              onChange={(e) => setCode(e.target.value.replace(/\D/g, "").slice(0, 6))}
              inputMode="numeric"
              autoComplete="one-time-code"
              pattern="\d{6}"
              placeholder="123456"
              autoFocus
              required
              className={cn(fieldCls, "h-11 w-full text-center font-mono text-[20px] tracking-[0.4em]")}
            />
          </label>
          {err && (
            <p role="alert" className="text-[14px] font-medium text-bad">
              {err}
            </p>
          )}
          <button type="submit" disabled={busy || code.length !== 6} className={cn(primaryBtn, "!mt-4 h-11 w-full")}>
            {busy ? <Loader2 className="animate-spin" aria-hidden /> : <ShieldCheck aria-hidden />}
            Verificar
          </button>
          <button type="button" onClick={restart} className="flex w-full cursor-pointer items-center justify-center gap-1.5 text-[13px] text-muted-foreground hover:text-primary">
            <ArrowLeft className="size-3.5" aria-hidden /> Volver
          </button>
        </form>
      ) : (
      <form onSubmit={(e) => void submit(e)} className="mt-5 space-y-3">
        <label className="block">
          <span className="mb-1 block text-[13.5px] font-medium text-muted-foreground">Usuario</span>
          <input value={user} onChange={(e) => setUser(e.target.value)} autoComplete="username" autoFocus required className={cn(fieldCls, "h-11 w-full")} />
        </label>
        <label className="block">
          <span className="mb-1 block text-[13.5px] font-medium text-muted-foreground">Contraseña</span>
          <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} autoComplete="current-password" required className={cn(fieldCls, "h-11 w-full")} />
        </label>
        {err && (
          <p role="alert" className="text-[14px] font-medium text-bad">
            {err}
          </p>
        )}
        <button type="submit" disabled={busy} className={cn(primaryBtn, "!mt-4 h-11 w-full")}>
          {busy ? <Loader2 className="animate-spin" aria-hidden /> : <LogIn aria-hidden />}
          Entrar
        </button>
      </form>
      )}

      {!mfa && (
      <div className="mt-5 border-t border-border pt-4">
        <p className="text-[12.5px] font-medium text-muted-foreground">Entrar como (demostración)</p>
        <ul className="mt-2 space-y-1.5">
          {DEMO.map((d) => (
            <li key={d.user}>
              <button
                type="button"
                disabled={busy}
                onClick={() => {
                  setUser(d.user);
                  setPassword(d.password);
                  void submit(undefined, d.user, d.password);
                }}
                title={d.text}
                className="flex w-full cursor-pointer items-center gap-3 rounded-xl border border-border px-3.5 py-2 text-left transition-colors hover:border-primary/40 hover:bg-surface disabled:opacity-50"
              >
                <span className="min-w-0 flex-1 truncate text-[14px] font-semibold text-primary">{d.role}</span>
                <span className="shrink-0 font-mono text-[12px] text-subtle">{d.user}</span>
              </button>
            </li>
          ))}
        </ul>
        <p className="mt-3 text-[12px] leading-snug text-subtle">Acceso de demostración. En producción, con la cuenta corporativa (Microsoft Entra ID). El administrador entra siempre con Google Authenticator.</p>
      </div>
      )}
    </div>
  );
}

export default function Page() {
  const [leaving, setLeaving] = useState<string | null>(null);
  return (
    <main className="relative isolate flex min-h-dvh flex-col items-center justify-center overflow-x-hidden bg-primary-deep p-4">
      {/* Fondo en vídeo (sin audio, en bucle). La imagen fija es su primer fotograma: se ve mientras carga, si el vídeo
          falla y con «reducir movimiento» activado (el vídeo se oculta). /videos/ no pasa por proxy.ts: carga sin sesión. */}
      <img src="/images/login-poster.jpg" alt="" className="absolute inset-0 -z-20 size-full object-cover object-center" aria-hidden />
      <video
        autoPlay
        muted
        loop
        playsInline
        preload="auto"
        poster="/images/login-poster.jpg"
        className="absolute inset-0 -z-10 size-full object-cover object-center motion-reduce:hidden"
        aria-hidden
      >
        <source src="/videos/video.mp4" type="video/mp4" />
      </video>
      <div className="absolute inset-0 -z-10 bg-[linear-gradient(100deg,#081b3c_10%,rgba(8,27,60,0.86)_45%,rgba(0,32,91,0.45)_100%)]" aria-hidden />

      {/* Sin barra superior. La rejilla ocupa todo el ancho: la marca se centra (en ambos ejes) en todo el hueco que va
          del borde izquierdo de la pantalla al formulario; el formulario se queda donde estaba (margen derecho del
          contenedor de 1180 px). Todo entra escalonado (.rise, ver globals.css). */}
      <div className={cn("login-stage grid w-full items-stretch gap-12 lg:grid-cols-[minmax(0,1fr)_auto]", leaving !== null && "login-out")}>
        <div className="hidden flex-col items-center justify-center text-center text-white lg:flex lg:pl-8">
          <p className="rise eyebrow text-mist" style={{ "--d": "0ms" } as React.CSSProperties}>
            Aerospace · Plataforma de auditoría documental
          </p>
          <p
            className="rise mt-3 pl-[0.14em] text-[clamp(80px,8.5vw,148px)] font-bold leading-none tracking-[0.14em] [text-shadow:0_10px_32px_rgba(0,0,0,0.35)]"
            style={{ "--d": "80ms" } as React.CSSProperties}
          >
            NIMBUS
          </p>
          <p className="rise font-display mt-6 max-w-[820px] text-balance text-[clamp(22px,1.9vw,32px)] font-medium leading-[1.25] tracking-[-0.015em] text-[#d7e3ec]" style={{ "--d": "180ms" } as React.CSSProperties}>
            Auditoría normativa de la documentación técnica.
          </p>
        </div>
        <div className="flex flex-col items-center gap-6 lg:block lg:pr-[max(0px,calc((100vw-1212px)/2))]">
          {/* En pantallas estrechas la columna de la marca no se ve: la marca va encima del formulario. */}
          <p className="pl-[0.14em] text-[44px] font-bold leading-none tracking-[0.14em] text-white lg:hidden">NIMBUS</p>
          <Suspense>
            <LoginForm onLeave={(n) => setLeaving(n)} />
          </Suspense>
        </div>
      </div>

      <p className="mt-2 text-center text-[12px] text-mist/80 lg:absolute lg:bottom-4 lg:left-6 lg:right-6 lg:mt-0 lg:text-left">NIMBUS Aerospace es una empresa ficticia; no es un producto de Airbus.</p>

      {leaving !== null && (
        <p className="fade-in pointer-events-none absolute inset-x-0 top-1/2 -translate-y-1/2 text-center font-display text-[32px] font-medium text-white" role="status">
          {leaving ? `Hola, ${leaving.split(" ")[0]}.` : "Entrando…"}
        </p>
      )}
    </main>
  );
}
