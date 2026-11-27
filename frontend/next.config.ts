import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  devIndicators: false,
  poweredByHeader: false,
  // El proxy (proxy.ts) guarda en memoria el cuerpo de cada petición, 10 MB por defecto: un PDF de hasta 50 MB debe
  // caber en una tanda de subida (app/admin/documentos sube la carpeta en tandas de ≤ 40 MB).
  experimental: { proxyClientMaxBodySize: "60mb" },
  // Cabeceras de seguridad para todas las respuestas (clickjacking, MIME sniffing, fuga de URL en Referer).
  async headers() {
    return [
      {
        source: "/:path*",
        headers: [
          { key: "X-Frame-Options", value: "SAMEORIGIN" },
          { key: "Content-Security-Policy", value: "frame-ancestors 'self'; base-uri 'self'; form-action 'self'; object-src 'none'" },
          { key: "X-Content-Type-Options", value: "nosniff" },
          { key: "Referrer-Policy", value: "same-origin" },
          { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
        ],
      },
    ];
  },
  // El backend es el propio servidor de Next (app/api, app/auth, app/local) con la BBDD SQLite de lib/server/db.ts.
  // Rutas de versiones anteriores → estructura actual (Inicio, Auditoría, Resultados, Documentación, Proceso).
  // /auditoria era la tabla de hallazgos en 1be6d99: si llega con filtros, se envía a Resultados.
  async redirects() {
    const findingFilters = ["status", "documento", "tipo", "clausula", "familia"];
    return [
      ...findingFilters.map((key) => ({ source: "/auditoria", has: [{ type: "query" as const, key }], destination: "/resultados", permanent: false })),
      { source: "/procesamiento", has: [{ type: "query" as const, key: "tab", value: "fases" }], destination: "/proceso", permanent: false },
      { source: "/procesamiento", has: [{ type: "query" as const, key: "tab", value: "extraccion" }], destination: "/documentacion", permanent: false },
      { source: "/procesamiento", destination: "/auditoria", permanent: false },
      { source: "/ejecutar", destination: "/auditoria", permanent: false },
      { source: "/pipeline", destination: "/proceso", permanent: false },
      // Trazabilidad se eliminó del menú; la exportación de la revisión humana está en Documentos.
      { source: "/trazabilidad", destination: "/documentos", permanent: false },
      { source: "/extraccion", destination: "/documentacion?tab=extraccion", permanent: false },
    ];
  },
};

export default nextConfig;
