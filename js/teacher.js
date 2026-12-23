// 老師專區：題目與解答、學生成績、出題與派題。輸入密碼才能進來；解開的解答只留在記憶體，重新整理或登出就沒了。
import { h, toast, download, pickFiles } from './dom.js';
import { store } from './store.js';
import { UNITS, BUILTIN } from './problems.js';
import { COURSE, SERIES, OPEN } from './course.js';
import { toCsv, readScores, mergeScores, keyOf, HEAD } from './csv.js';
import { toPython } from './python.js';
import { unlock } from './vault.js';
import { BOX } from './teacher-data.js';
import * as BK from './blocks.js';

let answers = null;            // 解開的參考解答
let files = [], view = 'all';  // 匯入的成績檔，與總表的範圍；只在記憶體
const TABS = { bank: '題目與解答', scores: '學生成績', sets: '出題與派題' };

// 全部題組：題庫、加練系列、闖關、老師自己出的。code 用在網址
const groupsNow = () => [
  ...SERIES.map((s) => [s.name, COURSE.filter((g) => s.stages.some(([k]) => k === g.stage)).map((g) => ({ code: g.code, stage: g.stage, name: `${g.label} ${g.name}`, share: `#/g/${g.code}`, problems: g.problems }))]),
  ['闖關 60 題', UNITS.map((u, i) => ({ code: `Q${i + 1}`, stage: 'quest', name: `第 ${i + 1} 關 ${u.name}`, share: '#/g/quest', problems: u.problems }))],
  ['老師的題組', store.sets.map((s) => ({ code: s.id, stage: 'mine', name: s.name, problems: s.problems }))],
].filter(([, l]) => l.length);
const link = (hash) => location.origin + location.pathname + hash;
const copy = (text, done) => navigator.clipboard.writeText(text).then(() => toast(done), () => toast('瀏覽器不讓網頁複製，請自己選取文字'));

