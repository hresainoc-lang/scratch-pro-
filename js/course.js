// S0 到 S4-4 題庫（資料在 bank.js）。每組第 1～5 題是示範，第 6～10 題是練習。
// 測資包成 Base64，要用到時才解開；畫面上只公開前 OPEN 組當範例，其餘只告訴學生過或沒過。
import { GROUPS } from './bank.js';
export const OPEN = 2;
export const STAGES = ['S0', 'S1', 'S2', 'S3', 'S4'];
export const COURSE = GROUPS.map((g) => ({
  code: g.code, stage: g.code.slice(0, 2), name: g.name,
  problems: g.problems.map(({ cases, ...q }, i) => {
    let list = null;
    return {
      ...q, unit: `${g.code} ${g.name}`, course: true, kind: i < 5 ? '示範' : '練習', tone: i < 5 ? 0 : 1,
      related: q.refs.map((n) => ({ id: g.problems[n - 1].id, title: `第 ${n} 題　${g.problems[n - 1].title}` })),
      get cases() { return (list ??= JSON.parse(atob(cases)).map(([a, b]) => ({ in: a, out: b }))); },
    };
  }),
}));
export const COURSE_PROBLEMS = COURSE.flatMap((g) => g.problems);
