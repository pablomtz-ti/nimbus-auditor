/**
 * Dónde está, sobre el PDF, la evidencia de un hallazgo. Usa SOLO las coordenadas que devolvió Azure
 * Document Intelligence (polígonos en pulgadas de líneas, párrafos y celdas), cacheadas en .cache/di/.
 * Orden de búsqueda (el primero que encuentra gana):
 *   1. fila de tabla cuya celda es exactamente un identificador del hallazgo (VUL-2026-071…);
 *   2. líneas de texto que forman la cita literal;
 *   3. líneas que contienen el identificador como palabra completa;
 *   4. si la ubicación nombra una tabla («Tabla 1 (falta E-1033)»), la tabla entera (bbox del extractor).
 * Si nada coincide, no se devuelve ninguna posición (la interfaz lo dice; nunca se inventa).
 */
import { readFile, readdir } from "node:fs/promises";
import path from "node:path";
import { ROOT, readRecordText, type LocalSrc } from "./local-files";

const DI = path.join(ROOT, ".cache", "di");
const diCache = new Map<string, Promise<unknown | null>>();

/** Respuesta en bruto de Azure Document Intelligence cacheada por extraction/ (.cache/di/<sha256>-*.json). */
function readDiCache(sha: string): Promise<unknown | null> {
  if (!/^[0-9a-f]{64}$/.test(sha)) return Promise.resolve(null);
  let p = diCache.get(sha);
  if (!p) {
    p = (async () => {
      try {
        const name = (await readdir(DI)).find((n) => n.startsWith(sha + "-") && n.endsWith(".json"));
        return name ? JSON.parse(await readFile(path.join(DI, name), "utf8")) : null;
      } catch {
        return null;
      }
    })();
    if (diCache.size > 24) diCache.delete(diCache.keys().next().value!);
    diCache.set(sha, p);
  }
  return p;
}

type Region = { pageNumber: number; polygon: number[] };
type DiPage = { pageNumber: number; width: number; height: number; unit: string; lines?: { content: string; polygon: number[] }[]; words?: { content: string; polygon: number[] }[] };
type DiCell = { rowIndex: number; columnIndex: number; content: string; boundingRegions?: Region[] };
type DiResult = { pages: DiPage[]; tables?: { cells: DiCell[] }[]; paragraphs?: { content: string; boundingRegions?: Region[] }[] };

/** Caja envolvente (x0..y1) y, si se conoce, el contorno real `poly` (x,y,x,y… en pulgadas) que sigue la inclinación del escaneo. */
export type Box = { x0: number; y0: number; x1: number; y1: number; poly?: number[] };
export type BoxResult = {
  page: number;
  width: number;
  height: number;
  unit: string;
  boxes: Box[];
  method: "fila de tabla" | "cita literal" | "identificador" | "tabla completa";
  detail: string;
};

const norm = (s: string) => s.replace(/\s+/g, " ").trim().toLowerCase();
const WORD = /[a-z0-9-]/i;

function bboxOf(pts: number[]): Box {
  const xs = pts.filter((_, i) => i % 2 === 0);
  const ys = pts.filter((_, i) => i % 2 === 1);
  return { x0: Math.min(...xs), y0: Math.min(...ys), x1: Math.max(...xs), y1: Math.max(...ys), poly: pts };
}
/** Caja de un polígono de DI: conserva el polígono (inclinado en páginas escaneadas torcidas), no su rectángulo envolvente. */
function polyBox(p: number[]): Box {
  return bboxOf(p);
}
const pointsOf = (b: Box): number[] => b.poly ?? [b.x0, b.y0, b.x1, b.y0, b.x1, b.y1, b.x0, b.y1];
/**
 * Un único rectángulo girado que contiene todas las cajas. El giro sale de la inclinación de las propias
 * líneas de DI (borde superior de cada polígono), así que en un escaneo torcido el recuadro sigue el texto
 * y queda con esquinas rectas en vez de formas raras.
 */
function union(bs: Box[]): Box {
  let sx = 0;
  let sy = 0;
  for (const b of bs) {
    if (b.poly && b.poly.length >= 4) {
      sx += b.poly[2] - b.poly[0];
      sy += b.poly[3] - b.poly[1];
    }
  }
  const ang = sx || sy ? Math.atan2(sy, sx) : 0;
  const c = Math.cos(ang);
  const sn = Math.sin(ang);
  let u0 = Infinity;
  let v0 = Infinity;
  let u1 = -Infinity;
  let v1 = -Infinity;
  for (const b of bs) {
    const p = pointsOf(b);
    for (let i = 0; i + 1 < p.length; i += 2) {
      const u = p[i] * c + p[i + 1] * sn;
      const v = -p[i] * sn + p[i + 1] * c;
      u0 = Math.min(u0, u);
      u1 = Math.max(u1, u);
      v0 = Math.min(v0, v);
      v1 = Math.max(v1, v);
    }
  }
  const back = (u: number, v: number) => [u * c - v * sn, u * sn + v * c];
  return bboxOf([...back(u0, v0), ...back(u1, v0), ...back(u1, v1), ...back(u0, v1)]);
}
/**
 * Junta las cajas que se tocan o están en la misma columna y casi pegadas (líneas consecutivas de una misma
 * celda o párrafo), para que no se dibujen recuadros que se pisan entre sí.
 */
