"use client";

import { Suspense } from "react";
import { BookOpenText, FileSearch, Files } from "lucide-react";
import { PageHeader } from "@/components/data-gate";
import { SectionTabs } from "@/components/section-tabs";
import { DocumentosView } from "@/components/views/documentos-view";
import { ReferenciasView } from "@/components/views/referencias-view";
import { ExtraccionView } from "@/components/views/extraccion-view";
import { PdfDropzone } from "@/components/pdf-dropzone";
import { useSession } from "@/lib/session";

export default function Page() {
  const { can } = useSession();
  return (
    <>
      <PageHeader
        eyebrow="Documentación"
        title="Documentos y fuentes de referencia"
        description="Los documentos técnicos auditados, la normativa contra la que se comparan y lo que el extractor leyó de cada PDF."
      />
      <Suspense>
        <SectionTabs
          base="/documentacion"
          tabs={[
            { id: "documentos", label: "Documentos auditados", hint: "Estado, puntos y vigencia", icon: Files, render: () => <DocumentosView /> },
            { id: "referencias", label: "Referencias normativas", hint: "Part-IS, estándar y lista maestra", icon: BookOpenText, render: () => <ReferenciasView /> },
            {
              id: "extraccion",
              label: "Extracción y PDF",
              hint: "Texto extraído y archivos originales",
              icon: FileSearch,
              render: () => (
                <div className="flex flex-col gap-8">
                  <ExtraccionView />
                  {can.launch && <PdfDropzone />}
                </div>
              ),
            },
          ]}
        />
      </Suspense>
    </>
  );
}
