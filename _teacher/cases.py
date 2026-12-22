"""每題練習的測資規格。同一個函式有兩種用途：產生隨機輸入（Gen），以及檢查輸入是否符合題目範圍（Check）。
T[題名] = (規格, 手選的邊界測資)；手選測資用 | 隔開，每筆裡用空白隔開各行。"""
import random
import re
import string

ABC = string.ascii_lowercase

class Retry(Exception): pass
class Bad(Exception): pass

class Gen:
    checking = False
    # mode：極值模式，讓數值偏向下限、上限、負數、0、正數，或整份清單相同、遞增、遞減
    def __init__(self, rng, size, mode=None): self.r, self.size, self.out, self.style, self.mode = rng, size, [], rng.random(), mode
    def extreme(self, lo, hi, mode):
        if mode == 'lo': return lo
        if mode == 'hi': return hi
        if mode == 'zero' and lo <= 0 <= hi: return 0
        if mode == 'neg' and lo < 0: return self.r.randint(lo, min(hi, -1))
        if mode == 'pos' and hi > 0: return self.r.randint(max(lo, 1), hi)
    def put(self, x): self.out.append(str(x)); return x
    def count(self, lo, hi, near=()):
        ok = [x for x in near if lo <= x <= hi]
        if ok and self.r.random() < .7: return self.r.choice(ok)
        if self.size == 'min': return lo
        if self.size == 'max': return hi
        return self.r.randint(lo, min(hi, lo + 8) if self.size == 'small' else hi)
    def n(self, lo, hi, near=()): return self.put(self.count(lo, hi, near))
    def i(self, lo, hi, near=()):
        if self.mode and self.r.random() < .75:  # 'mix' 每個數各自抽一種極值，組合出一正一負、一個是 0 等情況
            x = self.extreme(lo, hi, self.r.choice(['lo', 'hi', 'zero', 'neg', 'pos']) if self.mode == 'mix' else self.mode)
            if x is not None: return self.put(x)
        ok = [x for x in near if lo <= x <= hi]
        return self.put(self.r.choice(ok) if ok and self.r.random() < .65 else self.r.randint(lo, hi))
    def l(self, n, lo, hi, sort=False, uniq=False, tight=None):
        if self.mode and not uniq:
            m = self.mode
            if m == 'same': a = [self.r.randint(lo, hi)] * n
            elif m == 'mix': a = [self.extreme(lo, hi, self.r.choice(['lo', 'hi', 'zero', 'neg', 'pos'])) for _ in range(n)]; a = [self.r.randint(lo, hi) if x is None else x for x in a]
            elif m in ('asc', 'desc', 'free'): a = sorted((self.r.randint(lo, hi) for _ in range(n)), reverse=m == 'desc'); m == 'free' and self.r.shuffle(a)
            else: a = [self.extreme(lo, hi, m) for _ in range(n)]
            if None not in a:
                if sort: a.sort()
                for x in a: self.put(x)
                return a
        if tight and self.style < .75: lo, hi = tight
        elif not tight and not uniq and self.style < .4: lo = self.r.randint(lo, max(lo, hi - 4)); hi = min(hi, lo + 4)
        if uniq: hi = max(hi, lo + n - 1); a = self.r.sample(range(lo, hi + 1), n)
        else: a = [self.r.randint(lo, hi) for _ in range(n)]
        if sort: a.sort()
        for x in a: self.put(x)
        return a
    def s(self, lo, hi, chars=ABC, tight=True):
        if tight and len(set(chars)) > 9 and self.style < .5: chars = self.r.sample(chars, 3)
        return self.put(''.join(self.r.choice(chars) for _ in range(self.count(lo, hi))))
    def c(self, *options): return self.put(self.r.choice(options))
    def raw(self, make, ok): return self.put(make(self.r, self))
    def need(self, cond):
        if not cond: raise Retry

