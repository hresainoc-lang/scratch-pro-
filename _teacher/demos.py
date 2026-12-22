"""示範題（每組第 1～5 題）的測資規格與參考解答。前兩筆手選測資會顯示成網站上的範例。"""
from collections import Counter
from math import comb, factorial, gcd, isqrt
from itertools import accumulate, combinations, groupby, permutations, product
from bisect import bisect_left, bisect_right
from cases import (T, t, many, lst, lst_x, lst_k, word, word_k, pal, bracket, graph, lr, kids, subs, ABC, BIN, string)
from common import ints, arr, row, yn, prime, pairs
import bank_s1 as b1, bank_s2 as b2, bank_s3 as b3

SOLVE = {}
def d(title, edges, spec, solve):
    assert title not in T, title
    if edges: t(title, edges, spec)
    else: T[title] = (spec, [''])
    SOLVE[title] = solve
def two(f): return lambda x: f(*ints(x))          # 固定個數的整數
one = two
def L(f): return lambda x: f(*(lambda a, r: (a, *ints(r)))(*arr(x)))  # 清單＋其他整數
POS2 = many(2, 1, 1000)
def N(lo, hi): return many(1, lo, hi)

# ---- S0 ----
d('輸出招呼語', '', lambda g: None, lambda x: 'Hello')
d('原樣輸出（回聲）', 'Hello|123|a|Taiwan|0', lambda g: g.s(1, 20, string.ascii_letters + string.digits), lambda x: x[0])
d('兩數相加', '3 5|10 -4|0 0|-7 -8', many(2), two(lambda a, b: a + b))
d('平方', '5|-3|0|1|100', many(1), one(lambda n: n * n))
d('三數相加', '1 2 3|10 -5 7|0 0 0|-1 -2 -3', many(3), two(lambda a, b, c: a + b + c))
# ---- S1-1 ----
d('交換兩數', '3 8|-1 5|4 4|0 9', many(2), two(lambda a, b: row([b, a])))
d('長方形面積與周長', '5 3|1 1|10 10|1 100', POS2, two(lambda a, b: [a * b, 2 * (a + b)]))
d('累計總和', '1 2 3|10 -4 5|0 0 0', many(3), lambda x: list(accumulate(ints(x))))
d('公尺換公分', '3|0|1|100', N(0, 1000), one(lambda m: m * 100))
d('輸出完整算式', '3 5|10 20|0 0|99 1', many(2, 0, 1000), two(lambda a, b: f'{a}+{b}={a + b}'))
# ---- S1-2 ----
d('商與餘數', '17 5|20 4|3 8|1 1', POS2, two(lambda a, b: row(divmod(a, b))))
d('四捨五入', '7 2|10 4|10 3|1 3|1 2|9 3', POS2, two(lambda a, b: (2 * a + b) // (2 * b)))
d('絕對值', '3 8|8 3|5 5|-4 6|-9 -2', many(2), two(lambda a, b: abs(a - b)))
d('取個位數字', '123|40|0|7|999', N(0, 10**6), one(lambda n: n % 10))
d('無條件進位', '10 4|8 4|1 5|5 1|9 8', POS2, two(lambda a, b: (a + b - 1) // b))
# ---- S1-3 ----
d('奇數或偶數', '4|7|0|1|100', N(0, 10**6), one(lambda n: 'Odd' if n % 2 else 'Even'))
d('是否及格', '75|59|60|61|0|100', N(0, 100), one(lambda n: 'Pass' if n >= 60 else 'Fail'))
d('兩數取大', '3 9|9 3|5 5|-2 -10|0 -1', many(2), two(max))
d('正數負數或零', '5|-3|0|1|-1', lambda g: g.i(-1000, 1000, near=[0]), one(lambda n: 'Positive' if n > 0 else 'Negative' if n < 0 else 'Zero'))
d('範圍判斷', '50|101|1|100|0|-5', lambda g: g.i(-1000, 1000, near=range(1, 130)), one(lambda n: yn(1 <= n <= 100)))
# ---- S1-4 ----
d('從1數到N', '3|5|1|2|20', N(1, 100), one(lambda n: list(range(1, n + 1))))
d('1加到N', '4|10|1|2|1000', N(1, 1000), one(lambda n: n * (n + 1) // 2))
d('倒數計時', '3|5|1|2|20', N(1, 100), one(lambda n: list(range(n, 0, -1))))
d('N個數求和', '3 1 2 3|2 10 -4|1 7|4 0 0 0 0', lst(), L(sum))
d('列出偶數', '6|7|2|3|20', N(2, 100), one(lambda n: list(range(2, n + 1, 2))))
# ---- S1-5 ----
d('字串長度', 'apple|a|ab', word(), lambda x: len(x[0]))
d('取第K個字元', 'apple 2|cat 3|a 1|dog 1', word_k, lambda x: x[0][int(x[1]) - 1])
d('逐字輸出', 'cat|a|hello', word(1, 50), lambda x: list(x[0]))
d('字串反轉', 'apple|level|a|ab', word(), lambda x: x[0][::-1])
def letter_in(g): s = g.s(1, 100); g.raw(lambda r, _: r.choice(s + ABC[:3]), '[a-z]')
d('字元出現次數', 'banana a|hello z|a a|aaaa a|abc b', letter_in, lambda x: x[0].count(x[1]))
# ---- S1-6 ----
d('清單存取', '3 5 1 9|2 -4 0|1 7', lst(), L(lambda a: a))
d('取第K項', '4 3 8 1 6 2|3 5 6 7 3|1 9 1|3 5 6 7 1', lst_k(), L(lambda a, k: a[k - 1]))
d('清單最大值', '4 3 8 1 6|3 -5 -2 -9|1 0|3 4 4 4', lst(), L(max))
d('倒序輸出', '3 1 2 3|2 9 -5|1 4', lst(), L(lambda a: a[::-1]))
d('是否在清單裡', '3 5 8 2 8|3 5 8 2 7|1 0 0|1 0 1|3 1 2 3 3', lst_x(), L(lambda a, x: yn(x in a)))
# ---- S1-7 ----
def until(stop, lo, hi):
    def f(g):
        if g.checking:
            while g.i(lo, hi) != stop: pass
        else:
            for _ in range(g.count(0, 40)): x = g.r.randint(lo, hi); g.put(x if x != stop else x + 1)
            g.put(stop)
    return f
d('讀到0為止', '3 5 2 0|0|-4 4 0|10 -20 5 0', until(0, -1000, 1000), lambda x: sum(ints(x)))
def power2(n):
    p = 1
    while p < n: p *= 2
    return p
d('超過目標的次方', '10|8|1|2|3|1000000', N(1, 10**6), one(power2))
d('猜到對為止', '1111 5678 1234|1234|1000 1234', until(1234, 1000, 9999), len)
d('最小因數', '15|7|2|4|49|9973|10000', N(2, 10000), one(lambda n: next(i for i in range(2, n + 1) if n % i == 0)))
d('跳過三的倍數', '7|3|1|2|9', N(1, 100), one(lambda n: [i for i in range(1, n + 1) if i % 3]))
# ---- S1-8 ----
d('取前K個字元', 'computer 4|cat 3|a 1|dog 1', word_k, lambda x: x[0][:int(x[1])])
def part(g): s = g.s(1, 100); lr(g, len(s))
d('取中間一段', 'computer 2 4|cat 1 3|a 1 1|dog 3 3|dog 1 1', part, lambda x: x[0][int(x[1]) - 1:int(x[2])])
def cutk(g): s = g.s(2, 100); g.n(1, len(s) - 1, near=[1, 2, 3])
d('去掉前K個字元', 'computer 3|cat 2|ab 1|abcdef 1', cutk, lambda x: x[0][int(x[1]):])
d('用逗號分割', 'cat,dog,bird|apple|a,b|x,y,z,w', lambda g: g.raw(lambda r, g: ','.join(''.join(r.choice(ABC) for _ in range(r.randint(1, 6))) for _ in range(g.count(1, 15))), r'[a-z]+(,[a-z]+)*'), lambda x: x[0].split(','))
d('固定長度切段', 'abcdefgh 3|abcdef 2|a 1|abc 5|abc 1', lambda g: (g.s(1, 60), g.i(1, 60, near=[2, 3, 4, 5, 7])), lambda x: [x[0][i:i + int(x[1])] for i in range(0, len(x[0]), int(x[1]))])
# ---- S1-9 ----
d('加到最後', '3 1 2 3 9|1 5 6|2 0 0 0', lst_x(), L(lambda a, x: row(a + [x])))
def insk(g): n = g.n(1, 100); g.l(n, -1000, 1000); g.n(1, n, near=[1, n, n // 2]); g.i(-1000, 1000)
d('插入到第K項', '3 1 2 3 2 9|3 1 2 3 1 9|1 5 1 6|3 1 2 3 3 9', insk, L(lambda a, k, x: row(a[:k - 1] + [x] + a[k - 1:])))
def delk(g): n = g.n(2, 100); g.l(n, -1000, 1000); g.n(1, n, near=[1, n, n // 2])
d('刪除第K項', '4 5 6 7 8 2|3 1 2 3 3|2 1 2 1|2 1 2 2', delk, L(lambda a, k: row(a[:k - 1] + a[k:])))
d('取代第K項', '3 1 2 3 2 9|3 1 2 3 3 0|1 5 1 6|3 1 2 3 1 -4', insk, L(lambda a, k, x: row(a[:k - 1] + [x] + a[k:])))
def swapij(g): n = g.n(1, 100); g.l(n, -1000, 1000); g.i(1, n); g.i(1, n)
def swap(a, i, j): a = a[:]; a[i - 1], a[j - 1] = a[j - 1], a[i - 1]; return row(a)
d('交換兩項', '4 1 2 3 4 1 4|3 7 8 9 2 3|1 5 1 1|3 1 2 3 2 2|3 1 2 3 3 1', swapij, L(swap))
# ---- S2-1 ----
d('列出因數', '12|7|1|36|10000', N(1, 10000), one(lambda n: [i for i in range(1, n + 1) if n % i == 0]))
d('因數個數', '12|7|1|36|10000', N(1, 10000), one(lambda n: sum(n % i == 0 for i in range(1, n + 1))))
d('最大公因數', '12 18|7 5|1 1|9 9|100 75|1071 462', lambda g: (lambda k: (g.put(k * g.r.randint(1, 100)), g.put(k * g.r.randint(1, 100))))(g.r.randint(1, 100)) if not g.checking else (g.i(1, 10000), g.i(1, 10000)), two(gcd))
d('判斷質數', '13|12|1|2|3|9|121|143|9973|9999', N(1, 10000), one(lambda n: yn(prime(n))))
d('倍數有幾個', '20 3|10 5|1 1|3 7|1000000000 7', lambda g: (g.i(1, 10**9), g.i(1, 10**9, near=[2, 3, 7, 10, 97, 1000])), two(lambda n, k: n // k))
# ---- S2-2 ----
d('數位和', '123|0|9|10|999999999', N(0, 10**9), lambda x: sum(ints(x[0])))
d('幾位數', '123|7|10|99|100|1000000000', lambda g: g.i(1, 10**9) if g.checking else g.i(1, 10**g.r.randint(1, 9)), lambda x: len(x[0]))
d('數字反轉', '123|120|7|100|1000000000|505', N(1, 10**9), lambda x: int(x[0][::-1]))
d('十進位轉二進位', '10|7|1|2|255|256|1000000', N(1, 10**6), one(lambda n: b2.base(n, 2)))
d('二進位轉十進位', '1010|1|10|111|11111111111111111111', lambda g: g.raw(lambda r, g: '1' + ''.join(r.choice('01') for _ in range(g.count(0, 19))), BIN), lambda x: int(x[0], 2))
# ---- S2-3 ----
RC = many(2, 1, 20)
d('星號矩形', '2 5|3 1|1 1|1 6|20 20', RC, two(lambda r, c: ['*' * c] * r))
d('直角三角形', '3|5|1|2|20', N(1, 20), one(lambda n: ['*' * i for i in range(1, n + 1)]))
d('乘法表', '3|4|1|2|9|20', N(1, 20), one(lambda n: [row(i * j for j in range(1, n + 1)) for i in range(1, n + 1)]))
d('列舉數對', '3|4|2|5|10', N(2, 12), one(lambda n: [row(c) for c in combinations(range(1, n + 1), 2)]))
d('連續數字方陣', '2 3|3 2|1 1|1 5|5 1|10 10', RC, two(lambda r, c: [row(range(i * c + 1, i * c + c + 1)) for i in range(r)]))
# ---- S2-4 ----
d('字元統計', 'banana|abc|a|zzz|abab', word(), lambda x: [f'{c} {n}' for c, n in Counter(x[0]).items()])
d('字母轉編號', 'c|z|a|m|y|b', lambda g: g.raw(lambda r, _: r.choice(ABC), '[a-z]'), lambda x: ABC.index(x[0]) + 1)
d('尋找子字串', 'banana nan|hello xyz|a a|a ab|abcabc abc|aaab ab', subs, lambda x: x[0].find(x[1]) + 1)
d('去除重複字元', 'banana|abc|a|zzzz|abcabcd', word(), lambda x: ''.join(dict.fromkeys(x[0])))
d('連續壓縮', 'aaabb|abc|a|aabaa|zzzzzzzzzzzz', word(), lambda x: ''.join(f'{c}{len(list(g))}' for c, g in groupby(x[0])))
# ---- S2-5 ----
d('畫一排星號', '3 1 5|2 2 2|1 1 1|20 10 1', many(3, 1, 50), lambda x: ['*' * n for n in ints(x)])
d('較大值函式', '3 9|9 3|5 5|-2 -10', many(2), two(max))
d('質數函式', '7|9|1|2|97|49|121|143|1000', N(1, 1000), one(lambda n: yn(prime(n))))
d('階乘函式', '5|0|1|2|3|10|12', N(0, 12), one(factorial))
d('距離函式', '3 8|5 -2|0 0|-3 -9', many(2), two(lambda a, b: abs(a - b)))
# ---- S2-6 ----
d('線性搜尋', '5 4 7 1 7 3 7|3 1 2 3 9|1 5 5|3 1 2 3 3', lst_x(), L(lambda a, x: a.index(x) + 1 if x in a else 0))
d('計算出現次數', '5 4 7 1 7 3 7|3 1 2 3 9|1 5 5|3 2 2 2 2', lst_x(tight=(1, 8)), L(lambda a, x: a.count(x)))
d('最大與最小', '4 3 8 1 6|3 -5 -2 -9|1 4|3 7 7 7', lst(), L(lambda a: row([max(a), min(a)])))
d('平均數', '3 80 90 100|2 1 2|1 0|3 1 1 2|3 1 2 2', lst(0, 1000), L(lambda a: (2 * sum(a) + len(a)) // (2 * len(a))))
d('眾數', '5 3 7 3 7 1|4 9 2 9 5|1 100|3 3 2 1', lst(1, 100), L(lambda a: max(sorted(set(a)), key=a.count)))
# ---- S2-7 ----
d('邏輯運算', '1 0|1 1|0 0|0 1', many(2, 0, 1), two(lambda a, b: row([a & b, a | b, a ^ b])))
d('最低位元', '10|7|0|1|1000000', N(0, 10**6), one(lambda n: n % 2))
d('第K個位元', '10 1|10 2|0 0|1 0|1 5|1000000 19', lambda g: (g.i(0, 10**6), g.i(0, 25)), two(lambda n, k: n >> k & 1))
d('1的個數', '7|8|0|1|1023|1000000', N(0, 10**6), one(lambda n: bin(n).count('1')))
d('2的次方判斷', '16|12|1|2|3|1024|1023|524288', lambda g: g.i(1, 10**6, near=[2**k for k in range(20)]), one(lambda n: yn(n & (n - 1) == 0)))
# ---- S2-8 ----
d('建立前綴和', '4 1 2 3 4|3 5 -2 7|1 9', lst(), L(lambda a: row(accumulate(a))))
def seg(g): n = g.n(1, 100); g.l(n, -1000, 1000); lr(g, n)
d('一段的總和', '5 1 2 3 4 5 2 4|3 5 -2 7 1 3|1 9 1 1|3 1 2 3 3 3', seg, L(lambda a, l, r: sum(a[l - 1:r])))
def asks(x): a, r = arr(x); return [sum(a[l - 1:e]) for l, e in pairs(ints(r[1:]))]
d('多次區間查詢', '5 1 2 3 4 5 2 1 3 2 5|3 5 -2 7 1 2 2|1 4 2 1 1 1 1', T['區間偶數個數'][0], asks)
d('前綴計數', '5 1 2 3 4 6|3 1 3 5|1 2|2 0 -2', lst(), L(lambda a: row(accumulate(int(x % 2 == 0) for x in a))))
d('前綴和還原', '4 1 3 6 10|3 5 3 10|1 9|3 4 4 4', lst(), L(lambda a: row([a[0]] + [y - x for x, y in zip(a, a[1:])])))
# ---- S3-1 ----
d('由小到大排序', '5 3 1 5 2 4|3 7 -2 7|1 5|4 4 3 2 1', lst(), L(lambda a: row(sorted(a))))
d('由大到小排序', '5 3 1 5 2 4|3 7 -2 7|1 5|4 1 2 3 4', lst(), L(lambda a: row(sorted(a, reverse=True))))
d('插入已排序清單', '4 1 3 5 7 4|3 1 2 3 9|1 5 1|3 2 2 2 2|3 5 6 7 0', lst_x(sort=True), L(lambda a, x: row(sorted(a + [x]))))
def odd(g): n = g.n(1, 99); g.need(n % 2); g.l(n, -1000, 1000)
d('中位數', '5 3 1 5 2 4|3 10 -5 10|1 7|3 1 2 3', odd, L(lambda a: sorted(a)[len(a) // 2]))
d('交換次數', '4 4 3 2 1|3 1 2 3|1 5|3 2 2 2|4 2 1 4 3', lst(), L(lambda a: sum(x > y for x, y in combinations(a, 2))))
# ---- S3-2 ----
d('開關狀態', '3|4|0|1|1000', N(0, 1000), one(lambda n: 'On' if n % 2 else 'Off'))
d('紅綠燈切換', '1|3|0|2|1000', N(0, 1000), one(lambda n: ['Green', 'Yellow', 'Red'][n % 3]))
d('旋轉門', 'cpc|cp|c|p|cc|pp|ccp', word(1, 100, 'cp'), lambda x: 'Unlocked' if x[0][-1] == 'c' else 'Locked')
d('最長連續1', '1101110|000|1|0|1111|10101', word(1, 100, '011'), lambda x: max(map(len, x[0].split('0'))))
d('機器人轉向', 'RRL|L|R|RR|LLLL|LLR', word(1, 100, 'LR'), lambda x: 'NESW'[(x[0].count('R') - x[0].count('L')) % 4])
# ---- S3-3 ----
def ops(push, pop, end):
    def spec(g):
        for _ in range(g.n(1, 50)):
            if g.c(push, push, pop) == push: g.i(-1000, 1000)
        if not g.checking: g.need(pop in g.out)
    def solve(x):
        q, r, i = [], [], 1
        for _ in range(int(x[0])):
            if x[i] == push: q.append(x[i + 1]); i += 2
            else: r.append(q.pop(end) if q else 'Empty'); i += 1
        return r
    return spec, solve
d('堆疊', '5 push 3 push 5 pop pop pop|3 push 7 pop pop|1 pop|4 pop push 1 push 2 pop', *ops('push', 'pop', -1))
d('佇列', '5 in 3 in 5 out out out|3 in 7 out out|1 out|4 out in 1 in 2 out', *ops('in', 'out', 0))
def paren(x):
    n = 0
    for c in x[0]:
        n += 1 if c == '(' else -1
        if n < 0: return 'No'
    return yn(n == 0)
d('小括號配對', '(()())|())(|()|(|)|(()|)(', lambda g: g.raw(lambda r, g: ''.join('(' if c in '([{' else ')' for c in bracket(r, g)), r'[()]{1,100}'), paren)
def table(g):
    ks = []
    for _ in range(g.n(1, 50)): k = g.s(1, 6, tight=False); g.need(k not in ks); ks.append(k); g.i(-1000, 1000)
    g.raw(lambda r, _: r.choice(ks) if r.random() < .7 else r.choice(ks) + r.choice(ABC), '[a-z]{1,20}')
d('對照表', '2 cat 3 dog 5 dog|2 cat 3 dog 5 cow|1 a 0 a|3 one 1 two 2 three 3 one', table, lambda x: dict(pairs(x[1:-1])).get(x[-1], 'None'))
d('用堆疊反轉', '3 1 2 3|2 9 -5|1 4', lst(), L(lambda a: row(a[::-1])))
# ---- S3-4 ----
d('遞迴階乘', '5|0|1|2|3|10|12', N(0, 12), one(factorial))
d('遞迴倒數', '3|5|1|2|20', N(1, 100), one(lambda n: list(range(n, 0, -1))))
d('費氏數列', '6|1|2|3|7|10|15', N(1, 15), one(lambda n: b3.fib(n - 1)))
d('遞迴數位和', '123|0|9|10|999999999', N(0, 10**9), lambda x: sum(ints(x[0])))
d('遞迴最大公因數', '12 18|7 5|1 1|9 9|100 75|1071 462', T['最大公因數'][0], two(gcd))
# ---- S3-5 ----
d('固定長度最大和', '6 2 1 5 1 3 2 3|3 -4 -1 -7 1|4 1 2 3 9 2|4 9 3 2 1 2|1 5 1|3 1 2 3 3', lst_k(), L(lambda a, k: max(sum(a[i:i + k]) for i in range(len(a) - k + 1))))
def pairsum(g): a = g.l(g.n(2, 100), -1000, 1000, sort=True, tight=(0, 300)); g.i(-2000, 2000, near=[a[0] + a[-1], a[0] * 2, a[0] + a[len(a) // 2]])
d('兩數之和', '5 1 3 5 7 9 12|3 1 2 3 9|2 1 2 3|2 3 5 6|3 4 4 9 8|3 1 5 9 6', pairsum, L(lambda a, s: yn(any(x + y == s for x, y in combinations(a, 2)))))
d('雙指標迴文', 'level|hello|a|ab|abba|abca', lambda g: g.raw(pal(1), r'[a-z]{1,100}'), lambda x: yn(x[0] == x[0][::-1]))
def least(g): a = g.l(g.n(1, 100), 1, 1000); g.i(1, 100000, near=[sum(a), sum(a) + 1, sum(a) // 2 + 1, a[0], sum(a) // 4 + 1])
def shortest(a, s):
    p = [0, *accumulate(a)]; return min((bisect_left(p, p[i] + s) - i for i in range(len(a)) if p[-1] - p[i] >= s), default=0)
d('達標的最短區間', '6 2 3 1 2 4 3 7|3 1 1 1 9|1 5 5|1 5 6|3 1 1 1 3|3 1 9 1 9', least, L(shortest))
d('已排序去重', '6 1 1 2 3 3 3|3 1 2 3|1 5|4 7 7 7 7', lst(sort=True, tight=(0, 30)), L(lambda a: row(sorted(set(a)))))
# ---- S3-6 ----
d('二分搜尋', '5 1 3 5 7 9 7|5 1 3 5 7 9 4|1 5 5|1 5 6|3 1 2 3 1|3 1 2 3 3', lst_x(sort=True, uniq=True), L(lambda a, x: a.index(x) + 1 if x in a else 0))
def guesses(n, x):
    l, h, k = 1, n, 0
    while True:
        m = (l + h) // 2; k += 1
        if m == x: return k
        if m < x: l = m + 1
        else: h = m - 1
def guessing(g): n = g.n(1, 1000); g.i(1, n)
d('猜數字次數', '7 4|7 7|1 1|2 1|2 2|1000 1000|1000 1', guessing, two(guesses))
d('第一個不小於x', '5 1 3 3 5 7 3|3 1 2 3 9|1 5 5|1 5 1|4 2 2 2 2 2|3 1 5 9 6', lst_x(sort=True), L(lambda a, x: bisect_left(a, x) + 1))
d('整數平方根', '10|16|0|1|15|999999999|1000000000', N(0, 10**9), one(isqrt))
d('最後一個不大於x', '5 1 3 3 5 7 3|3 4 5 6 1|1 5 5|1 5 9|4 2 2 2 2 2|3 1 5 9 6', lst_x(sort=True), L(lambda a, x: bisect_right(a, x)))
# ---- S4-1 ----
d('最少硬幣數', '68|50|0|1|4|49|100000', N(0, 100000), lambda x: sum(ints(b_coins(x).split())))
import bank_s4 as b4
b_coins = b4.coins
def acts(g):
    for _ in range(g.n(1, 100)): s = g.i(0, 1000); g.i(s + 1, 1100, near=range(s + 1, s + 60))
def act(x):
    end = k = 0
    for s, e in sorted(pairs(ints(x[1:])), key=lambda p: p[1]):
        if s >= end: end = e; k += 1
    return k
d('最多活動數', '3 1 3 2 5 3 6|2 1 5 2 4|1 0 1|3 1 2 2 3 3 4|3 1 10 2 3 4 5', acts, act)
d('最短等待時間', '3 3 1 2|2 5 5|1 7|4 4 3 2 1', lst(1, 100), L(lambda a: sum(accumulate(sorted(a)))))
def boat(g): a = g.l(g.n(1, 100), 1, 100); g.i(max(a), 200, near=[100, 120, 150, max(a)])
def boats(a, w):
    a = sorted(a); i, j, k = 0, len(a) - 1, 0
    while i <= j:
        if a[i] + a[j] <= w: i += 1
        j -= 1; k += 1
    return k
d('兩人一船', '4 50 70 30 60 100|2 40 50 90|1 5 5|3 5 5 5 5|3 5 5 5 10', boat, L(boats))
d('挑K個最大和', '5 3 9 1 7 5 2|3 -5 -2 -9 2|1 4 1|3 1 2 3 3', lst_k(), L(lambda a, k: sum(sorted(a)[-k:])))
# ---- S4-2 ----
d('爬樓梯', '4|1|2|3|10|50', N(1, 50), one(b3.fib))
d('最大連續和', '6 -2 4 -1 3 -5 2|3 -5 -2 -9|1 5|1 -5|4 1 2 3 4', lst(), L(lambda a: max(accumulate(a, lambda s, x: max(s, 0) + x))))
def rob(a):
    p = q = 0
    for x in a: p, q = q, max(q, p + x)
    return q
d('不相鄰取數', '5 2 7 9 3 1|2 5 9|1 4|4 9 1 1 9|3 5 9 5', lst(1, 1000), L(rob))
def fewest(x):
    a, r = arr(x); f = [0] + [10**9] * int(r[0])
    for i in range(1, len(f)): f[i] = min([f[i - c] + 1 for c in a if c <= i], default=10**9)
    return f[-1] if f[-1] < 10**9 else -1
d('最少硬幣數進階', '3 1 3 4 6|1 5 3|1 5 5|2 3 5 7|2 4 6 9|4 1 5 10 50 500', T['湊錢方法數'][0], fewest)
d('方格路徑數', '3 3|2 5|1 1|1 9|10 10|20 20', RC, two(lambda r, c: comb(r + c - 2, r - 1)))
# ---- S4-3 ----
d('列舉二進位字串', '2|3|1|4|5|6', N(1, 6), one(lambda n: [''.join(p) for p in product('01', repeat=n)]))
d('全排列', '3|2|1|4|5', N(1, 5), one(lambda n: [row(p) for p in permutations(range(1, n + 1))]))
def nk6(g): n = g.n(1, 6); g.i(1, n)
d('選K個的組合', '4 2|3 3|1 1|6 1|6 3|6 6', nk6, two(lambda n, k: [row(c) for c in combinations(range(1, n + 1), k)]))
d('子集合的和', '4 3 5 8 2 10|3 2 4 6 5|1 5 5|1 5 4|3 1 2 4 7', T['湊出目標的方法數'][0], lambda x: yn(b4.subsets(x)))
d('皇后問題解數', '4|1|2|3|5|6', N(1, 6), one(lambda n: sum(len({p[i] + i for i in range(n)}) == n == len({p[i] - i for i in range(n)}) for p in permutations(range(n)))))
# ---- S4-4 ----
def plus(k):
    def f(g):
        graph('plain')(g); n = int((g.d if g.checking else g.out)[0]); a = g.i(1, n)
        if k == 2: b = g.i(1, n); g.need(a != b)
    return f
def tour(x):
    """回傳（各點鄰居, 剩下的值）。"""
    n, m = ints(x[:2]); e = pairs(ints(x[2:2 + 2 * m])); g = {i: [] for i in range(1, n + 1)}
    for u, v in e: g[u].append(v); g[v].append(u)
    return g, ints(x[2 + 2 * m:])
def far(g, s):
    f, q = {s: 0}, [s]
    for u in q:
        for v in g[u]:
            if v not in f: f[v] = f[u] + 1; q.append(v)
    return f
def G2(f): return lambda x: f(*tour(x))
d('點的連接數', '4 3 1 2 2 3 2 4|3 1 1 3|1 0|3 0', graph('plain'), G2(lambda g, r: row(len(v) for v in g.values())))
d('是否直接相連', '4 3 1 2 2 3 2 4 3 2|4 3 1 2 2 3 2 4 1 3|2 0 1 2|2 1 1 2 2 1', plus(2), G2(lambda g, r: yn(r[1] in g[r[0]])))
d('最少經過幾條邊', '5 4 1 2 2 3 3 4 1 4 1 3|4 2 1 2 3 4 1 4|2 0 1 2|2 1 1 2 2 1|4 3 1 2 2 3 3 4 1 4', plus(2), G2(lambda g, r: far(g, r[0]).get(r[1], -1)))
d('能到達幾個點', '5 3 1 2 2 3 4 5 1|3 0 2|1 0 1|3 3 1 2 2 3 1 3 3', plus(1), G2(lambda g, r: len(far(g, r[0]))))
d('連通塊數', '5 3 1 2 2 3 4 5|3 0|1 0|3 3 1 2 2 3 1 3|4 2 1 2 3 4', graph('plain'), G2(lambda g, r: len({min(far(g, s)) for s in g})))
