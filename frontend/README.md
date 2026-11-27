# frontend/ · MARIAN

Visor desacoplado (adaptación de `navantia-frontend-main`: Next.js + shadcn/ui + Recharts).
**Solo lee ficheros**; la ejecución CLI nunca depende de él.

## Entradas (contrato)

- `audit_traces.json` → modelo `AuditTrace` de [`shared/schemas.py`](../shared/schemas.py) (`schema_version`, `docs[]`, `findings[]`, `corpus_rules`)
- `respuestas.csv` → `documento,ubicacion,tipo,clausula,justificacion`
- `eval/report.json` (opcional) → métricas de `eval/run_eval.py` para la vista de calidad

Generar datos de prueba sin Azure:

```bash
python run_audit.py --mock --output out/respuestas.csv   # crea out/audit_traces.json
```

`frontend/mock_data.json` es una copia de esa salida.

## Vistas mínimas

1. Resumen: defectos por familia / canal / tipo / cláusula; tiempos por documento.
2. Tabla de hallazgos filtrable (documento, familia, tipo, cláusula, canal, `status` defecto/revisar/descartado).
3. Detalle de hallazgo: cita literal + página, norma (`norm_refs`), regla o modelo origen, veredicto del verificador, PNG de figura si existe, `notes` del validador.
4. Calidad (para el pitch): F1, precisión, recall por canal (de `eval/report.json`).

---

## Demo web (Next.js) · cómo arrancarla

Aplicación Next.js 16 + TypeScript + Tailwind 4 + componentes al estilo shadcn/ui (sin librería de gráficos).
El backend es el propio servidor de Next (rutas `app/api`, `app/auth`, `app/local`) con una base de datos SQLite
(ver «Backend y base de datos»). No hay ningún otro servicio que arrancar; requiere **Node ≥ 22.5** (`node:sqlite`).

```bash
cd frontend
npm install        # solo la primera vez
npm run dev        # http://localhost:3000
```

Para lanzar auditorías desde la web se usa el Python de `../.venv` (o `NIMBUS_PYTHON`).

Otros scripts: `npm run build`, `npm run start`, `npm run typecheck`.

### Fuente de datos (selector en la cabecera)

- **Última ejecución local**: `GET /api/traces` y `GET /api/csv` → la ejecución más reciente de la BBDD (`?run=<run_id>`
  para otra), filtrada por rol. Si el trace se generó con `--mock` (`input_dir == "mock"`), la franja superior lo indica.
- **Datos de demostración**: `frontend/mock_data.json` (no consulta el servidor). Una franja ámbar visible en todas
  las vistas lo marca: 2 documentos y 2 hallazgos de ejemplo, **no** el resultado del corpus.

## Secciones y de dónde sale cada dato

| Sección | Fuente | Qué muestra |
| :--- | :--- | :--- |
| **Resumen** | `AuditTrace` (+ `/api/status`, `/api/csv` en modo local) | Ejecución (id, fecha, entrada, duración, estándar), estado del proceso, documentos, hallazgos por estado, por tipo, por cláusula, documentos con más incidencias, coherencia `respuestas.csv` ↔ trace, contexto normativo (`corpus_rules`) |
| **Puntos** | `AuditTrace.findings` (+ `docs[].family`) | Tabla filtrable por documento, familia, tipo, cláusula, canal, estado y texto; panel de detalle con evidencia literal y página, justificación, cláusula, fuente normativa, documentos relacionados, veredicto, confianza, origen y notas |
| **Documentos** | `AuditTrace.docs` + `corpus_rules.master_list` (+ extracción si se ha cargado) | Columnas agrupadas por fuente: auditoría, lista maestra, extracción. Nunca se mezclan en una misma columna |
| **Extracción** | Ficheros de `python -m extraction --out …` leídos en el navegador | Documentos, páginas, escaneados, requisitos, tablas y filas, figuras, avisos, motor, confianza OCR, metadatos |
| **Pipeline** | `lib/pipeline-model.ts` (revisión del código) + log de `/api/status` | 8 etapas con su grado de implementación y el estado real de la fase de `run_audit.py` en la que se ejecutan |
| **Ejecución** | `POST /api/run`, `GET /api/status`, `GET /api/csv` | Parámetros que admite el backend, estado, progreso por fase, log filtrable por nivel, `respuestas.csv` y vista previa local de PDF |