class Check:
    checking = True
    def __init__(self, tokens): self.d, self.p, self.f, self.nums, self.calls, self.scalars = tokens, 0, set(), [], 0, []
    # f 記錄這筆輸入碰到哪些情況；nums 是「數值」的位置（不含個數），給動手腳檢查用
    def note(self, *x): self.f.add((min(self.calls, 5), *x))
    def next(self):
        if self.p >= len(self.d): raise Bad('輸入太少')
        self.p += 1; return self.d[self.p - 1]
    def i(self, lo, hi, near=(), count=False):
        t = self.next()
        if not re.fullmatch(r'0|-?[1-9]\d*', t) or not lo <= int(t) <= hi: raise Bad(f'{t} 不在 {lo}..{hi}')
        x = int(t); self.calls += 1
        if count: self.note('count', 'lo' if x == lo else 'hi' if x == hi else 'mid')
        else:
            self.nums.append(self.p - 1); self.scalars.append(x)
            self.note('neg' if x < 0 else 'zero' if x == 0 else 'pos')
            if x == lo: self.note('lo')
            if x == hi: self.note('hi')
        return x
    def n(self, lo, hi, near=()): return self.i(lo, hi, count=True)
    def l(self, n, lo, hi, sort=False, uniq=False, tight=None):
        a = []
        for _ in range(n):
            t = self.next()
            if not re.fullmatch(r'0|-?[1-9]\d*', t) or not lo <= int(t) <= hi: raise Bad(f'{t} 不在 {lo}..{hi}')
            a.append(int(t)); self.nums.append(self.p - 1)
        self.calls += 1; top, low = max(a), min(a)
        for name, cond in dict(allneg=top < 0, allzero=top == low == 0, allpos=low > 0, mixed=low < 0 < top, haszero=0 in a, lo=low == lo, hi=top == hi, alllo=top == lo, allhi=low == hi).items():
            if cond: self.note('list', name)
        if n > 1:
            for name, cond in dict(same=top == low, dup=len(set(a)) < n, asc=top > low and a == sorted(a), desc=top > low and a == sorted(a, reverse=True),
                                   topfirst=a.count(top) == 1 and a[0] == top, toplast=a.count(top) == 1 and a[-1] == top, lowfirst=a.count(low) == 1 and a[0] == low, lowlast=a.count(low) == 1 and a[-1] == low).items():
                if cond: self.note('list', name)
        if sort and a != sorted(a) or uniq and len(set(a)) != n: raise Bad('清單順序或重複不符')
        return a
    def s(self, lo, hi, chars=ABC, tight=True):
        t = self.next()
        if not lo <= len(t) <= hi or set(t) - set(chars): raise Bad(t)
        self.calls += 1
        if len(t) in (lo, hi): self.note('len', len(t))
        if len(t) > 1 and len(set(t)) == 1: self.note('samechar')
        return t
    def c(self, *options):
        t = self.next()
        for x in options:
            if str(x) == t: return x
        raise Bad(f'{t} 不在 {options}')
    def raw(self, make, ok):
        t = self.next()
        if not (re.fullmatch(ok, t) if isinstance(ok, str) else ok(t)): raise Bad(t)
        return t
    def need(self, cond):
        if not cond: raise Bad('不符合題目保證')

def check(title, tokens):
    g = Check(tokens); T[title][0](g)
    if g.p != len(tokens): raise Bad('輸入太多')
    s = g.scalars
    if len(s) == 2: g.f |= {('sign', *[(x > 0) - (x < 0) for x in s]), ('cmp', (s[0] > s[1]) - (s[0] < s[1])), ('absequal', abs(s[0]) == abs(s[1]) and s[0] != s[1])}
    if 3 <= len(s) <= 4: g.f |= {('top', s.index(max(s))), ('low', s.index(min(s))), ('kinds', len(set(s))), ('sign', all(x < 0 for x in s), all(x > 0 for x in s))}
    return g

T = {}
def t(title, edges, spec): T[title] = (spec, [e.strip() for e in edges.split('|') if e.strip()])

# ---- 常用規格 ----
def many(k, lo=-1000, hi=1000): return lambda g: [g.i(lo, hi) for _ in range(k)]
def lst(lo=-1000, hi=1000, n=(1, 100), **kw): return lambda g: g.l(g.n(*n), lo, hi, **kw)
def lst_x(lo=-1000, hi=1000, n=(1, 100), **kw):
    def f(g): a = g.l(g.n(*n), lo, hi, **kw); g.i(-2000, 2000, near=a)
    return f
