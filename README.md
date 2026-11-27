<p align="center"><img src="docs/img/logo.svg" alt="NIMBUS" width="260"></p>

<h1 align="center">NIMBUS · Auditor normativo con IA agéntica</h1>

<p align="center">
  <b>IndesIAhack 2026 · Reto Airbus</b> · auditoría de documentación de seguridad aeronáutica frente a Part-IS (EASA)<br>
  <b>F1 0,910</b> en el corpus oculto, el más alto del reto · 75 documentos y 568 páginas en ~14 minutos
</p>

<p align="center">
  <img alt="CI" src="https://github.com/pablomtz-ti/nimbus-auditor/actions/workflows/ci.yml/badge.svg">
  <img alt="Python" src="https://img.shields.io/badge/python-3.11%2B-blue">
  <img alt="Next.js" src="https://img.shields.io/badge/frontend-Next.js-black">
  <img alt="Azure" src="https://img.shields.io/badge/Azure-Foundry%20%C2%B7%20Document%20Intelligence%20%C2%B7%20AI%20Search-0078D4">
</p>

![Revisión de un hallazgo con el PDF marcado](docs/img/hallazgo-pdf.png)

## El problema

Un operador aeronáutico tiene que demostrar que su documentación de seguridad de la información cumple el **Reglamento (UE) 2023/203 (Part-IS de EASA)** y su estándar corporativo. Hoy esa revisión se hace a mano, documento a documento. Hay que recalcular plazos en registros, cruzar documentos entre sí, leer escaneados y diagramas, y citar la cláusula exacta que se incumple.

**NIMBUS** recibe la carpeta de PDFs y, con una sola orden y sin intervención humana, devuelve cada defecto con su documento, su ubicación exacta, su tipo, la cláusula de Part-IS afectada y una justificación basada en la evidencia.

```bash
python run_audit.py --input <carpeta_pdfs> --output respuestas.csv
```

## Resultados (corpus oculto, evaluados por el jurado)

| Métrica | Valor |
| :--- | :--- |
| **F1** | **0,910**, la puntuación más alta del reto |
| Precisión | 0,914 (587 aciertos de 642 hallazgos) |
| Cobertura (recall) | 0,906 |
| Cláusula de Part-IS correcta | 88 % de los aciertos |
| Tiempo para todo el corpus | 842 s ≈ 14 min (límite oficial: 45 min) |
| Coste de cómputo | ~0,30 USD por documento |

Según el jurado, todas las familias de documentos superan el 80 % y la solución **generaliza**: en el corpus oculto rinde mejor que en el de trabajo.

## Arquitectura

```text
Carpeta de PDF
 │
 ▼ 1 · EXTRACCIÓN    Azure Document Intelligence + capa de texto del PDF + consenso de lectores en escaneados
 ▼ 2 · CONTEXTO      LISTA-DOC → versión vigente → STD-SEC-001 vigente → parámetros · Part-IS (XML de EASA) indexada
 ▼ 3 · AUDITORÍA     39 reglas deterministas · comparador del estándar · auditor de prosa (LLM) · auditor de figuras (visión)
 ▼ 4 · VERIFICACIÓN  un segundo modelo (o un comité) intenta refutar cada hallazgo · validador determinista
 ▼ 5 · SALIDA        respuestas.csv + audit_traces.json (evidencia completa) → visor web
```

**Principio de diseño: código para calcular, IA para leer y razonar.** Los plazos, las fechas, los conteos y los identificadores duplicados los resuelve Python. Los modelos leen la prosa, interpretan columnas desconocidas y juzgan lo ambiguo.

- **Extracción (`extraction/`).** Usa Document Intelligence (`prebuilt-layout`), corregido con la capa de texto del PDF (PyMuPDF). En los escaneados, Document Intelligence, Claude y GPT leen cada tabla y **votan celda a celda**. Una caché por SHA-256 hace que reprocesar el mismo corpus tarde segundos.
- **Normativa y RAG (`rag/`).** Un parser del XML oficial de Part-IS (IR, AMC y GM) alimenta una búsqueda híbrida en Azure AI Search con `text-embedding-3-large` y el reranker Cohere.
- **Agentes (`agents/`).** 39 reglas deterministas que se aplican según la forma de cada tabla, un comparador del estándar, auditores de prosa y de figuras, un verificador o comité que intenta refutar y una salvaguarda contra reglas que saltan en masa.
- **Validación (`verify/`).** Está alineada con el puntuador oficial: los identificadores tienen que existir, la cláusula tiene que tener un formato válido, se eliminan los duplicados y la escritura es atómica.
- **Visor (`frontend/`).** Next.js con roles (auditor técnico, auditor de calidad y administrador) y 2FA TOTP para el administrador. Muestra el PDF con la fila marcada, permite aceptar, rechazar o pedir aclaración, propone correcciones y genera un informe en PDF.

El diseño completo está en **[ARQUITECTURA.md](ARQUITECTURA.md)**.

| Inicio | Revisión |
| :---: | :---: |
| ![Inicio](docs/img/inicio.png) | ![Revisión](docs/img/revision.png) |

## Calidad

- 95 tests automáticos (`pytest`) y CI en GitHub Actions.
- `run_audit.py --mock` recorre toda la tubería sin credenciales de Azure.
- Evaluación interna en `eval/`: benchmark, barrido del umbral de confianza y análisis de errores.
- Un banco de **~300 documentos sintéticos** para afinar la ingesta y detectar defectos nunca vistos: 130 PDFs con su texto esperado, un corpus perturbado y un corpus con defectos plantados por código.

## Arranque rápido

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest -q
python run_audit.py --mock --output out/respuestas.csv   # punta a punta, sin Azure
```

Para una ejecución real, copia `.env.example` a `.env` y rellena tus credenciales de Azure (Foundry, Document Intelligence y AI Search). Después:

```bash
python run_audit.py --input <carpeta_pdfs> --output respuestas.csv [--workers 4] [--no-vision]
python eval/run_eval.py respuestas.csv
```

Visor web: `cd frontend && npm install && npm run dev`. Las instrucciones y los usuarios de demostración están en [frontend/README.md](frontend/README.md).

## Equipo

Proyecto desarrollado en equipo durante IndesIAhack 2026:

| Persona | Módulo |
| :--- | :--- |
| **Pablo Martínez** | Extracción de documentos (OCR, tablas, escaneados con consenso) y banco de pruebas sintético |
| Víctor | Normativa y RAG |
| Jose | Agentes, verificación y CLI |
| Marian | Frontend (visor web) |
| Álvaro | Evaluación y prompts |

> NIMBUS Aerospace es una organización ficticia creada para el reto. El corpus de `data/` es material sintético del hackathon.