function mergeBoxes(bs: Box[]): Box[] {
  const groups: Box[][] = [];
  for (const b of [...bs].sort((x, y) => x.y0 + x.y1 - (y.y0 + y.y1))) {
    const g = groups.find((gr) =>
      gr.some((o) => {
        const ox = Math.min(o.x1, b.x1) - Math.max(o.x0, b.x0);
        const gap = Math.max(o.y0, b.y0) - Math.min(o.y1, b.y1);
        const h = Math.min(o.y1 - o.y0, b.y1 - b.y0);
        return ox > 0 && gap <= h * 0.8;
      }),
    );
    if (g) g.push(b);
    else groups.push([b]);
  }
  return groups.map((g) => (g.length === 1 ? g[0] : union(g)));
}
function hasWord(text: string, key: string): boolean {
  for (let i = text.indexOf(key); i >= 0; i = text.indexOf(key, i + 1)) {
    if (!WORD.test(text[i - 1] ?? "") && !WORD.test(text[i + key.length] ?? "")) return true;
  }
  return false;
}
/** Páginas a probar: primero la indicada por el hallazgo, luego el resto. */
const pageOrder = (pages: DiPage[], hint: number | null) => {
  const all = pages.map((p) => p.pageNumber);
  return hint && all.includes(hint) ? [hint, ...all.filter((n) => n !== hint)] : all;
};

const compact = (s: string) => s.replace(/\s+/g, "").toLowerCase();

/**
 * Filas cuya celda es exactamente una clave (comparando sin espacios: DI parte «RFC-2026-127» en dos líneas
 * si la columna es estrecha). Si hay varias, gana la que contiene más fragmentos de la cita; luego la página.
 */
function byRow(r: DiResult, keys: string[], quote: string, order: number[]): { page: number; boxes: Box[]; detail: string } | null {
  const kc = keys.map(compact);
  const parts = quote
    .split(/\||→/)
    .map((x) => compact(x.replace(/^(última prueba|solicitante|aprobador|aprobación|hasta|nivel|residual)\s+/i, "")))
    .filter((x) => x.length >= 2);
  const found: { page: number; boxes: Box[]; detail: string; score: number }[] = [];
  for (const t of r.tables ?? []) {
    for (const c of t.cells) {
      const i = kc.indexOf(compact(c.content));
      if (i < 0 || !c.boundingRegions?.length) continue;
      const page = c.boundingRegions[0].pageNumber;
      const row = t.cells.filter((x) => x.rowIndex === c.rowIndex && x.boundingRegions?.some((g) => g.pageNumber === page));
      const boxes = row.flatMap((x) => (x.boundingRegions ?? []).filter((g) => g.pageNumber === page).map((g) => polyBox(g.polygon)));
      const text = compact(row.map((x) => x.content).join(" "));
      if (boxes.length) found.push({ page, boxes: [union(boxes)], detail: `fila ${keys[i]}`, score: parts.filter((p) => text.includes(p)).length });
    }
  }
  if (!found.length) return null;
  const rank = (p: number) => (order.indexOf(p) < 0 ? 999 : order.indexOf(p));
  found.sort((x, y) => y.score - x.score || rank(x.page) - rank(y.page));
  const { score: _s, ...best } = found[0];
  return best;
}

/** Palabras de DI dentro de la caja de una línea, en orden de lectura. */
function wordsIn(pg: DiPage, line: Box): { content: string; box: Box }[] {
  return (pg.words ?? [])
    .map((w) => ({ content: w.content, box: polyBox(w.polygon) }))
    .filter((w) => {
      const cy = (w.box.y0 + w.box.y1) / 2;
      return cy >= line.y0 && cy <= line.y1 && w.box.x0 >= line.x0 - 0.05 && w.box.x1 <= line.x1 + 0.05;
    })
    .sort((x, y) => x.box.x0 - y.box.x0);
}

/**
 * Líneas que forman la cita. Las líneas completas dentro de la cita se marcan enteras; la línea anterior o
 * posterior que solo la empieza o la termina («corporativas. Tipo: …») se marca solo en las palabras de la cita.
 */
