"""測資產生器：python3 _teacher/build_cases.py
每題先放兩組題目範例，再放手選的邊界測資，接著補齊極值（正、負、0、上下限、只有一筆、全部相同…），最後用隨機測資補到至少 10 筆。固定亂數種子，重跑結果相同。"""
import functools
import random
import re
from collections import Counter
from pathlib import Path

import build
from cases import T, Gen, Retry, Bad, check
from main_cases import MAIN, LINE

S0 = ('S0', '平台基礎', [
    dict(title='打招呼', ex=['Amy', 'Bob'], solve=lambda d: 'Hello ' + d[0]),
    dict(title='兩數相減', ex=['10 3', '3 10'], solve=lambda d: int(d[0]) - int(d[1])),
    dict(title='立方', ex=['2', '3'], solve=lambda d: int(d[0]) ** 3),
    dict(title='和的平方', ex=['1 2', '3 -1'], solve=lambda d: (int(d[0]) + int(d[1])) ** 2),
    dict(title='和與差', ex=['5 3', '2 7'], solve=lambda d: f'{int(d[0]) + int(d[1])} {int(d[0]) - int(d[1])}'),
])
GOAL, MOST = 10, 20
MODES = [None, 'lo', 'hi', 'neg', 'zero', 'pos', 'mix', 'mix', 'same', 'asc', 'desc', 'free']
# 模擬「不完備的程式」：把輸入動手腳後再用正確解答計算。如果答案會因此不同，就一定要有測資抓得到。
def every(f): return lambda v: [f(x) for x in v]
TWISTS = dict(忽略負號=every(abs), 負數當成0=every(lambda x: max(x, 0)), 零當成1=every(lambda x: x or 1), 零當成負1=every(lambda x: x or -1), 正負顛倒=every(lambda x: -x),
              超過999算999=every(lambda x: min(x, 999)), 只看兩位數=every(lambda x: abs(x) % 100 * (1 if x >= 0 else -1)), 每個多1=every(lambda x: x + 1), 每個少1=every(lambda x: x - 1),
              第一個數當0=lambda v: [0] + v[1:], 最後一個數當0=lambda v: v[:-1] + [0], 第一個數重複第二個=lambda v: v[1:2] + v[1:], 最後一個數重複前一個=lambda v: v[:-1] + v[-2:-1])

def field(block, name):
    """讀出題目文字檔的一個欄位，可以有很多行。"""
    m = re.search(rf'^{name}：(.*?)(?=^(?:自學技巧|練習對應|學習銜接|輸入說明|輸出說明|範例輸入\d|範例輸出\d)：|\Z)', block, re.M | re.S)
    return m[1].strip() if m else ''

@functools.lru_cache(None)
def groups():
    """[(組碼, 組名, 題目)]：S0、主系列 S1～S4（10 題都在），加練系列 X1～X4（只有練習題；示範題在 demos.py）。"""
    build.load(); r = [S0]
    for f in build.files()[1:]:
        code, name = f.stem.split('_'); ps = []
        for b in f.read_text('utf-8-sig').strip().split('\n\n'):
            title = b.split('\n')[0]; shown = [(field(b, f'範例輸入{k}'), field(b, f'範例輸出{k}')) for k in '12']
            p = dict(title=title, key='主:' + title, ex=[i for i, _ in shown], solve=MAIN[title], line=title in LINE)
            for i, o in shown: assert build.answer(p, i) == [o], f'{title}：範例和參考解答不同'
            ps.append(p)
        assert len(ps) == 10, code
        r.append((code, name, ps))
    return r + [(c, n, ps) for c, n, _, ps in build.GROUPS]

def fooled(p, tokens, info, right):
    """回傳這筆測資抓得到哪些動手腳的程式。"""
    r = set()
    if not info.nums or len(tokens) > 110: return r
    for name, f in TWISTS.items():
        v = f([int(tokens[i]) for i in info.nums])
        if len(v) != len(info.nums): continue
        d = tokens[:]
        for i, x in zip(info.nums, v): d[i] = str(x)
        if d == tokens: continue
        try: check(p['key'], d)  # 動手腳後仍要符合題目範圍，解答才有意義
        except Bad: continue
        if tuple(build.answer(p, ' '.join(d))) != right: r.add(('twist', name))
    return r

@functools.lru_cache(None)
def _cases(key, ex, solve):
    p = dict(key=key, solve=solve); spec, edges = T[key]
    got = list(dict.fromkeys([*(' '.join(e.split()) for e in ex), *edges])); ans, cover = {}, {}
    def look(e):
        d = e.split(); g = check(key, d); ans[e] = tuple(build.answer(p, e))
        out = {('answer', x) for x in (['-'] if ans[e][0].startswith('-') else []) + (['0'] if ans[e] == ('0',) else [])}
        cover[e] = g.f | out | fooled(p, d, g, ans[e])
    for e in got: look(e)
    rng, pool = random.Random(key), []
    for k in range(400):
        g = Gen(rng, ['max', 'mid', 'small', 'small', 'min'][k % 5], MODES[k % len(MODES)])
        try: spec(g)
        except Retry: continue
        e = ' '.join(g.out)
        if e in ans: continue
        if 'max' == g.size and len(g.out) > 150 and sum(len(x) > 700 for x in pool) > 25: continue
        look(e); pool.append(e)
        if len(pool) >= 150: break
    # 先補齊還沒碰到的情況（正負 0、上下限、個數最少最多、相同、遞增遞減、動手腳的程式），能一次補最多的優先
    left = set().union(*(cover[e] for e in pool), set()) - set().union(*(cover[e] for e in got))
    while left and pool and len(got) < MOST:
        e = max(pool, key=lambda e: (len(cover[e] & left), -len(e))); pool.remove(e); got.append(e); left -= cover[e]
    while len(got) < GOAL and pool:  # 優先挑目前最少出現的答案，避免全部都是 Yes 或 0
        seen = Counter(ans[e] for e in got); e = min(pool, key=lambda e: seen[ans[e]]); pool.remove(e); got.append(e)
    return [(e.split(), list(ans[e])) for e in got], left

def cases(p):
    """回傳 [(輸入行, 輸出行)]；所有輸入都先檢查是否符合題目範圍。"""
    return _cases(p.get('key', p['title']), tuple(p['ex']), p['solve'])[0]

def main():
    out = build.HERE / '測資'; out.mkdir(exist_ok=True); total = 0
    for f in out.glob('*_測資.txt'): f.unlink()
    series = dict(S=[], X=[])
    for code, name, ps in groups():
        parts = []
        for no, p in enumerate(ps, 11 - len(ps)):
            rows = [f'第{no}題 {p["title"]}']
            for k, (i, o) in enumerate(cases(p), 1):
                rows += [build.show(f'測資輸入{k}', [' '.join(i)] if p.get('line') else i), build.show(f'測資輸出{k}', o)]; total += 1
            parts.append('\n'.join(rows))
        text = '\n\n'.join(parts) + '\n'
        build.write(out / f'{code}_{name}_測資.txt', text); series[code[0]].append((code, name, text))
    build.write(build.HERE / '全部測資_S0到S4-4.txt', build.joined(series['S'])); build.write(build.HERE / '全部測資_加練系列.txt', build.joined(series['X']))
    print(len(groups()), '組', total, '筆測資')

if __name__ == '__main__': main()
