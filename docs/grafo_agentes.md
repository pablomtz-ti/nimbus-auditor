# El módulo de agentes, explicado de forma sencilla

## En una frase

El módulo `agents/` es el **equipo de revisores** del sistema: recibe los documentos de NIMBUS ya leídos y decide
qué errores tienen frente a la normativa EASA Part-IS. El resultado es la lista de defectos que acaba en
`respuestas.csv`.

## La idea con una comparación

Imagina una oficina de auditoría con varias personas. Cada una tiene un papel distinto:

1. **El recepcionista** mira cada documento y decide quién tiene que revisarlo.
2. **El contable** comprueba las cuentas: fechas, plazos, totales, si un código existe o está repetido.
   Nunca se equivoca con los números, pero no entiende textos ambiguos.
3. **El experto en normas** compara las cifras de cada documento con el estándar interno de la empresa (por
   ejemplo, si una contraseña exige menos caracteres de los obligatorios).
4. **El auditor jefe** lee el documento entero, como lo haría una persona, y busca contradicciones,
   omisiones o requisitos mal clasificados. Siempre tiene que copiar la frase exacta en la que se basa.
5. **El revisor de figuras** mira los diagramas y comprueba que dicen lo mismo que el texto.
6. **El segundo revisor** es una persona *distinta* del auditor jefe. Relee cada sospecha y la acepta o la
   rechaza. Así, un error del auditor jefe no llega al informe final.
7. **El secretario** hace la última comprobación de formato: que los códigos existan, que la cláusula sea
   válida y que no haya duplicados.

Solo lo que supera todos estos filtros se publica como **defecto**.

```mermaid
graph LR
  A[Documento leído] --> B[Recepcionista]
  B --> C[Contable<br/>reglas fijas]
  C --> D[Experto en normas<br/>compara con el estándar]
  D --> E[Auditor jefe<br/>lee el documento]
  D --> F[Revisor de figuras]
  E --> G[Segundo revisor]
  F --> G
  C --> H[Secretario<br/>control final]
  G --> H
  H --> I[respuestas.csv]
```

## Qué ha cambiado en la arquitectura nueva

- **Los registros también los lee la IA.** Antes, las tablas de registros (accesos, formación, vulnerabilidades…)
  solo las revisaba el contable. Si una tabla tenía columnas con nombres nuevos, se quedaba sin revisar. Ahora el
  auditor jefe también las lee, fila por fila.
- **Listón de confianza más alto (0,6).** Una sospecha de la IA solo se publica si su seguridad es de al menos
  el 60 %. Con el listón anterior (40 %) se colaban falsos positivos.
- **Calidad completa siempre.** Antes, si el tiempo apretaba, se saltaban pasos (figuras, segunda revisión).
  Ahora todos los documentos pasan por todos los pasos. Si se supera el tiempo objetivo, solo se avisa.
- **Las referencias rotas solo las decide el contable.** Si un documento cita un código que no existe, lo decide
  una regla fija, no la IA, porque es un dato que se puede comprobar sin interpretar.
- **Nuevas reglas fijas**, por ejemplo para comprobar que el resumen de riesgos coincide con su tabla, y reglas
  nuevas de responsabilidades y referencias.

## Quién es quién (con el modelo que usa)

| Papel | Qué es por dentro | Modelo |
| :--- | :--- | :--- |
| Recepcionista | Código | — |
| Contable | Unas 40 reglas programadas | — (no usa IA, coste cero) |
| Experto en normas | La IA extrae las cifras y el código las compara | **Claude Haiku 5.5** (rápido y barato) |
| Auditor jefe | IA que lee el documento completo | **Claude Opus 5.5** (el más capaz) |
| Revisor de figuras | IA que ve imágenes | **GPT-6.1 «sol»** |
| Segundo revisor | IA de **otra empresa** que el auditor jefe, para no repetir sus mismos errores | **GPT-6.1 «sol»** (texto) y **GPT-6 «luna»** (figuras) |
| Secretario | Código | — |

Todos los modelos se usan a través de los recursos comunes de **Microsoft Azure (Foundry)** del reto, con una sola
clave. Si un modelo falla, hay un respaldo automático (por ejemplo, Claude Sonnet 5.5 sustituye al auditor jefe).

## Resultados

- En el corpus de desarrollo, el sistema acierta con un **F1 de 0,97** (de 0 a 1, cuanto más alto, mejor).
- En documentos sintéticos nuevos, que el sistema no había visto nunca, pasó de 0,75 a **0,94** con estos cambios.
- La revisión de los ~75 documentos tarda unos **6 minutos** sin caché (el límite oficial es de 45 minutos para
  todo el proceso).

## Cuánto cuesta

Medido en una ejecución completa (87 documentos, 26/11/2026), contando todas las llamadas a la IA del módulo:

| Papel | Modelo | Texto leído | Texto escrito | Coste aproximado |
| :--- | :--- | ---: | ---: | ---: |
| Auditor jefe | Claude Opus 5.5 | 2,12 M tokens | 0,26 M tokens | **13,80 $** |
| Experto en normas | Claude Haiku 5.5 | 0,05 M tokens | 0,04 M tokens | 0,02 $ |
| Segundo revisor y figuras | GPT «sol» y «luna» | 1,32 M tokens | 0,07 M tokens | ≈ 6–7 $ *(estimado)* |
| **Total** | | | | **≈ 20 $ por auditoría completa** |

*Un token equivale más o menos a ¾ de palabra. «M» = millón.*

- Las tarifas de Claude son las oficiales de Anthropic, que son las mismas en Azure Foundry: Opus 5.5 cuesta
  4 $ por millón de tokens leídos y 20 $ por millón escritos; Haiku 5.5, 0,10 $ y 0,50 $.
- La tarifa de los modelos GPT del recurso de Azure aún no está confirmada. El cálculo supone un precio parecido al
  de Opus. Cuando se conozca, se apunta en `config.yaml` (`pricing`) y `eval/metrics.py` calcula el coste exacto.
- Eso sale a unos **0,25 $ por documento**. El 70 % del gasto es el auditor jefe, porque lee cada documento
  entero.
- Volver a ejecutar sobre los mismos documentos **no cuesta nada**: las respuestas se guardan en caché.
- El contable, el recepcionista y el secretario son código normal y no generan coste.

---

## Anexo técnico (para el equipo)

- Orden de pasos por documento: [`agents/pipeline.py`](../agents/pipeline.py) (reglas → comparador STD →
  auditor LLM → visión → verificador). Reglas en [`agents/rules/`](../agents/rules/).
- Modelos y respaldos: `pools` y `fallbacks` en [`config.yaml`](../config.yaml). Listón: `thresholds.tau`.
- Consumo por llamada: `eval/usage.jsonl` (las respuestas de caché se marcan `cached` y no cuentan para el coste).
- Existe además una capa opcional con LangGraph ([`agents/graph.py`](../agents/graph.py)) con un **comité de tres
  expertos** que votan (GPT «sol», GPT-6 «luna» y Claude Sonnet) y una pausa para revisión humana en la demo. Da el
  mismo resultado que `run_audit` (F1 sin núcleo 0,735 frente a 0,736), y lo que aporta es trazabilidad de quién votó
  qué. No es el camino que puntúa.

```bash
python run_audit.py --input <carpeta_pdfs> --output respuestas.csv                     # camino oficial
python -m agents.graph --parsed data/extraccion/docs --comite --output out/grafo/respuestas.csv  # comité
python -m agents.graph --parsed data/extraccion/docs --only SRS-SEC-C2L --comite --revision      # demo con revisión humana
```