El frontend **no aplica lógica de auditoría**: solo agrupa y filtra lo que decidió el backend. La salida oficial sigue
siendo `respuestas.csv`; el Resumen y Ejecución comprueban que sus filas coinciden con los defectos del trace.

## Ejecutar una auditoría (sección «Ejecución»)

Usa `POST /api/run` (solo el administrador) y consulta `GET /api/status` cada ~0,8 s.

- **Mock** (por defecto): `{"mock": true}` → `run_audit.py --mock`. Sin Azure.
- **Carpeta local**: ruta (por defecto `data/corpus`, relativa a la raíz del repo) y `--only`, `--no-llm`, `--no-vision`,
  `--no-verify`, `--workers`. Requiere una confirmación explícita. La carpeta debe estar dentro de `data/`. Lo lanza
  `lib/server/runner.ts` (sin shell) con la configuración del backend; el frontend nunca lee `.env`. El proceso no depende de que la página siga abierta.
- Cada ejecución **sobrescribe** `out/audit_traces.json` y `out/respuestas.csv`; al terminar se importa a la BBDD, así que
  las anteriores siguen consultables.

## Qué es real, qué es documentación y qué no existe

| Elemento | Origen |
| :--- | :--- |
| Métricas, tablas, hallazgos, documentos, parámetros STD, lista maestra | Calculados desde `AuditTrace`, validado con zod contra `shared/schemas.py` (`lib/schema.ts`) |
| Coherencia CSV ↔ trace | Comparación fila a fila de `/api/csv` con los hallazgos `status = defecto` (`lib/csv.ts`) |
| Estado de las fases de ejecución | Líneas reales del log: `Fase 1:`, `[i/n] DOC`, `Fin:` (`lib/log-progress.ts`) |
| Grado de implementación de cada etapa (Pipeline) | **Documentación** leída del código (`lib/pipeline-model.ts`); se actualiza a mano |
| Actividad por agente en tiempo real | **No existe**: el backend no emite eventos por agente; no se muestra |
| Vista previa de PDF | **Local / no enviada al backend**: no hay endpoint de subida; nada se audita |
| Cumple / no cumple por requisito | **No disponible**: el esquema no tiene esa entidad |
| Historial de ejecuciones | BBDD: tablas `runs` (auditadas) y `jobs` (lanzadas desde la web); `GET /api/runs`, `GET /local/admin/history` |
| Estado de `/api/status` | En memoria del servidor mientras corre; después, el último registro de `jobs` |
| Imágenes de figuras (`figure_png`) | Solo la ruta; el servidor no sirve los PNG |
| Métricas de calidad (`eval/report.json`) | Panel del administrador (`GET /local/admin/usage`) |
| «Composición del corpus» (Extracción) | **Documentación**: transcripción de `INVENTARIO_CORPUS.md` |
| Recuentos de chunks / resultados RAG | **No disponibles**: el chunker no se ejecuta en el pipeline; indexado y búsqueda híbrida son stubs |

## Sección «Extracción» (salida de `extraction/`)

```bash
python -m extraction --input data/corpus --out out/extraction           # usa Azure DI del backend (fallback PyMuPDF)
python -m extraction --input data/corpus --out out/extraction --vision  # + grafo de figuras con visión
```

En **Extracción**, «Seleccionar carpeta» → `out/extraction`. Se aceptan `index.json` (`extraction/writer.py::write_index`)
y `docs/<doc_code>.json` (`DocumentRecord`, `extraction/models.py`). Los JSON con forma de `ParsedDocument`
se ignoran con aviso. Esquema del frontend: `lib/extraction-schema.ts` (no es contrato congelado: revisar si cambia
`EXTRACTION_VERSION`).

## Cómo evoluciona el frontend con el backend

| Si el backend… | Tocar en `frontend/` |
| :--- | :--- |
| completa un componente (p. ej. `load_corpus_rules`, verificador, auditor LLM) | `level` y `note` en `lib/pipeline-model.ts` |
| añade campos a `Finding` / `AuditTrace` (sube `SCHEMA_VERSION`) | `lib/schema.ts` (los campos extra se toleran; un aviso indica versión distinta) y `components/finding-detail.tsx` |
| cambia el formato del log de `run_audit.py` | expresiones de `lib/log-progress.ts` |
| genera un fichero nuevo que la web debe mostrar | ruta en `app/api/` con `requireUser()`; si es por ejecución, importarlo en `lib/server/ingest.ts` |
| cambia `DocumentRecord` | `lib/extraction-schema.ts` |

