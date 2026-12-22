"""題庫文字檔產生器：python3 _teacher/build.py
題目寫在 bank_s1.py～bank_s4.py。範例輸出由每題的參考解答算出，不是手填。
S0_平台基礎.txt 是老師提供的原稿，只會讀取，不會改寫。"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent          # 解答與測資：不發布到網站
BANK = HERE.parent / 'question-bank'            # 只有題目，會發布
GROUPS = []

def G(code, name, demos, practice):
    GROUPS.append((code, name, demos, practice))

def D(title, tags, desc, tip):
    return dict(title=title, tags=tags, desc=desc, tip=tip)

def P(title, tags, desc, refs, inp, out, ex1, ex2, solve):
    return dict(title=title, tags=tags, desc=desc, refs=refs, inp=inp, out=out, ex=[ex1, ex2], solve=solve)

def show(label, lines):
    return f'{label}：{lines[0]}' if len(lines) == 1 else '\n'.join([label + '：', *lines])

def answer(p, ex):
    r = p['solve'](ex.split())
    return [str(x) for x in (r if isinstance(r, list) else [r])]

def render(code, demos, practice):
    level, out = code.split('-')[0], []
    for i, q in enumerate(demos, 1):
        to = [f'第{j}題「{p["title"]}」' for j, p in enumerate(practice, 6) if i in p['refs']]
        out.append('\n'.join([q['title'], f'標籤：{level}・{q["tags"]}', q['desc'], '自學技巧：' + q['tip'],
            '練習對應：' + ('、'.join(to) or '此題提供本題庫的基本操作，請與其他示範題組合運用。')]))
    for p in practice:
        rows = [p['title'], f'標籤：{level}・{p["tags"]}', p['desc'],
            f'學習銜接：先複習本題庫第{"、".join(map(str, p["refs"]))}題的自學技巧，再把它們組合或變形；請先自行作答，再用測資驗證。',
            '輸入說明：' + p['inp'], '輸出說明：' + p['out']]
        for k, ex in enumerate(p['ex'], 1):
            rows += [show(f'範例輸入{k}', ex.split()), show(f'範例輸出{k}', answer(p, ex))]
        out.append('\n'.join(rows))
    return '\n\n'.join(out) + '\n'

def main():
    import bank_s1, bank_s2, bank_s3, bank_s4  # noqa: F401  載入時會登記題組
    s0 = (BANK / 'S0_平台基礎.txt').read_text('utf-8-sig').replace('\r\n', '\n').strip() + '\n'
    every = [('S0', '平台基礎', s0)]
    for code, name, demos, practice in GROUPS:
        assert len(demos) == len(practice) == 5, code
        titles = [q['title'] for q in demos + practice]
        assert len(set(titles)) == 10, code
        text = render(code, demos, practice)
        assert not re.search(r'[ \t]+$', text, re.M), code
        (BANK / f'{code}_{name}.txt').write_text(text, 'utf-8', newline='\r\n')
        every.append((code, name, text))
    (BANK / '全部題庫_S0到S4-4.txt').write_text('\n\n'.join(f'【{c} {n}】\n\n{t}' for c, n, t in every), 'utf-8', newline='\r\n')
    print(len(every), '組')

if __name__ == '__main__':
    import sys
    sys.modules['build'] = sys.modules['__main__']
    main()
