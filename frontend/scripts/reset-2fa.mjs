/**
 * Recuperación: restablece Google Authenticator (2FA) de una cuenta desde el propio servidor, p. ej. si el único
 * administrador pierde el móvil. Requiere acceso al servidor (no hay forma de hacerlo desde la web sin otro admin).
 *
 *   node scripts/reset-2fa.mjs <usuario>
 *
 * Borra el secreto TOTP y cierra las sesiones abiertas de esa cuenta; en su próximo acceso tendrá que escanear un QR
 * nuevo. Base de datos: NIMBUS_DB o frontend/.data/nimbus.db (como lib/server/db.ts).
 */
import path from "node:path";
import { DatabaseSync } from "node:sqlite";
import { fileURLToPath } from "node:url";

const user = (process.argv[2] ?? "").trim().toLowerCase();
if (!user) {
  console.error("Uso: node scripts/reset-2fa.mjs <usuario>");
  process.exit(2);
}
const root = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const file = path.resolve(process.env.NIMBUS_DB ?? path.join(root, ".data", "nimbus.db"));
const db = new DatabaseSync(file);
db.exec("PRAGMA busy_timeout = 5000;");
const now = new Date().toISOString();
const r = db
  .prepare("UPDATE users SET totp_secret = NULL, totp_pending = NULL, totp_last_step = NULL, pwd_changed_at = ?, updated_at = ? WHERE username = ?")
  .run(now, now, user);
if (!r.changes) {
  console.error(`No existe el usuario «${user}» en ${file}`);
  process.exit(1);
}
db.prepare("INSERT INTO audit_log (user_id, action, detail) VALUES (NULL, '2fa_restablecida_servidor', ?)").run(JSON.stringify({ user }));
console.log(`2FA de «${user}» restablecida. En su próximo inicio de sesión tendrá que dar de alta Google Authenticator.`);