Estructura: `app/` (una carpeta por sección) · `components/` (piezas reutilizables; `ui/` = primitivas) ·
`lib/` (tipos, validación, acceso a API, utilidades sin lógica de auditoría).

## Línea visual

Revisión de brand.airbus.com (26/11/2026). Se distingue lo verificado de lo decidido por el equipo.

| Elemento | Origen | Uso en la interfaz |
| :--- | :--- | :--- |
| Airbus blue `#00205B` (Pantone 281 C, «main colour») | Verificado: paleta publicada en `/en/asset-library/colours` | Sidebar, títulos, acción principal |
| `#081B3C` (289 C), `#005587` (7692 C), `#0085AD` (7704 C), `#6399AE` (7696 C), `#B7C9D3` (5445 C) | Verificado (mismos hex y RGB en la paleta) | Hover de botón, enlaces (7,9:1), foco y progreso, textos sobre la sidebar, «descartado» |
| Highlight `#84BD00`, `#FE5000`, `#E4002B` | Verificado (paleta de highlight) | Solo indicadores de estado: icono, punto, borde, barra |
| Texto de estado `#3F6600`, `#A33400`, `#C4001F` | **Decisión propia**: tonos oscuros derivados porque `#84BD00` y `#FE5000` no llegan a 4,5:1 sobre blanco | Texto de etiquetas y mensajes de estado |
| Grises neutros de interfaz | **Decisión propia** | Fondos, bordes, texto secundario |
| Inter | Verificado: indicada para «Websites/Applications/Mobile apps»; sustituye a Neue Helvetica LT | Toda la interfaz (`next/font`, autoalojada) |
| Sin cursivas; mayúsculas solo en titulares de ≤ 3 palabras; texto alineado a la izquierda | Verificado (página de tipografía) | Etiquetas de grupo de la navegación |
| «Una sola highlight colour por página» | Verificado | Regla de comunicación de marca; en una herramienta de datos se usan tres para estados, siempre con icono y texto (**decisión propia**) |
| Logotipo, *key line*, iconos de marca, Airbus Design System | **No usados**: el sistema de diseño y los kits son solo para empleados, y no hay proporciones verificables | Iconos de `lucide-react` con trazo uniforme |

Tokens en `app/globals.css`; primitivas en `components/ui/primitives.tsx`; estados en `components/status.tsx`.


## NIMBUS Aerospace · estructura actual

| Sección | Ruta | Qué reúne |
| :--- | :--- | :--- |
| **Inicio** | `/` | Centro de mando en el hero: búsqueda con resultados al vuelo (abre el hallazgo), accesos por estado y tipo, lanzar auditoría (tipo + carpeta), respuestas.csv (coincidencia y descarga), documentos y cláusulas con más defectos, progreso de la revisión humana |
| **Auditoría** | `/auditoria` | Nueva auditoría en tres pasos (documentación, tipo, confirmación) con `POST /api/run`; estado por fase, actividad de los agentes según el log, registro técnico, «Consultar resultados», «Descargar CSV» y «Reintentar ejecución» |
| **Resultados** | `/resultados?tab=hallazgos\|csv` | Hallazgos filtrables con detalle (evidencia, contexto del documento, PDF en la página, cláusula Part-IS, fila de respuestas.csv) y el CSV oficial tal cual |
| **Documentación** | `/documentacion?tab=documentos\|referencias\|extraccion` | Documentos auditados; referencias normativas (Part-IS, parámetros del STD vigente, lista maestra); extracción y PDF locales |
| **Proceso** | `/proceso` | Seis fases (extracción, identificación de requisitos, recuperación de normativa, comparación, verificación, generación de resultados) con estado de código y de última ejecución |

Las rutas anteriores (`/hallazgos`, `/documentos`, `/procesamiento`, `/ejecutar`, `/pipeline`, `/extraccion` y `/auditoria` con filtros de
hallazgos) redirigen a la sección equivalente conservando la consulta.

### Actividad de los agentes

Se deriva solo de líneas reales del registro (`lib/log-progress.ts`): `doc_auditor DOC: …`, `std_comparator DOC: …`, `verifier DOC: …`,
`Regla X falló en DOC` y `<paso> falló`. Con `--mock` o `--no-llm` los agentes con modelo no corren y la interfaz lo indica en lugar
de mostrar actividad.

