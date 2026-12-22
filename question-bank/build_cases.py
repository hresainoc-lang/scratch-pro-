"""測資產生器：python3 question-bank/build_cases.py
每題先放兩組題目範例，再放手選的邊界測資，不足 10 筆用隨機測資補滿。固定亂數種子，重跑結果相同。"""
import random
from collections import Counter
from pathlib import Path

import build
from cases import T, Gen, Retry, check

S0 = ('S0', '平台基礎', [
    dict(title='打招呼', ex=['Amy', 'Bob'], solve=lambda d: 'Hello ' + d[0]),
    dict(title='兩數相減', ex=['10 3', '3 10'], solve=lambda d: int(d[0]) - int(d[1])),
    dict(title='立方', ex=['2', '3'], solve=lambda d: int(d[0]) ** 3),
    dict(title='和的平方', ex=['1 2', '3 -1'], solve=lambda d: (int(d[0]) + int(d[1])) ** 2),
    dict(title='和與差', ex=['5 3', '2 7'], solve=lambda d: f'{int(d[0]) + int(d[1])} {int(d[0]) - int(d[1])}'),
])
GOAL = 10

def groups():
    import bank_s1, bank_s2, bank_s3, bank_s4  # noqa: F401
    return [S0] + [(c, n, ps) for c, n, _, ps in build.GROUPS]

def cases(p):
    """回傳 [(輸入行, 輸出行)]；所有輸入都先檢查是否符合題目範圍。"""
    spec, edges = T[p['title']]
    got = list(dict.fromkeys(p['ex'] + edges))
    for e in got: check(p['title'], e.split())
    ans = {e: tuple(build.answer(p, e)) for e in got}
    rng, pool = random.Random(p['title']), []
    if len(got) < GOAL:
        for k in range(400):
            g = Gen(rng, ['max', 'mid', 'small', 'mid'][k % 4])
            try: spec(g)
            except Retry: continue
            e = ' '.join(g.out)
            if e not in ans: check(p['title'], g.out); ans[e] = tuple(build.answer(p, e)); pool.append(e)
            if len(pool) >= 60: break
    while len(got) < GOAL and pool:  # 優先挑目前最少出現的答案，避免全部都是 Yes 或 0
        seen = Counter(ans[e] for e in got); e = min(pool, key=lambda e: seen[ans[e]]); pool.remove(e); got.append(e)
    return [(e.split(), list(ans[e])) for e in got]

def main():
    out = build.HERE / '測資'; out.mkdir(exist_ok=True); every, total = [], 0
    for code, name, ps in groups():
        parts = []
        for no, p in enumerate(ps, 6):
            rows = [f'第{no}題 {p["title"]}']
            for k, (i, o) in enumerate(cases(p), 1):
                rows += [build.show(f'測資輸入{k}', i), build.show(f'測資輸出{k}', o)]; total += 1
            parts.append('\n'.join(rows))
        text = '\n\n'.join(parts) + '\n'
        (out / f'{code}_{name}_測資.txt').write_text(text, 'utf-8', newline='\r\n'); every.append(f'【{code} {name}】\n\n{text}')
    (build.HERE / '全部測資_S0到S4-4.txt').write_text('\n\n'.join(every), 'utf-8', newline='\r\n')
    print(len(every), '組', total, '筆測資')

if __name__ == '__main__': main()