def lst_k(lo=-1000, hi=1000, n=(1, 100), **kw):
    def f(g): a = g.l(g.n(*n), lo, hi, **kw); g.n(1, len(a), near=[1, 2, 3, 5, len(a) // 2])
    return f
def word(lo=1, hi=100, chars=ABC): return lambda g: g.s(lo, hi, chars)
def pal(mutate, chars=ABC, hi=100):
    """一半以上機率產生迴文，再隨機改掉或插入 mutate 個字。"""
    def make(r, g):
        n = g.count(1, hi); cs = r.sample(chars, min(4, len(chars))); h = ''.join(r.choice(cs) for _ in range((n + 1) // 2)); s = h + h[::-1][n % 2:]
        for _ in range(r.randint(0, mutate)):
            i = r.randrange(len(s)); s = s[:i] + r.choice(cs) + s[i + r.randint(0, 1):]
        return s[:hi] or 'a'
    return make

# ---- S0 ----
t('打招呼', 'Tom|Cindy|A|Z|David|Jennifer|Christopher|Leo', lambda g: g.s(1, 20, string.ascii_letters))
t('兩數相減', '0 0|5 5|-3 -8|-8 3|0 7|1000 1', many(2))
t('立方', '0|1|-1|-3|10|1000|-1000', many(1))
t('和的平方', '0 0|5 -5|-3 -4|10 0|100 200', many(2))
t('和與差', '0 0|4 4|-3 -8|-5 5|0 9|1000 -1000', many(2))

# ---- S1-1 ----
t('三數輪轉', '0 0 0|5 5 1|-1 -2 -3', many(3))
t('圍籬費用', '1 1 1|1 100 5|1000 1000 100', many(3, 1, 1000))
t('身高換算', '0 0|0 99|1 5|1 100', lambda g: (g.i(0, 20), g.i(0, 200)))
def bank(g): a = g.i(0, 10000); b = g.i(0, 10000); g.i(0, a + b)
t('存錢筒', '0 0 0|100 0 0|100 0 100|50 50 1', bank)
t('面積算式', '1 1|1 9|100 100|7 7', many(2, 1, 100))
# ---- S1-2 ----
t('秒數換算', '0|60|61|3600|100000|1', many(1, 0, 100000))
t('三科平均', '0 0 0|100 100 100|99 100 100|70 71 71|0 0 1|0 1 1', many(3, 0, 100))
t('棋盤街道距離', '0 0 0 0|5 5 5 9|-3 -4 3 4|3 4 -3 -4', many(4))
t('取十位數字', '0|10|99|100|105|1000000', many(1, 0, 1000000))
t('校外教學租車', '1 40|39 40|41 40|1 1|100 1', lambda g: (g.i(1, 1000), g.i(1, 60)))
# ---- S1-3 ----
def multiple(g): a = g.i(1, 1000); g.i(1, 1000, near=[k for k in range(1, a + 1) if a % k == 0])
t('倍數判斷', '1 1|5 5|3 6|7 1|100 25|101 25', multiple)
t('三數取大', '1 2 3|3 2 1|5 5 5|7 7 2|2 7 7|0 -1 -5', many(3))
t('成績等第', '100|90|89|80|79|70|69|60|0', many(1, 0, 100))
t('閏年判斷', '2000|2023|2100|4|1|400|2400|1996|1998', many(1, 1, 9999))
t('能不能圍成三角形', '5 5 5|1 1 2|1 10 1|10 1 1|1 1 10|7 10 5|2 3 3|5 3 2', many(3, 1, 100))
# ---- S1-4 ----
def seq(g): a = g.i(-1000, 1000); b = g.i(-1000, 1000, near=range(a, a + 60)); k = g.i(1, 100, near=range(1, 9)); g.need(0 <= b - a <= 100 * k)
t('間隔數列', '5 5 1|-5 5 5|1 10 20|0 9 3|1 100 1|0 10 3', seq)
t('階乘', '2|3|4|6|7|8|9|10|11|12', many(1, 1, 12))
t('只加正數', '1 0|1 7|3 1 2 3|4 0 0 0 0', lst())
t('九九乘法一排', '1|2|4|5|6|8|9', many(1, 1, 9))
t('倒數累加', '1|2|4|5|6|99|100', many(1, 1, 100))
# ---- S1-5 ----
t('頭尾字元', 'ab|aa|abcdefghij', word())
t('迴文判斷', 'a|aa|ab|abba|abca|abcba|abcda', lambda g: g.raw(pal(1), r'[a-z]{1,100}'))
t('母音個數', 'a|b|aeiou|aaa|bcdfg|u|programming', word())
t('字元間加減號', 'ab|aaa|xyzzy', word())
def repl(g): s = g.s(1, 100); g.raw(lambda r, _: r.choice(s + ABC[:5]), '[a-z]'); g.s(1, 1, tight=False)
t('取代字元', 'a a b|a b c|aaaa a z|abcabc c c|abab b a', repl)
# ---- S1-6 ----
t('頭尾相加', '1 0|1 -4|2 3 7|3 5 100 -5', lst())
t('最小值與位置', '1 9|3 4 4 4|4 1 2 3 4|4 4 3 2 1', lst())
t('高於平均的人數', '2 0 1|3 1 1 2|1 100|2 0 100|3 0 0 1|4 70 71 71 71', lst(0, 100))
t('倒序排成一行', '1 5|2 1 2|3 7 7 7', lst())
t('尋找位置', '1 5 5|1 5 4|3 1 2 3 1|3 1 2 3 3|4 0 0 0 0 0', lst_x())
# ---- S1-7 ----
def absent(g):
    if g.checking:
        while g.i(-1, 100) != -1: pass
    else:
        for _ in range(g.count(0, 50)): g.i(0, 100, near=[0, 60, 80, 90])
        g.put(-1)
t('缺考不計', '-1|0 0 0 -1|100 -1|1 2 3 -1|0 50 -1', absent)
t('存錢計畫', '1|2|3|4|5050|5051|100000', many(1, 1, 100000))
t('質數判斷', '2|3|4|9|49|121|143|97|9973|9999|10000', many(1, 1, 10000))
def login(g): p = g.i(1000, 9999); [g.i(1000, 9999, near=[p, p + 1, p - 1]) for _ in range(3)]
t('三次登入機會', '1234 1234 1234 1234|1234 4321 1111 1234|1234 1235 1234 1234|9999 1000 9998 9990|1000 1000 1001 1002', login)
t('角谷猜想', '2|3|7|8|27|871|1000', many(1, 1, 1000))
# ---- S1-8 ----
def word_k(g): s = g.s(1, 100); g.n(1, len(s))
t('取後K個字元', 'a 1|ab 1|abcdef 5|abcdef 6', word_k)
def date_ok(x):
    import datetime
    try: return datetime.date.fromisoformat(x).year >= 1000 and len(x) == 10
    except ValueError: return False
t('日期拆解', '2000-02-29|1000-01-01|2024-10-10|2023-11-09|9999-12-31|2010-10-01', lambda g: g.raw(lambda r, _: f'{r.randint(1000, 2100)}-{r.randint(1, 12):02}-{r.randint(1, 28):02}', date_ok))
t('逗號數列求和', '0|7|-9|-1,-2,-3|0,0,0|100,-100|1,1', lambda g: g.raw(lambda r, g: ','.join(str(r.randint(-1000, 1000)) for _ in range(g.count(1, 30))), r'(0|-?[1-9]\d{0,3})(,(0|-?[1-9]\d{0,3})){0,29}'))
def ins(g): s = g.s(1, 50); g.n(0, len(s)); g.s(1, 50)
t('插入字串', 'a 0 b|a 1 b|abc 3 xyz|abc 0 xyz|abc 1 z', ins)
t('序號分組', '1|12|123|1234|000|0070', word(1, 100, string.digits))
# ---- S1-9 ----
def drop(g): n = g.n(1, 100); a = g.l(n, -1000, 1000, tight=(0, 4)); x = g.i(-2000, 2000, near=a); g.need(any(y != x for y in a))
t('刪除指定的數', '1 5 4|3 2 2 1 2|3 1 2 2 2|4 2 1 1 2 2|5 7 7 7 7 1 7', drop)
t('隊伍輪替', '2 1 2|3 5 5 1', lst())
t('補救成績', '1 0|1 60|1 59|1 100|3 0 0 0|3 100 60 61', lst(0, 100))
t('原地反轉', '1 9|2 1 2|3 1 2 3|6 1 2 3 4 5 6', lst())
def commands(g):
    n = g.n(1, 50); g.l(n, -1000, 1000)
    for _ in range(g.n(1, 50)):
        op = g.c('add', 'front') if n == 1 else g.c('add', 'front', 'del')
        if op == 'del': g.n(1, n, near=[1, n]); n -= 1
        else: g.i(-1000, 1000); n += 1
t('清單指令', '1 5 1 add 6|1 5 1 front 6|2 1 2 1 del 2|3 1 2 3 2 del 1 del 1|1 5 3 add 5 del 1 front 5', commands)
# ---- S2-1 ----
t('最小公倍數', '1 1|6 6|4 12|12 4|10000 9999|10000 1', many(2, 1, 10000))
t('完全數', '1|2|6|27|496|8128|10000|24', many(1, 1, 10000))
t('質數個數', '2|3|4|100|499|500', many(1, 1, 500))
t('質因數分解', '2|4|6|1024|8192|9409|9973|10000', many(1, 2, 10000))
def rng(g): a = g.i(1, 10**9); b = g.i(1, 10**9); g.need(a <= b); g.i(1, 10**9, near=[2, 3, 7, 10, 97, 1000])
t('區間倍數個數', '1 1 1|1 1 2|7 7 7|6 9 5|1 1000000000 1|1000000000 1000000000 1000000000|10 20 10', rng)
# ---- S2-2 ----
t('數根', '0|9|10|18|38|999999999|1000000000', many(1, 0, 10**9))
def palnum(r, g):
    while True:
        s = pal(1, string.digits, 9)(r, g)
        if s[0] != '0': return s
t('迴文數', '1|10|11|1221|1231|100000001|1000000000|999999999', lambda g: g.raw(palnum, lambda x: x.isdigit() and x[0] != '0' and int(x) <= 10**9))
t('阿姆斯壯數', '1|9|10|370|371|372|407|1634|54748|100000', many(1, 1, 100000))
t('轉成K進位', '1 2|7 7|8 9|1000000 2|1000000 9|81 9', lambda g: (g.i(1, 10**6), g.i(2, 9)))
BIN = r'1[01]{0,19}'
def binary(g): g.raw(lambda r, g: '1' + ''.join(r.choice('01') for _ in range(g.count(0, 19))), BIN)
t('二進位加法', '1 1|1 10|111 1|1000 111|11111111111111111111 1|11111111111111111111 11111111111111111111', lambda g: (binary(g), binary(g)))
# ---- S2-3 ----
N20 = '2|4|5|8|10|15|19|20'
t('倒三角形', N20, many(1, 1, 20))
t('空心矩形', '1 1|1 5|5 1|2 2|3 3|20 20', many(2, 1, 20))
t('湊成K的數對', '2 3|2 4|5 1|10 10|100 101|100 200|100 199|3 2', lambda g: (g.i(2, 100), g.i(1, 200)))
t('數字三角形', '1|3|5|9|10|11|15|20', many(1, 1, 20))
t('金字塔', N20, many(1, 1, 20))
# ---- S2-4 ----
t('凱薩密碼', 'z 1|z 25|a 0|a 25|xyzabc 13', lambda g: (g.s(1, 100), g.i(0, 25)))
t('最常出現的字母', 'a|ab|ba|abb|zzaab|aabbb', word())
def subs(g):
    s = g.s(1, 100)
    def make(r, _):
        i = r.randrange(len(s)); u = s[i:i + r.randint(1, 3)]; return u if r.random() < .85 else u + r.choice(ABC)
    g.raw(make, r'[a-z]{1,100}')
t('子字串出現次數', 'a aa|a a|abc abc|abc abd|ababababa aba|aaaaaa aaa|abcab ab', subs)
t('連續解壓縮', 'a1|a9|a9b9|a2a3|z1y1x1', lambda g: g.raw(lambda r, g: ''.join(r.choice(ABC) + r.choice('123456789') for _ in range(g.count(1, 20))), r'([a-z][1-9]){1,20}'))
def anagram(g):
    s = g.s(1, 100)
    def make(r, _):
        a = list(s); r.shuffle(a)
        if r.random() < .5: a[0] = r.choice(ABC)
        return ''.join(a)
    g.raw(make, r'[a-z]{1,100}')
t('字母重組', 'a a|a b|ab abc|abc ab|aabb abab|aabb aaab|abc cba', anagram)
# ---- S2-5 ----
t('四數最大值', '1 2 3 4|4 3 2 1|0 0 0 0|1 9 9 1|-1 -2 -3 0', many(4))
t('來回路程', '0 0 0|5 5 9|1 2 3|3 2 1|-5 0 5', many(3))
def nk(g): g.n(0, g.n(0, 12))
t('組合數', '0 0|1 1|12 0|12 12|12 6|12 1|10 3', nk)
t('孿生質數', '1|5|6|7|13|100|200', many(1, 1, 200))
t('雙層階梯', '1 5|5 1|3 3|15 15', many(2, 1, 15))
# ---- S2-6 ----
t('第一個超過標準', '1 5 4|1 5 5|1 5 6|3 9 1 2 5|3 1 2 9 5', lst_x())
t('最高分人數', '1 100|3 5 5 5|3 1 2 3|3 3 2 1', lst(0, 100))
t('評審平均', '3 0 50 100|3 7 7 7|4 0 0 100 100|4 90 91 92 93|5 100 100 100 100 0', lst(0, 100, n=(3, 100)))
def second(g): a = g.l(g.n(2, 100), -1000, 1000); g.need(len(set(a)) > 1)
t('第二大的數', '2 1 2|2 2 1|3 5 5 4|3 4 5 5|4 0 -1 0 -2', second)
def votes(g): m = g.i(1, 20); g.l(g.n(1, 100), 1, m)
t('班長選舉', '1 1 1|2 2 2 1|3 3 3 2 1|20 1 20|5 4 5 5 4 4', votes)
# ---- S2-7 ----
BITS = many(2, 0, 10**6)
t('互斥或', '0 0|0 5|5 0|1 2|1023 1024|1000000 1', BITS)
t('同位檢查碼', '0|1|2|3|1023|1024|1000000', many(1, 0, 10**6))
t('最高位元', '2|3|4|7|8|1023|1024|1000000', many(1, 1, 10**6))
def lamps(g): n = g.n(1, 50); g.l(g.n(1, 100), 1, n)
t('電燈開關', '1 1 1|1 2 1 1|3 3 1 2 3|3 3 2 2 2', lamps)
t('漢明距離', '0 0|0 1|7 0|1023 1024|1000000 0', BITS)
# ---- S2-8 ----
def section(g, n): l = g.n(1, n); r = g.n(1, n); g.need(l <= r)
def avg(g): n = g.n(1, 100); g.l(n, 0, 1000); section(g, n)
t('區間平均', '1 5 1 1|3 1 2 3 1 1|3 1 2 3 3 3|4 0 0 0 1 1 4', avg)
def lr(g, n):
    if g.checking: l = g.i(1, n); g.i(l, n)
    else: l, r = sorted(g.r.randint(1, n) for _ in range(2)); g.put(l); g.put(r)
def queries(g):
    n = g.n(1, 100); g.l(n, -1000, 1000)
    for _ in range(g.n(1, 100, near=[1, 5, 20])): lr(g, n)
t('區間偶數個數', '1 2 1 1 1|1 3 1 1 1|4 0 0 0 0 2 1 4 2 3', queries)
def balance(g):
    if g.checking or g.r.random() < .4: g.l(g.n(1, 100), -1000, 1000, tight=(-2, 2)); return
    a = [g.r.randint(0, 20) for _ in range(g.count(1, 40))]; b = a[:]; g.r.shuffle(b); g.put(2 * len(a) + 1)
    for x in a + [g.r.randint(1, 9)] + b: g.put(x)
t('平衡位置', '1 5|2 0 3|2 3 0|3 4 9 4|3 0 0 0|4 1 -1 5 0|2 1 1', balance)
t('連續K天最高業績', '4 1 2 3 9 2|4 9 3 2 1 2|1 5 1|3 1 2 3 3|3 -5 -2 -9 1|5 9 0 0 0 9 2', lst_k())
def bonus(g):
    n = g.n(1, 100)
    for _ in range(g.n(1, 100, near=[1, 5, 20])): lr(g, n); g.i(-100, 100)
t('區間加分', '1 1 1 1 5|4 1 1 4 7|4 2 1 4 3 1 4 -3|3 2 3 3 1 1 1 2', bonus)

# ---- S3-1 ----
t('前K名', '1 5 1|3 3 3 3 2|4 1 2 3 4 4|4 4 3 2 1 2', lst_k(0, 100))
t('最接近的兩數', '2 1 2|2 100 -100|4 1 10 20 30|4 -5 5 0 100', lst(-10000, 10000, n=(2, 100)))
def merge(g):
    for _ in range(2): g.l(g.n(1, 50), 1, 200, sort=True)
t('合併兩個隊伍', '1 120 1 130|1 130 1 120|2 110 120 2 130 140|2 130 140 2 110 120|3 150 150 150 2 150 150', merge)
def scores(g):
    for _ in range(g.n(1, 50)):
        g.raw(lambda r, _: (r.choice(ABC) + ''.join(r.choice(ABC) for _ in range(r.randint(2, 5)))).capitalize(), '[A-Za-z]{1,20}'); g.i(0, 100, near=[60, 70, 80])
t('成績排行榜', '1 Amy 0|3 Amy 60 Bob 60 Cat 60|3 Amy 1 Bob 2 Cat 3|4 Amy 90 Bob 100 Cat 90 Dan 100', scores)
t('逆序對', '1 5|3 1 2 3|3 2 2 2|2 2 1|3 3 1 2', lst())
# ---- S3-2 ----
t('旋轉門通過人數', 'c|p|cp|cc|pp|ccpp|cpcpcp', word(1, 100, 'cp'))
t('機器人走路', 'F|L|LLF|RF|FRFRFRF|RRFF|LLLF', word(1, 100, 'LRFF'))
t('紅綠燈時間', '0|29|34|35|59|60|89|94|95|1000000', many(1, 0, 10**6))
t('偵測101', '1|0|101|1101|10010|101101|1010101|11011', word(1, 100, '01'))
def money(g): [g.c(5, 10) for _ in range(g.n(1, 100))]
t('自動販賣機', '1 5|1 10|2 10 5|2 10 10|3 5 5 5|3 10 10 10', money)
# ---- S3-3 ----
def bracket(r, g):
    s, st = '', []
    for _ in range(max(1, g.count(1, 50))):
        if st and r.random() < .5: s += st.pop()
        else: a = r.choice(['()', '[]', '{}']); s += a[0]; st.append(a[1])
    s += ''.join(reversed(st))
    if r.random() < .5: i = r.randrange(len(s)); s = s[:i] + r.choice('()[]{}') + s[i + 1:]
    return s[:100]
t('多種括號配對', '(|)|()|([{}])|(]|(()|}{|())', lambda g: g.raw(bracket, r'[()\[\]{}]{1,100}'))
def postfix(g):
    n = g.n(1, 50); st = []
    if not g.checking and n % 2 == 0: raise Retry
    for left in range(n, 0, -1):
        num = left - 1 >= len(st)
        if g.checking: x = g.raw(None, r'0|-?[1-9]\d{0,2}|[-+*]')
        else:
            x = g.r.choice('++--*') if len(st) >= 2 and (not num or g.r.random() < .5) else g.r.randint(-20, 20); g.put(x)
        if str(x) in '+-*':
            g.need(len(st) >= 2); b, a = st.pop(), st.pop(); st.append({'+': a + b, '-': a - b, '*': a * b}[str(x)])
        else: st.append(int(x))
        g.need(abs(st[-1]) <= 10**9)
    g.need(len(st) == 1)
t('後序運算式', '1 7|3 2 3 *|3 3 5 -|5 10 2 3 - -|5 1 2 3 * +|7 1 2 + 3 4 + *', postfix)
t('圍圈報數', '1 1|1 5|2 1|2 2|5 1|41 3|100 1|100 100', many(2, 1, 100))
def pages(g):
    for _ in range(g.n(1, 50)):
        if g.c('visit', 'back') == 'visit': g.s(1, 8)
t('瀏覽器上一頁', '1 back|1 visit news|2 back visit map|2 visit map back|4 visit a visit b back back|5 back back visit a visit b back', pages)
def words(g):
    ks = []
    for _ in range(g.n(1, 50)): k = g.s(1, 6, tight=False); g.need(k not in ks); ks.append(k); g.s(1, 6)
    for _ in range(g.n(1, 50)): g.raw(lambda r, _: r.choice(ks) if r.random() < .7 else r.choice(ks) + r.choice(ABC), '[a-z]{1,20}')
t('小小字典', '1 a b 1 b|1 a b 2 a a|2 one two two three 2 two three', words)
# ---- S3-4 ----
t('遞迴次方', '1 10|10 10|5 0|10 0|9 1|3 5', lambda g: (g.i(1, 10), g.i(0, 10)))
t('走樓梯', '2|3|5|6|8|10|14|15', many(1, 1, 15))
t('約分', '1 1|5 10|7 3|10000 1|1 10000|9999 6666|64 48', many(2, 1, 10000))
t('遞迴轉二進位', '2|3|8|255|256|65535|100000', many(1, 1, 100000))
t('河內塔', '1|4|5|6', many(1, 1, 6))
# ---- S3-5 ----
def power(g): n = g.n(1, 100); g.l(n, 0, 1000); g.n(1, n, near=[1, 2, 3, 5, 24])
t('最省電的時段', '1 5 1|3 1 2 3 3|4 3 2 1 0 2|4 0 1 2 3 2', power)
def two(g): a = g.l(g.n(2, 100), -1000, 1000, sort=True, uniq=True, tight=(0, 130)); g.i(-2000, 2000, near=[x + y for x, y in zip(a, reversed(a))])
t('兩數之和的組數', '2 1 2 3|2 1 2 4|3 1 2 3 4|3 1 2 3 2|4 -3 -1 1 3 0', two)
t('刪一字變迴文', 'a|ab|abc|aba|abccba|cuucu|deeeed|abcdba|aabbc', lambda g: g.raw(pal(2), r'[a-z]{1,100}'))
t('最長不重複子字串', 'a|ab|abba|dvdf|abcdef|pwwkew|abcdefghijklmnopqrstuvwxyza', word())
t('把零移到最後', '1 0|1 5|3 0 0 0|3 1 2 3|4 1 0 2 0', lst(tight=(0, 3)))
# ---- S3-6 ----
t('搜尋紀錄', '1 5 5|1 5 6|2 1 3 3|7 1 3 5 7 9 11 13 7|7 1 3 5 7 9 11 13 1|7 1 3 5 7 9 11 13 0', lst_x(sort=True, uniq=True))
t('有幾個x', '1 5 5|1 5 4|4 7 7 7 7 7|4 1 1 2 3 1|4 1 2 3 3 3', lst_x(sort=True, tight=(1, 9)))
t('整數立方根', '0|1|7|8|26|27|999999999|1000000000', many(1, 0, 10**9))
t('最接近的數', '1 5 100|3 10 20 30 15|3 10 20 30 16|3 10 20 30 40|3 10 20 30 20', lst_x(sort=True))
def ropes(g): g.l(g.n(1, 100), 1, 100000); g.i(1, 1000, near=[1, 5, 50, 100])
t('剪繩子', '1 10 1|1 10 10|1 10 11|1 10 3|2 100000 1 1|3 1 1 1 3', ropes)

# ---- S4-1 ----
t('找零明細', '0|1|4|5|9|10|50|66|100000', many(1, 0, 100000))
def visits(g):
    for _ in range(g.n(1, 100)):
        s = g.i(0, 1000); g.i(s, 1100, near=range(s, s + 60))
t('最少巡查次數', '1 5 5|2 1 2 3 4|3 1 10 2 3 4 5|3 1 2 2 3 3 4|3 1 9 1 9 1 9', visits)
def kids(g):
    for _ in range(2): g.l(g.n(1, 100), 1, 100)
t('分配餅乾', '1 5 1 5|1 5 1 4|3 1 1 1 1 9|1 3 3 1 2 3|3 1 2 3 3 3 2 1', kids)
t('兩個櫃台', '2 5 9|3 1 1 1|3 9 1 5|5 5 4 3 2 1', lst(1, 100))
t('多次買賣股票', '1 5|2 1 9|2 9 1|4 1 2 3 4|4 5 5 5 5|5 1 5 1 5 1', lst(1, 1000))
# ---- S4-2 ----
def stair(g): n = g.n(2, 50); g.n(1, n - 1)
t('壞掉的階梯', '2 1|3 1|3 2|10 5|50 1|50 25|50 49', stair)
def grid(g): r = g.n(1, 20, near=[2, 3, 5, 8]); c = g.n(1, 20, near=[2, 3, 5, 8]); g.l(r * c, 0, 99)
t('最小路徑和', '1 1 5|3 1 1 2 3|2 2 1 9 1 1|2 3 1 1 9 9 1 1', grid)
def change(g): g.l(g.n(1, 5), 1, 500, uniq=True, tight=(1, 20)); g.i(1, 500, near=[10, 50, 100, 500])
t('湊錢方法數', '1 5 5|2 2 4 7|3 1 5 10 10|3 10 5 1 10|2 3 4 6|4 1 5 10 50 500', change)
def items(g):
    n = g.n(1, 20); g.i(1, 200, near=[10, 30, 50])
    for _ in range(n): g.i(1, 200, near=range(1, 25)); g.i(1, 1000, near=range(1, 60))
t('背包問題', '1 5 5 10|2 10 5 10 5 20|3 50 10 60 20 100 30 120|3 6 4 7 3 5 3 5|2 1 2 9 2 9', items)
t('最長遞增子序列', '1 5|4 1 2 3 4|4 4 3 2 1|6 3 1 4 1 5 9|6 0 8 4 12 2 10', lst())
# ---- S4-3 ----
t('字母排列', 'a|mz|bdf|abcd|abcde', lambda g: g.raw(lambda r, g: ''.join(sorted(r.sample(ABC, g.count(1, 5)))), lambda x: x == ''.join(sorted(set(x))) and re.fullmatch('[a-z]{1,5}', x)))
def subsetsum(g): a = g.l(g.n(1, 12), 1, 100, tight=(1, 12)); g.i(1, 1000, near=[a[0], sum(a), sum(a[::2]), sum(a[:3])])
t('湊出目標的方法數', '1 5 5|1 5 4|4 1 1 1 1 2|3 1 2 4 7|12 1 1 1 1 1 1 1 1 1 1 1 1 6', subsetsum)
def comb(g): n = g.n(1, 9); k = g.n(1, n); g.i(1, 45, near=range(k * (k + 1) // 2, k * (2 * n - k + 1) // 2 + 1))
t('總和固定的組合', '1 1 1|1 1 2|9 3 15|9 9 45|9 1 9|5 2 1|9 4 20', comb)
t('沒有連續1的字串', '2|4|5|6|7|8', many(1, 1, 8))
t('皇后的第一種放法', '5|7|8', many(1, 4, 8))
# ---- S4-4 ----
def graph(kind):
    def f(g):
        n = g.n(2 if kind == 'road' else 1, 50); top = n * (n - 1) // (1 if kind == 'course' else 2)
        m = g.n(0, min(200, top), near=[n // 2, n - 1, n, n * 3 // 2]); used = set()
        g.need(g.checking or m <= n * (n - 1) // 2)  # 沒有循環的圖最多只有這麼多邊
        order = list(range(1, n + 1))
        if not g.checking: g.r.shuffle(order)
        for _ in range(m):
            if g.checking: u = g.i(1, n); v = g.i(1, n)
            else:
                while True:
                    u, v = g.r.sample(order, 2)
                    if kind == 'course':
                        if g.style < .6 and order.index(u) > order.index(v): u, v = v, u
                        if (u, v) not in used: break
                    elif (u, v) not in used and (v, u) not in used: break
                g.put(u); g.put(v)
            g.need(u != v and (u, v) not in used and (kind == 'course' or (v, u) not in used)); used.add((u, v))
            if kind == 'road': g.i(1, 1000)
    return f
t('最大的轉運站', '1 0|2 1 1 2|4 3 4 1 4 2 4 3|4 2 1 2 3 4', graph('plain'))
t('消息傳播時間', '1 0|2 0|4 3 1 2 2 3 3 4|4 4 1 2 2 3 3 4 4 1|4 1 3 4', graph('plain'))
def sea(g): r = g.n(1, 20); c = g.n(1, 20); ch = '01' if g.checking or g.style < .5 else '011'; [g.s(c, c, ch) for _ in range(r)]
t('島嶼數量', '1 1 1|1 1 0|3 3 101 010 101|3 3 111 101 111|3 3 111 111 111|1 5 10101', sea)
t('修課順序', '1 0|3 0|3 2 3 2 2 1|3 3 1 2 2 3 3 1|4 3 1 2 2 3 3 2|4 4 4 3 4 2 3 1 2 1', graph('course'))
t('最短行車距離', '2 0|2 1 1 2 1000|3 3 1 3 10 1 2 3 2 3 4|3 3 1 3 5 1 2 3 2 3 4|3 1 2 3 1|4 5 1 2 10 1 3 1 3 2 1 2 4 1 3 4 100', graph('road'))