### Límites de la ejecución desde la interfaz

`lib/server/runner.ts` traslada a `run_audit.py` solo `mock`, `input`, `only`, `no_llm`, `no_vision`, `no_verify` y `workers`. Las opciones
nuevas `--parsed` (auditar JSON ya extraídos) y `--no-rag` solo están disponibles desde la línea de comandos.

### Trazabilidad en el detalle de un hallazgo

- **Cláusula Part-IS**: texto oficial (IR) y material de guía (AMC/GM) desde `data/easa_clauses.json`, que
  `scripts/sync-reference.mjs` copia a `public/reference/` antes de `dev` y `build` (copia ignorada por git).
- **Contexto del documento**: si se carga `docs/<doc>.json` en Procesamiento → Extracción, se localiza la cita literal
  (o el identificador de la ubicación) en el texto extraído, con su página, y la fila de tabla cuyo ID es la ubicación.
- **PDF**: los PDF elegidos en Procesamiento → Ejecución se abren en la página citada (`#page=N`). Se emparejan por el
  nombre de fichero del DocumentRecord, por el código en el nombre (`Doc_006_SRS-SEC-C2L_…`) o por asociación manual
  (necesaria en `00_nucleo`, cuyos nombres no llevan el código). Nada se sube al servidor.
- **respuestas.csv**: fila exacta (igualdad de las cinco columnas) en la tabla y en el detalle.

### Identidad visual

Referencia: airbus.com (página «Airbus en España»): cabecera horizontal, hero panorámico con H1 grande, secciones con etiqueta
y H2, módulo de cifras clave, tarjetas de texto, preguntas frecuentes y pie de página en azul. Colores y tipografía según la tabla
«Línea visual». NIMBUS Aerospace usa un logotipo tipográfico propio; no se usa ningún logotipo ni imagen de Airbus.
Imagen del hero: NASA (ISS, `iss073e0028091`), créditos en `public/images/CREDITS.md`.

### Lo que falta en el backend para ir más allá

| Necesidad | Integración sugerida |
| :--- | :--- |
| Servir `out/extraction/` (texto del documento sin carga manual) | `GET /api/extraction/index` y `GET /api/extraction/docs/<doc>`; el frontend ya valida `DocumentRecord` |
| Servir los PDF del corpus | `GET /api/pdf/<doc>` (por `file_path` del DocumentRecord); el detalle ya abre `#page=N` |
| Imágenes de figuras (`figure_png`) | `GET /api/figure?path=…` restringido a `.cache`/`out` |
| Veredicto por requisito y trazas de agente | Nuevos campos en `AuditTrace` (subiendo `SCHEMA_VERSION`); el frontend los mostraría en el detalle |
| Métricas de calidad (`eval/report.json`) | `GET /api/eval` |

## Interfaz de operario (NIMBUS)

Composición inspirada en una landing de referencia (hero fotográfico con controles en cristal, bloque «¿Qué quieres hacer?»
con lista y tarjeta de datos sobre foto, banda final), adaptada a la marca: Airbus blue `#00205B` y azules de la paleta principal,
sin highlight decorativo (rojo/naranja solo para estados), Inter en la interfaz e Inter Tight en titulares (ambas autoalojadas con
`next/font`), sin cursivas, mayúsculas solo en etiquetas de ≤ 3 palabras. Fotografía de NASA (`public/images/CREDITS.md`).

Barra de navegación flotante siempre visible (`components/nimbus/shell.tsx`) con cuatro secciones y «+ Nueva auditoría»
(`components/nimbus/new-audit.tsx`). Desde el hero se elige el tipo (completa · solo reglas · prueba rápida) y se lanza con un clic
sobre `data/corpus` (`POST /api/run`); «cambiar carpeta» abre el diálogo. La tarjeta del hero muestra el progreso real mientras corre.

