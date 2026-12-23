// 執行：node --test tests/*.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { BUILTIN, UNITS } from '../js/problems.js';
import { Machine, runAll, grade, compare, normalize } from '../js/engine.js';
import { COURSE, COURSE_PROBLEMS, SERIES } from '../js/course.js';
import { terms, pieces } from '../js/glossary.js';
import { toPython } from '../js/python.js';
import { createHash } from 'node:crypto';
import { HEAD, toCsv, readScores, mergeScores, keyOf } from '../js/csv.js';
import { unlock } from '../js/vault.js';
import { BOX } from '../js/teacher-data.js';

const L = (v) => ({ op: 'lit', v: String(v) });
const main = (...s) => ({ main: s, procs: [] });
const val = (e) => runAll(main({ op: 'say', A: e }), '').output;

test('題號不重複', () => assert.equal(new Set(BUILTIN.map((p) => p.id)).size, BUILTIN.length));
test('每單元 10 題，難度由淺到深', () => {
  for (const u of UNITS) {
    const lv = u.problems.map((p) => p.level);
    assert.equal(lv.length, 10, u.name);
    assert.deepEqual(lv, [...lv].sort(), u.name);
    assert.deepEqual([...new Set(lv)], [1, 2, 3], u.name);
  }
});
for (const p of BUILTIN) test(`參考解答：${p.title}`, () => {
  for (const r of grade(p.solution, p.cases)) assert.ok(r.ok, JSON.stringify(r));
});
test('Python 對照與積木結果相同', () => {
  const jobs = [...BUILTIN, ...COURSE_PROBLEMS].map((p) => ({ title: `${p.id} ${p.title}`, code: toPython(p.solution ?? ANSWERS[p.id]), line: p.line, cases: p.cases }));
  const runner = `
import sys, json, io, builtins, contextlib
bad = []
for j in json.load(sys.stdin):
    for c in j['cases']:
        it = iter([l.strip() for l in c['in'].split('\\n') if l.strip()] if j.get('line') else c['in'].split())
        out = io.StringIO()
        g = {'__name__': 'x', 'input': lambda *a: next(it)}
        try:
            with contextlib.redirect_stdout(out): exec(j['code'], g)
            r = out.getvalue()
        except Exception as e: r = repr(e)
        if [l.rstrip() for l in r.strip().splitlines()] != [l.rstrip() for l in c['out'].strip().splitlines()]: bad.append([j['title'], c, r, j['code']])
print(json.dumps(bad, ensure_ascii=False))`;
  const r = spawnSync('python3', ['-c', runner], { input: JSON.stringify(jobs), encoding: 'utf8' });
  assert.equal(r.status, 0, r.stderr);
  const bad = JSON.parse(r.stdout);
  assert.deepEqual(bad, []);
});
test('Scratch 的值規則', () => {
  assert.equal(compare('10', '9') > 0, true);
  assert.equal(compare('abc', 'ABC'), 0);
  assert.equal(compare('', 0) !== 0, true);
  assert.equal(val({ op: 'mod', A: L(-1), B: L(5) }), '4');
  assert.equal(val({ op: 'mod', A: L(1), B: L(-5) }), '-4');
  assert.equal(val({ op: 'add', A: L('abc'), B: L(5) }), '5');
  assert.equal(val({ op: 'letter', I: L(9), A: L('ab') }), '');
});
test('停不下來的程式會被擋下', () => {
  assert.match(runAll(main({ op: 'forever', DO: [] }), '').error, /太久/);
  assert.match(runAll(main({ op: 'repeat', N: L('Infinity'), DO: [] }), '').error, /太久/);
  const v = { op: 'var', V: 'x' };
  assert.match(runAll(main({ op: 'set', V: 'x', A: L('aaaa') }, { op: 'forever', DO: [{ op: 'set', V: 'x', A: { op: 'join', A: v, B: v } }] }), '').error, /太長/);
  const rec = { op: 'call', name: 'f', args: [] };
  assert.match(runAll({ main: [rec], procs: [{ name: 'f', params: [], body: [rec] }] }, '').error, /呼叫自己/);
});
test('停止：全部與這個程式', () => {
  const p = (M) => ({ main: [{ op: 'call', name: 'f', args: [] }, { op: 'say', A: L('後面') }], procs: [{ name: 'f', params: [], body: [{ op: 'stop', M }] }] });
  assert.equal(runAll(p('all'), '').output, ''); assert.equal(runAll(p('this script'), '').output, '後面');
});
test('比對輸出忽略行尾空白', () => assert.equal(normalize('a \r\nb\n\n'), 'a\nb'));

