"use client";

import Link from "next/link";
import type { ReactNode } from "react";
import type { GroupRow } from "@/lib/findings";
import { StatusBar } from "./status";

/**
 * Desglose compacto por estado: etiqueta, barra apilada y cifras exactas.
 * La barra es apoyo visual; las cifras de la derecha son la información.
 */
export function BreakdownTable({
  rows,
  label,
  hrefFor,
  renderKey,
  limit,
  empty = "Sin puntos.",
}: {
  rows: GroupRow[];
  label: string;
  hrefFor?: (key: string) => string;
  renderKey?: (key: string) => ReactNode;
  limit?: number;
  empty?: string;
}) {
  const shown = limit ? rows.slice(0, limit) : rows;
  const max = Math.max(1, ...rows.map((r) => r.total));
  if (!rows.length) return <p className="px-4 py-6 text-center text-[13px] text-muted-foreground">{empty}</p>;
  return (
    <div className="overflow-x-auto">
      <table className="data-table">
        <thead>
          <tr>
            <th scope="col">{label}</th>
            <th scope="col" className="w-[22%] min-w-20">
              <span className="sr-only">Distribución</span>
            </th>
            <th scope="col" className="num">
              Defecto
            </th>
            <th scope="col" className="num">
              Revisar
            </th>
            <th scope="col" className="num">
              Descart.
            </th>
            <th scope="col" className="num">
              Total
            </th>
          </tr>
        </thead>
        <tbody>
          {shown.map((r) => (
            <tr key={r.key}>
              <td className="whitespace-nowrap">
                {hrefFor ? (
                  <Link href={hrefFor(r.key)} className="text-accent hover:underline">
                    {renderKey ? renderKey(r.key) : r.key}
                  </Link>
                ) : renderKey ? (
                  renderKey(r.key)
                ) : (
                  r.key
                )}
              </td>
              <td className="align-middle">
                <StatusBar counts={r} max={max} />
              </td>
              <td className="num font-medium">{r.defecto}</td>
              <td className="num">{r.revisar}</td>
              <td className="num text-muted-foreground">{r.descartado}</td>
              <td className="num">{r.total}</td>
            </tr>
          ))}
        </tbody>
      </table>
      {limit && rows.length > limit && (
        <p className="border-t border-border px-3 py-2 text-xs text-muted-foreground">
          Se muestran {limit} de {rows.length}.
        </p>
      )}
    </div>
  );
}
