"use client";

import Link from "next/link";
import { Play } from "lucide-react";
import { PageHeader } from "@/components/data-gate";
import { Button } from "@/components/ui/primitives";
import { PipelineView } from "@/components/views/pipeline-view";

export default function Page() {
  return (
    <>
      <PageHeader
        eyebrow="Proceso"
        title="Cómo se audita un documento"
        description="Seis fases, de la extracción del PDF a la generación de resultados. Cada fase indica qué está implementado en el código y qué se ejecutó realmente en la última auditoría."
        actions={
          <Button asChild variant="outline">
            <Link href="/auditoria">
              <Play aria-hidden /> Nueva auditoría
            </Link>
          </Button>
        }
      />
      <PipelineView />
    </>
  );
}
