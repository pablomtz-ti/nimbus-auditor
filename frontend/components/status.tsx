/*
 * Todas las etiquetas de estado de la aplicación. Verde / ámbar / rojo solo aquí,
 * y siempre con icono + texto (nunca solo color).
 */
import {
  AlertOctagon,
  CheckCircle2,
  CircleDashed,
  CircleDot,
  CircleHelp,
  HelpCircle,
  Loader2,
  MinusCircle,
  TriangleAlert,
  XCircle,
} from "lucide-react";
import { Badge } from "@/components/ui/primitives";
import { STATUS_LABEL, VERDICT_LABEL, type Finding, type Status } from "@/lib/schema";
import { LEVEL_LABEL, type Level } from "@/lib/pipeline-model";
import type { PhaseState } from "@/lib/log-progress";
import { cn } from "@/lib/utils";

/**
 * Color por estado para barras de recuento (siempre con leyenda y cifras).
 * Defecto = rojo 185 C, revisar = naranja 021 C (highlight Airbus), descartado = 5445 C (gris azulado).
 */
export const STATUS_BAR: Record<Status, string> = {
  defecto: "#e4002b",
  revisar: "#fe5000",
  descartado: "#b7c9d3",
};

const STATUS_VARIANT = { defecto: "bad", revisar: "warn", descartado: "muted" } as const;
const STATUS_ICON = { defecto: AlertOctagon, revisar: CircleHelp, descartado: MinusCircle } as const;

export function StatusBadge({ status, className }: { status: Status; className?: string }) {
  const Icon = STATUS_ICON[status];
  return (
    <Badge variant={STATUS_VARIANT[status]} className={className}>
      <Icon aria-hidden />
      {STATUS_LABEL[status]}
    </Badge>
  );
}

export function VerdictBadge({ verdict }: { verdict: Finding["verifier_verdict"] }) {
  const map = {
    confirmado: { Icon: CheckCircle2, v: "ok" },
    refutado: { Icon: XCircle, v: "bad" },
    no_verificado: { Icon: CircleDashed, v: "muted" },
  } as const;
  const { Icon, v } = map[verdict];
  return (
    <Badge variant={v}>
      <Icon aria-hidden />
      {VERDICT_LABEL[verdict]}
    </Badge>
  );
}

export function LevelBadge({ level }: { level: Level }) {
  const map = {
    implementado: { Icon: CheckCircle2, v: "ok" },
    parcial: { Icon: CircleDot, v: "navy" },
    no_conectado: { Icon: CircleDashed, v: "muted" },
    pendiente: { Icon: MinusCircle, v: "warn" },
  } as const;
  const { Icon, v } = map[level];
  return (
    <Badge variant={v}>
      <Icon aria-hidden />
      {LEVEL_LABEL[level]}
    </Badge>
  );
}

const PHASE_UI: Record<PhaseState, { label: string; Icon: typeof CheckCircle2; v: "ok" | "bad" | "muted" | "navy" }> = {
  pendiente: { label: "Pendiente", Icon: CircleDashed, v: "muted" },
  en_curso: { label: "En curso", Icon: Loader2, v: "navy" },
  completada: { label: "Completada", Icon: CheckCircle2, v: "ok" },
  error: { label: "Interrumpida", Icon: XCircle, v: "bad" },
  desconocido: { label: "Sin dato en el log", Icon: HelpCircle, v: "muted" },
};

export function PhaseBadge({ state }: { state: PhaseState }) {
  const { label, Icon, v } = PHASE_UI[state];
  return (
    <Badge variant={v}>
      <Icon aria-hidden className={cn(state === "en_curso" && "animate-spin")} />
      {label}
    </Badge>
  );
}

export function VigenciaBadge({ vigente, estado }: { vigente: boolean | null | undefined; estado?: string | null }) {
  if (vigente === true)
    return (
      <Badge variant="ok">
        <CheckCircle2 aria-hidden /> {estado || "Vigente"}
      </Badge>
    );
  if (vigente === false)
    return (
      <Badge variant="bad">
        <TriangleAlert aria-hidden /> {estado || "No vigente"}
      </Badge>
    );
  return (
    <Badge variant="muted">
      <HelpCircle aria-hidden /> Sin dato
    </Badge>
  );
}

/** Barra horizontal apilada por estado (defecto / revisar / descartado). Sin ejes: es un apoyo a la cifra. */
export function StatusBar({ counts, max }: { counts: Record<Status, number>; max: number }) {
  const parts: Status[] = ["defecto", "revisar", "descartado"];
  return (
    <div className="flex h-1.5 w-full overflow-hidden rounded-full bg-muted" aria-hidden>
      {parts.map((s) =>
        counts[s] ? <div key={s} style={{ width: `${(counts[s] / Math.max(1, max)) * 100}%`, background: STATUS_BAR[s] }} className="h-full border-r-2 border-card last:border-r-0" /> : null,
      )}
    </div>
  );
}

export function StatusLegend() {
  return (
    <ul className="flex flex-wrap gap-x-4 gap-y-1 text-[12.5px] text-muted-foreground" aria-label="Leyenda">
      {(["defecto", "revisar", "descartado"] as const).map((s) => (
        <li key={s} className="flex items-center gap-1.5">
          <span className="inline-block size-2.5 rounded-full" style={{ background: STATUS_BAR[s] }} aria-hidden />
          {STATUS_LABEL[s]}
        </li>
      ))}
    </ul>
  );
}