function byQuote(r: DiResult, quote: string, order: number[]): { page: number; boxes: Box[]; detail: string } | null {
  const q = norm(quote);
  if (q.length < 12) return null;
  for (const n of order) {
    const pg = r.pages.find((p) => p.pageNumber === n);
    const lines = pg?.lines ?? [];
    const idx = lines
      .map((l, i) => {
        const t = norm(l.content);
        return (t.length >= 12 && q.includes(t)) || (t.length >= q.length && t.includes(q)) ? i : -1;
      })
      .filter((i) => i >= 0);
    if (!pg || !idx.length) continue;
    const boxes = idx.map((i) => polyBox(lines[i].polygon));
    const partial = (i: number, fromStart: boolean) => {
      const l = lines[i];
      if (!l) return;
      const lb = polyBox(l.polygon);
      const ws = wordsIn(pg, lb);
      for (let k = ws.length; k >= 1; k--) {
        const part = fromStart ? ws.slice(0, k) : ws.slice(ws.length - k);
        const txt = norm(part.map((w) => w.content).join(" "));
        if (txt.length >= 5 && (fromStart ? q.endsWith(txt) : q.startsWith(txt))) {
          boxes.push(union(part.map((w) => w.box)));
          return;
        }
      }
    };
    partial(idx[idx.length - 1] + 1, true);
    partial(idx[0] - 1, false);
    return { page: n, boxes: mergeBoxes(boxes), detail: "cita literal" };
  }
  return null;
}

function byKey(r: DiResult, keys: string[], order: number[]): { page: number; boxes: Box[]; detail: string } | null {
  for (const key of keys) {
    for (const n of order) {
      const lines = r.pages.find((p) => p.pageNumber === n)?.lines ?? [];
      const hits = lines.filter((l) => hasWord(l.content, key)).slice(0, 3);
      if (hits.length) return { page: n, boxes: mergeBoxes(hits.map((l) => polyBox(l.polygon))), detail: key };
    }
  }
  return null;
}

export async function locateBoxes(
  code: string,
  q: { keys: string[]; quote: string; page: number | null; canal: string; ubicacion: string },
  src: LocalSrc = "local",
): Promise<BoxResult | { error: string }> {
  const txt = await readRecordText(code, src);
  if (!txt) return { error: `No hay extracción de ${code}.` };
  let sha: unknown;
  let tables: { table_ref?: string; bbox?: { page: number; x0: number; y0: number; x1: number; y1: number } | null }[] = [];
  try {
    const rec = JSON.parse(txt);
    sha = rec.sha256;
    tables = Array.isArray(rec.tables) ? rec.tables : [];
  } catch {
    return { error: "Extracción ilegible." };
  }
  const r = (typeof sha === "string" ? await readDiCache(sha) : null) as DiResult | null;
  if (!r?.pages?.length) return { error: "No está la respuesta de Document Intelligence de este PDF en .cache/di/." };

  const order = pageOrder(r.pages, q.page);
  // Un identificador al inicio de una cita tabular («VUL-2026-071 | Crítica | …») también vale como clave de fila.
  const first = q.quote.split("|")[0]?.trim();
  const all = [...new Set([...q.keys, ...(first && first.length <= 40 ? [first] : [])])].filter((k) => !/^(tabla|figura|§)/i.test(k));
  // Identificadores con cifras (VUL-2026-071) valen para todo; los códigos cortos (TLM, SUS) solo como celda de fila.
  const keys = all.filter((k) => /\d/.test(k));
  const rowKeys = [...new Set([...all.filter((k) => /\d/.test(k) || /^[A-ZÁÉÍÓÚÑ]{2,8}$/.test(k)), ...(first && first.length <= 40 ? [first] : [])])];
  const tabular = q.canal === "tabla" || q.quote.includes("|");

  const attempts: [BoxResult["method"], () => ReturnType<typeof byRow>][] = tabular
    ? [["fila de tabla", () => byRow(r, rowKeys, q.quote, order)], ["cita literal", () => byQuote(r, q.quote, order)], ["identificador", () => byKey(r, keys, order)]]
    : [["cita literal", () => byQuote(r, q.quote, order)], ["fila de tabla", () => byRow(r, rowKeys, q.quote, order)], ["identificador", () => byKey(r, keys, order)]];
  for (const [method, run] of attempts) {
    const hit = run();
    if (hit) {
      const pg = r.pages.find((p) => p.pageNumber === hit.page)!;
      return { page: hit.page, width: pg.width, height: pg.height, unit: pg.unit, boxes: hit.boxes, method, detail: hit.detail };
    }
  }
  const ref = /Tabla \d+/.exec(q.ubicacion)?.[0];
  const t = ref ? tables.find((x) => x.table_ref === ref && x.bbox) : undefined;
  const pg = t?.bbox ? r.pages.find((p) => p.pageNumber === t.bbox!.page) : undefined;
  if (t?.bbox && pg) {
    const { x0, y0, x1, y1 } = t.bbox;
    return { page: pg.pageNumber, width: pg.width, height: pg.height, unit: pg.unit, boxes: [{ x0, y0, x1, y1 }], method: "tabla completa", detail: ref! };
  }
  return { error: "Document Intelligence no tiene ningún elemento que coincida con la evidencia." };
}