| Sección | Ruta | Qué muestra |
| :--- | :--- | :--- |
| **Inicio** | `/` | Defectos / a revisar / descartados, documentos con más defectos, coherencia CSV ↔ auditoría en una línea, progreso si hay una auditoría en curso |
| **Revisión** (cada elemento es un «punto») | `/hallazgos?estado=&tipo=&documento=&h=` | Un documento por fila, plegado; al pulsarlo se despliegan sus hallazgos (con «Desplegar todo»). Se despliegan solos al buscar, al filtrar por documento y el del hallazgo abierto. Búsqueda y filtros de estado y tipo; `?h=<finding_id>` abre su trazabilidad (enlace compartible) |
| **Documentos** | `/documentos?vigencia=` | Control de versiones: versión de cada documento y su vigencia frente a la lista maestra (calculada por `extraction/`), con filtros Vigentes / No vigentes / Fuera de la lista. Cada fila abre la ficha (`components/nimbus/doc-version-dialog.tsx`): historial de versiones (marca la del documento, la vigente y una versión de portada que no figure en el historial), aprobaciones y documentos referenciados con su propia vigencia. En la banda, «Descargar revisión humana» exporta un CSV aparte con las revisiones (provisional) |

Detalle de un hallazgo en un popup grande y centrado (`components/nimbus/finding-workspace.tsx`): a la izquierda lo esencial
(estado, ubicación, justificación, revisión) y la trazabilidad en siete líneas plegables (`components/nimbus/trace-compact.tsx`); el
documento a la derecha (`components/nimbus/doc-viewer.tsx`), con dos vistas:

- **PDF con el error** (por defecto): el PDF original dibujado con pdf.js (`components/nimbus/pdf-marked.tsx`) y un recuadro
  sobre la evidencia con las coordenadas que devolvió Azure Document Intelligence (`.cache/di/<sha256>-*.json`, cruzado por el
  `sha256` del DocumentRecord). `lib/di-boxes.ts` busca, por este orden: la fila de tabla cuya celda es el identificador (sin
  espacios, desempatando con los fragmentos de la cita), las líneas de la cita literal (palabra a palabra en las líneas que la
  empiezan o terminan), el identificador como palabra completa y, en hallazgos de ausencia, la tabla entera. Sobre el corpus
  real sitúa los 277 hallazgos (211 filas, 62 citas, 4 tablas completas). Si no encuentra nada, lo dice y no dibuja nada.
- **Texto extraído**: la página del DocumentRecord con la fila o la cita marcadas (`lib/document-context.ts`).

La página de `evidence_page` difiere de la posición real en 128 de los 277 hallazgos del corpus, por eso las listas no la muestran
y el popup usa siempre la de Document Intelligence (indicando la citada si difiere; en Trazabilidad figura como «Pág. citada»).
El panel izquierdo del hallazgo usa un único sistema de paneles (`components/nimbus/panel.tsx`): mismo recipiente y misma etiqueta
(mayúsculas pequeñas sobre fondo gris) en filas de datos (Documento · Ubicación · En el PDF · Norma · Por qué), Dictamen y Trazabilidad.
Revisión humana como «Dictamen del auditor» (Confirmar en verde · Falso positivo en rojo · «Requiere aclaración» en azul de marca, con motivo): se guarda por ejecución en el
navegador y se exporta aparte (`lib/review-store.tsx`); no modifica respuestas.csv. La norma va siempre visible en una tira compacta
(`components/nimbus/norm-card.tsx`, fila de la tabla de datos); al pulsarla el panel izquierdo muestra solo la norma (panel independiente, sin la tabla, el dictamen ni la trazabilidad) y el panel izquierdo se ensancha con una secuencia (el contenido se oculta, se recoloca ya con el ancho nuevo y reaparece
con las líneas en cascada; el PDF se escala en vivo con el panel y se repinta nítido al asentarse, con el recuadro del error
a la vista) y muestra el texto oficial a tamaño de lectura, las guías AMC/GM y el requisito interno de `norm_refs`.
La ubicación de respuestas.csv se descompone en elemento + tabla + apartado (`lib/ubicacion.ts`, `components/nimbus/location.tsx`). ← / → cambian de hallazgo. Dependencia: `pdfjs-dist`; su
worker se copia a `public/pdfjs/` en `scripts/sync-reference.mjs` (antes de `dev` y `build`).

Rutas locales de solo lectura servidas por Next (`lib/local-files.ts`), con sesión obligatoria:
`GET /local/doc/<doc>` → `out/extraction/docs/<doc>.json`, `GET /local/pdf/<doc>` → el PDF de su `file_path` (restringido a `data/`)
y `GET /local/boxes/<doc>?page=&keys=&quote=&canal=&ubicacion=` → recuadros de la evidencia en pulgadas de DI.
`GET /local/versions` → versión, historial, aprobaciones, fechas, vigencia y referencias de cada DocumentRecord (`lib/doc-versions.ts`).
La raíz del repositorio se puede cambiar con `NIMBUS_REPO_ROOT`.

