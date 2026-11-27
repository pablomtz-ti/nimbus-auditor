import type { Metadata, Viewport } from "next";
import { Archivo, IBM_Plex_Sans, Inter, Inter_Tight, Public_Sans, Source_Sans_3 } from "next/font/google";
import "./globals.css";
import { DataProvider } from "@/lib/data-context";
import { ExtractionProvider } from "@/lib/extraction-context";
import { PdfProvider } from "@/lib/pdf-store";
import { ReviewProvider } from "@/lib/review-store";
import { AppShell } from "@/components/app-shell";
import { SessionProvider } from "@/lib/session";

/*
 * Inter: tipografía que brand.airbus.com indica para «Websites/Applications/Mobile apps».
 * next/font la autoaloja en el build (sin peticiones a Google en tiempo de ejecución).
 */
const inter = Inter({ subsets: ["latin", "latin-ext"], variable: "--font-inter", display: "swap" });
/* Inter Tight: indicada por la marca para piezas corporativas y diseño gráfico; aquí solo en titulares. */
const interTight = Inter_Tight({ subsets: ["latin", "latin-ext"], variable: "--font-inter-tight", display: "swap" });
/* PRUEBA DE TIPOGRAFÍA (temporal): alternativas comparables desde el pie. Se quitará al elegir una. */
const plex = IBM_Plex_Sans({ subsets: ["latin", "latin-ext"], weight: ["400", "500", "600", "700"], variable: "--font-plex", display: "swap", preload: false });
const archivo = Archivo({ subsets: ["latin", "latin-ext"], variable: "--font-archivo", display: "swap", preload: false });
const publicSans = Public_Sans({ subsets: ["latin", "latin-ext"], variable: "--font-public", display: "swap", preload: false });
const sourceSans = Source_Sans_3({ subsets: ["latin", "latin-ext"], variable: "--font-source", display: "swap", preload: false });

export const metadata: Metadata = {
  title: "Auditoría normativa · Reto Airbus IndesIAhack 2026",
  description: "Revisión de puntos del auditor normativo (Part-IS · STD-SEC-001)",
};

export const viewport: Viewport = { width: "device-width", initialScale: 1, themeColor: "#00205b" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="es" className={[inter, interTight, plex, archivo, publicSans, sourceSans].map((f) => f.variable).join(" ")}>
      <head>
        <link rel="preload" as="image" href="/images/orbital-sunrise-iss073e0028091.jpg" />
      </head>
      <body className="font-sans antialiased">
        <SessionProvider>
        <DataProvider>
          <ExtractionProvider>
            <PdfProvider>
              <ReviewProvider>
                                  <AppShell>{children}</AppShell>
                              </ReviewProvider>
            </PdfProvider>
          </ExtractionProvider>
        </DataProvider>
        </SessionProvider>
      </body>
    </html>
  );
}
