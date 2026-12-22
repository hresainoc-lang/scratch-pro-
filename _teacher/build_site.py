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
    return base64.b64encode(json.dumps([['\n'.join(i), '\n'.join(map(str, o))] for i, o in cs], separators=(',', ':')).encode('ascii')).decode()

def main():
    bank, total = [], 0
    for code, name, practice in build_cases.groups():
        blocks = (build.BANK / f'{code}_{name}.txt').read_text('utf-8-sig').strip().split('\n\n')
        assert len(blocks) == 10, code
        solve, out = {p['title']: p for p in practice}, []
        for no, b in enumerate(blocks, 1):
            title, tags, desc, *_ = b.split('\n')
            field = lambda k: (re.search(rf'^{k}：(.+)$', b, re.M) or [None, ''])[1]
            p = solve[title] if no > 5 else dict(title=title, ex=[], solve=demos.SOLVE[title])
            cs = build_cases.cases(p); total += len(cs)
            q = dict(id=f'{code}-{no}', title=title, tags=tags.split('：')[1].split('・')[1:], desc=desc, cases=pack(cs))
            if no > 5: q |= dict(inp=field('輸入說明'), out=field('輸出說明'), refs=[int(x) for x in re.findall(r'\d+', field('學習銜接'))])
            else: q |= dict(tip=field('自學技巧'), refs=[int(x) for x in re.findall(r'第(\d+)題', field('練習對應'))])
            out.append(q)
        bank.append(dict(code=code, name=name, problems=out))
    body = ',\n'.join(json.dumps(g, ensure_ascii=False, separators=(',', ':')) for g in bank)
    (build.HERE.parent / 'js' / 'bank.js').write_text(f'// S0 到 S4-4 題庫。由 _teacher/build_site.py 產生，請勿手動修改。\nexport const GROUPS = [\n{body},\n];\n', 'utf-8')
    print(len(bank), '組', sum(len(g['problems']) for g in bank), '題', total, '筆測資')

if __name__ == '__main__': main()
