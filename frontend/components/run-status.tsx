"use client";

import { CheckCircle2, CircleDashed, Loader2, PlugZap, XCircle } from "lucide-react";
import { Badge } from "@/components/ui/primitives";
import { useData } from "@/lib/data-context";

/** Estado de la última ejecución lanzada desde la web (/api/status; historial en la tabla jobs de la BBDD). */
export function RunStatusBadge() {
  const { status, statusError } = useData();
  if (statusError)
    return (
      <Badge variant="muted">
        <PlugZap aria-hidden /> Servidor local no disponible
      </Badge>
    );
  if (!status) return <Badge variant="muted">Consultando…</Badge>;
  if (status.running)
    return (
      <Badge variant="navy">
        <Loader2 className="animate-spin" aria-hidden /> En curso · {Math.round(status.elapsed ?? 0)} s
      </Badge>
    );
  if (status.rc === null)
    return (
      <Badge variant="muted">
        <CircleDashed aria-hidden /> Sin ejecuciones desde que arrancó el servidor
      </Badge>
    );
  return status.rc === 0 ? (
    <Badge variant="ok">
      <CheckCircle2 aria-hidden /> Terminada correctamente
    </Badge>
  ) : (
    <Badge variant="bad">
      <XCircle aria-hidden /> Terminada con código {status.rc}
    </Badge>
  );
}
