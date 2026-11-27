"use client";

/**
 * Documentación (administrador general): sube una CARPETA (con subcarpetas; no PDF sueltos) a
 * data/subidas/<fecha-hora>-<carpeta>/ (POST /local/upload, en tandas de ≤ 40 MB). El procesado es TRANSPARENTE: se lanza
 * solo (POST /api/run con queue: en cola si ya hay otro en curso) y aquí no se muestra ni se gestiona. Los resultados
 * aparecen a los auditores cuando están listos; el historial queda en la BBDD (tabla jobs).
 */
import { useCallback, useEffect, useRef, useState } from "react";
import { Check, CircleAlert, FileText, FolderOpen, FolderUp, Loader2, RefreshCw, Trash2 } from "lucide-react";
import { startRun } from "@/lib/api";
import { cn } from "@/lib/utils";
import { runOptions } from "@/components/nimbus/new-audit";
import { outlineBtn, primaryBtn } from "@/components/nimbus/ui";
import { Card, Muted, PageHead, delay } from "@/components/admin/ui";

type Upload = { dir: string; files: number; at: string };
type Item = { file: File; path: string };
type Folder = { name: string; items: Item[]; ignored: number };
type Rejected = { name: string; reason: string };

const fmtDate = (iso: string) => new Date(iso).toLocaleString("es-ES", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
const fmtBytes = (n: number) => (n > 1024 * 1024 ? `${(n / 1024 / 1024).toFixed(1).replace(".", ",")} MB` : `${Math.max(1, Math.round(n / 1024))} KB`);
const isPdf = (name: string) => /\.pdf$/i.test(name);

// Tandas de subida: el proxy de Next solo guarda unos MB del cuerpo (next.config.ts: proxyClientMaxBodySize).
const BATCH_BYTES = 40 * 1024 * 1024;
const BATCH_FILES = 100;

function batches(items: Item[]): Item[][] {
  const out: Item[][] = [];
  let cur: Item[] = [];
  let size = 0;
  for (const it of items) {
    if (cur.length && (size + it.file.size > BATCH_BYTES || cur.length >= BATCH_FILES)) {
      out.push(cur);
      cur = [];
      size = 0;
    }
    cur.push(it);
    size += it.file.size;
  }
  if (cur.length) out.push(cur);
  return out;
}

// Carpeta arrastrada: File System Entries API (webkitGetAsEntry), recorrida recursivamente.
/** Añade a «out» los PDF bajo «entry» con su ruta relativa; devuelve cuántos archivos que no son PDF se ignoraron. */
async function walk(entry: FileSystemEntry, out: Item[], prefix = ""): Promise<number> {
  const rel = prefix ? `${prefix}/${entry.name}` : entry.name;
  if (entry.isFile) {
    if (!isPdf(entry.name)) return 1;
    const file = await new Promise<File>((ok, err) => (entry as FileSystemFileEntry).file(ok, err));
    out.push({ file, path: rel });
    return 0;
  }
  if (!entry.isDirectory) return 0;
  const reader = (entry as FileSystemDirectoryEntry).createReader();
  let ignored = 0;
  // readEntries devuelve los hijos por bloques (≈100): se repite hasta que llega vacío.
  for (;;) {
    const chunk = await new Promise<FileSystemEntry[]>((ok, err) => reader.readEntries(ok, err));
    if (!chunk.length) break;
    for (const c of chunk) ignored += await walk(c, out, rel);
  }
  return ignored;
}

/** Archivos → carpeta, si todos cuelgan de una sola carpeta raíz; si no, el mensaje de error. */
function toFolder(items: Item[], ignored: number): Folder | string {
  if (!items.length) return ignored ? "La carpeta no contiene ningún PDF." : "La carpeta está vacía.";
  if (items.some((i) => !i.path.includes("/"))) return "Solo se admiten carpetas, no PDF sueltos.";
  const roots = new Set(items.map((i) => i.path.split("/")[0]));
  if (roots.size !== 1) return "Sube una sola carpeta cada vez.";
  items.sort((a, b) => a.path.localeCompare(b.path, "es"));
  return { name: [...roots][0], items, ignored };
}

export default function Page() {
  const inputRef = useRef<HTMLInputElement | null>(null);
  const [folder, setFolder] = useState<Folder | null>(null);
  const [drag, setDrag] = useState(false);
  const [busy, setBusy] = useState(false);
  const [progress, setProgress] = useState<{ done: number; total: number } | null>(null);
  const [msg, setMsg] = useState<{ tone: "ok" | "bad"; text: string } | null>(null);
  const [uploads, setUploads] = useState<Upload[] | null>(null);

  const loadUploads = useCallback(() => {
    fetch("/local/upload", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : { uploads: [] }))
      .then((j) => setUploads(j.uploads ?? []))
      .catch(() => setUploads([]));
  }, []);
  useEffect(() => loadUploads(), [loadUploads]);

  // Selector de carpetas: atributo no estándar (todos los navegadores actuales lo admiten), React no lo tipa.
  const dirInput = useCallback((el: HTMLInputElement | null) => {
    inputRef.current = el;
    el?.setAttribute("webkitdirectory", "");
    el?.setAttribute("directory", "");
  }, []);

  const choose = (f: Folder | string) => {
    if (typeof f === "string") {
      setFolder(null);
      setMsg({ tone: "bad", text: f });
      return;
    }
    setFolder(f);
    setMsg(f.ignored ? { tone: "bad", text: `${f.ignored} archivo(s) que no son PDF se ignorarán.` } : null);
  };

  const pickInput = (list: FileList | null) => {
    if (!list?.length) return;
    const all = Array.from(list);
    const items = all.filter((f) => isPdf(f.name)).map((file) => ({ file, path: file.webkitRelativePath || file.name }));
    choose(toFolder(items, all.length - items.length));
  };

  const pickDrop = async (dt: DataTransfer) => {
    const entries = Array.from(dt.items)
      .map((i) => i.webkitGetAsEntry?.() ?? null)
      .filter((e): e is FileSystemEntry => !!e);
    if (!entries.length) return choose("Tu navegador no permite arrastrar carpetas: usa «Elegir carpeta».");
    if (entries.some((e) => e.isFile)) return choose("Solo se admiten carpetas, no PDF sueltos. Arrastra la carpeta que los contiene.");
    if (entries.length > 1) return choose("Sube una sola carpeta cada vez.");
    const items: Item[] = [];
    try {
      const ignored = await walk(entries[0], items);
      choose(toFolder(items, ignored));
    } catch {
      choose("No se pudo leer la carpeta.");
    }
  };

  const upload = async () => {
    if (!folder) return;
    setBusy(true);
    setMsg(null);
    const parts = batches(folder.items);
    let dir: string | null = null;
    let accepted = 0;
    const rejected: Rejected[] = [];
    try {
      for (let i = 0; i < parts.length; i++) {
        setProgress({ done: i, total: parts.length });
        const fd = new FormData();
        if (dir) fd.append("dir", dir);
        for (const it of parts[i]) {
          fd.append("files", it.file);
          fd.append("paths", it.path);
        }
        const r = await fetch("/local/upload", { method: "POST", body: fd });
        const j = (await r.json().catch(() => ({}))) as { dir?: string; accepted?: unknown[]; rejected?: Rejected[]; error?: string };
        rejected.push(...(j.rejected ?? []));
        if (!r.ok) {
          // Una tanda sin ningún PDF válido (todos rechazados) no anula las anteriores ni corta las siguientes.
          if (r.status === 400 && j.rejected?.length) continue;
          throw new Error(j.error ?? `No se pudo subir (HTTP ${r.status})`);
        }
        dir = j.dir ?? dir;
        accepted += j.accepted?.length ?? 0;
      }
      setFolder(null);
      loadUploads();
      const rej = rejected.length ? ` Rechazados: ${rejected.map((b) => `${b.name} (${b.reason})`).join(", ")}.` : "";
      if (!dir || !accepted) throw new Error(`Ningún PDF válido en la carpeta.${rej}`);
      // La auditoría (de toda la carpeta) se encola en el servidor: no hay nada que vigilar ni que pulsar.
      const run = await startRun({ ...runOptions("completa", dir), queue: true });
      if (!run.ok) setMsg({ tone: "bad", text: `La carpeta se ha guardado (${accepted} PDF), pero no se pudo poner en marcha su auditoría: ${run.error}${rej}` });
      else setMsg({ tone: rejected.length ? "bad" : "ok", text: `Carpeta «${folder.name}» subida: ${accepted} PDF. Los auditores verán los resultados en cuanto estén listos.${rej}` });
    } catch (e) {
      setMsg({ tone: "bad", text: (e as Error).message });
    }
    setProgress(null);
    setBusy(false);
  };

  const total = folder?.items.reduce((n, i) => n + i.file.size, 0) ?? 0;
  // Resumen por subcarpeta de primer nivel bajo la raíz.
  const groups = folder
    ? Object.entries(
        folder.items.reduce<Record<string, number>>((acc, i) => {
          const parts = i.path.split("/");
          const k = parts.length > 2 ? parts[1] : "(raíz)";
          acc[k] = (acc[k] ?? 0) + 1;
          return acc;
        }, {}),
      )
    : [];

  return (
    <>
      <PageHead
        eyebrow="Documentación"
        title="Subir documentación"
        subtitle="Sube la carpeta de documentación de la organización, con sus subcarpetas. No hay que hacer nada más: los auditores reciben los hallazgos en cuanto están listos."
      />

      <div className="grid items-start gap-5 lg:grid-cols-[minmax(0,1fr)_380px]">
        <div className="flex min-w-0 flex-col gap-5">
          <Card title="Nueva carga" icon={FolderUp} style={delay(40)}>
            <div
              onDragOver={(e) => {
                e.preventDefault();
                setDrag(true);
              }}
              onDragLeave={() => setDrag(false)}
              onDrop={(e) => {
                e.preventDefault();
                setDrag(false);
                if (!busy) void pickDrop(e.dataTransfer);
              }}
              className={cn("flex flex-col items-center rounded-2xl border-2 border-dashed px-6 py-10 text-center transition-colors", drag ? "border-ring bg-accent-soft" : "border-border-strong bg-[#fafbfd]")}
            >
              <span className="grid size-14 place-items-center rounded-full bg-white text-accent shadow-[0_2px_8px_rgba(0,32,91,0.12)]" aria-hidden>
                <FolderUp className="size-6" />
              </span>
              <p className="mt-4 text-[16px] font-semibold text-foreground">Arrastra aquí la carpeta</p>
              <p className="mt-1 max-w-md text-[13.5px] text-muted-foreground">
                Una carpeta con los PDF (especificaciones, políticas, procedimientos, registros…) y sus subcarpetas. No se admiten PDF sueltos. Máximo 50 MB por archivo.
              </p>
              <button onClick={() => inputRef.current?.click()} disabled={busy} className={cn(outlineBtn, "mt-5 py-2")}>
                Elegir carpeta
              </button>
              <input
                ref={dirInput}
                type="file"
                multiple
                hidden
                onChange={(e) => {
                  pickInput(e.target.files);
                  e.target.value = "";
                }}
              />
            </div>

            {folder && (
              <div className="mt-4">
                <div className="mb-3 flex items-center gap-3 rounded-2xl border border-border px-4 py-3">
                  <FolderOpen className="size-5 shrink-0 text-accent" aria-hidden />
                  <span className="min-w-0 flex-1">
                    <span className="block truncate text-[14.5px] font-semibold text-foreground">{folder.name}</span>
                    <span className="block text-[12.5px] text-subtle">
                      {groups.length === 1 && groups[0][0] === "(raíz)" ? `${folder.items.length} PDF` : groups.map(([k, n]) => `${k} (${n})`).join(" · ")}
                    </span>
                  </span>
                  <button
                    onClick={() => {
                      setFolder(null);
                      setMsg(null);
                    }}
                    disabled={busy}
                    className="grid size-8 cursor-pointer place-items-center rounded-full text-subtle hover:bg-bad-bg hover:text-bad"
                    aria-label="Quitar carpeta"
                  >
                    <Trash2 className="size-4" />
                  </button>
                </div>
                <ul className="max-h-56 divide-y divide-border overflow-y-auto rounded-2xl border border-border">
                  {folder.items.map((it) => (
                    <li key={it.path} className="flex items-center gap-3 px-4 py-2 text-[13.5px]">
                      <FileText className="size-4 shrink-0 text-steel" aria-hidden />
                      <span className="min-w-0 flex-1 truncate font-mono text-[12.5px]" title={it.path}>
                        {it.path.slice(folder.name.length + 1)}
                      </span>
                      <span className="shrink-0 text-[13px] text-subtle tabular">{fmtBytes(it.file.size)}</span>
                    </li>
                  ))}
                </ul>
                <div className="mt-4 flex flex-wrap items-center gap-3">
                  <button onClick={() => void upload()} disabled={busy} className={primaryBtn}>
                    {busy ? <Loader2 className="animate-spin" aria-hidden /> : <FolderUp aria-hidden />}
                    {progress && progress.total > 1 ? `Subiendo ${progress.done + 1}/${progress.total}…` : `Subir carpeta (${folder.items.length} PDF)`}
                  </button>
                  <span className="text-[13.5px] text-muted-foreground tabular">{fmtBytes(total)} en total</span>
                </div>
              </div>
            )}

            {msg && (
              <p role={msg.tone === "bad" ? "alert" : "status"} className={cn("mt-4 flex items-start gap-2 rounded-xl px-4 py-3 text-[14px]", msg.tone === "ok" ? "bg-ok-bg text-ok" : "bg-bad-bg text-bad")}>
                {msg.tone === "ok" ? <Check className="mt-0.5 size-4 shrink-0" aria-hidden /> : <CircleAlert className="mt-0.5 size-4 shrink-0" aria-hidden />}
                <span className="break-all">{msg.text}</span>
              </p>
            )}
          </Card>
        </div>

        <aside className="flex flex-col gap-5">
          <Card
            title="Cargas anteriores"
            icon={FolderOpen}
            style={delay(100)}
            aside={
              <button onClick={loadUploads} className="grid size-9 cursor-pointer place-items-center rounded-full text-accent hover:bg-accent-soft" aria-label="Actualizar" title="Actualizar">
                <RefreshCw className="size-4" />
              </button>
            }
          >
            {!uploads ? (
              <Muted>Cargando…</Muted>
            ) : uploads.length === 0 ? (
              <Muted>Aún no se ha subido documentación desde aquí.</Muted>
            ) : (
              <ul className="divide-y divide-border">
                {uploads.map((u) => (
                  <li key={u.dir} className="flex items-center gap-3 py-3">
                    <FolderOpen className="size-4 shrink-0 text-steel" aria-hidden />
                    <span className="min-w-0 flex-1">
                      <span className="block truncate font-mono text-[12.5px] text-foreground">{u.dir.replace("data/subidas/", "")}</span>
                      <span className="block text-[12.5px] text-subtle">
                        {u.files} PDF · {fmtDate(u.at)}
                      </span>
                    </span>
                  </li>
                ))}
              </ul>
            )}
          </Card>
        </aside>
      </div>
    </>
  );
}
