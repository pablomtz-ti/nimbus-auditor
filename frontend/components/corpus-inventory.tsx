"use client";

import { useState } from "react";
import { BookOpen, ChevronDown } from "lucide-react";
import { Badge, Panel } from "@/components/ui/primitives";
import { cn } from "@/lib/utils";

/**
 * Transcripción de INVENTARIO_CORPUS.md (raíz del repo). Es DOCUMENTACIÓN del equipo,
 * no un resultado calculado: si el inventario cambia, actualizar esta tabla.
 */
const FAMILIES: { family: string; contenido: string; papel: string; clave: boolean; vision?: boolean }[] = [
  { family: "00_nucleo", contenido: "Caso de ejemplo: SRS-SEC-NIMBUS-GCS, ISMS-POL-NIMBUS, PR-SEC-012, SUP-SEC-ACME, LOG-INC-2026", papel: "Auditar como documento", clave: true },
  { family: "01_especificaciones", contenido: "10 SRS, uno por subsistema (C2L, MPS, MDR, OPC, RMG, TLM, XIG, IAM, SLM, SUS)", papel: "Auditar como documento", clave: true },
  { family: "02_politicas_y_estandares", contenido: "STD-SEC-001 v3.0, LISTA-DOC, MAN-ISMS-001 y POL-SEC-002…006", papel: "Referencia (RAG) · las políticas también se auditan", clave: false },
  { family: "03_procedimientos", contenido: "PR-SEC-020…031; contienen las reglas que se aplican a los registros", papel: "Auditar como documento", clave: false },
  { family: "04_proveedores", contenido: "ANX-SEC-SUP y 8 declaraciones SUP-SEC-* escaneadas", papel: "Comparar declaración ↔ anexo", clave: true, vision: true },
  { family: "05_registros_operativos", contenido: "11 registros en tablas (REG-*, LOG-INC-*)", papel: "Auditar como datos (código)", clave: true },
  { family: "06_verificacion", contenido: "IVS-SEC-C2L, MDR, RMG, IAM", papel: "Auditar como documento (contra su SRS)", clave: true },
  { family: "07_interfaces", contenido: "ICD-XIG-EXT, ICD-C2L-OPC, ICD-RMG-PRV, ICD-MPS-MDR", papel: "Auditar como documento", clave: true },
  { family: "08_evaluaciones_de_riesgos", contenido: "EVR-C2L, MDR, XIG, IAM, PRV (tablas de riesgos R-nn)", papel: "Auditar como documento", clave: true },
  { family: "09_auditorias_y_revision", contenido: "AUD-2026-01/02/03 y ACT-RD-2025/2026 (escaneados)", papel: "Leer con visión", clave: true, vision: true },
  { family: "10_cumplimiento_normativo", contenido: "MCM-PARTIS-001 (matriz de cumplimiento Part-IS)", papel: "Auditar como documento (contra Part-IS)", clave: false },
];

export function CorpusInventory() {
  const [open, setOpen] = useState(false);
  return (
    <Panel>
      <button
        onClick={() => setOpen((o) => !o)}
        aria-expanded={open}
        className="flex w-full cursor-pointer items-start justify-between gap-3 px-4 py-3 text-left focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring"
      >
        <div>
          <div className="flex flex-wrap items-center gap-2">
            <BookOpen className="size-3.5 text-muted-foreground" aria-hidden />
            <span className="text-[13px] font-semibold">Composición del corpus de trabajo</span>
            <Badge variant="muted">Documentación · INVENTARIO_CORPUS.md</Badge>
          </div>
          <p className="mt-0.5 text-xs text-muted-foreground">
            Según el inventario del equipo: 75 PDF en 11 familias, 13 escaneados. No es un resultado de extracción ni de auditoría.
          </p>
        </div>
        <ChevronDown className={cn("mt-0.5 size-4 shrink-0 text-muted-foreground", open && "rotate-180")} aria-hidden />
      </button>
      {open && (
        <div className="overflow-x-auto border-t border-border">
          <table className="data-table">
            <thead>
              <tr>
                <th scope="col">Familia</th>
                <th scope="col">Contenido</th>
                <th scope="col">Papel en la solución</th>
                <th scope="col">Clave de desarrollo</th>
              </tr>
            </thead>
            <tbody>
              {FAMILIES.map((f) => (
                <tr key={f.family}>
                  <td className="whitespace-nowrap font-mono text-[12px]">{f.family}</td>
                  <td>{f.contenido}</td>
                  <td>
                    {f.papel}
                    {f.vision && (
                      <Badge variant="outline" className="ml-1.5">
                        visión
                      </Badge>
                    )}
                  </td>
                  <td>{f.clave ? "Algún documento" : "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <p className="border-t border-border px-4 py-2 text-xs text-muted-foreground">
            Avisos del inventario: STD-SEC-001-V2 está sustituido (vale la v3.0 según LISTA-DOC); Part-IS no viene en el corpus y se descarga de EASA.
          </p>
        </div>
      )}
    </Panel>
  );
}