Cadena de trazabilidad (`components/nimbus/trace-chain.tsx`): justificación y revisión humana arriba; debajo, la cadena
documento de origen (página, PDF) → evidencia literal → detección (regla/modelo, confianza, claves) → norma (texto Part-IS)
→ verificación → decisión del validador → fila exacta de respuestas.csv.

Navegación: la barra es la misma en todas las páginas (en Inicio «Nueva auditoría» lleva al panel del hero), el indicador de
sección se desliza y cada página entra con una transición (`app/template.tsx`, clases en `globals.css`; se anulan con
`prefers-reduced-motion`). **Temporal:** selector «Tipografía» en el pie para comparar Inter con IBM Plex Sans, Archivo, Public Sans
y Source Sans 3 (se quitará al elegir).

Las vistas anteriores siguen como «Vista técnica» en el pie (`/resultados`, `/auditoria`, `/documentacion`, `/proceso`).
Por defecto se cargan los datos reales; «Ejemplo» (pie) usa `mock_data.json`.

### Inicio de sesión y roles

Sin sesión, cualquier página lleva a `/login` y los datos (`/api/*`, `/local/*`) responden 401. Usuarios iniciales (se crean
solo si la tabla `users` está vacía; el administrador puede cambiarles la contraseña o desactivarlos):

| Usuario | Contraseña | Rol | Puede |
| :--- | :--- | :--- | :--- |
| `calidad` | `calidad2026` | Auditor de calidad | Ver los hallazgos a dictaminar (defecto y revisar) y dictaminarlos |
| `tecnico` | `tecnico2026` | Auditor de análisis técnico | Ver todo, incluidos descartados, detalle interno del motor y vista técnica; no dictamina |
| `admin` | `admin2026` | Administrador general (perfil prototipo «Elena Ruiz») | No dictamina. **Administración** (`/admin`): coste y uso de modelos, historial, subir documentación (se procesa sola) y usuarios |

> **Seguridad:** estas contraseñas son públicas. Con `NODE_ENV=production` (`next start`) las cuentas que aún las conservan
> **no pueden iniciar sesión** (cámbialas antes desde Administración → Usuarios, o define `NIMBUS_ALLOW_DEMO_PASSWORDS=1`
> solo para una demo). Define también `NIMBUS_AUTH_SECRET` (≥ 32 caracteres aleatorios). Inicio de sesión limitado a
> 5 fallos por usuario y 30 por IP cada 15 min; cambiar una contraseña cierra las sesiones abiertas de esa cuenta.

**Administrador: Google Authenticator obligatorio (2FA, TOTP).** Tras la contraseña se pide el código de 6 dígitos. La
primera vez se muestra un QR (y la clave para escribirla a mano) para darlo de alta; el alta se confirma con el primer
código válido. Vale cualquier app TOTP (Google/Microsoft Authenticator, Authy…). Detalles (`lib/server/totp.ts`):

- La sesión del administrador lleva la marca de segundo factor; sin ella, `proxy.ts` y las rutas la rechazan (también si
  alguien pasa a ser admin con la sesión abierta).
- Secreto TOTP cifrado en la BBDD (AES-256-GCM, clave derivada de `NIMBUS_AUTH_SECRET`/`.auth-secret`); cada código solo
  vale una vez; ±30 s de margen de reloj; los códigos erróneos cuentan para el límite de intentos.
- Móvil perdido: otro administrador pulsa **Restablecer 2FA** en Administración → Usuarios (uno mismo no puede), o en el
  servidor `node scripts/reset-2fa.mjs <usuario>`. **Si cambias el secreto de sesión**, los secretos TOTP ya no se pueden
  descifrar: restablece la 2FA de cada administrador con ese script.

Qué recibe cada rol (lo filtra el servidor, `lib/server/repo.ts`; el navegador nunca recibe lo que su rol no puede ver):

| Dato | calidad | tecnico | admin |
| :--- | :---: | :---: | :---: |
| Hallazgos `defecto` y `revisar` (justificación, cita, página, norma, confianza, veredicto) | ✓ | ✓ | ✓ |
| Hallazgos `descartado` | — | ✓ | ✓ |
| Regla de origen, claves de emparejamiento, notas del validador, modelos usados | — | ✓ | ✓ |
| Log y comando de la ejecución (`/api/status`) | — | ✓ | ✓ |
| Vistas técnicas `/resultados` y `/proceso` | — (→ `/hallazgos`) | ✓ | ✓ |
| Dictaminar (`PUT/DELETE /api/reviews`) | ✓ | — | — |
| Lanzar auditorías y subir PDF (`POST /api/run`, `/local/upload`) | — | — | ✓ |
| Usuarios, tarifas, historial y coste (`/auth/users`, `/local/admin/*`) | — | — | ✓ |

