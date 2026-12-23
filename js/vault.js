// 用老師密碼打開 js/teacher-data.js（加密的參考解答）。密碼不在網站裡，也不會存下來。
const bytes = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
export const clean = (pw) => pw.normalize('NFKC').toLowerCase().replace(/[\s-]/g, '');
// 密碼錯誤時回傳 null
export async function unlock(box, password) {
  const S = crypto.subtle;
  const base = await S.importKey('raw', new TextEncoder().encode(clean(password)), 'PBKDF2', false, ['deriveKey']);
  const kek = await S.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt: bytes(box.salt), iterations: box.rounds }, base, { name: 'AES-GCM', length: 256 }, false, ['decrypt']);
  let pkcs8;
  try { pkcs8 = await S.decrypt({ name: 'AES-GCM', iv: bytes(box.lockIv) }, kek, bytes(box.lock)); } catch { return null; }
  const priv = await S.importKey('pkcs8', pkcs8, { name: 'RSA-OAEP', hash: 'SHA-256' }, false, ['decrypt']);
  const key = await S.importKey('raw', await S.decrypt('RSA-OAEP', priv, bytes(box.key)), 'AES-GCM', false, ['decrypt']);
  const zip = await S.decrypt({ name: 'AES-GCM', iv: bytes(box.iv) }, key, bytes(box.body));
  return new Response(new Blob([zip]).stream().pipeThrough(new DecompressionStream('gzip'))).json();
}
