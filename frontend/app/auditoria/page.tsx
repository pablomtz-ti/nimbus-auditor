"use client";

import Link from "next/link";
import { ArrowRight } from "lucide-react";
import { PageHeader } from "@/components/data-gate";
import { EjecucionView } from "@/components/views/ejecucion-view";

export default function Page() {
  return (
    <>
      <PageHeader
        eyebrow="Auditoría"
        title="Lanzar y seguir una auditoría"
        description="Elige la documentación, inicia la ejecución y sigue cada fase mientras ocurre. La auditoría corre en el servidor y continúa aunque cierres esta página."
        actions={
          <Link href="/proceso" className="inline-flex items-center gap-1.5 text-[14.5px] font-semibold text-accent hover:underline">
            Ver cómo funciona el proceso <ArrowRight className="size-4" aria-hidden />
          </Link>
        }
      />
      <EjecucionView />
    </>
  );
}
