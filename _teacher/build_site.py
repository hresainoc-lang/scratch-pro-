"""把文字題庫和測資做成網站用的 js/bank.js：python3 _teacher/build_site.py
題目文字直接讀 question-bank/ 的文字檔，所以網站和文字檔一定相同。
測資只供瀏覽器自動評分，用 Base64 包起來，畫面上不顯示；懂技術的人仍可還原，正式考試不要用。"""
import base64
import json
import re

import build
import build_cases
import demos

def pack(cs):
    return base64.b64encode(json.dumps([[i, '\n'.join(map(str, o))] for i, o in cs], ensure_ascii=True, separators=(',', ':')).encode('ascii')).decode()

def main():
    bank, total = [], 0
    for code, name, ps in build_cases.groups():
        folder = build.EXTRA if code[0] == 'X' else build.BANK
        blocks = (folder / f'{code}_{name}.txt').read_text('utf-8-sig').strip().split('\n\n')
        assert len(blocks) == 10, code
        solve, out = {p['title']: p for p in ps}, []
        for no, b in enumerate(blocks, 1):
            lines, field = b.split('\n'), lambda k: build_cases.field(b, k)
            title, k = lines[0], next(i for i, l in enumerate(lines) if l.startswith('標籤：'))
            p = solve.get(title) or dict(title=title, ex=[], solve=demos.SOLVE[title]); line = p.get('line')
            cs = [((' ' if line else '\n').join(i), o) for i, o in build_cases.cases(p)]; total += len(cs)
            if 'key' in p: cs[:2] = [(e, o) for e, (_, o) in zip(p['ex'], cs)]  # 範例照老師題目的排法
            q = dict(id=f'{code}-{no}', title=title, tags=lines[k].split('：')[1].split('・')[1:], desc=lines[k + 1], cases=pack(cs))
            for key, label in dict(inp='輸入說明', out='輸出說明', tip='自學技巧').items():
                if field(label): q[key] = field(label)
            if no > 5: q['refs'] = [int(x) for x in re.findall(r'\d+', field('學習銜接').split('的自學')[0])]
            else: q['refs'] = [int(x) for x in re.findall(r'第(\d+)題', field('練習對應'))]
            if line: q['line'] = 1
            if title in ('轉大寫', '大小寫互換', '不分大小寫的迴文'): q['blocks'] = ['case', 'isupper']
            out.append(q)
        bank.append(dict(code=code, name=name, problems=out))
    body = ',\n'.join(json.dumps(g, ensure_ascii=False, separators=(',', ':')) for g in bank)
    (build.HERE.parent / 'js' / 'bank.js').write_text(f'// 主系列 S0～S4 和加練系列 X1～X4。由 _teacher/build_site.py 產生，請勿手動修改。\nexport const GROUPS = [\n{body},\n];\n', 'utf-8')
    print(len(bank), '組', sum(len(g['problems']) for g in bank), '題', total, '筆測資')

if __name__ == '__main__': main()
