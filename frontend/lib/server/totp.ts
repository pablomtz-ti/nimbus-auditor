/**
 * Segundo factor TOTP (RFC 6238: HMAC-SHA1, 6 dígitos, 30 s), compatible con Google Authenticator, Microsoft
 * Authenticator, Authy, 1Password…  Sin dependencias: node:crypto.
 *
 *  - El secreto (20 bytes aleatorios) se guarda CIFRADO en la BBDD (AES-256-GCM, clave derivada de NIMBUS_AUTH_SECRET /
 *    .auth-secret con deriveKey). Robar solo nimbus.db no permite generar códigos.
 *    Ojo: si se cambia el secreto de sesión, los secretos TOTP dejan de poder descifrarse y hay que volver a dar de alta
 *    el Authenticator (scripts/reset-2fa.mjs <usuario>).
 *  - Ventana de ±1 paso (±30 s) para desfases de reloj.
 *  - Anti-reutilización: se guarda el último paso aceptado; un código ya usado (o uno anterior) no vale otra vez.
 */
import { createCipheriv, createDecipheriv, createHmac, randomBytes, timingSafeEqual } from "node:crypto";
import QRCode from "qrcode";
import { deriveKey } from "@/lib/auth";

const ISSUER = "NIMBUS";
const STEP = 30;
const DIGITS = 6;
const WINDOW = 1;
const B32 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567";

export function base32Encode(buf: Buffer): string {
  let bits = 0;
  let value = 0;
  let out = "";
  for (const byte of buf) {
    value = (value << 8) | byte;
    bits += 8;
    while (bits >= 5) {
      out += B32[(value >>> (bits - 5)) & 31];
      bits -= 5;
    }
  }
  if (bits > 0) out += B32[(value << (5 - bits)) & 31];
  return out;
}

export function base32Decode(s: string): Buffer {
  const clean = s.replace(/[\s=-]/g, "").toUpperCase();
  let bits = 0;
  let value = 0;
  const out: number[] = [];
  for (const ch of clean) {
    const i = B32.indexOf(ch);
    if (i < 0) throw new Error("base32 no válido");
    value = (value << 5) | i;
    bits += 5;
    if (bits >= 8) {
      out.push((value >>> (bits - 8)) & 255);
      bits -= 8;
    }
  }
  return Buffer.from(out);
}

/** Código de un paso concreto (HOTP, RFC 4226). */
export function hotp(key: Buffer, counter: number): string {
  const msg = Buffer.alloc(8);
  msg.writeBigUInt64BE(BigInt(counter));
  const h = createHmac("sha1", key).update(msg).digest();
  const off = h[h.length - 1] & 0x0f;
  const bin = ((h[off] & 0x7f) << 24) | (h[off + 1] << 16) | (h[off + 2] << 8) | h[off + 3];
  return String(bin % 10 ** DIGITS).padStart(DIGITS, "0");
}

export const currentStep = (now = Date.now()) => Math.floor(now / 1000 / STEP);

/**
 * Comprueba un código contra el secreto (base32). Devuelve el paso aceptado, o null si no vale. Rechaza pasos ≤ lastStep
 * (código ya usado). Comparación en tiempo constante.
 */
export function verifyTotp(secretB32: string, code: string, lastStep: number | null, now = Date.now()): number | null {
  const c = code.replace(/\s/g, "");
  if (!new RegExp(`^\\d{${DIGITS}}$`).test(c)) return null;
  const key = base32Decode(secretB32);
  const step = currentStep(now);
  let found: number | null = null;
  for (let d = -WINDOW; d <= WINDOW; d++) {
    const s = step + d;
    const ok = timingSafeEqual(Buffer.from(hotp(key, s)), Buffer.from(c));
    if (ok && (lastStep === null || s > lastStep) && found === null) found = s;
  }
  return found;
}

export const newSecret = () => base32Encode(randomBytes(20));

export function otpauthUri(username: string, secretB32: string): string {
  const label = encodeURIComponent(`${ISSUER}:${username}`);
  return `otpauth://totp/${label}?secret=${secretB32}&issuer=${encodeURIComponent(ISSUER)}&algorithm=SHA1&digits=${DIGITS}&period=${STEP}`;
}

/** QR del alta (PNG en data: URL) para escanear con Google Authenticator. */
export function qrDataUrl(uri: string): Promise<string> {
  return QRCode.toDataURL(uri, { errorCorrectionLevel: "M", margin: 1, width: 220 });
}

// ── Cifrado del secreto en la BBDD ───────────────────────────────────────────────────────────────────────────────
const key = () => deriveKey("totp-v1");

export function sealSecret(secretB32: string): string {
  const iv = randomBytes(12);
  const c = createCipheriv("aes-256-gcm", key(), iv);
  const enc = Buffer.concat([c.update(secretB32, "utf8"), c.final()]);
  return ["v1", iv.toString("base64url"), c.getAuthTag().toString("base64url"), enc.toString("base64url")].join(".");
}

export function openSecret(sealed: string): string | null {
  const [v, iv, tag, enc] = sealed.split(".");
  if (v !== "v1" || !iv || !tag || !enc) return null;
  try {
    const d = createDecipheriv("aes-256-gcm", key(), Buffer.from(iv, "base64url"));
    d.setAuthTag(Buffer.from(tag, "base64url"));
    return Buffer.concat([d.update(Buffer.from(enc, "base64url")), d.final()]).toString("utf8");
  } catch {
    return null; // secreto de sesión cambiado o dato manipulado
  }
}