test('官方清單位置：末、全部、隨機', () => {
  const add = (...v) => v.map((x) => ({ op: 'ladd', A: L(x), L: 'a' }));
  const say = (e) => ({ op: 'say', A: e }), item = (i) => say({ op: 'item', I: L(i), L: 'a' });
  assert.equal(runAll(main(...add('x', 'y', 'z'), item('last'), item('9'), item('0')), '').output, 'z\n\n');
  assert.equal(runAll(main(...add('x', 'y'), { op: 'ldel', I: L('all'), L: 'a' }, say({ op: 'llen', L: 'a' })), '').output, '0');
  assert.equal(runAll(main(...add('x', 'y'), { op: 'lins', I: L('last'), L: 'a', A: L('w') }, say({ op: 'lvalue', L: 'a' })), '').output, 'xyw');
  assert.match(runAll(main(...add('x'), item('random')), '').output, /^x$/);
});
test('數學函數與等待、計時器', () => {
  const m = (M, x) => val({ op: 'math', M, A: L(x) });
  assert.deepEqual([m('ceiling', 1.2), m('sin', 30), m('log', 1000), m('10 ^', 3), m('tan', 90), m('atan', 1)], ['2', '0.5', '2.9999999999999996', '1000', 'Infinity', '45']);
  const t0 = Date.now();
  assert.equal(runAll(main({ op: 'wait', N: L(5) }, { op: 'say', A: { op: 'timer' } }), '').output, '5');
  assert.equal(runAll(main({ op: 'waituntil', C: { op: 'gt', A: { op: 'timer' }, B: L(1) } }, { op: 'sayfor', A: L('好'), N: L(9) }, { op: 'think', A: L('嗯') }), '').output, '好');
  assert.ok(Date.now() - t0 < 1000, '評分時不會真的等待');
  assert.match(runAll(main({ op: 'waituntil', C: { op: 'false' } }), '').error, /太久/);
});

test('中斷循環、繼續下一個循環、重複當、比較與次方', () => {
  const V = { op: 'var', V: 'i' }, inc = { op: 'change', V: 'i', A: L(1) }, say = { op: 'say', A: V };
  const lt = (n) => ({ op: 'lt', A: V, B: L(n) }), when = (op, n, s) => ({ op: 'if', C: { op, A: V, B: L(n) }, DO: [{ op: s }] });
  assert.equal(runAll(main({ op: 'while', C: lt(9), DO: [inc, when('eq', 2, 'continue'), when('ge', 5, 'break'), say] }), '').output, '1\n3\n4');
  assert.equal(runAll(main({ op: 'repeat', N: L(2), DO: [{ op: 'repeat', N: L(3), DO: [inc, { op: 'break' }] }] }, say), '').output, '2');
  assert.match(runAll(main({ op: 'break' }), '').error, /要放在「重複」裡面/);
  assert.match(runAll({ main: [{ op: 'repeat', N: L(1), DO: [{ op: 'call', name: 'f', args: [] }] }], procs: [{ name: 'f', params: [], body: [{ op: 'break' }] }] }, '').error, /要放在/);
  const m = new Machine(main({ op: 'debug', A: L('嗨') }, say)); for (const _ of m.run());
  assert.deepEqual([m.messages, m.output], [['嗨'], ['0']]);
  const b = (op) => val({ op: 'join', A: { op, A: L(2), B: L(2) }, B: L('') });
  assert.deepEqual([b('ne'), b('le'), b('ge'), b('pow'), val({ op: 'join', A: { op: 'bool', M: 'true' }, B: L('') })], ['false', 'true', 'true', '4', 'true']);
});