- `lib/auth.ts`: sesión en cookie httpOnly firmada con HMAC (8 h) y permisos por rol. Sin BBDD (lo usa `proxy.ts`).
  `NIMBUS_AUTH_SECRET` fija el secreto (si no, se genera en `frontend/.auth-secret`, ignorado en git).
- `proxy.ts` (el antiguo *middleware* en Next 16): primera barrera; exige sesión y aparta las áreas de administración y técnicas.
- `lib/server/users.ts`: `requireUser(permiso)` en cada ruta de datos comprueba en la BBDD que la cuenta sigue **activa** y
  usa su rol **actual** (una baja o un cambio de rol se aplican en la siguiente petición, sin esperar a que caduque la cookie).
- Rutas `/auth/login`, `/auth/logout`, `/auth/me`, `/auth/users` (GET lista, POST alta), `/auth/users/<usuario>` (PATCH nombre,
  rol, activo, contraseña). Siempre queda al menos un administrador activo y nadie puede desactivarse a sí mismo.
- Área de administración (`app/admin`, `components/admin/`, permiso `manage`; `/` lleva al administrador a `/admin`):
  - **Panel**: coste estimado (tokens × tarifa; la caché local no se factura), llamadas, tokens, uso por agente, histórico por
    ejecución (`GET /local/admin/usage` ← tabla `usage`), calidad en la clave de desarrollo (`eval/report.json`) y tarifas
    editables guardadas en la BBDD (`/local/admin/prices`).
  - **Documentación**: `POST /local/upload` guarda los PDF en `data/subidas/<fecha-hora>/` (ignorado en git; solo PDF reales,
    máx. 50 MB) y lanza su procesado completo (`POST /api/run`).
  - **Usuarios**: alta, rol, activar/desactivar y contraseña.
  - `GET /local/admin/history`: trabajos lanzados (quién, opciones, estado, duración, coste), ejecuciones, coste por usuario y
    registro de acciones.
- En producción: Microsoft Entra ID (OIDC) con los grupos del directorio como roles.

### Backend y base de datos
### Propuesta de corrección (detalle del hallazgo, debajo del Dictamen)

Bajo demanda, quien revisa (permiso `review`) pulsa «Generar propuesta» y el sistema propone cómo corregir el hallazgo
para que cumpla. Es una ayuda para la persona: **no** forma parte de la auditoría, **no** cambia el documento, `audit_traces.json`
ni `respuestas.csv`, y siempre se muestra como propuesta para revisar.

- **El modo lo decide el código, no el modelo** (`agents/propuesta.py`, `modo_de`), según la familia del documento y el tipo:

  | Modo | Cuándo | Qué propone |
  | :--- | :--- | :--- |
  | Nueva redacción | núcleo, especificaciones, políticas, procedimientos, interfaces | el punto reescrito con el cambio mínimo (texto actual y propuesta, con las diferencias resaltadas) |
  | Texto a añadir | «Cobertura faltante» en esos documentos | el texto que falta y dónde iría |
  | Acción correctiva | registros, verificación, evaluaciones de riesgo, auditorías, **proveedores** | qué hacer en la realidad: esas evidencias (o la respuesta de un tercero) no se reescriben, porque sería falsearlas |
  | Qué comprobar | «No verificable» | la evidencia que falta y dónde debe constar |

- **Contexto que recibe el modelo** (pool `REASONING`): la cita literal, el texto del documento alrededor (en tablas: título,
  cabecera de columnas y fila; `out/extraction/docs/`), la justificación, el texto de la cláusula Part-IS (`data/easa_clauses.json`)
  y, si el hallazgo se apoya en él, el STD-SEC-001 citado (v2.0 o v3.0).
- **Sin datos inventados**: si falta un plazo, un responsable o un valor, deja un hueco (`[PLAZO A DEFINIR]`), que la interfaz
  resalta. **Salvaguardas** del backend, mostradas como avisos: cifras de la propuesta que no salen de ninguna fuente, fragmento de
  norma que no aparece literal, propuesta igual al original. El texto que se sustituye solo se acepta si está literal en la cita o
  en el documento (si no, se usa la cita).
