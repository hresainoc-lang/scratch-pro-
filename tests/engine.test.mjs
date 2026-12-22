// 執行：node --test tests/*.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { BUILTIN, UNITS } from '../js/problems.js';
import { Machine, runAll, grade, compare, normalize } from '../js/engine.js';
import { COURSE, COURSE_PROBLEMS } from '../js/course.js';
import { toPython } from '../js/python.js';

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
  const jobs = BUILTIN.map((p) => ({ title: p.title, code: toPython(p.solution), cases: p.cases }));
  const runner = `
import sys, json, io, builtins, contextlib
bad = []
for j in json.load(sys.stdin):
    for c in j['cases']:
        it = iter(c['in'].split())
        out = io.StringIO()
        g = {'__name__': 'x', 'input': lambda *a: next(it)}
        try:
            with contextlib.redirect_stdout(out): exec(j['code'], g)
            r = out.getvalue()
        except Exception as e: r = repr(e)
        if r.strip() != c['out'].strip(): bad.append([j['title'], c, r, j['code']])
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

test('S0～S4 題庫：28 組、每組 10 題，題號不重複，內容完整', () => {
  assert.equal(COURSE.length, 28);
  assert.equal(new Set([...COURSE_PROBLEMS, ...BUILTIN].map((p) => p.id)).size, 340);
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
test('S0～S4 題庫可以用積木解出並評分', () => {
  const v = (V) => ({ op: 'var', V }), two = (op, A, B) => ({ op, A, B }), ask = { op: 'ask', A: L('') }, ans = { op: 'answer' };
  const set = (V, A) => ({ op: 'set', V, A }), inc = (V, n = 1) => ({ op: 'change', V, A: L(n) }), rep = (N, ...DO) => ({ op: 'repeat', N, DO }), when = (C, ...DO) => ({ op: 'if', C, DO });
  const item = (I) => ({ op: 'item', I, L: 'a' }), put = (I, A) => ({ op: 'lset', I, L: 'a', A }), say = (A) => ({ op: 'say', A }), call = (name, ...args) => ({ op: 'call', name, args }), arg = (N) => ({ op: 'arg', N });
  const ok = (title, prog) => { const p = COURSE_PROBLEMS.find((x) => x.title === title); for (const r of grade(prog, p.cases)) assert.ok(r.ok, title + JSON.stringify(r).slice(0, 300)); };
  const j1 = two('add', v('j'), L(1));
  ok('輸出招呼語', main(say(L('Hello'))));
  ok('打招呼', main(ask, say(two('join', L('Hello '), ans))));
  ok('兩數相減', main(ask, set('a', ans), ask, say(two('sub', v('a'), ans))));
  ok('由小到大排序', main(ask, set('n', ans), rep(v('n'), ask, { op: 'ladd', A: ans, L: 'a' }),
    rep(v('n'), set('j', L(1)), rep(two('sub', v('n'), L(1)), when(two('gt', item(v('j')), item(j1)), set('t', item(v('j'))), put(v('j'), item(j1)), put(j1, v('t'))), inc('j'))),
    set('s', item(L(1))), set('j', L(2)), rep(two('sub', v('n'), L(1)), set('s', two('join', v('s'), two('join', L(' '), item(v('j'))))), inc('j')), say(v('s'))));
  // 刻意用最慢的寫法（每個數都從 1 試到自己），也要能在限制內跑完
  ok('質數個數', main(ask, set('n', ans), set('i', L(1)), set('c', L(0)), rep(v('n'), set('j', L(1)), set('k', L(0)), rep(v('i'), when(two('eq', two('mod', v('i'), v('j')), L(0)), inc('k')), inc('j')), when(two('eq', v('k'), L(2)), inc('c')), inc('i')), say(v('c'))));
  const f = '搬 %s %s %s %s', less = two('sub', arg('n'), L(1));
  ok('河內塔', { main: [ask, call(f, ans, L('A'), L('B'), L('C'))], procs: [{ name: f, params: ['n', 'x', 'y', 'z'], body: [when(two('gt', arg('n'), L(0)), call(f, less, arg('x'), arg('z'), arg('y')), say(two('join', arg('x'), two('join', L('->'), arg('z')))), call(f, less, arg('y'), arg('x'), arg('z')))] }] });
});
