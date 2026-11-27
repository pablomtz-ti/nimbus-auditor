/**
 * Control de acceso (Next 16: «proxy», antes «middleware»). Primera barrera, antes que las páginas y las rutas de datos:
 *  - Sin sesión: las páginas redirigen a /login; /api/* y /local/* responden 401.
 *  - Lanzar una auditoría (POST /api/run) o subir documentación (POST /api/upload): solo el administrador.
 *  - Área de administración (/admin), usuarios (/auth/users[/…]), subidas (/local/upload) y /local/admin/*: solo el administrador general.
 *  - Pedir o validar una propuesta de corrección (POST /api/propuesta, /api/propuesta/revision): solo quien dictamina
 *    (permiso review). Verlas y descargar el informe de correcciones: cualquier sesión.
 * Solo valida la cookie firmada (sin BBDD). Cada ruta de datos vuelve a comprobar en la BBDD que la cuenta sigue activa,
 * su rol actual y el permiso que necesita (requireUser() en lib/server/users.ts), y filtra lo que devuelve por rol.
 */
import { NextResponse, type NextRequest } from "next/server";
import { PERMISSIONS, SESSION_COOKIE, readSession } from "@/lib/auth";

const PUBLIC = ["/login", "/auth/login", "/auth/logout"];

const SAFE_METHODS = ["GET", "HEAD", "OPTIONS"];

/** Peticiones que cambian algo: el Origin (si lo envía el navegador) debe ser el propio sitio. Defensa CSRF extra a SameSite. */
function crossSite(req: NextRequest): boolean {
  if (SAFE_METHODS.includes(req.method)) return false;
  const origin = req.headers.get("origin");
  if (!origin) return req.headers.get("sec-fetch-site") === "cross-site";
  const host = req.headers.get("x-forwarded-host") ?? req.headers.get("host");
  try {
    return new URL(origin).host !== host;
  } catch {
    return true;
  }
}

export function proxy(req: NextRequest) {
  const { pathname, search } = req.nextUrl;
  if (crossSite(req)) return NextResponse.json({ error: "Origen no permitido" }, { status: 403 });
  if (PUBLIC.includes(pathname)) return NextResponse.next();

  const user = readSession(req.cookies.get(SESSION_COOKIE)?.value);
  const isData = pathname.startsWith("/api/") || pathname.startsWith("/local/") || pathname.startsWith("/auth/");
  if (!user) {
    if (isData) return NextResponse.json({ error: "Inicia sesión para continuar" }, { status: 401 });
    const url = new URL("/login", req.url);
    if (pathname !== "/") url.searchParams.set("next", pathname + search);
    return NextResponse.redirect(url);
  }
  // El administrador general trabaja en su panel: el Inicio del auditor no es su espacio.
  if (pathname === "/" && PERMISSIONS[user.role].manage) return NextResponse.redirect(new URL("/admin", req.url));
  const adminArea = pathname === "/admin" || pathname.startsWith("/admin/") || pathname === "/auth/users" || pathname.startsWith("/auth/users/") || pathname === "/local/upload" || pathname.startsWith("/local/admin/");
  if (adminArea && !PERMISSIONS[user.role].manage) {
    if (isData) return NextResponse.json({ error: "Solo el administrador general" }, { status: 403 });
    return NextResponse.redirect(new URL("/", req.url));
  }
  // Vistas técnicas (tabla completa con descartados, fases del motor): solo roles con «technical».
  const techArea = ["/resultados", "/proceso"].some((p) => pathname === p || pathname.startsWith(p + "/"));
  if (techArea && !PERMISSIONS[user.role].technical) return NextResponse.redirect(new URL("/hallazgos", req.url));
  if (req.method === "POST" && (pathname === "/api/run" || pathname.startsWith("/api/upload")) && !PERMISSIONS[user.role].launch) {
    return NextResponse.json({ error: "Solo el administrador puede lanzar auditorías o subir documentación" }, { status: 403 });
  }
  if (req.method === "POST" && pathname.startsWith("/api/propuesta") && !PERMISSIONS[user.role].review) {
    return NextResponse.json({ error: "Solo quien revisa los hallazgos puede pedir o validar una propuesta de corrección" }, { status: 403 });
  }
  return NextResponse.next();
}

export const config = {
  // Todo menos los recursos estáticos (JS/CSS de Next, fotografías, vídeo de fondo, worker de pdf.js e iconos).
  matcher: ["/((?!_next/static|_next/image|images/|videos/|pdfjs/|favicon.ico|icon.svg).*)"],
};