- **Backend** (`lib/server/propuestas.ts` → `tools/web_bridge.py` → `agents/propuesta.py`): `POST /api/propuesta {finding_id, regenerar?}`
  lanza la generación en segundo plano (el modelo puede tardar) y `GET /api/propuesta?finding_id=` devuelve `ninguna | generando |
  lista | error`; la interfaz consulta cada 2,5 s (`lib/propuesta.ts`). Se guardan en `out/propuestas/<run_id>/` (ignorado en git);
  `GET /api/propuestas` las lista para la exportación. `proxy.ts`: pedirla o validarla exige `review` (403 si no); verla, solo sesión.
- **Validación humana** (panel, solo con `review`): «Aceptar» tal cual, «Editar» (p. ej. completar `[PLAZO A DEFINIR]`) y
  aceptar, o «Descartar»; «Deshacer» la devuelve a pendiente. Se guarda en el fichero de la propuesta (`revision`: estado, texto
  final, si se editó, quién —usuario y rol de la sesión, comprobados en la BBDD— y cuándo) con
  `POST /api/propuesta/revision`. Con una validación hecha no se puede regenerar (primero «Deshacer»).
- **Informe de correcciones** (PDF; `agents/informe_correcciones.py`, PyMuPDF): solo las propuestas **aceptadas**, con el texto
  final, agrupadas por documento (texto actual → corregido, texto a añadir, o acción correctiva sin tocar la evidencia), la norma,
  el dictamen y la nota del auditor de este navegador, y quién la validó. Botón «Informe de correcciones» en la banda de
  Documentos (toda la auditoría) y en la ficha de cada documento: `POST /api/informe-correcciones {doc?, reviews}` (cualquier
  sesión; 409 si aún no hay ninguna aceptada). «Descargar propuesta» (vista ampliada de la propuesta) da el PDF de UNA sola
  propuesta en cualquier estado (`finding_id` en el mismo endpoint; si no está validada, el PDF lo indica), con su base
  normativa y los puntos a verificar (lo que el sistema ha tenido que suponer). Desde la línea de órdenes: `.venv/bin/python -m agents.informe_correcciones [DOC] > informe.pdf`.
- **Exportación**: el CSV de revisión humana añade `propuesta_tipo`, `propuesta_estado` (Aceptada, Descartada, Sin validar) y
  `propuesta` (el texto final; vacío si se descartó) de cada hallazgo revisado que la tenga.
- **Probar la calidad** sobre hallazgos reales antes de tocar el prompt (`agents/prompts/propuesta.txt`):
  `.venv/bin/python tools/prueba_propuesta.py [finding_id …]` (escribe `out/prueba_propuestas.json`).

### Subida de documentación: endpoint pendiente en el backend

SQLite con el módulo integrado `node:sqlite` (sin dependencias nativas). Fichero `frontend/.data/nimbus.db` (o `NIMBUS_DB`),
ignorado en git; se crea y migra solo al primer uso (`lib/server/db.ts`).

| Tabla | Contenido |
| :--- | :--- |
| `users` | cuentas: usuario, nombre, rol, activo, último acceso; contraseña con **scrypt** y sal aleatoria de 16 bytes (nunca en claro) |
| `runs` · `documents` · `findings` | cada ejecución auditada (de `audit_traces.json`) con su `respuestas.csv` original |
| `reviews` | dictamen humano por hallazgo: marca, nota, quién y cuándo (antes en `localStorage`) |
| `jobs` | historial de procesamiento lanzado desde la web: usuario, opciones, comando, estado, código de salida, duración, final del log |
| `usage` | uso de modelos por ejecución, pool y endpoint (de `eval/usage.jsonl`) |
| `prices` | tarifas USD/millón de tokens fijadas por el administrador (si no hay fila, las de `lib/admin-model.ts`) |
| `audit_log` | inicios de sesión (también fallidos), altas y cambios de usuario, auditorías, dictámenes, subidas y tarifas |

Importación (`lib/server/ingest.ts`, como mucho cada 5 s al consultar datos): `out/audit_traces.json`, cada
`eval/runs/out/*/audit_traces.json` y `eval/usage.jsonl`. Cada fichero se reimporta solo si cambia su tamaño o fecha. El
backend Python no cambia: sigue escribiendo los mismos ficheros.
