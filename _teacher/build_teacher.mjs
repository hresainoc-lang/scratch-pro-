// 產生 js/teacher-data.js：老師專區的參考解答（加密）。
//   node _teacher/build_teacher.mjs                      改了解答或題庫後重新產生，密碼不變、也不需要知道密碼
//   TEACHER_PASSWORD='新密碼' node _teacher/build_teacher.mjs   換密碼
// 作法：解答用公鑰加密；能解開的私鑰用老師密碼鎖住。公鑰放在產生的檔案裡，所以重新產生不需要密碼。
import { spawnSync } from 'node:child_process';
import { createHash, webcrypto } from 'node:crypto';
import { existsSync, writeFileSync } from 'node:fs';
import { gzipSync } from 'node:zlib';
import { fileURLToPath } from 'node:url';
import { COURSE_PROBLEMS } from '../js/course.js';
import { grade } from '../js/engine.js';
import { clean } from '../js/vault.js';

const S = webcrypto.subtle, OUT = fileURLToPath(new URL('../js/teacher-data.js', import.meta.url));
const b64 = (b) => Buffer.from(b).toString('base64'), rand = (n) => webcrypto.getRandomValues(new Uint8Array(n));
const RSA = { name: 'RSA-OAEP', hash: 'SHA-256' };

const run = spawnSync('python3', [fileURLToPath(new URL('./solutions.py', import.meta.url))], { encoding: 'utf8', maxBuffer: 1e8 });
if (run.status) { console.error(run.stderr); process.exit(1); }
const text = run.stdout.trim(), answers = JSON.parse(text);
let bad = 0;
for (const p of COURSE_PROBLEMS) {
  const fail = answers[p.id] ? grade(answers[p.id], p.cases, p.line).filter((r) => !r.ok) : null;
  if (!fail) { console.error(`${p.id} ${p.title}：沒有解答`); bad++; }
  else if (fail.length) { console.error(`${p.id} ${p.title}：${fail.length} 筆不對`, JSON.stringify(fail[0])); bad++; }
}
if (bad) process.exit(1);

let old = existsSync(OUT) ? (await import(OUT)).BOX : {};
const password = process.env.TEACHER_PASSWORD;
if (password) {
  if (clean(password).length < 10) { console.error('密碼至少要 10 個字（不算空白和減號）。加密檔是公開的，太短會被猜中。'); process.exit(1); }
  const pair = await S.generateKey({ ...RSA, modulusLength: 3072, publicExponent: new Uint8Array([1, 0, 1]) }, true, ['encrypt', 'decrypt']);
  const salt = rand(16), lockIv = rand(12), rounds = 600000;
  const base = await S.importKey('raw', new TextEncoder().encode(clean(password)), 'PBKDF2', false, ['deriveKey']);
  const kek = await S.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt, iterations: rounds }, base, { name: 'AES-GCM', length: 256 }, false, ['encrypt']);
  const lock = await S.encrypt({ name: 'AES-GCM', iv: lockIv }, kek, await S.exportKey('pkcs8', pair.privateKey));
  old = { pub: b64(await S.exportKey('spki', pair.publicKey)), salt: b64(salt), rounds, lockIv: b64(lockIv), lock: b64(lock) };
} else if (!old.pub) { console.error('第一次產生要用 TEACHER_PASSWORD 設定密碼。'); process.exit(1); }

const sum = createHash('sha256').update(text).digest('hex');
if (sum === old.sum) console.log('解答沒有改變，不用重新產生。');
else {
  const pub = await S.importKey('spki', Buffer.from(old.pub, 'base64'), RSA, false, ['encrypt']);
  const raw = rand(32), iv = rand(12), key = await S.importKey('raw', raw, 'AES-GCM', false, ['encrypt']);
  const body = await S.encrypt({ name: 'AES-GCM', iv }, key, gzipSync(text, { level: 9 }));
  const box = { ...old, sum, iv: b64(iv), key: b64(await S.encrypt('RSA-OAEP', pub, raw)), body: b64(body) };
  writeFileSync(OUT, `// 由 _teacher/build_teacher.mjs 產生，請勿手動修改。加密的參考解答，要有老師密碼才能打開。\nexport const BOX = ${JSON.stringify(box, null, 1)};\n`);
  console.log(`${Object.keys(answers).length} 題解答，${Math.round(body.byteLength / 1024)} KB`);
}
