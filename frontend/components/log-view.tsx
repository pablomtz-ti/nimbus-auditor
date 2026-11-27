"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { cn } from "@/lib/utils";

/** Formato de logging de run_audit.py: "%(asctime)s %(levelname)s %(message)s". */
const LEVEL_RE = /^\d{4}-\d{2}-\d{2} [\d:,]+ (DEBUG|INFO|WARNING|ERROR|CRITICAL) /;

type Lvl = "DEBUG" | "INFO" | "WARNING" | "ERROR" | "OTHER";
type Line = { text: string; level: Lvl; head: boolean };

/** Las líneas sin cabecera (tracebacks) heredan el nivel de la línea que las origina. */
function parse(log: string): Line[] {
  const out: Line[] = [];
  for (const text of log.split("\n")) {
    const m = LEVEL_RE.exec(text);
    const raw = m?.[1];
    const level: Lvl = raw === "CRITICAL" ? "ERROR" : (raw as Lvl | undefined) ?? (out.length ? out[out.length - 1].level : "OTHER");
    out.push({ text, level, head: !!m });
  }
  return out;
}

type Filter = "all" | "issues" | "errors";

export function LogView({ log, placeholder }: { log: string; placeholder: string }) {
  const [filter, setFilter] = useState<Filter>("all");
  const ref = useRef<HTMLPreElement>(null);
  const lines = useMemo(() => parse(log), [log]);
  const count = (l: Lvl) => lines.filter((x) => x.head && x.level === l).length;
  const n = { info: count("INFO") + count("DEBUG"), warn: count("WARNING"), err: count("ERROR") };
  const shown = lines.filter((l) => filter === "all" || (filter === "errors" ? l.level === "ERROR" : l.level === "WARNING" || l.level === "ERROR"));

  useEffect(() => {
    if (ref.current && filter === "all") ref.current.scrollTop = ref.current.scrollHeight;
  }, [log, filter]);

  const tabs: [Filter, string][] = [
    ["all", `Todo · ${n.info} info`],
    ["issues", `Advertencias y errores · ${n.warn + n.err}`],
    ["errors", `Errores · ${n.err}`],
  ];

  return (
    <div className="flex min-h-0 flex-1 flex-col">
      <div className="flex flex-wrap items-center gap-1 border-b border-border px-4 py-2" role="tablist" aria-label="Nivel del log">
        {tabs.map(([v, label]) => (
          <button
            key={v}
            role="tab"
            aria-selected={filter === v}
            disabled={!log}
            onClick={() => setFilter(v)}
            className={cn(
              "cursor-pointer rounded-[3px] px-2.5 py-1 text-[13px] transition-colors disabled:cursor-default disabled:opacity-50",
              filter === v ? "bg-accent-soft font-semibold text-primary" : "text-muted-foreground hover:text-foreground",
            )}
          >
            {label}
          </button>
        ))}
        <span className="ml-auto flex gap-3 text-[12px] text-muted-foreground">
          <span className="flex items-center gap-1">
            <span className="size-2 rounded-full bg-ind-warn" aria-hidden /> WARNING
          </span>
          <span className="flex items-center gap-1">
            <span className="size-2 rounded-full bg-ind-bad" aria-hidden /> ERROR
          </span>
        </span>
      </div>
      <pre
        ref={ref}
        aria-live="off"
        className="min-h-[300px] flex-1 overflow-auto whitespace-pre-wrap break-words bg-[#fafbfd] py-2 font-mono text-[12.5px] leading-[1.65] text-foreground xl:max-h-[460px]"
      >
        {log
          ? shown.map((l, i) => (
              <span
                key={i}
                className={cn(
                  "block border-l-[3px] border-transparent px-4",
                  l.level === "WARNING" && "border-l-ind-warn bg-warn-bg text-warn",
                  l.level === "ERROR" && "border-l-ind-bad bg-bad-bg text-bad",
                  l.level === "DEBUG" && "text-subtle",
                )}
              >
                {l.text || " "}
              </span>
            ))
          : <span className="block px-4 text-muted-foreground">{placeholder}</span>}
        {log && filter !== "all" && !shown.length && <span className="block px-4 text-subtle">Sin líneas de este nivel.</span>}
      </pre>
    </div>
  );
}