test('題庫：主系列 28 組、加練系列 27 組，每組 10 題，題號不重複，內容完整', () => {
  assert.deepEqual([COURSE.filter((g) => g.code[0] === 'S').length, COURSE.filter((g) => g.code[0] === 'X').length], [28, 27]);
  assert.deepEqual(SERIES.flatMap((s) => s.stages.map(([k]) => k)), [...new Set(COURSE.map((g) => g.stage))]);
  assert.equal(new Set([...COURSE_PROBLEMS, ...BUILTIN].map((p) => p.id)).size, 610);
  for (const g of COURSE) {
    assert.equal(g.problems.length, 10, g.code);
    g.problems.forEach((p, i) => {
      assert.ok(p.title && p.desc && (i < 5 ? p.tip : p.inp && p.out && p.refs.length), p.id);
      assert.ok(p.cases.length && p.cases.every((c) => c.out.trim()), p.id);
      assert.equal(p.solution, undefined, '題庫不可附解答');
      for (const c of p.cases) assert.equal(normalize(c.out), c.out, p.id);
    });
  }
});
test('藍字：每個詞都有圖和說明，標藍後文字不變', () => {
  assert.ok(terms.length > 100);
  for (const t of terms) { assert.ok(t.title && t.pic.length && t.pic.every((p) => p.h > 0 && p.draw) && t.text.length, t.title); }
  for (const p of COURSE_PROBLEMS) for (const x of [p.desc, p.inp, p.out, p.tip]) if (x) assert.equal(pieces(x).map((q) => q.word ?? q).join(''), x, p.id);
  const hit = (s) => pieces(s).filter((x) => x.term).map((x) => `${x.word}=${x.term.title}`);
  assert.deepEqual(hit('求最大公因數，再求因數'), ['最大公因數=最大公因數', '因數=因數']);
  assert.deepEqual(hit('兩個因數、因數'), ['因數=因數']);
  assert.deepEqual(hit('summer 的左邊'), []);
});
test('舊的 S1～S4 進度會搬到加練系列，而且只搬一次', async () => {
  const box = { 'practice.v1': JSON.stringify({ who: '小明', done: { 'S1-1-6': { passed: 3, total: 3 }, 'S0-1': { passed: 1, total: 1 }, u1p1: { passed: 1, total: 2 } }, tries: { 'S4-4-10': 2 }, drafts: { 'S2-1-7': '積木' }, sets: [] }) };
  globalThis.localStorage = { getItem: (k) => box[k] ?? null, setItem: (k, v) => { box[k] = v; } };
  const { store } = await import('../js/store.js?a');
  assert.deepEqual([store.done('X1-1-6')?.passed, store.done('S1-1-6'), store.done('S0-1')?.passed, store.done('u1p1')?.total, store.tries('X4-4-10'), store.draft('X2-1-7')], [3, undefined, 1, 2, 2, '積木']);
  store.record('S1-1-6', 1, 2);
  const again = (await import('../js/store.js?b')).store;
  assert.deepEqual([again.done('S1-1-6').passed, again.done('X1-1-6').passed], [1, 3]);
  delete globalThis.localStorage;
});
test('整行讀取與大小寫積木', () => {
  const ask = { op: 'ask', A: L('') }, say = (A) => ({ op: 'say', A }), ans = { op: 'answer' };
  const prog = main(ask, say(ans), ask, say({ op: 'case', M: 'upper', A: ans }), say({ op: 'isupper', A: ans }));
  assert.equal(runAll(prog, 'a b  c\r\n\nd E', true).output, 'a b  c\nD E\nfalse');
  assert.equal(runAll(prog, 'a b  c').output, 'a\nB\nfalse');
  assert.deepEqual(['A', 'a', '1', ''].map((c) => val({ op: 'isupper', A: L(c) })), ['true', 'false', 'false', 'false']);
  assert.match(toPython(prog), /\.upper\(\)/); assert.match(toPython(prog), /\.isupper\(\)/);
});
test('題庫可以用積木解出並評分', () => {
  const v = (V) => ({ op: 'var', V }), two = (op, A, B) => ({ op, A, B }), ask = { op: 'ask', A: L('') }, ans = { op: 'answer' };
  const set = (V, A) => ({ op: 'set', V, A }), inc = (V, n = 1) => ({ op: 'change', V, A: L(n) }), rep = (N, ...DO) => ({ op: 'repeat', N, DO }), when = (C, ...DO) => ({ op: 'if', C, DO });
  const item = (I) => ({ op: 'item', I, L: 'a' }), put = (I, A) => ({ op: 'lset', I, L: 'a', A }), say = (A) => ({ op: 'say', A }), call = (name, ...args) => ({ op: 'call', name, args }), arg = (N) => ({ op: 'arg', N });
  const ok = (title, prog, kind = 'S') => { const p = COURSE_PROBLEMS.find((x) => x.title === title && x.id[0] === kind); for (const r of grade(prog, p.cases, p.line)) assert.ok(r.ok, title + JSON.stringify(r).slice(0, 300)); };
  const j1 = two('add', v('j'), L(1));
  ok('輸出招呼語', main(say(L('Hello'))));
  ok('打招呼', main(ask, say(two('join', L('Hello '), ans))));
  ok('兩數相減', main(ask, set('a', ans), ask, say(two('sub', v('a'), ans))));
  ok('由小到大排序', main(ask, set('n', ans), rep(v('n'), ask, { op: 'ladd', A: ans, L: 'a' }),
    rep(v('n'), set('j', L(1)), rep(two('sub', v('n'), L(1)), when(two('gt', item(v('j')), item(j1)), set('t', item(v('j'))), put(v('j'), item(j1)), put(j1, v('t'))), inc('j'))),
    set('s', item(L(1))), set('j', L(2)), rep(two('sub', v('n'), L(1)), set('s', two('join', v('s'), two('join', L(' '), item(v('j'))))), inc('j')), say(v('s'))), 'X');
  // 刻意用最慢的寫法（每個數都從 1 試到自己），也要能在限制內跑完
  ok('質數個數', main(ask, set('n', ans), set('i', L(1)), set('c', L(0)), rep(v('n'), set('j', L(1)), set('k', L(0)), rep(v('i'), when(two('eq', two('mod', v('i'), v('j')), L(0)), inc('k')), inc('j')), when(two('eq', v('k'), L(2)), inc('c')), inc('i')), say(v('c'))));
  const f = '搬 %s %s %s %s', less = two('sub', arg('n'), L(1));
  ok('河內塔', { main: [ask, call(f, ans, L('A'), L('B'), L('C'))], procs: [{ name: f, params: ['n', 'x', 'y', 'z'], body: [when(two('gt', arg('n'), L(0)), call(f, less, arg('x'), arg('z'), arg('y')), say(two('join', arg('x'), two('join', L('->'), arg('z')))), call(f, less, arg('y'), arg('x'), arg('z')))] }] }, 'X');
  // 主系列裡最花步數、最深的題目，用直接的寫法也要跑得完
  const loop = (V, N, ...DO) => [set(V, L(1)), rep(N, ...DO, inc(V))], fn = (name, params, ...body) => ({ name, params, body }), eq = (a, b) => two('eq', a, b), sub = (a, b) => two('sub', a, b), add = (a, b) => two('add', a, b);
  ok('乘法表總和', main(ask, set('n', ans), set('s', L(0)), ...loop('i', v('n'), ...loop('j', v('n'), set('s', add(v('s'), two('mul', v('i'), v('j')))))), say(v('s'))));
  ok('質數總和', main(ask, set('n', ans), set('s', L(0)), ...loop('i', v('n'), set('k', L(0)), ...loop('j', v('i'), when(eq(two('mod', v('i'), v('j')), L(0)), inc('k'))), when(eq(v('k'), L(2)), set('s', add(v('s'), v('i'))))), say(v('s'))));
  const ifelse = (C, a, b) => ({ op: 'ifelse', C, DO: a, ELSE: b });
  ok('遞迴求和', { main: [ask, set('r', L(0)), call('f %s', ans), say(v('r'))], procs: [fn('f %s', ['n'], when(two('gt', arg('n'), L(0)), call('f %s', sub(arg('n'), L(1))), set('r', add(v('r'), arg('n')))))] });
  ok('費氏數列', { main: [ask, set('r', L(0)), call('f %s', ans), say(v('r'))], procs: [fn('f %s', ['n'], when(two('lt', arg('n'), L(3)), inc('r')), when(two('gt', arg('n'), L(2)), call('f %s', sub(arg('n'), L(1))), call('f %s', sub(arg('n'), L(2)))))] });
  const at = (l, I) => ({ op: 'item', I, L: l }), putl = (l, I, A) => ({ op: 'lset', I, L: l, A });
  ok('N 皇后解數', { main: [ask, set('n', ans), set('r', L(0)), rep(L(40), ...['c', 'p', 'q'].map((l) => ({ op: 'ladd', A: L(0), L: l }))), call('f %s', L(1)), say(v('r'))], procs: [
    fn('f %s', ['r'], when(two('gt', arg('r'), v('n')), inc('r')), when(two('lt', arg('r'), add(v('n'), L(1))), call('g %s %s', arg('r'), L(1)))),
    fn('g %s %s', ['r', 'j'], when(eq(add(at('c', arg('j')), add(at('p', add(arg('r'), arg('j'))), at('q', add(L(20), sub(arg('r'), arg('j')))))), L(0)),
      putl('c', arg('j'), L(1)), putl('p', add(arg('r'), arg('j')), L(1)), putl('q', add(L(20), sub(arg('r'), arg('j'))), L(1)), call('f %s', add(arg('r'), L(1))),
      putl('c', arg('j'), L(0)), putl('p', add(arg('r'), arg('j')), L(0)), putl('q', add(L(20), sub(arg('r'), arg('j'))), L(0))),
    when(two('lt', arg('j'), v('n')), call('g %s %s', arg('r'), add(arg('j'), L(1)))))] });
  const ch = (I) => ({ op: 'letter', I, A: v('s') }), size = { op: 'length', A: v('s') }, read = [ask, set('s', ans)];
  ok('計算單字數', main(...read, set('c', L(1)), ...loop('i', size, when(eq(ch(v('i')), L(' ')), inc('c'))), say(v('c'))));
  ok('轉大寫', main(ask, say({ op: 'case', M: 'upper', A: ans })));
  ok('大小寫互換', main(...read, set('t', L('')), ...loop('i', size, ifelse({ op: 'isupper', A: ch(v('i')) }, [set('t', two('join', v('t'), { op: 'case', M: 'lower', A: ch(v('i')) }))], [set('t', two('join', v('t'), { op: 'case', M: 'upper', A: ch(v('i')) }))])), say(v('t'))));
  const last = (n) => at('k', sub({ op: 'llen', L: 'k' }, L(n))), drop = { op: 'ldel', I: L('last'), L: 'k' };
  const push = when(eq(eq(v('w'), L('')), L('false')), ifelse({ op: 'contains', A: L('+-*'), B: v('w') }, [set('b', last(0)), set('a', last(1)), drop, drop,
    ...[['+', 'add'], ['-', 'sub'], ['*', 'mul']].map(([c, o]) => when(eq(v('w'), L(c)), { op: 'ladd', L: 'k', A: two(o, v('a'), v('b')) }))], [{ op: 'ladd', L: 'k', A: v('w') }]), set('w', L('')));
  ok('後序式計算（堆疊）', main(...read, { op: 'ldel', I: L('all'), L: 'k' }, set('w', L('')), ...loop('i', size, ifelse(eq(ch(v('i')), L(' ')), [push], [set('w', two('join', v('w'), ch(v('i'))))])), push, say(last(0))));
});