export function openTeacher(root, arg, { importSet }) {
  document.title = '老師專區 - 積木程式練習';
  const [name, ...rest] = arg.split('/'), tab = TABS[name] ? name : 'bank';
  let clean = null;
  if (!answers) login(); else page();
  return () => clean?.();

  function login() {
    const box = h('input', { type: 'password', id: 'pw', autocomplete: 'current-password', required: true }), msg = h('p', { class: 'bad', role: 'alert' });
    const go = h('button', { class: 'primary' }, '進入');
    const submit = async (e) => {
      e.preventDefault(); go.disabled = true; msg.textContent = '';
      try {
        answers = await unlock(BOX, box.value);
        if (!box.isConnected) return;
        if (answers) return page();
        msg.textContent = '密碼不對，請再試一次。'; box.select();
      } catch { msg.textContent = '這個瀏覽器打不開，請更新瀏覽器，並確認網址是 https 開頭。'; }
      go.disabled = false;
    };
    root.replaceChildren(h('main', { class: 'login' }, h('h1', {}, '老師專區'), h('p', {}, '看全部測資與參考解答、統計學生成績、出題。'),
      h('form', { onsubmit: submit }, h('label', { class: 'field', for: 'pw' }, h('span', {}, '老師密碼'), box), msg, h('div', { class: 'row' }, go, h('a', { href: '#/' }, '回首頁')))));
    box.focus();
  }
  function page() {
    const body = h('div', { class: 'tbody' });
    root.replaceChildren(h('main', { class: 'teacher' },
      h('header', { class: 'thead' }, h('h1', {}, '老師專區'), h('div', { class: 'viewtabs' }, Object.entries(TABS).map(([k, t]) => h('a', { class: 'button' + (k === tab ? ' primary' : ''), href: `#/teacher/${k}`, 'aria-current': k === tab && 'page' }, t))),
        h('button', { onclick: () => { clean?.(); clean = null; answers = null; files = []; view = 'all'; location.hash = '#/'; } }, '登出')), body));
    ({ bank, scores, sets })[tab](body);
  }

  // ---- 題目與解答 ----
  function bank(body) {
    const groups = groupsNow(), flat = groups.flatMap(([, l]) => l);
    const g = flat.find((x) => x.code === rest[0]) ?? flat.find((x) => x.problems.some((p) => p.id === rest[0])) ?? flat[0];
    const p = g.problems.find((x) => x.id === rest[0]) ?? g.problems[0];
    const pick = h('select', { id: 'tgroup', onchange: () => { location.hash = `#/teacher/bank/${pick.value}`; } }, groups.map(([label, l]) => h('optgroup', { label }, l.map((x) => h('option', { value: x.code }, x.name)))));
    pick.value = g.code;
    const answer = answers[p.id] ?? p.solution, show = h('div', { class: 'show' });
    const io = (t) => h('td', {}, h('pre', {}, t || '（沒有輸入）'));
    const part = (title, text) => text && [h('h3', {}, title), h('p', { class: 'desc' }, text)];
    const file = () => download(`${p.title}-測資.txt`, '\ufeff' + p.cases.map((c, i) => `【第 ${i + 1} 筆】\r\n輸入：\r\n${c.in.replace(/\n/g, '\r\n')}\r\n輸出：\r\n${c.out.replace(/\n/g, '\r\n')}\r\n`).join('\r\n'), 'text/plain');
    body.classList.add('split');
    body.replaceChildren(
      h('aside', {}, h('label', { class: 'field', for: 'tgroup' }, h('span', {}, '題組'), pick),
        h('ol', { class: 'plist' }, g.problems.map((x, i) => h('li', {}, h('a', { href: `#/teacher/bank/${x.id}`, 'aria-current': x === p && 'page' }, `${i + 1}. ${x.title}`)))),
        g.share && h('button', { onclick: () => copy(link(g.share), '已複製，貼給學生就能打開這個題組') }, '複製題組連結')),
      h('article', {}, h('h2', {}, p.title), h('p', { class: 'note' }, [g.name, p.kind && `${p.kind}題`, ...(p.tags ?? [])].filter(Boolean).join('・')),
        h('div', { class: 'row' }, h('a', { class: 'button', href: `#/p/${p.id}` }, '打開學生的作答頁'), !p.id.startsWith('c-') && h('button', { onclick: () => copy(link(`#/p/${p.id}`), '已複製，貼給學生就能打開這一題') }, '複製這題連結')),
        part('題目', p.desc), part('輸入說明', p.inp), part('輸出說明', p.out), part(p.tip ? '自學技巧' : '提示', p.tip ?? p.hint),
        h('h3', {}, '參考解答'), answer ? [h('p', { class: 'note' }, '解法不只一種，這是其中一種。'), show] : h('p', {}, '自己出的題目沒有參考解答。'),
        h('div', { class: 'row' }, h('h3', {}, `全部測資（${p.cases.length} 筆）`), h('button', { onclick: file }, '下載測資')),
        h('p', { class: 'note' }, `學生只看得到前 ${OPEN} 筆的內容${p.course ? '，其他只知道過或沒過' : '，評分後會列出沒過的那幾筆'}。`),
        h('div', { class: 'scroll' }, h('table', { class: 'cases' }, h('thead', {}, h('tr', {}, ['', '輸入', '正確輸出'].map((t) => h('th', { scope: 'col' }, t)))),
          h('tbody', {}, p.cases.map((c, i) => h('tr', { class: i < OPEN ? 'open' : '' }, h('th', { scope: 'row' }, String(i + 1), i < OPEN && h('small', {}, '範例')), io(c.in), io(c.out)))))) ));
    if (!answer) return;
    let ws = null;
    const drop = () => { ws?.dispose(); ws = null; };
    const blocks = (box) => { ws = BK.injectViewer(box, 0.8); BK.load(ws, BK.toXml(answer)); ws.resize(); };
    const python = (box) => { const code = toPython(answer); box.classList.add('text'); box.append(h('pre', { class: 'code' }, code), h('div', { class: 'row' }, h('button', { onclick: () => copy(code, '已複製') }, '複製 Python'))); };
    const draw = (now) => {
      drop();
      const box = h('div', { class: 'viewer' });
      show.replaceChildren(h('div', { class: 'viewtabs' }, [['積木', blocks], ['Python', python]].map(([t, f]) => h('button', { class: f === now ? 'primary' : '', 'aria-pressed': String(f === now), onclick: () => draw(f) }, t))), box);
      now(box);
    };
    draw(blocks); clean = drop;
  }

  // ---- 學生成績 ----
  function scores(body) {
    const add = async () => {
      const bad = []; let n = 0;
      for (const f of await pickFiles('.csv')) {
        try { const rows = readScores(f.text); files = [...files.filter((x) => x.name !== f.name || JSON.stringify(x.rows) !== JSON.stringify(rows)), { name: f.name, rows }]; n++; } catch { bad.push(f.name); }
      }
      if (body.isConnected) draw();
      toast([n && `加入 ${n} 個檔案`, bad.length && `不是成績檔：${bad.join('、')}`].filter(Boolean).join('。'));
    };
    const draw = () => {
      const people = mergeScores(files.flatMap((f) => f.rows));
      const intro = h('p', {}, '請學生在首頁按「下載成績」，把檔案交給你，再一次選取全班的檔案加入。同一個人交很多次，會自動留最好的成績。');
      const tools = h('div', { class: 'row' }, h('button', { class: people.size ? '' : 'primary', onclick: add }, people.size ? '再加入檔案' : '選取成績檔'));
      const safe = h('p', { class: 'note' }, '成績只在這個分頁裡計算，不會上傳，也不會存下來；重新整理就要重選。');
      if (!people.size) return body.replaceChildren(intro, tools, safe);
      // 每一欄是一群題目：全部看階段、階段看題組、題組看每一題
      const groups = groupsNow().flatMap(([, l]) => l).map((g) => ({ ...g, keys: g.problems.map((p) => ({ title: p.title, key: keyOf({ unit: p.unit ?? g.name, title: p.title }) })) }));
      const known = new Set(groups.flatMap((g) => g.keys.map((k) => k.key))), other = new Map();
      for (const m of people.values()) for (const [key, r] of m) if (!known.has(key)) other.set(r.unit, (other.get(r.unit) ?? new Map()).set(key, r.title));
      for (const [unit, m] of other) groups.push({ code: `other:${unit}`, stage: 'other', name: unit || '其他', keys: [...m].map(([key, title]) => ({ key, title })) });
      const stages = [...SERIES.flatMap((s) => s.stages), ['quest', '闖關'], ['mine', '老師的題組'], ['other', '其他題組']].filter(([k]) => groups.some((g) => g.stage === k));
      const col = (name, gs, to) => ({ name, to, keys: gs.flatMap((g) => g.keys.map((k) => k.key)) });
      const one = groups.find((g) => g.code === view);
      if (!one && !stages.some(([k]) => k === view)) view = 'all';
      const cols = view === 'all' ? stages.map(([k, t]) => col(t, groups.filter((g) => g.stage === k), k))
        : one ? one.keys.map((k, i) => ({ name: `${i + 1}. ${k.title}`, keys: [k.key] })) : groups.filter((g) => g.stage === view).map((g) => col(g.name, [g], g.code));
      const full = (r) => !!r && r.passed === r.total, count = (m, keys) => keys.filter((k) => full(m.get(k))).length;
      const everything = cols.flatMap((c) => c.keys);
      const text = (m, c) => { if (c.keys.length > 1 || !one) return `${count(m, c.keys)}/${c.keys.length}`; const r = m.get(c.keys[0]); return r ? (full(r) ? '✓' : `${r.passed}/${r.total}`) : ''; };
      const tone = (m, c) => { const n = count(m, c.keys); return n === c.keys.length ? 'full' : n || c.keys.some((k) => m.has(k)) ? 'some' : 'none'; };
      const go = (v) => { view = v; draw(); };
      const pick = h('select', { id: 'range', onchange: () => go(pick.value) }, h('option', { value: 'all' }, '全部（每個階段完成幾題）'),
        stages.map(([k, t]) => h('optgroup', { label: t }, h('option', { value: k }, `${t} 全部題組`), groups.filter((g) => g.stage === k).map((g) => h('option', { value: g.code }, g.name)))));
      pick.value = view;
      const label = pick.selectedOptions[0].textContent;
      const table = [['姓名', '完成題數', ...cols.map((c) => c.name)], ...[...people].map(([who, m]) => [who, `${count(m, everything)}/${everything.length}`, ...cols.map((c) => text(m, c))])];
      // 3/10 交給試算表會變成日期，所以寫成「3 / 10」
      const save = () => download(`全班成績-${label}.csv`, toCsv(table.map((r) => r.map((v) => v.replace(/^(\d+)\/(\d+)$/, '$1 / $2')))), 'text/csv');
      const saveAll = () => download('全班成績明細.csv', toCsv([HEAD, ...[...people.values()].flatMap((m) => [...m.values()].map((r) => [r.who, r.unit, r.title, r.passed, r.total, r.tries, r.when]))]), 'text/csv');
      tools.append(h('button', { onclick: save }, '下載這張表'), h('button', { onclick: saveAll }, '下載全部明細'), h('button', { onclick: () => { files = []; go('all'); } }, '清空'));
      body.replaceChildren(intro, tools, h('div', { class: 'row' }, h('label', { class: 'range', for: 'range' }, '範圍', pick), h('strong', {}, `${people.size} 位學生`)),
        h('div', { class: 'scroll' }, h('table', { class: 'scores' },
          h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, '姓名'), h('th', { scope: 'col' }, '完成題數'), cols.map((c) => h('th', { scope: 'col' }, c.to ? h('button', { class: 'term', onclick: () => go(c.to) }, c.name) : c.name)))),
          h('tbody', {}, [...people].map(([who, m], i) => h('tr', {}, h('th', { scope: 'row' }, who), h('td', {}, table[i + 1][1]), cols.map((c) => h('td', { class: tone(m, c) }, text(m, c) || '－'))))),
          h('tfoot', {}, h('tr', {}, h('th', { scope: 'row' }, '全部做完的人'), h('td', {}, String([...people.values()].filter((m) => count(m, everything) === everything.length).length)), cols.map((c) => h('td', {}, String([...people.values()].filter((m) => tone(m, c) === 'full').length))))))),
        h('p', { class: 'note' }, one ? '✓ 是全部測資都過；3/8 是 8 筆過了 3 筆；－ 是還沒評分過。' : '數字是「完成題數／全部題數」，全部測資都過才算完成。點欄位名稱可以看得更細。'), safe);
    };
    draw();
  }

  // ---- 出題與派題 ----
  function sets(body) {
    body.replaceChildren(
      h('section', {}, h('h2', {}, '自己出題'), h('p', {}, '在網頁上寫題目和測資，再用連結或題組檔分享給學生。'),
        h('div', { class: 'row' }, h('a', { class: 'button primary', href: '#/edit/new' }, '新增題組'), h('button', { onclick: importSet }, '匯入題組檔'))),
      h('section', {}, h('h2', {}, '這台電腦裡的題組'), store.sets.length ? h('ul', { class: 'mysets' }, store.sets.map((s) => h('li', {}, h('b', {}, s.name), h('span', { class: 'note' }, `${s.problems.length} 題`), h('a', { href: `#/edit/${s.id}` }, '編輯與分享'), h('a', { href: `#/teacher/bank/${s.id}` }, '看測資')))) : h('p', {}, '還沒有題組。題組只存在這個瀏覽器，換電腦前請先在「編輯與分享」下載題組檔。')),
      h('section', {}, h('h2', {}, '指定題庫的題目'), h('p', {}, '到「題目與解答」選好題組或題目，按「複製題組連結」或「複製這題連結」，貼到班級群組或聯絡簿，學生點開就能做。'),
        h('div', { class: 'row' }, h('a', { class: 'button', href: '#/teacher/bank' }, '去選題目'))));
  }
}
