"""加練系列文字檔產生器：python3 _teacher/build.py
主系列 S0～S4（question-bank/*.txt）是老師提供的題庫，只會讀取，不會改寫。
加練系列 X1～X4 寫在 bank_s1.py～bank_s4.py（檔案裡的 S1-1 就是 X1-1），產生到 question-bank/加練系列/。範例輸出由參考解答算出，不是手填。"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent          # 解答與測資：不發布到網站
BANK = HERE.parent / 'question-bank'            # 只有題目，會發布
EXTRA = BANK / '加練系列'
GROUPS = []

def G(code, name, demos, practice):
    GROUPS.append(('X' + code[1:], name, demos, practice))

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
    level, out = 'S' + code[1], []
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

def load():
    import bank_s1, bank_s2, bank_s3, bank_s4  # noqa: F401  載入時會登記題組

def write(path, text): path.write_text(text, 'utf-8', newline='\r\n')
def joined(every): return '\n\n'.join(f'【{c} {n}】\n\n{t}' for c, n, t in every)
def files(): return sorted(BANK.glob('S*_*.txt'))   # 主系列的題目檔

def main():
    load(); every = []
    for code, name, demos, practice in GROUPS:
        assert len(demos) == len(practice) == 5, code
        titles = [q['title'] for q in demos + practice]
        assert len(set(titles)) == 10, code
        text = render(code, demos, practice)
        assert not re.search(r'[ \t]+$', text, re.M), code
        write(EXTRA / f'{code}_{name}.txt', text); every.append((code, name, text))
    write(EXTRA / '全部加練題庫_X1到X4-4.txt', joined(every))
    main_bank = [(*f.stem.split('_'), f.read_text('utf-8-sig').strip() + '\n') for f in files()]
    write(BANK / '全部題庫_S0到S4-4.txt', joined(main_bank))
    print('主系列', len(main_bank), '組，加練系列', len(every), '組')

if __name__ == '__main__':
    import sys
    sys.modules['build'] = sys.modules['__main__']
    main()
