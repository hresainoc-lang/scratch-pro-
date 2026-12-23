// 成績檔（CSV）的欄位、寫出與讀入。學生的「下載成績」和老師的「學生成績」共用。
export const HEAD = ['姓名', '單元', '題目', '通過測資', '全部測資', '評分次數', '最佳成績時間'];
// 開頭是 = + - @ 的文字前面加 '，避免試算表把它當成公式
const cell = (v) => { let s = String(v); if (/^[=+\-@\t]/.test(s)) s = "'" + s; return `"${s.replace(/"/g, '""')}"`; };
export const toCsv = (rows) => '\ufeff' + rows.map((r) => r.map(cell).join(',')).join('\r\n');
export function parseCsv(text) {
  const rows = []; let row = [''], quoted = false; text = text.replace(/^\ufeff/, '');
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) { if (c !== '"') row[row.length - 1] += c; else if (text[i + 1] === '"') { row[row.length - 1] += '"'; i++; } else quoted = false; }
    else if (c === '"') quoted = true;
    else if (c === ',') row.push('');
    else if (c === '\n') { rows.push(row); row = ['']; }
    else if (c !== '\r') row[row.length - 1] += c;
  }
  rows.push(row);
  return rows.map((r) => r.map((v) => v.replace(/^'(?=[=+\-@\t])/, '').trim())).filter((r) => r.some(Boolean));
}
// 一個成績檔 → 一筆一筆的成績；不是成績檔就丟出錯誤
export function readScores(text) {
  const [head, ...rows] = parseCsv(text), at = HEAD.map((k) => head?.indexOf(k) ?? -1);
  if (at.slice(0, 5).some((i) => i < 0)) throw new Error('不是學生的成績檔');
  return rows.map((r) => {
    const [who, unit, title, a, b, tries, when] = at.map((i) => r[i] ?? '');
    return { who, unit, title, passed: Number(a), total: Number(b), tries: Number(tries) || 0, when };
  }).filter((r) => r.who && r.title && r.total > 0 && r.passed >= 0 && r.passed <= r.total);
}
export const keyOf = (r) => `${r.unit}\n${r.title}`;
// 合併多個檔案：同一個人同一題留最好的一次。回傳 Map(姓名 → Map(題目 → 成績))，姓名由小到大
export function mergeScores(rows) {
  const all = new Map();
  for (const r of rows) {
    if (!all.has(r.who)) all.set(r.who, new Map());
    const mine = all.get(r.who), old = mine.get(keyOf(r));
    const best = !old || r.passed / r.total > old.passed / old.total ? r : old;
    mine.set(keyOf(r), { ...best, tries: Math.max(r.tries, old?.tries ?? 0) });
  }
  return new Map([...all].sort(([a], [b]) => a.localeCompare(b, 'zh-Hant', { numeric: true })));
}
