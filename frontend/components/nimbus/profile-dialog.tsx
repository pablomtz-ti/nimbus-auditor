"use client";

/**
 * «Mi perfil»: ventana centrada (mismo estilo que «Nueva auditoría») con el rol, el usuario, qué permite el rol y
 * «Cerrar sesión». Los permisos vienen de /auth/me (lib/session.tsx); quien los aplica de verdad es proxy.ts.
 */
import * as Dialog from "@radix-ui/react-dialog";
import { Check, LogOut, X } from "lucide-react";
import { ROLE_LABEL, useSession, type Permissions } from "@/lib/session";
import { cn } from "@/lib/utils";
import { ghostBtn, primaryBtn } from "./ui";

const ABILITIES: { key: keyof Permissions | null; label: string; detail: string }[] = [
  { key: null, label: "Consultar puntos y documentos", detail: "Incluye descargar respuestas.csv y la revisión humana." },
  { key: "review", label: "Revisar puntos", detail: "Aceptar, rechazar o pedir aclaración de cada punto." },
  { key: "technical", label: "Vista técnica", detail: "Resultados detallados, extracción y proceso de la auditoría." },
  { key: "launch", label: "Subir documentación", detail: "Subir PDF, que el sistema audita automáticamente." },
  { key: "manage", label: "Administración", detail: "Panel de costes y uso, documentación y usuarios." },
];

export function ProfileDialog({ open, onOpenChange }: { open: boolean; onOpenChange: (o: boolean) => void }) {
  const { user, can, logout } = useSession();
  return (
    <Dialog.Root open={open && !!user} onOpenChange={onOpenChange}>
      <Dialog.Portal>
        <Dialog.Overlay className="fade-in fixed inset-0 z-50 bg-primary-deep/50 backdrop-blur-[2px]" />
        <Dialog.Content
          aria-describedby={undefined}
          className="fade-in fixed left-1/2 top-1/2 z-50 max-h-[92dvh] w-[calc(100%-24px)] max-w-[520px] -translate-x-1/2 -translate-y-1/2 overflow-y-auto rounded-[28px] bg-white p-6 shadow-[0_30px_80px_-20px_rgba(0,32,91,0.5)] outline-none sm:p-8"
        >
          {user && (
            <>
              <div className="mb-5 flex items-start justify-between gap-4">
                <div>
                  <p className="eyebrow text-accent">Mi perfil</p>
                  <Dialog.Title className="font-display mt-2 text-[28px] font-medium leading-tight text-primary">{ROLE_LABEL[user.role]}</Dialog.Title>
                  <p className="mt-1 font-mono text-[14px] text-muted-foreground">{user.user}</p>
                </div>
                <Dialog.Close className={cn(ghostBtn, "p-2")} aria-label="Cerrar">
                  <X className="size-5" />
                </Dialog.Close>
              </div>

              <h3 className="border-b border-border pb-2 text-[15px] font-semibold text-primary">Qué puedes hacer</h3>
              <ul>
                {ABILITIES.map(({ key, label, detail }) => {
                  const ok = key === null || can[key];
                  return (
                    <li key={label} className="flex items-start gap-3.5 border-b border-border py-3 last:border-b-0">
                      <span className={cn("mt-0.5 grid size-6 shrink-0 place-items-center rounded-full", ok ? "bg-ok-bg text-[#3f6600]" : "bg-muted text-subtle")}>
                        {ok ? <Check className="size-3.5" strokeWidth={2.75} aria-hidden /> : <X className="size-3.5" strokeWidth={2.75} aria-hidden />}
                      </span>
                      <span className="min-w-0">
                        <span className={cn("block text-[15px] font-medium", ok ? "text-foreground" : "text-muted-foreground")}>
                          {label}
                          <span className="sr-only">{ok ? ": permitido" : ": no incluido en tu rol"}</span>
                        </span>
                        <span className="block text-[13.5px] text-muted-foreground">{detail}</span>
                      </span>
                    </li>
                  );
                })}
              </ul>

              <div className="mt-6 flex flex-wrap items-center justify-between gap-3">
                <p className="text-[13px] text-subtle">La sesión dura 8 horas.</p>
                <button onClick={() => void logout()} className={primaryBtn}>
                  <LogOut aria-hidden /> Cerrar sesión
                </button>
              </div>
            </>
          )}
        </Dialog.Content>
      </Dialog.Portal>
    </Dialog.Root>
  );
}
