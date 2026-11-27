/**
 * Base de datos local de la plataforma (SQLite, módulo integrado `node:sqlite` de Node ≥ 22; sin dependencias nativas).
 * Solo se usa en el servidor de Next (rutas /api/*, /auth/* y /local/*); nunca en proxy.ts ni en el navegador.
 *
 * Fichero: NIMBUS_DB o frontend/.data/nimbus.db (ignorado en git). Se crea y se migra solo al primer uso.
 *
 * Tablas
 *  - users      cuentas (contraseña: scrypt + sal aleatoria; nunca en claro), rol y estado activo.
 *  - runs       una fila por ejecución auditada (run_id de audit_traces.json) + respuestas.csv original.
 *  - documents  documentos de cada ejecución (DocRun).
 *  - findings   hallazgos de cada ejecución (columnas indexadas + JSON completo del Finding).
 *  - reviews    dictamen humano por hallazgo (quién, cuándo, marca y nota).
 *  - jobs       historial de procesamiento lanzado desde la web (quién, opciones, duración, código de salida, log).
 *  - usage      uso de modelos agregado por ejecución, pool y endpoint (de eval/usage.jsonl).
 *  - prices     tarifas USD / millón de tokens editadas por el administrador (si no hay fila: lib/admin-model.ts).
 *  - audit_log  registro de acciones (inicios de sesión, altas, ejecuciones, dictámenes, tarifas).
 *  - meta       control de importación de ficheros (ruta → tamaño y fecha).
 */
import { mkdirSync } from "node:fs";
import path from "node:path";
import { DatabaseSync } from "node:sqlite";

export const DB_PATH = path.resolve(process.env.NIMBUS_DB ?? path.join(process.cwd(), ".data", "nimbus.db"));

const SCHEMA = `
CREATE TABLE IF NOT EXISTS users (
  id            INTEGER PRIMARY KEY,
  username      TEXT NOT NULL UNIQUE COLLATE NOCASE,
  name          TEXT NOT NULL,
  role          TEXT NOT NULL CHECK (role IN ('calidad','tecnico','admin')),
  salt          TEXT NOT NULL,
  hash          TEXT NOT NULL,
  active        INTEGER NOT NULL DEFAULT 1,
  created_at    TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  updated_at    TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  last_login_at TEXT
);

CREATE TABLE IF NOT EXISTS runs (
  run_id         TEXT PRIMARY KEY,
  started_at     TEXT NOT NULL,
  input_dir      TEXT NOT NULL,
  total_seconds  REAL NOT NULL DEFAULT 0,
  schema_version TEXT NOT NULL,
  corpus_rules   TEXT NOT NULL,          -- JSON
  csv_text       TEXT,                   -- respuestas.csv tal cual
  source_path    TEXT,                   -- de dónde se importó
  n_docs         INTEGER NOT NULL DEFAULT 0,
  n_defecto      INTEGER NOT NULL DEFAULT 0,
  n_revisar      INTEGER NOT NULL DEFAULT 0,
  n_descartado   INTEGER NOT NULL DEFAULT 0,
  imported_at    TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS runs_started ON runs(started_at);

CREATE TABLE IF NOT EXISTS documents (
  run_id    TEXT NOT NULL REFERENCES runs(run_id) ON DELETE CASCADE,
  pos       INTEGER NOT NULL,
  doc_code  TEXT NOT NULL,
  family    TEXT NOT NULL,
  seconds   REAL NOT NULL DEFAULT 0,
  n_defecto INTEGER NOT NULL DEFAULT 0,
  n_revisar INTEGER NOT NULL DEFAULT 0,
  error     TEXT,
  PRIMARY KEY (run_id, pos)
);

CREATE TABLE IF NOT EXISTS findings (
  run_id      TEXT NOT NULL REFERENCES runs(run_id) ON DELETE CASCADE,
  pos         INTEGER NOT NULL,
  finding_key TEXT NOT NULL,
  documento   TEXT NOT NULL,
  ubicacion   TEXT NOT NULL,
  tipo        TEXT NOT NULL,
  clausula    TEXT NOT NULL,
  canal       TEXT NOT NULL,
  source      TEXT NOT NULL,
  status      TEXT NOT NULL,
  confidence  REAL NOT NULL,
  verdict     TEXT NOT NULL,
  data        TEXT NOT NULL,             -- JSON del Finding completo
  PRIMARY KEY (run_id, pos)
);
CREATE INDEX IF NOT EXISTS findings_status ON findings(run_id, status);
CREATE INDEX IF NOT EXISTS findings_doc ON findings(run_id, documento);

CREATE TABLE IF NOT EXISTS reviews (
  run_id      TEXT NOT NULL,
  finding_key TEXT NOT NULL,
  mark        TEXT NOT NULL CHECK (mark IN ('acuerdo','desacuerdo','duda')),
  note        TEXT NOT NULL DEFAULT '',
  user_id     INTEGER REFERENCES users(id),
  at          TEXT NOT NULL,
  PRIMARY KEY (run_id, finding_key)
);

CREATE TABLE IF NOT EXISTS jobs (
  id          INTEGER PRIMARY KEY,
  user_id     INTEGER REFERENCES users(id),
  options     TEXT NOT NULL,             -- JSON
  cmd         TEXT NOT NULL,
  state       TEXT NOT NULL CHECK (state IN ('running','ok','error','interrupted')),
  rc          INTEGER,
  run_id      TEXT,
  started_at  TEXT NOT NULL,
  finished_at TEXT,
  seconds     REAL,
  log_tail    TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS usage (
  run_id     TEXT NOT NULL,
  pool       TEXT NOT NULL,
  endpoint   TEXT NOT NULL,
  calls      INTEGER NOT NULL,
  cached     INTEGER NOT NULL,
  tokens_in  INTEGER NOT NULL,
  tokens_out INTEGER NOT NULL,
  latency_ms INTEGER NOT NULL,
  first_ts   TEXT NOT NULL,
  last_ts    TEXT NOT NULL,
  PRIMARY KEY (run_id, pool, endpoint)
);

CREATE TABLE IF NOT EXISTS prices (
  endpoint   TEXT PRIMARY KEY,
  input      REAL,                       -- NULL = sin tarifa
  output     REAL,
  updated_by INTEGER REFERENCES users(id),
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS audit_log (
  id      INTEGER PRIMARY KEY,
  at      TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  user_id INTEGER REFERENCES users(id),
  action  TEXT NOT NULL,
  detail  TEXT                           -- JSON
);
CREATE INDEX IF NOT EXISTS audit_at ON audit_log(at);

CREATE TABLE IF NOT EXISTS meta (
  key   TEXT PRIMARY KEY,
  value TEXT NOT NULL
);
`;

