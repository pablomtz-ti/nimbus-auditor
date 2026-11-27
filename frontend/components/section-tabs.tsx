"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import type { ReactNode } from "react";
import type { LucideIcon } from "lucide-react";
import { cn } from "@/lib/utils";

export type SectionTab = { id: string; label: string; hint: string; icon: LucideIcon; render: () => ReactNode };

/** Pestañas de sección enlazables (?tab=…): se pueden compartir y el botón «atrás» funciona. */
export function SectionTabs({ base, tabs }: { base: string; tabs: SectionTab[] }) {
  const params = useSearchParams();
  const current = tabs.find((t) => t.id === params.get("tab")) ?? tabs[0];
  return (
    <>
      <div role="tablist" aria-label="Apartados" className="mb-10 flex gap-6 overflow-x-auto border-b border-border sm:gap-0">
        {tabs.map(({ id, label, hint, icon: Icon }) => {
          const active = current.id === id;
          return (
            <Link
              key={id}
              role="tab"
              aria-selected={active}
              href={`${base}?tab=${id}`}
              scroll={false}
              className={cn(
                "-mb-px flex shrink-0 items-start gap-3 border-b-2 pb-4 pt-1 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring sm:flex-1 sm:px-4",
                active ? "border-b-primary" : "border-b-transparent hover:border-b-border-strong",
              )}
            >
              <Icon className={cn("mt-0.5 size-5 shrink-0", active ? "text-primary" : "text-subtle")} aria-hidden />
              <span>
                <span className={cn("block text-[15px] font-semibold", active ? "text-primary" : "text-foreground")}>{label}</span>
                <span className="hidden text-[13px] text-muted-foreground sm:block">{hint}</span>
              </span>
            </Link>
          );
        })}
      </div>
      <div role="tabpanel" aria-label={current.label}>
        {current.render()}
      </div>
    </>
  );
}
