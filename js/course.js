// 題庫（資料在 bank.js）。主系列 S0～S4 是老師的題庫，加練系列 X1～X4 是另外的練習。每組第 1～5 題是示範，第 6～10 題是練習。
// 測資包成 Base64，要用到時才解開；畫面上只公開前 OPEN 組當範例，其餘只告訴學生過或沒過。
import { GROUPS } from './bank.js';
export const OPEN = 2;
// stages：[分頁代碼, 分頁名稱]，代碼就是題號的前兩個字
export const SERIES = [
  { name: '題庫 S0～S4', stages: [['S0', 'S0'], ['S1', 'S1'], ['S2', 'S2'], ['S3', 'S3'], ['S4', 'S4']] },
  { name: '加練系列', stages: [['X1', '加練 1'], ['X2', '加練 2'], ['X3', '加練 3'], ['X4', '加練 4']] },
];
export const COURSE = GROUPS.map((g) => {
  const label = g.code.startsWith('X') ? `加練 ${g.code.slice(1)}` : g.code;
  return {
    code: g.code, stage: g.code.slice(0, 2), label, name: g.name,
    problems: g.problems.map(({ cases, ...q }, i) => {
      let list = null;
      return {
        ...q, unit: `${label} ${g.name}`, course: true, kind: i < 5 ? '示範' : '練習', tone: i < 5 ? 0 : 1,
        related: q.refs.map((n) => ({ id: g.problems[n - 1].id, title: `第 ${n} 題　${g.problems[n - 1].title}` })),
        get cases() { return (list ??= JSON.parse(atob(cases)).map(([a, b]) => ({ in: a, out: b }))); },
      };
    }),
  };
});
export const COURSE_PROBLEMS = COURSE.flatMap((g) => g.problems);
