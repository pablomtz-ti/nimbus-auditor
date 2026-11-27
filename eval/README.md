# Benchmark y evaluación

Todo parte de `eval/matching.py`: el **mismo emparejamiento que `shared/puntuar.py`** (el oficial, intacto) pero con
resultado estructurado (TP/FP/FN con sus IDs). `tests/test_eval_matching.py` comprueba que da exactamente los mismos
números que el puntuador sobre la clave real.

| Herramienta | Para qué |
| :--- | :--- |
| `python eval/bench.py ...` | **Un comando**: ejecuta `run_audit.py`, puntúa, mide tiempo/tokens/coste, analiza errores y guarda la ejecución en `eval/runs/` |
| `python eval/run_eval.py respuestas.csv` | Puntuar un CSV: F1 completo y `--sin-nucleo` (la que cuenta), IC95 por documento, F1 por familia y «sin cada familia» |
| `python eval/error_analysis.py out/audit_traces.json` | FP por `source_rule`, FN por canal/familia/dificultad/tipo, cláusulas equivocadas, **candidatos recuperables** (estaban en revisar/descartado) |
| `python eval/sweep_tau.py out/audit_traces.json --caps 8 12 16` | Curva P/R/F1 vs τ y tope por documento, **sin llamar a ningún LLM** |
| `python eval/metrics.py [--run ID]` | Tiempos por módulo (p50/p95), paralelismo efectivo, tokens y coste por modelo |
| `python eval/history.py list / compare A B / baseline / gate` | Histórico, delta entre ejecuciones («mejora real» vs «≈ ruido») y gate de regresión |

## Flujo recomendado

```bash
# 1. Línea base, en frío y con repeticiones (varianza y coste reales)
python eval/bench.py --input <pdfs> --cold --repeat 3 --label "base" --set-baseline
# 2. Cambias un prompt/regla y mides contra la base
python eval/bench.py --parsed data/extraccion/docs --label "prompt v3" --gate
# 2b. Global (corpus + 15 sintéticos, 322 defectos): detecta sobreajuste a la clave dev
python eval/bench.py --parsed data/extraccion/docs data/sinteticos/docs --clave data/sinteticos/clave_global.csv --label "prompt v3"
python eval/history.py compare baseline last
# 3. Dónde se pierde F1
python eval/error_analysis.py eval/runs/out/<carpeta>/audit_traces.json
python eval/sweep_tau.py eval/runs/out/<carpeta>/audit_traces.json --caps 8 12 16
```

- **`--cold`** da una caché vacía por repetición (`AUDIT_CACHE_DIR` temporal): mide el tiempo y el coste REALES.
  Sin él, las repeticiones reutilizan la caché de LLM → varianza 0 y tiempo optimista.
- **Datos de entrada para `--parsed`** (versionados en git):
  - `data/extraccion/docs/`: extracción actual de los 75 PDF del corpus (Azure DI + consenso, `extraction_version` 1.4).
  - `data/sinteticos/docs/`: 15 documentos sintéticos de `tools/synth_test` (lotes 1 y 2), ya extraídos.
  - `data/sinteticos/clave_global.csv`: `clave_desarrollo.csv` (213) + 109 defectos sintéticos = 322 filas.
  Si cambia el extractor, regenera con `python -m extraction --input data/corpus --out data/extraccion`.
- **`--parsed`** salta la extracción (usa JSON ya parseados): bucle rápido para iterar prompts y reglas.
- Se compara siempre con la **métrica oficial** (`--sin-nucleo`). Una diferencia solo es real si supera el ruido:
  `compare` lo marca con el IC95 por documento y la desviación entre repeticiones.
- **Coste**: rellena `pricing` en `config.yaml` (USD por millón de tokens). Los tokens se registran siempre
  (`eval/usage.jsonl`, desde `shared/usage.py`); las respuestas servidas desde caché no cuentan.
- **Gate**: `eval/baseline.json` (se versiona) guarda la línea base y sus tolerancias (F1 −0,02, cláusulas −3 pp,
  tiempo +25 %, coste +30 %). `bench.py --gate` y `history.py gate` salen con código 1 si empeora.

## Sobreajuste

La clave tiene ~210 defectos y el corpus oculto es otro. Mira `por_familia` y `f1_sin_familia` del informe: si el F1
solo se sostiene en una familia, las reglas están ajustadas a la clave. Para calibrar τ elige el centro de la
meseta que imprime `sweep_tau.py`, no el máximo puntual.

## Qué se registra

- `eval/timings.jsonl` · tiempos por módulo y documento (con `run_id`).
- `eval/usage.jsonl` · una línea por llamada LLM: pool, modelo, tokens, latencia, caché (con `run_id`).
- `eval/runs/*.json` · una ejecución del benchmark (commit, configuración, F1 ± std, IC, tiempos, coste, repeticiones).
- `eval/runs/out/<fecha>-<n>/` · `respuestas.csv`, `audit_traces.json` y `error_report.json` de esa ejecución.
- `eval/extraction/evaluar_extraccion.py` · evaluación específica de la fase de extracción.
