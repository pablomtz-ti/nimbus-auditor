"use client";

/**
 * Panel del administrador general: coste y uso de los modelos por ejecución (eval/usage.jsonl), calidad en la clave
 * de desarrollo (eval/report.json), hallazgos y tiempos de la última auditoría (audit_traces.json) y tarifas.
 * El coste es una ESTIMACIÓN: tokens × tarifa; las llamadas servidas desde la caché local no se facturan.
 */
import { useMemo, useState } from "react";
import { Activity, BadgeDollarSign, Clock, Coins, Cpu, FileText, Gauge, Layers, RotateCcw, Target, Timer, TriangleAlert } from "lucide-react";
import { useData } from "@/lib/data-context";
import { ENDPOINTS, fmtTokens, fmtUsd, poolLabel, rowCost, runCost, type RunUsage } from "@/lib/admin-model";
import { formatSeconds, cn } from "@/lib/utils";
import { useAdmin } from "@/components/admin/admin-shell";
import { Card, Columns, HBars, Muted, PageHead, StatTile, delay, type BarItem } from "@/components/admin/ui";

const pct = (x: number) => `${Math.round(x * 1000) / 10} %`.replace(".", ",");
const fmtDate = (iso: string) => new Date(iso).toLocaleString("es-ES", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
const ORIGIN: Record<string, string> = { rule: "Reglas deterministas", llm: "Modelos de lenguaje", vision: "Visión (figuras)" };
const CANAL: Record<string, string> = { tabla: "Tablas", prosa: "Prosa", cruzado: "Cruce entre documentos", figura: "Figuras" };

function PricesCard() {
  const { prices, setPrice, resetPrices } = useAdmin();
  const num = (v: string) => (v.trim() === "" ? NaN : Number(v.replace(",", ".")));
  return (
    <Card title="Tarifas" eyebrow="USD por millón de tokens" icon={BadgeDollarSign} id="tarifas" style={delay(320)} aside={
      <button onClick={resetPrices} className="inline-flex cursor-pointer items-center gap-1.5 rounded-full px-3 py-1.5 text-[13.5px] font-medium text-accent hover:bg-accent-soft">
        <RotateCcw className="size-3.5" aria-hidden /> Restablecer
      </button>
    }>
      <div className="-mx-6 overflow-x-auto">
        <table className="data-table">
          <thead>
            <tr>
              <th scope="col" className="!pl-6">Modelo</th>
              <th scope="col">Proveedor</th>
              <th scope="col" className="!text-right">Entrada</th>
              <th scope="col" className="!pr-6 !text-right">Salida</th>
            </tr>
          </thead>
          <tbody>
            {Object.values(ENDPOINTS).map((e) => {
              const p = prices[e.id];
              return (
                <tr key={e.id}>
                  <td className="!pl-6">
                    <span className="block font-medium">{e.label}</span>
                    <span className="block font-mono text-[12px] text-subtle">{e.id}</span>
                  </td>
                  <td className="text-[13.5px]">{e.family}</td>
                  {(["input", "output"] as const).map((k, i) => (
                    <td key={k} className={cn("!text-right", i === 1 && "!pr-6")}>
                      <input
                        key={`${e.id}-${k}-${p?.[k] ?? ""}`}
                        inputMode="decimal"
                        aria-label={`${e.label}: tarifa de ${k === "input" ? "entrada" : "salida"}`}
                        defaultValue={p ? String(p[k]).replace(".", ",") : ""}
                        placeholder="—"
                        onBlur={(ev) => {
                          const v = num(ev.target.value);
                          const other = p?.[k === "input" ? "output" : "input"] ?? 0;
                          if (Number.isNaN(v)) return setPrice(e.id, null);
                          setPrice(e.id, k === "input" ? { input: v, output: other } : { input: other, output: v });
                        }}
                        className="h-9 w-24 rounded-lg border border-border-strong px-2.5 text-right text-[14px] tabular outline-none focus:border-ring focus:ring-2 focus:ring-ring/25"
                      />
                    </td>
                  ))}
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
      <Muted>
        Claude: tarifa oficial de Anthropic, la misma en Microsoft Foundry. GPT y embeddings: introduce la tarifa de vuestro contrato de Azure; sin ella, esas
        llamadas no suman al coste. Se guarda en la base de datos de la plataforma.
      </Muted>
    </Card>
  );
}

export default function Page() {
  const { trace } = useData();
  const { runs, report, error, prices } = useAdmin();
  const [sel, setSel] = useState<string | null>(null);

  const run: RunUsage | undefined = useMemo(() => {
    if (!runs?.length) return undefined;
    return runs.find((r) => r.run_id === sel) ?? runs.find((r) => r.run_id === trace?.run_id) ?? runs[0];
  }, [runs, sel, trace?.run_id]);
  const isTraceRun = !!trace && run?.run_id === trace.run_id;

  const cost = run ? runCost(run, prices) : null;
  const tokensIn = run?.rows.reduce((n, r) => n + r.tokens_in, 0) ?? 0;
  const tokensOut = run?.rows.reduce((n, r) => n + r.tokens_out, 0) ?? 0;
  const cached = run?.rows.reduce((n, r) => n + r.cached, 0) ?? 0;

  // coste por modelo
  const byModel: BarItem[] = useMemo(() => {
    if (!run) return [];
    const m = new Map<string, { calls: number; cached: number; tin: number; tout: number; usd: number | null }>();
    for (const r of run.rows) {
      const g = m.get(r.endpoint) ?? { calls: 0, cached: 0, tin: 0, tout: 0, usd: 0 };
      const c = rowCost(r, prices);
      g.calls += r.calls;
      g.cached += r.cached;
      g.tin += r.tokens_in;
      g.tout += r.tokens_out;
      g.usd = c === null || g.usd === null ? null : g.usd + c;
      m.set(r.endpoint, g);
    }
    return [...m.entries()]
      .map(([ep, g]) => ({
        key: ep,
        label: ENDPOINTS[ep]?.label ?? ep,
        value: g.usd ?? 0,
        display: g.usd === null ? "sin tarifa" : fmtUsd(g.usd),
        muted: g.usd === null,
        detail: (
          <>
            {g.calls} llamadas{g.cached ? ` (${g.cached} desde caché)` : ""}
            <br />
            {fmtTokens(g.tin)} tokens de entrada · {fmtTokens(g.tout)} de salida
          </>
        ),
      }))
      .sort((a, b) => b.value - a.value || (a.muted ? 1 : -1));
  }, [run, prices]);

  // uso por agente (tokens)
  const byAgent: BarItem[] = useMemo(() => {
    if (!run) return [];
    const m = new Map<string, { calls: number; tokens: number; lat: number; eps: Set<string> }>();
    for (const r of run.rows) {
      const g = m.get(r.pool) ?? { calls: 0, tokens: 0, lat: 0, eps: new Set<string>() };
      g.calls += r.calls;
      g.tokens += r.tokens_in + r.tokens_out;
      g.lat += r.latency_ms;
      g.eps.add(ENDPOINTS[r.endpoint]?.label ?? r.endpoint);
      m.set(r.pool, g);
    }
    return [...m.entries()]
      .map(([pool, g]) => ({
        key: pool,
        label: poolLabel(pool),
        value: g.tokens,
        display: `${fmtTokens(g.tokens)} tok`,
        detail: (
          <>
            {[...g.eps].join(", ")}
            <br />
            {g.calls} llamadas · {(g.lat / g.calls / 1000).toLocaleString("es-ES", { maximumFractionDigits: 1 })} s de media
          </>
        ),
      }))
      .sort((a, b) => b.value - a.value);
  }, [run]);

  // histórico de coste
  const history: BarItem[] = useMemo(
    () =>
      [...(runs ?? [])]
        .reverse()
        .map((r) => {
          const c = runCost(r, prices);
          return {
            key: r.run_id,
            label: r.run_id.slice(0, 4),
            value: c.usd,
            display: fmtUsd(c.usd),
            detail: (
              <>
                <span className="font-mono">{r.run_id}</span> · {fmtDate(r.first)}
                <br />
                {fmtUsd(c.usd)} · {c.calls} llamadas{c.unpricedCalls ? ` (${c.unpricedCalls} sin tarifa)` : ""}
              </>
            ),
          };
        }),
    [runs, prices],
  );

  // hallazgos y tiempos de la auditoría cargada
  const findings = trace?.findings ?? [];
  const defects = findings.filter((f) => f.status === "defecto");
  const countBy = (key: (f: (typeof findings)[number]) => string, labels: Record<string, string>): BarItem[] => {
    const m = new Map<string, number>();
    for (const f of defects) m.set(key(f), (m.get(key(f)) ?? 0) + 1);
    return [...m.entries()].sort((a, b) => b[1] - a[1]).map(([k, n]) => ({ key: k, label: labels[k] ?? k, value: n, display: String(n), detail: `${pct(n / Math.max(1, defects.length))} de los defectos` }));
  };
  const slowest: BarItem[] = [...(trace?.docs ?? [])]
    .sort((a, b) => b.seconds - a.seconds)
    .slice(0, 8)
    .map((d) => ({ key: d.doc_code, label: d.doc_code, value: d.seconds, display: formatSeconds(d.seconds), detail: `${d.n_defecto} defectos · ${d.n_revisar} a revisar` }));

  const dev = report?.sin_nucleo;
  const canal: BarItem[] = dev
    ? Object.entries(dev.canal).map(([k, [ok, n]]) => ({ key: k, label: CANAL[k] ?? k, value: n ? ok / n : 0, display: `${ok}/${n}`, detail: `Recall ${pct(n ? ok / n : 0)}` }))
    : [];

  return (
    <>
      <PageHead
        eyebrow="Panel"
        title="Estado de la plataforma"
        subtitle={run ? <>Ejecución <span className="font-mono text-[14px]">{run.run_id}</span> · {fmtDate(run.first)}{isTraceRun ? " · la que ven los auditores" : ""}</> : "Coste, uso de los modelos y calidad de las auditorías."}
        actions={
          runs && runs.length > 1 ? (
            <label className="flex items-center gap-2 text-[14px] text-muted-foreground">
              Ejecución
              <select value={run?.run_id ?? ""} onChange={(e) => setSel(e.target.value)} className="h-10 cursor-pointer rounded-xl border border-border-strong bg-white px-3 font-mono text-[13.5px] text-foreground outline-none focus:border-ring">
                {runs.map((r) => (
                  <option key={r.run_id} value={r.run_id}>
                    {r.run_id} · {fmtDate(r.first)}
                    {r.run_id === trace?.run_id ? " (actual)" : ""}
                  </option>
                ))}
              </select>
            </label>
          ) : null
        }
      />

      {error && (
        <p role="alert" className="mb-5 flex items-center gap-2 rounded-xl bg-warn-bg px-4 py-3 text-[14px] text-warn">
          <TriangleAlert className="size-4 shrink-0" aria-hidden /> {error}
        </p>
      )}

      {/* ---------------------------------------------------------------- cifras */}
      <div className="grid grid-cols-2 gap-4 md:grid-cols-3 xl:grid-cols-6">
        <StatTile
          tone="navy"
          icon={Coins}
          label="Coste estimado"
          value={cost ? fmtUsd(cost.usd) : "—"}
          note={cost?.unpricedCalls ? <a href="#tarifas" className="underline underline-offset-2">{cost.unpricedCalls} llamadas sin tarifa</a> : "Tokens × tarifa oficial"}
          style={delay(0)}
        />
        <StatTile icon={Activity} label="Llamadas a modelos" value={cost?.calls ?? "—"} note={cached ? `${cached} desde la caché local` : "Ninguna desde caché"} style={delay(40)} />
        <StatTile icon={Cpu} label="Tokens" value={run ? fmtTokens(tokensIn + tokensOut) : "—"} note={run ? `${fmtTokens(tokensIn)} entrada · ${fmtTokens(tokensOut)} salida` : undefined} style={delay(80)} />
        <StatTile icon={Clock} label="Duración" value={isTraceRun ? formatSeconds(trace!.total_seconds) : run ? formatSeconds((Date.parse(run.last) - Date.parse(run.first)) / 1000) : "—"} note={isTraceRun ? "Objetivo < 30 min" : "Primera a última llamada"} style={delay(120)} />
        <StatTile icon={FileText} label="Documentos" value={trace?.docs.length ?? "—"} note="En la auditoría cargada" style={delay(160)} />
        <StatTile icon={Layers} label="Defectos" value={trace ? defects.length : "—"} note={trace ? `${findings.filter((f) => f.status === "revisar").length} a revisar · ${findings.filter((f) => f.status === "descartado").length} descartados` : undefined} style={delay(200)} />
      </div>

      {/* ---------------------------------------------------------------- coste y uso */}
      <div className="mt-5 grid gap-5 lg:grid-cols-2">
        <Card title="Coste por modelo" eyebrow="Ejecución seleccionada" icon={Coins} style={delay(120)}>
          <HBars items={byModel} ariaLabel="Coste estimado por modelo" empty="No hay registros de uso para esta ejecución." />
          <div className="mt-4">
            <Muted>Pasa el ratón por una barra para ver llamadas y tokens. En gris, los modelos sin tarifa configurada.</Muted>
          </div>
        </Card>
        <Card title="Uso por agente" eyebrow="Tokens de entrada + salida" icon={Gauge} style={delay(160)}>
          <HBars items={byAgent} ariaLabel="Tokens por agente" empty="No hay registros de uso para esta ejecución." />
        </Card>
      </div>

      {/* ---------------------------------------------------------------- calidad y hallazgos */}
      <div className="mt-5 grid gap-5 lg:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)]">
        <Card title="Calidad de la detección" eyebrow="Clave de desarrollo · sin núcleo" icon={Target} style={delay(200)}>
          {dev ? (
            <>
              <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
                {(
                  [
                    ["F1", dev.f1],
                    ["Precisión", dev.precision],
                    ["Cobertura", dev.recall],
                    ["Cláusula", dev.pct_clausulas],
                  ] as const
                ).map(([l, v], i) => (
                  <div key={l} className={cn("rounded-2xl p-4", i === 0 ? "bg-primary text-white" : "bg-surface")}>
                    <p className={cn("text-[13px]", i === 0 ? "text-mist" : "text-muted-foreground")}>{l}</p>
                    <p className="font-display mt-1 text-[26px] font-medium leading-none tabular">{l === "F1" ? v.toFixed(3).replace(".", ",") : pct(v)}</p>
                  </div>
                ))}
              </div>
              <p className="mb-3 mt-5 text-[13.5px] font-medium text-muted-foreground">Cobertura por canal</p>
              <HBars items={canal} max={1} ariaLabel="Cobertura por canal" />
              <div className="mt-4">
                <Muted>
                  {dev.aciertos} aciertos de {dev.presentados} puntos presentados; {dev.defectos_clave} defectos en la clave. Evaluación del {fmtDate(report!.at)} sobre
                  la clave de desarrollo: el corpus final es distinto.
                </Muted>
              </div>
            </>
          ) : (
            <Muted>No hay evaluación: ejecuta python eval/run_eval.py sobre respuestas.csv para generar eval/report.json.</Muted>
          )}
        </Card>

        <Card title="Defectos detectados" eyebrow="Auditoría cargada" icon={Layers} style={delay(240)}>
          {trace ? (
            <div className="space-y-6">
              <div>
                <p className="mb-3 text-[13.5px] font-medium text-muted-foreground">Por origen</p>
                <HBars items={countBy((f) => f.source, ORIGIN)} ariaLabel="Defectos por origen" />
              </div>
              <div>
                <p className="mb-3 text-[13.5px] font-medium text-muted-foreground">Por canal</p>
                <HBars items={countBy((f) => f.canal, CANAL)} ariaLabel="Defectos por canal" />
              </div>
            </div>
          ) : (
            <Muted>No hay ninguna auditoría cargada.</Muted>
          )}
        </Card>
      </div>

      {/* ---------------------------------------------------------------- histórico y tiempos */}
      <div className="mt-5 grid gap-5 lg:grid-cols-2">
        <Card title="Coste por ejecución" eyebrow={`Últimas ${history.length}`} icon={BadgeDollarSign} style={delay(280)}>
          <Columns items={history} ariaLabel="Coste estimado por ejecución" highlight={run?.run_id} />
          <div className="mt-4">
            <Muted>Solo suma los modelos con tarifa. Destacada, la ejecución seleccionada.</Muted>
          </div>
        </Card>
        <Card title="Documentos más lentos" eyebrow="Auditoría cargada" icon={Timer} style={delay(300)}>
          <HBars items={slowest} ariaLabel="Segundos por documento" empty="No hay ninguna auditoría cargada." />
        </Card>
      </div>

      <div className="mt-5">
        <PricesCard />
      </div>
    </>
  );
}
