"""把 solutions_s.txt、solutions_x.txt 的精簡 Python 轉成積木程式（和 js/engine.js 相同的格式），從標準輸出印出 JSON。
由 build_teacher.mjs 呼叫。只支援解答用得到的寫法，寫錯會直接停下來。"""
import ast
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
BIN = {ast.Add: 'add', ast.Sub: 'sub', ast.Mult: 'mul', ast.Div: 'div', ast.Mod: 'mod', ast.Pow: 'pow', ast.BitAnd: 'join'}
CMP = {ast.Eq: 'eq', ast.NotEq: 'ne', ast.Lt: 'lt', ast.LtE: 'le', ast.Gt: 'gt', ast.GtE: 'ge'}
# 共用的小段落（題目太常用到，用到時展開成積木）
MACRO = {
    '讀入': ('L_ n_', 'for _ in range(n_):\n    L_.append(ask())'),
    '輸出': ('L_', "結果 = ''\nfor i in to(1, len(L_)):\n    結果 = 結果 & L_[i] & ' '\nsay(結果)"),
    '交換': ('L_ j_', '暫存 = L_[j_]\nL_[j_] = L_[j_ + 1]\nL_[j_ + 1] = 暫存'),
    '排序': ('L_', 'for _ in range(len(L_)):\n    for j in to(1, len(L_) - 1):\n        if L_[j] > L_[j + 1]:\n            交換(L_, j)'),
    '一起排序': ('L_ M_', 'for _ in range(len(L_)):\n    for j in to(1, len(L_) - 1):\n        if L_[j] > L_[j + 1]:\n            交換(L_, j)\n            交換(M_, j)'),
}
def lit(v): return dict(op='lit', v=str(v))
def two(op, a, b): return dict(op=op, A=a, B=b)
def islist(n): return isinstance(n, ast.Name) and re.fullmatch('[A-Z]', n.id)