/** Usuarios iniciales (los de demostración de siempre; contraseñas en el README). Solo si la tabla está vacía. */
export const SEED_USERS = [
  { username: "calidad", name: "Auditoría de calidad", role: "calidad", salt: "b28c245c377545cea7f4414d95f4d4cd", hash: "6df264b40edbf07987c3e6ffa0dc3a964c93e65144748895ddd20b1da98d0a29" },
  { username: "tecnico", name: "Análisis técnico", role: "tecnico", salt: "f8f136b0080bf9cd0ee214885fbc0970", hash: "b97108125dd34e8e4b1438652ac183f37ea9941aaccd273aeccc40628009ff35" },
  { username: "admin", name: "Elena Ruiz", role: "admin", salt: "105cb0512badf1ea6cde9afcd55f39d5", hash: "00d8eb2d9f877d1461f059f85de502c7714c37c003b787c83fd36be6c2fc7336" },
];

/**
 * Columnas añadidas después de crear la BBDD. Idempotente. Se aplica al abrir y también sobre una conexión ya abierta
 * cuando cambia MIGRATION (el modo dev de Next conserva la conexión en globalThis entre recargas de código).
 */
const MIGRATION = 2;
function migrate(db: DatabaseSync) {
  const cols = new Set((db.prepare("PRAGMA table_info(users)").all() as { name: string }[]).map((c) => c.name));
  // Fecha del último cambio de contraseña o restablecimiento de 2FA (las sesiones emitidas antes dejan de valer).
  if (!cols.has("pwd_changed_at")) db.exec("ALTER TABLE users ADD COLUMN pwd_changed_at TEXT");
  // Segundo factor TOTP (lib/server/totp.ts): secreto cifrado, secreto pendiente de confirmar en el alta y último paso usado.
  if (!cols.has("totp_secret")) db.exec("ALTER TABLE users ADD COLUMN totp_secret TEXT");
  if (!cols.has("totp_pending")) db.exec("ALTER TABLE users ADD COLUMN totp_pending TEXT");
  if (!cols.has("totp_last_step")) db.exec("ALTER TABLE users ADD COLUMN totp_last_step INTEGER");
}

function open(): DatabaseSync {
  mkdirSync(path.dirname(DB_PATH), { recursive: true });
  const db = new DatabaseSync(DB_PATH);
  db.exec("PRAGMA journal_mode = WAL; PRAGMA foreign_keys = ON; PRAGMA busy_timeout = 5000;");
  db.exec(SCHEMA);
  migrate(db);
  g.__nimbusMigration = MIGRATION;
  const { n } = db.prepare("SELECT COUNT(*) AS n FROM users").get() as { n: number };
  if (n === 0) {
    const ins = db.prepare("INSERT INTO users (username, name, role, salt, hash) VALUES (?, ?, ?, ?, ?)");
    for (const u of SEED_USERS) ins.run(u.username, u.name, u.role, u.salt, u.hash);
  }
  // Un proceso de auditoría no sobrevive a un reinicio del servidor.
  db.prepare("UPDATE jobs SET state = 'interrupted', finished_at = ? WHERE state = 'running'").run(new Date().toISOString());
  return db;
}

// Una sola conexión por proceso (el modo dev de Next recarga módulos: se guarda en globalThis).
const g = globalThis as unknown as { __nimbusDb?: DatabaseSync; __nimbusMigration?: number };
export function db(): DatabaseSync {
  const conn = (g.__nimbusDb ??= open());
  if (g.__nimbusMigration !== MIGRATION) {
    migrate(conn);
    g.__nimbusMigration = MIGRATION;
  }
  return conn;
}

/** Ejecuta fn dentro de una transacción (BEGIN IMMEDIATE … COMMIT / ROLLBACK). */
export function tx<T>(fn: (d: DatabaseSync) => T): T {
  const d = db();
  d.exec("BEGIN IMMEDIATE");
  try {
    const r = fn(d);
    d.exec("COMMIT");
    return r;
  } catch (e) {
    d.exec("ROLLBACK");
    throw e;
  }
}

/** Registro de acciones (no falla nunca la petición que lo llama). */
export function logAction(userId: number | null, action: string, detail?: unknown) {
  try {
    db().prepare("INSERT INTO audit_log (user_id, action, detail) VALUES (?, ?, ?)").run(userId, action, detail === undefined ? null : JSON.stringify(detail));
  } catch {
    /* el registro no debe romper la operación */
  }
}