// ---- 老師專區 ----
const ANSWERS = JSON.parse(spawnSync('python3', ['_teacher/solutions.py'], { encoding: 'utf8', maxBuffer: 1e8 }).stdout);
test('參考解答：每一題都有，而且通過全部測資', () => {
  for (const p of COURSE_PROBLEMS) {
    assert.ok(ANSWERS[p.id], p.id);
    for (const r of grade(ANSWERS[p.id], p.cases, p.line)) assert.ok(r.ok, p.id + JSON.stringify(r));
  }
});
test('加密的解答是最新的，學生端的檔案沒有解答', () => {
  const text = JSON.stringify(ANSWERS);
  assert.equal(createHash('sha256').update(text).digest('hex'), BOX.sum, '請執行 node _teacher/build_teacher.mjs');
  assert.deepEqual(Object.keys(BOX).sort(), ['body', 'iv', 'key', 'lock', 'lockIv', 'pub', 'rounds', 'salt', 'sum']);
  assert.ok(COURSE_PROBLEMS.every((p) => !p.solution));
});
test('密碼不對打不開', async () => assert.equal(await unlock(BOX, 'wrong-password'), null));
test('成績檔：寫出再讀入、合併留最好的', () => {
  const row = (who, a, tries) => [who, 'S1-1 循序', '=題目,"甲"', a, 5, tries, '2026/1/1'];
  const text = toCsv([HEAD, row('10 小明', 2, 4), row('2 小華', 5, 1)]);
  const rows = readScores(text);
  assert.equal(rows[0].title, '=題目,"甲"');
  const m = mergeScores([...rows, ...readScores(toCsv([HEAD, row('10 小明', 4, 3)]))]);
  assert.deepEqual([...m.keys()], ['2 小華', '10 小明']);
  const best = m.get('10 小明').get(keyOf(rows[0]));
  assert.deepEqual([best.passed, best.tries], [4, 4]);
  assert.throws(() => readScores('a,b\n1,2'));
  assert.equal(readScores(HEAD.join(',') + '\n甲,單元,題,3,5,1,x\n').length, 1); // Excel 另存後沒有引號
});
test('成績用「單元＋題目」對得到唯一一題', () => {
  const keys = [...COURSE_PROBLEMS, ...BUILTIN].map(keyOf);
  assert.equal(new Set(keys).size, keys.length);
});