class Program:
    def __init__(self, text):
        tree = ast.parse(text); self.args = []
        defs = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
        self.names = {d.name: d.name + ' %s' * len(d.args.args) for d in defs}; self.procs = []
        for d in defs:
            self.args = [a.arg for a in d.args.args]
            self.procs.append(dict(name=self.names[d.name], params=self.args, body=self.block(d.body)))
        self.args = []; self.main = self.block([n for n in tree.body if not isinstance(n, ast.FunctionDef)])

    def ex(self, n):
        e = self.ex
        if isinstance(n, ast.Constant): return dict(op='bool', M='true') if n.value is True else lit(n.value)
        if isinstance(n, ast.UnaryOp):
            if isinstance(n.op, ast.Not): return dict(op='not', A=e(n.operand))
            assert isinstance(n.op, ast.USub) and isinstance(n.operand, ast.Constant); return lit(-n.operand.value)
        if isinstance(n, ast.Name): assert not islist(n), n.id; return dict(op='arg', N=n.id) if n.id in self.args else dict(op='var', V=n.id)
        if isinstance(n, ast.BinOp):
            if isinstance(n.op, ast.FloorDiv): return dict(op='math', M='floor', A=two('div', e(n.left), e(n.right)))
            return two(BIN[type(n.op)], e(n.left), e(n.right))
        if isinstance(n, ast.BoolOp):
            r = e(n.values[-1])
            for v in reversed(n.values[:-1]): r = two('and' if isinstance(n.op, ast.And) else 'or', e(v), r)
            return r
        if isinstance(n, ast.Compare):
            (op,), (b,) = n.ops, n.comparators
            if isinstance(op, ast.In): return dict(op='lhas', L=b.id, A=e(n.left)) if islist(b) else two('contains', e(b), e(n.left))
            return two(CMP[type(op)], e(n.left), e(b))
        if isinstance(n, ast.Subscript):
            return dict(op='item', L=n.value.id, I=e(n.slice)) if islist(n.value) else dict(op='letter', I=e(n.slice), A=e(n.value))
        if isinstance(n, ast.Call):
            f, a = n.func.id, n.args
            if f == 'len': return dict(op='llen', L=a[0].id) if islist(a[0]) else dict(op='length', A=e(a[0]))
            if f == 'find': return dict(op='lindex', L=a[0].id, A=e(a[1]))
            if f in ('upper', 'lower'): return dict(op='case', M=f, A=e(a[0]))
            if f == 'isupper': return dict(op='isupper', A=e(a[0]))
            if f == 'round': return dict(op='round', A=e(a[0]))
            if f == 'ask': return dict(op='answer')
            if f in ('abs', 'floor', 'sqrt', 'ceiling'): return dict(op='math', M=f, A=e(a[0]))
        raise SyntaxError(ast.unparse(n))

    def block(self, body): return [s for n in body for s in self.st(n)]
    def asks(self, n): return [dict(op='ask', A=lit(''))] if any(isinstance(x, ast.Call) and isinstance(x.func, ast.Name) and x.func.id == 'ask' for x in ast.walk(n)) else []

    def st(self, n):
        e = self.ex
        if isinstance(n, ast.Assign):
            (t,) = n.targets
            if isinstance(t, ast.Subscript): return [*self.asks(n.value), dict(op='lset', L=t.value.id, I=e(t.slice), A=e(n.value))]
            assert t.id not in self.args and not islist(t), t.id
            return [*self.asks(n.value), dict(op='set', V=t.id, A=e(n.value))]
        if isinstance(n, ast.AugAssign):
            v = e(n.value)
            if isinstance(n.op, ast.Sub): v = lit(-n.value.value) if isinstance(n.value, ast.Constant) else two('sub', lit(0), v)
            else: assert isinstance(n.op, ast.Add)
            return [*self.asks(n.value), dict(op='change', V=n.target.id, A=v)]
        if isinstance(n, ast.If):
            return [dict(op='ifelse', C=e(n.test), DO=self.block(n.body), ELSE=self.block(n.orelse)) if n.orelse else dict(op='if', C=e(n.test), DO=self.block(n.body))]
        if isinstance(n, ast.While): return [dict(op='while', C=e(n.test), DO=self.block(n.body))]
        if isinstance(n, ast.Break): return [dict(op='break')]
        if isinstance(n, ast.Delete): (t,) = n.targets; return [dict(op='ldel', L=t.value.id, I=e(t.slice))]
        if isinstance(n, ast.For):
            f, a, body = n.iter.func.id, n.iter.args, self.block(n.body)
            if f == 'range': return [dict(op='repeat', N=e(a[0]), DO=body)]
            v = n.target.id; x, y = (a[0], a[1]) if f == 'to' else (a[1], a[0])   # 一個一個往上數或往下數
            return [dict(op='set', V=v, A=e(a[0])), dict(op='repeat', N=self.count(x, y), DO=[*body, dict(op='change', V=v, A=lit(1 if f == 'to' else -1))])]
        if isinstance(n, ast.Expr) and isinstance(n.value, ast.Call):
            c, a = n.value.func, n.value.args
            if isinstance(c, ast.Attribute):
                l = c.value.id
                if c.attr == 'append': return [*self.asks(a[0]), dict(op='ladd', L=l, A=e(a[0]))]
                if c.attr == 'insert': return [dict(op='lins', L=l, I=e(a[0]), A=e(a[1]))]
                if c.attr == 'clear': return [dict(op='lclear', L=l)]
            elif c.id == 'say': return [dict(op='say', A=e(a[0]))]
            elif c.id in self.names: return [dict(op='call', name=self.names[c.id], args=[e(x) for x in a])]
            elif c.id in MACRO:
                names, text = MACRO[c.id]
                for k, x in zip(names.split(), a): text = text.replace(k, ast.unparse(x))
                return self.block(ast.parse(text).body)
        raise SyntaxError(ast.unparse(n))

    def count(self, x, y):
        """從 x 數到 y 有幾個，能先算的就先算，積木比較短。"""
        if isinstance(x, ast.Constant):
            if x.value == 1: return self.ex(y)
            if isinstance(y, ast.BinOp) and isinstance(y.op, ast.Add) and isinstance(y.right, ast.Constant) and y.right.value == x.value - 1: return self.ex(y.left)
            return two('sub', self.ex(y), lit(x.value - 1))
        if isinstance(x, ast.BinOp) and isinstance(x.op, ast.Add) and isinstance(x.right, ast.Constant) and x.right.value == 1: return two('sub', self.ex(y), self.ex(x.left))
        return two('add', two('sub', self.ex(y), self.ex(x)), lit(1))

def main():
    out, share, src = {}, {}, {}
    for f in sorted(HERE.glob('solutions_*.txt')):
        for part in f.read_text('utf-8').split('\n== ')[1:]:
            name, text = part.split('\n', 1)
            text = re.sub(r'^@.+$', lambda m: share[m[0]].rstrip('\n'), text, flags=re.M)
            if name[0] == '@': share[name] = text; continue
            assert name not in out, name
            if text.startswith('同 '):  # 沿用另一題的寫法，只換輸出的文字
                _, other, *swap = text.split(); text = src[other]
                for x in swap: a, b = x.split('='); assert f"'{a}'" in text, name; text = text.replace(f"'{a}'", f"'{b}'")
            src[name] = text
            words = re.match('文字 (.+)\n', text); text = text[words.end():] if words else text
            try: p = Program(text)
            except Exception as err: raise SystemExit(f'{name}：{err!r}')
            out[name] = dict(main=p.main, procs=p.procs)
            if words: out[name]['text'] = [('l:' if re.fullmatch('[A-Z]', w) else 'v:') + w for w in words[1].split()]
    print(json.dumps(out, ensure_ascii=False, separators=(',', ':')))

if __name__ == '__main__': main()
