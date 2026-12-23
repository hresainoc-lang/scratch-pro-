"""主系列（老師提供的題庫）S1～S4 每題的測資規格與參考解答。
q(題名, 規格, 參考解答, 手選邊界測資)；題名要和 question-bank/ 的文字檔相同。
瀏覽器的數字超過 9×10^15 就不準，所以題目範圍更大時，測資只出到這裡；
太花時間的範圍（例如質數個數到 100000）也只出到積木跑得完的大小。"""
import string
from functools import lru_cache
from itertools import accumulate, combinations, permutations, product
from math import comb, factorial, gcd, isqrt, lcm, prod

import cases as C
from cases import ABC, T, many, lst, lst_x, lst_k, word, pal, graph, queries, balance, Retry
from common import ints, arr, row, prime, pairs

BIG = 9 * 10**15
MAIN = {}   # 題名 → 參考解答
LINE = {'計算單字數', '最長的單字', '首字母縮寫', '後序式計算（堆疊）'}  # 「詢問」要一次讀整行（含空白）的題目

def q(title, spec, solve, edges=''):
    assert title not in MAIN, title
    MAIN[title] = solve; C.t('主:' + title, edges, spec)

def y(c): return 'yes' if c else 'no'
def I(f): return lambda x: f(*ints(x))                                  # 全部是整數
def L(f): return lambda x: f(*(lambda a, r: (a, *ints(r)))(*arr(x)))    # 清單＋其他整數
def N(lo, hi): return many(1, lo, hi)
def orx(a, no): return row(a) if a else no
AN = string.ascii_lowercase + string.digits
LET = string.ascii_letters

# ---- S1-1 循序與運算 ----
def five(g): g.need(g.i(-100, 1000) % 5 == 0)
def pay(g): p = g.i(0, 10000); u = g.i(0, 500); g.need(p >= u * g.i(0, 100, near=range(p // max(u, 1) + 1)))
q('加倍', N(-10000, 10000), I(lambda n: 2 * n), '0|-1|-25|10000|-10000')
q('分鐘轉秒', N(0, 10000), I(lambda m: m * 60), '0|1|10000')
q('長方形面積', many(2, 1, 1000), I(lambda w, h: w * h), '1 1|1000 1000|1 9')
q('攝氏轉華氏', five, I(lambda c: c * 9 // 5 + 32), '-40|-5|5|-100|1000|-20|35')
q('總價', many(2, 0, 1000), I(lambda u, n: u * n), '0 5|5 0|0 0|1 1000')
q('時分轉秒', lambda g: (g.i(0, 100), g.i(0, 59)), I(lambda h, m: h * 3600 + m * 60), '0 0|1 0|0 59|100 59')
q('長方形周長', many(2, 1, 1000), I(lambda w, h: 2 * (w + h)), '1 1|1000 1000|1 9')
q('應找的錢', pay, I(lambda p, u, n: p - u * n), '0 0 0|100 100 1|100 0 5|100 5 0|100 1 99')
q('計程車車資', many(3, 0, 1000), I(lambda b, k, d: b + k * d), '0 0 0|0 5 3|85 20 1|85 0 9')
q('正方體表面積與體積', N(1, 1000), I(lambda a: row([6 * a * a, a**3])), '3|6|10|1000')
# ---- S1-2 數值運算 ----
def share(g): g.i(0, 10000, near=range(60)); g.i(1, 1000, near=range(1, 13))
q('餘數', share, I(lambda a, b: a % b), '0 5|3 5|5 5|7 1|10000 3')
q('整數商', share, I(lambda a, b: a // b), '0 5|3 5|5 5|7 1|19 5|10000 3')
q('個位數字', N(0, 10**6), I(lambda n: n % 10), '0|9|10|1000000|101')
q('十位數字', N(0, 10**6), I(lambda n: n // 10 % 10), '0|9|10|99|100|105|1000000')
q('絕對值', N(-10**6, 10**6), I(abs), '0|-1|1|-1000000|1000000')
q('百位數字', N(0, 10**6), I(lambda n: n // 100 % 10), '0|99|100|999|1000|1099|1000000')
q('分糖果（商與餘數）', share, I(lambda a, b: row(divmod(a, b))), '0 5|3 5|5 5|7 1|19 5')
q('三位數反轉', N(100, 999), I(lambda n: int(str(n)[::-1])), '100|999|101|110|210|505')
q('兩數的距離', many(2), I(lambda a, b: abs(a - b)), '0 0|5 5|-3 4|-10 -3|3 -4|1000 -1000')
q('幾點鐘', lambda g: (g.i(0, 23), g.i(0, 1000, near=range(50))), I(lambda h, k: (h + k) % 24), '0 0|23 1|0 24|12 12|23 1000|5 48')
# ---- S1-3 選擇判斷 ----
def tri(g): a = g.i(1, 100); b = g.i(1, 100); g.i(1, 100, near=[a + b, a + b - 1, abs(a - b), abs(a - b) + 1])
def leap(n): return n % 4 == 0 and n % 100 != 0 or n % 400 == 0
YEARS = [4, 100, 400, 1900, 1996, 2000, 2023, 2024, 2100, 2400]
q('奇偶判斷', many(1), I(lambda n: '奇數' if n % 2 else '偶數'), '0|-3|-4|1|2')
q('正負零', many(1), I(lambda n: '正數' if n > 0 else '負數' if n < 0 else '零'), '0|1|-1')
q('兩數最大', many(2), I(max), '5 5|-3 -9|-9 -3|0 -1')
q('三數最大', many(3), I(max), '1 2 9|5 5 5|-3 -9 -5|-9 -3 -5|-9 -5 -3|7 7 2')
q('閏年判斷', lambda g: g.i(1, 9999, near=YEARS), I(lambda n: y(leap(n))), '2024|2023|4|100|400|1996|2100|2400|1')
q('成績等第', lambda g: g.i(0, 100, near=[59, 60, 69, 70, 79, 80, 89, 90]), I(lambda s: next((c for k, c in [(90, 'A'), (80, 'B'), (70, 'C'), (60, 'D')] if s >= k), 'E')), '100|90|89|79|70|69|60|59|0')
q('三數最小', many(3), I(min), '9 5 1|5 5 5|-3 -9 -5|3 9 5|9 3 5|2 7 7')
q('Fizz Buzz', lambda g: g.i(1, 10000, near=range(1, 61)), I(lambda n: 'Fizz' * (n % 3 == 0) + 'Buzz' * (n % 5 == 0) or n), '1|3|5|10|30|7|45|10000')
q('能否組成三角形', tri, I(lambda a, b, c: y(2 * max(a, b, c) < a + b + c)), '5 5 5|1 1 2|1 10 1|10 1 1|1 1 10|2 3 3|5 3 2|3 5 2')
q('這個月有幾天', lambda g: (g.i(1, 9999, near=YEARS), g.i(1, 12, near=[2, 2, 4, 6, 9, 11])), I(lambda n, m: 28 + leap(n) if m == 2 else 30 if m in (4, 6, 9, 11) else 31), '1900 2|2000 2|2023 1|2023 4|2023 7|2023 8|2023 9|2023 12|2023 11|2023 10|2023 6|2023 3|2023 5')
# ---- S1-4 迴圈 ----
def ab(g): a = g.i(-10000, 10000); g.need(a <= g.i(-10000, 10000, near=range(a, a + 50)))
def geo(a, r, n): return [a * r**k for k in range(n)]
def geos(g):
    a = g.i(-100, 100); r = g.i(-10, 10); n = g.i(1, 20, near=range(1, 8)); g.need(max(map(abs, geo(a, r, n))) * 2 < BIG)
q('1 到 N 的總和', N(1, 100000), I(lambda n: n * (n + 1) // 2), '1|2|10|100000')
q('階乘', N(1, 20), I(factorial), '1|2|4|10|12|13|20')
q('次方', lambda g: (g.i(-10, 10), g.i(0, 15, near=range(6))), I(lambda m, n: m**n), '5 0|0 0|0 3|-2 3|-2 4|1 15|7 1|10 15')
q('偶數和', N(1, 100000), I(lambda n: sum(range(2, n + 1, 2))), '1|2|3|100|99999')
q('倍數計數', N(1, 100000), I(lambda n: n // 3), '1|2|3|4|9|100000')
q('奇數和', N(1, 100000), I(lambda n: sum(range(1, n + 1, 2))), '1|2|3|100|99999')
q('a 到 b 的總和', ab, I(lambda a, b: sum(range(a, b + 1))), '5 5|-3 3|-5 -2|0 0|-10000 10000|0 4')
q('3 或 5 的倍數總和', N(1, 100000), I(lambda n: sum(i for i in range(n + 1) if i % 3 == 0 or i % 5 == 0)), '1|2|3|5|30|14|16|100000')
q('平方和', N(1, 10000), I(lambda n: sum(i * i for i in range(n + 1))), '1|2|10|10000')
q('等比數列總和', geos, I(lambda a, r, n: sum(geo(a, r, n))), '5 1 4|5 0 3|3 -2 4|7 9 1|0 5 5|-1 2 3|1 -1 4|1 2 20')
# ---- S1-5 字串 ----
def wa(g): return g.s(1, 100, ABC if g.checking or g.style < .4 else 'aabn')
def wa_left(g): g.need(set(wa(g)) != {'a'})
def longer(g): a = g.s(1, 100, AN); g.raw(lambda r, _: ''.join(r.choice(AN) for _ in range(max(1, len(a) + r.choice([0, 0, 1, -1, 5])))), r'[a-z0-9]{1,105}')
W = word(1, 100, AN)
q('字串長度', W, lambda x: len(x[0]), 'a|ab|1234567890')
q('字串串接', lambda g: (g.s(1, 50, AN), g.s(1, 50, AN)), lambda x: x[0] + x[1], 'a b|12 34|b a|0 0|1 2')
q('重複字串', lambda g: (g.s(1, 20, AN), g.i(1, 100, near=range(1, 9))), lambda x: x[0] * int(x[1]), 'ab 1|a 100|12 2|0 3')
q('取首字元', W, lambda x: x[0][0], 'a|ab|7up|ba')
q('計算字母 a', wa, lambda x: x[0].count('a'), 'a|aaaa|b|ab|ba|bab')
q('取最後一個字元', W, lambda x: x[0][-1], 'a|ab|abc123|ba')
q('首尾字元', W, lambda x: x[0][0] + x[0][-1], 'a|ab|7up|abc9')
q('密碼遮蔽', W, lambda x: '*' * len(x[0]), 'a|1234567890|ab')
q('比較長的字串', longer, lambda x: x[0] if len(x[0]) >= len(x[1]) else x[1], 'a b|b a|aa b|b aa|zz abc|9 10|abc zz')
q('刪除字母 a', wa_left, lambda x: x[0].replace('a', ''), 'b|ab|ba|aab|abab|baab|sky')
# ---- S1-6 清單 ----
q('清單總和', lst(), L(sum), '1 5|1 -5|3 0 0 0|2 5 -5')
q('清單最大值', lst(), L(max), '1 -5|3 -3 -1 -2|3 9 1 2|3 1 2 9|2 5 5')
q('清單最小值', lst(), L(min), '1 5|3 3 1 2|3 1 9 9|3 9 9 1|2 5 5|3 1000 1000 1000')
q('偶數個數', lst(), L(lambda a: sum(x % 2 == 0 for x in a)), '1 0|1 1|3 -2 -3 -4|3 1 3 5')
q('全距（最大減最小）', lst(), L(lambda a: max(a) - min(a)), '1 5|1 -5|3 -3 -1 -2|2 5 5|2 -5 5')
q('去掉最高與最低分', lst(-1000, 1000, n=(3, 100)), L(lambda a: sum(a) - max(a) - min(a)), '3 5 5 5|3 0 0 0|4 9 9 1 1|3 -5 -3 -9|3 7 0 100')
q('高於平均的個數', lst(), L(lambda a: sum(x * len(a) > sum(a) for x in a)), '1 5|3 5 5 5|2 0 1|4 -1 -2 -3 -10|3 1 1 2|4 1 2 2 2')
q('最大值與最小值', lst(), L(lambda a: row([max(a), min(a)])), '1 -5|3 -3 -1 -2|1 5|2 5 5|2 1 9')
q('奇數總和', lst(), L(lambda a: sum(x for x in a if x % 2)), '1 2|1 1|3 -1 -3 2|2 -5 5')
q('最大值出現幾次', lst(tight=(-3, 0)), L(lambda a: a.count(max(a))), '1 5|3 5 5 5|3 -1 -1 -2|4 9 1 9 9|3 0 0 -1|4 1 1 1 9')
# ---- S1-7 條件迴圈與中斷 ----
def until0(least):
    def f(g):
        if g.checking:
            k = 0
            while g.i(-1000, 1000) != 0: k += 1
            g.need(least <= k <= 50)
        else:
            for _ in range(g.count(least, 50)): g.need(g.i(-1000, 1000) != 0)
            g.put(0)
    return f
def zero(x): return ints(x)[:-1]
def hail(n):
    r = [n]
    while n != 1: n = n * 3 + 1 if n % 2 else n // 2; r.append(n)
    return r
def saving(t):
    d = s = 0
    while s < t: d += 1; s += d
    return d
def guess(g):
    a = g.i(-1000, 1000)
    if g.checking:
        while g.i(-1000, 1000) != a: pass
    else:
        for _ in range(g.count(0, 50)): g.need(g.i(-1000, 1000, near=[a - 1, a + 1, -a]) != a)
        g.put(a)
HAIL = lambda g: g.i(1, 100000, near=[1, 2, 3, 7, 27, 97, 871, 6171, 77031])
q('累加到超過門檻', lambda g: (g.i(1, 10000, near=range(1, 60)), g.i(1, 1000, near=range(1, 12))), I(lambda t, s: t // s + 1), '9 3|1 1|1 5|5 5|10 11|10000 1')
q('對半到 1 的步數', lambda g: g.i(1, 10**9, near=[2, 3, 7, 1023, 1024, 2**29]), I(lambda n: n.bit_length() - 1), '2|3|7|1023|1024|1000000000')
q('第一個平方超過 N', lambda g: g.i(0, 10**6, near=[1, 2, 3, 8, 9, 99, 100]), I(lambda n: isqrt(n) + 1), '0|1|3|4|15|999999|1000000')
q('讀到 0 為止求和', until0(0), lambda x: sum(zero(x)), '0|5 0|-3 -5 0|5 -5 0')
q('冰雹數列步數', HAIL, I(lambda n: len(hail(n)) - 1), '2|3|7|27|97|100000')
q('讀到 0 為止的最大值', until0(1), lambda x: max(zero(x)), '-5 0|-3 -1 -2 0|9 1 2 0|1 0')
q('存錢達標', lambda g: g.i(1, 10**9, near=[1, 2, 3, 4, 6, 7, 5050, 5051]), I(saving), '1|2|3|4|6|7|5050|5051|1000000000')
q('冰雹數列最高點', HAIL, I(lambda n: max(hail(n))), '2|3|7|8|27|64|100000')
q('猜數字次數', guess, lambda x: x[1:].index(x[0]) + 1, '0 0|0 1 0|5 -5 5|-3 3 -3|9 8 8 9')
q('2 的次方超過 N', lambda g: g.i(0, 10**9, near=[0, 1, 2, 3, 4, 7, 8, 1023, 1024]), I(int.bit_length), '0|2|3|4|7|8|1023|1024|1000000000')
# ---- S1-8 字串切片與分割 ----
def sub(g): s = g.s(1, 100, AN, tight=False); a = g.n(0, len(s) - 1); g.need(a < g.n(1, len(s), near=[a + 1, a + 2, len(s)]))
def dict2(g):
    a = g.s(1, 20)
    def make(r, _):
        i = r.randint(0, len(a)); return r.choice([a, a[:i] + r.choice(ABC), a[:max(1, i)], a + r.choice(ABC), a[:i] + r.choice(ABC) + a[i:]])
    g.raw(make, r'[a-z]{1,22}')
def part(g):
    s = g.raw(lambda r, g: ','.join(''.join(r.choice(AN) for _ in range(r.randint(1, 5))) for _ in range(g.count(1, 20))), r'[a-z0-9]+(,[a-z0-9]+){0,19}'); g.n(1, s.count(',') + 1)
def fix(end):
    def f(g):
        s = g.s(1, 50)
        def make(r, _):
            k = r.randint(1, len(s)); p = s[-k:] if end else s[:k]; w = r.random()
            if w < .5: return p
            if w < .7: return s[:k] if end else s[-k:]
            if w < .85: i = r.randrange(k); return p[:i] + r.choice(ABC) + p[i + 1:]
            return r.choice(ABC) + s if end else s + r.choice(ABC)
        g.raw(make, r'[a-z]{1,51}')
    return f
def sentence(g):
    if g.checking:
        k = 0
        while g.p < len(g.d): g.s(1, 12); k += 1
        g.need(1 <= k <= 20)
    else:
        for _ in range(g.count(1, 20)): g.s(1, 12)
def mask(g): g.n(0, len(g.s(1, 50, LET + string.digits)))
NUM = r'(0|-?[1-9]\d{0,3})'
commas = lambda g: g.raw(lambda r, g: ','.join(str(r.randint(-1000, 1000)) for _ in range(g.count(1, 30))), NUM + '(,' + NUM + '){0,29}')
q('取子字串', sub, lambda x: x[0][int(x[1]):int(x[2])], 'a 0 1|abc 0 3|abc 2 3|abc 0 1|abcdef 2 5|abc 1 3')
q('字典序比較', dict2, lambda x: 'equal' if x[0] == x[1] else 'first' if x[0] < x[1] else 'second', 'banana apple|a ab|ab a|abc abd|z aaa|aaa z|a a|abd abc')
q('取第 k 段', part, lambda x: x[0].split(',')[int(x[1]) - 1], 'red 1|a,b,c 3|10,20,30 2|aa,b,cccc 1')
q('前綴判斷', fix(0), lambda x: y(x[0].startswith(x[1])), 'abc abc|abc abcd|abc bc|abc b|a b|abab ba|abc abd|a a')
q('計算單字數', sentence, len, 'hi|a b c|a a|one two three four five six')
q('後綴判斷', fix(1), lambda x: y(x[0].endswith(x[1])), 'abc abc|abc zabc|abc ab|abc b|a b|abab ba|abc bbc|a a')
q('逗號資料加總', commas, lambda x: sum(ints(x[0].split(','))), '0|-9|-1,-2,-3|100,-100|1,1|7,0,0')
q('最長的單字', sentence, lambda x: max(x, key=len), 'hi|a bb cc|aaa bb c|c bb aaa|same size word')
q('號碼遮罩', mask, lambda x: x[0][:int(x[1])] + '*' * (len(x[0]) - int(x[1])), 'A 0|A 1|ABC 0|ABC 3|A1 1')
q('首字母縮寫', sentence, lambda x: ''.join(w[0] for w in x), 'hi|a b c|as soon as possible|zoo')
# ---- S1-9 清單操作 ----
def anything(g):
    for _ in range(g.n(1, 100)): g.raw(lambda r, g: str(r.randint(-100, 1000)) if g.style < .6 else ''.join(r.choice(ABC) for _ in range(r.randint(1, 4))), r'[a-z]{1,4}|0|-?[1-9]\d{0,3}')
def insert(g): a = g.l(g.n(1, 100), -1000, 1000); g.i(0, len(a), near=[0, len(a), len(a) // 2]); g.i(-1000, 1000)
def delpos(g): n = g.n(1, 100); g.l(n, -1000, 1000); g.i(0, n - 1, near=[0, n - 1, n // 2])
def two_lists(lo=-1000, hi=1000, **k): return lambda g: [g.l(g.n(1, 50), lo, hi, **k) for _ in range(2)]
def split2(x): a, r = arr(x); return a, arr(r)[0]
def nth(a, i, rev=False): d = sorted(set(a), reverse=rev); return d[i] if len(d) > i else 'none'
q('清單反轉', anything, lambda x: row(x[1:][::-1]), '1 9|2 1 2|4 a b a c|3 7 7 8')
q('清單排序', lst(), L(lambda a: row(sorted(a))), '1 5|4 4 3 2 1|3 -1 -10 5|3 9 10 2|4 5 5 1 1|3 0 -1 1')
q('插入元素', insert, L(lambda a, p, v: row(a[:p] + [v] + a[p:])), '3 1 2 3 3 9|1 5 0 7|1 5 1 7|2 0 0 1 -1')
q('刪除指定值', lst_x(tight=(0, 4)), L(lambda a, v: orx([x for x in a if x != v], 'empty')), '1 5 4|1 5 5|3 1 2 2 2|4 2 2 1 2 2|3 0 1 0 0|3 1 2 3 9|2 -3 3 -3')
q('第二大的值', lst(), L(lambda a: nth(a, 1, True)), '1 5|2 5 5|3 -1 -5 -1|2 0 -3|2 1 2|2 2 1|4 9 9 9 1')
q('刪除指定位置', delpos, L(lambda a, p: orx(a[:p] + a[p + 1:], 'empty')), '1 5 0|2 5 5 1|3 1 2 3 2|3 1 2 3 0|3 7 7 8 1')
q('排序並去除重複', lst(tight=(-4, 4)), L(lambda a: row(sorted(set(a)))), '1 5|3 5 5 5|4 -1 0 -1 0|3 10 9 100|4 2 1 2 1')
q('合併兩個清單並排序', two_lists(), lambda x: row(sorted(sum(split2(x), []))), '1 5 1 3|1 3 1 5|1 0 3 -1 0 1|3 10 9 8 1 100|2 -5 5 2 -5 5')
q('插入後保持遞增', lst_x(sort=True), L(lambda a, v: row(sorted(a + [v]))), '1 5 5|1 5 9|1 5 1|3 1 3 5 9|3 2 2 2 2|3 -5 -3 -1 -4|2 9 100 10')
q('第二小的值', lst(), L(lambda a: nth(a, 1)), '1 5|2 5 5|3 1 5 1|2 0 3|2 1 2|2 2 1|4 -1 -1 -1 -9')
# ---- S2-1 數論基礎 ----
def two_gcd(hi):
    def f(g):
        if g.checking or g.mode or g.r.random() < .2: g.i(1, hi); g.i(1, hi); return
        d = g.r.randint(1, g.r.choice([12, 100, max(1, isqrt(hi))])); top = min(hi // d, g.r.choice([12, 100, hi]))
        for _ in range(2): g.put(d * g.r.randint(1, top))
    return f
PR = [1, 2, 3, 4, 9, 25, 49, 91, 97, 121, 9409, 9973, 10403]
PF = [6, 28, 496, 8128, 1, 2, 12, 18, 20, 24, 945, 97, 16]
def aliquot(n): return sum(i + (n // i if i * i != n and i > 1 else 0) for i in range(1, isqrt(n) + 1) if n % i == 0) if n > 1 else 0
def divs(n): return sum(2 - (i * i == n) for i in range(1, isqrt(n) + 1) if n % i == 0)
def next_prime(n):
    n += 1
    while not prime(n): n += 1
    return n
q('最大公因數', two_gcd(10**9), I(gcd), '1 1|5 5|12 4|4 12|1 9|1000000000 500000000|999999937 2|1000000000 1000000000')
q('最小公倍數', two_gcd(100000), I(lcm), '1 1|5 5|12 4|4 12|1 9|100000 99999|100000 100000')
q('質數判斷', lambda g: g.i(1, 10**9, near=PR + [999999937, 999950884, 99980001, 994009]), I(lambda n: y(prime(n))), '1|2|3|4|25|49|97|91|121|999999937|1000000000|994009')
q('因數個數', lambda g: g.i(1, 100000, near=PR + [36, 60, 100, 5040, 65536, 83160]), I(divs), '1|2|4|9|36|16|100000|99991')
q('完美數判斷', lambda g: g.i(1, 100000, near=PF), I(lambda n: y(aliquot(n) == n)), '1|2|496|8128|12|8|27|100000')
q('約分', two_gcd(10**9), I(lambda a, b: f'{a // gcd(a, b)}/{b // gcd(a, b)}'), '4 2|5 5|1 1|3 7|7 3|1000000000 999999999|1 9|9 1')
q('三個數的最小公倍數', many(3, 1, 1000), I(lcm), '1 1 1|5 5 5|2 4 8|8 4 2|997 991 983|1000 999 998|6 10 15')
q('下一個質數', lambda g: g.i(1, 10**6, near=PR + [89, 113, 1327, 999983]), I(next_prime), '1|2|3|7|8|89|113|1000000')
q('盈數、完美數或虧數', lambda g: g.i(1, 100000, near=PF), I(lambda n: '盈數' if aliquot(n) > n else '完美數' if aliquot(n) == n else '虧數'), '1|2|28|496|8128|945|16|18|100000')
q('兩數的公因數個數', two_gcd(10000), I(lambda a, b: divs(gcd(a, b))), '1 1|36 36|16 4|4 16|10000 5000|1 9')
# ---- S2-2 數位與進位 ----
def digits(n): return ints(str(n))
def root(n):
    while n > 9: n = sum(digits(n))
    return n
def base(n, b):
    s = ''
    while n: s = str(n % b) + s; n //= b
    return s or '0'
ARM = [1, 9, 10, 100, 153, 370, 371, 407, 372, 1634, 8208, 9474, 54748, 548834, 1741725, 9926315]
P2 = [1, 2, 3, 4, 7, 8, 1023, 1024, 2**29, 2**29 - 1]
palnum = lambda g: g.raw(C.palnum, lambda t: t.isdigit() and t[0] != '0' and int(t) <= 10**9)
q('各位數字和', N(0, BIG), I(lambda n: sum(digits(n))), '0|9|10|1000000000000000|8999999999999999|505')
q('數位根', lambda g: g.i(1, 10**12, near=[9, 10, 18, 19, 38, 99, 199]), I(root), '1|9|10|18|19|99|199|999999999999')
q('位數個數', lambda g: g.i(1, 10**12, near=[9, 10, 99, 100, 999, 1000]), I(lambda n: len(str(n))), '1|9|10|99|100|999999|1000000000000')
q('反轉數字', lambda g: g.i(1, 10**9, near=[10, 100, 120, 1001, 9]), I(lambda n: int(str(n)[::-1])), '1|10|100|1200|1001|1000000000|999999999')
q('十進位轉二進位', lambda g: g.i(1, 10**9, near=P2), I(lambda n: f'{n:b}'), '1|2|3|7|8|1023|1024|1000000000')
q('迴文數', palnum, lambda x: y(x[0] == x[0][::-1]), '1|10|11|1221|1231|100000001|1000000000|999999999|1021')
q('二進位中1的個數', lambda g: g.i(0, 10**9, near=[0] + P2), I(lambda n: f'{n:b}'.count('1')), '0|1|2|3|7|1023|1024|1000000000')
q('阿姆斯壯數', lambda g: g.i(1, 10**7, near=ARM), I(lambda n: y(sum(d ** len(str(n)) for d in digits(n)) == n)), '1|9|10|370|371|407|372|1634|9926315|10000000|100')
q('十進位轉 b 進位', lambda g: (g.i(0, 10**9, near=[0, 1, 7, 8, 9, 63, 64, 80, 81]), g.i(2, 9)), I(base), '0 2|1 9|7 7|8 9|9 9|1000000000 2|1000000000 9|80 3')
q('各位數字乘積', lambda g: g.i(1, 10**9, near=[1, 9, 10, 105, 111]), I(lambda n: prod(digits(n))), '1|9|10|105|111|999999999|1000000000|25')
# ---- S2-3 巢狀迴圈 ----
def span(lo, hi): return [n for n in range(lo, hi + 1) if prime(n)]
def ranges(g): a = g.i(1, 10000, near=range(1, 120)); b = g.i(1, 10000, near=range(a, a + 40)); g.need(a <= b and (b - a) * b <= 300000)
q('質數個數', lambda g: g.i(1, 500, near=range(1, 30)), I(lambda n: len(span(1, n))), '1|2|3|4|9|100|499|500')
q('印星號', N(1, 100), I(lambda n: '*' * n), '1|2|100')
q('乘法表某列之和', N(1, 9), I(lambda n: 45 * n), '1|2|4|5|6|8|9')
q('完全平方數個數', lambda g: g.i(1, 10**6, near=[1, 2, 3, 8, 9, 99, 100]), I(isqrt), '1|3|4|15|99|100|999999|1000000')
q('質數總和', lambda g: g.i(1, 500, near=range(1, 30)), I(lambda n: sum(span(1, n))), '1|2|3|4|9|11|499|500')
q('乘法表中的偶數', lambda g: g.i(1, 400, near=range(1, 12)), I(lambda n: n * n - ((n + 1) // 2) ** 2), '3|4|5|10|400')
q('乘法表總和', lambda g: g.i(1, 400, near=range(1, 12)), I(lambda n: (n * (n + 1) // 2) ** 2), '1|4|10|400')
q('區間內的質數', ranges, I(lambda a, b: orx(span(a, b), 'none')), '1 1|2 2|8 10|1 2|7 7|24 28|9973 10000|3 5')
q('孿生質數', lambda g: g.i(1, 500, near=range(1, 45)), I(lambda n: sum(prime(p) and prime(p + 2) for p in range(1, n - 1))), '1|3|4|5|6|7|12|13|500')
q('列出完美數', lambda g: g.i(1, 500, near=[1, 5, 6, 7, 27, 28, 29, 495, 496]), I(lambda n: orx([k for k in range(1, n + 1) if aliquot(k) == k], 'none')), '1|5|6|27|28|495|496|500')
# ---- S2-4 字串進階 ----
def ispal(s): return s == s[::-1]
def anycase(g): g.raw(lambda r, g: ''.join(r.choice([c, c.upper()]) for c in pal(1)(r, g)), r'[A-Za-z]{1,100}')
def word_c(g): s = g.s(1, 100, AN); g.raw(lambda r, _: r.choice(s + 'aeiou'), '[a-z0-9]')
q('迴文判斷', lambda g: g.raw(pal(1), r'[a-z]{1,100}'), lambda x: y(ispal(x[0])), 'a|aa|ab|abba|abca|abcba|abcda|aab')
q('母音個數', word(), lambda x: sum(c in 'aeiou' for c in x[0]), 'a|b|aeiou|aaa|bcdfg|u|programming')
q('反轉字串', W, lambda x: x[0][::-1], 'a|ab|aab|1230')
q('轉大寫', word(1, 100, LET), lambda x: x[0].upper(), 'a|Z|ABC|xyz|aZ')
q('指定字元計數', word_c, lambda x: x[0].count(x[1]), 'a a|a b|aaaa a|abca a|b1b1 1')
q('大小寫互換', word(1, 100, LET + '0123456789'), lambda x: x[0].swapcase(), 'a|Z|abc|XYZ|a1B2|999')
q('母音變星號', word(), lambda x: ''.join('*' if c in 'aeiou' else c for c in x[0]), 'a|b|aeiou|sky|uu|hi')
q('不分大小寫的迴文', anycase, lambda x: y(ispal(x[0].lower())), 'a|Aa|Ab|RaceCar|abcA|AbBa|aBcb')
q('凱撒密碼', lambda g: (g.s(1, 100), g.i(0, 25)), lambda x: ''.join(ABC[(ABC.index(c) + int(x[1])) % 26] for c in x[0]), 'z 1|z 25|a 0|a 25|xyzabc 13')
q('去除重複字元', W, lambda x: ''.join(dict.fromkeys(x[0])), 'a|aaaa|abab|abc|abca|1121')
# ---- S2-5 自訂函式 ----
q('平方函式', many(1), I(lambda n: n * n), '0|-1|-12|1|1000')
q('階乘函式', N(0, 20), I(factorial), '0|1|2|3|10|20')
q('最大公因數函式', two_gcd(10**6), I(gcd), '1 1|5 5|12 4|4 12|1 9|1000000 500000')
q('質數判斷函式', lambda g: g.i(1, 10000, near=PR), I(lambda n: y(prime(n))), '1|2|3|4|25|49|97|91|121|9973')
q('平方和（函式呼叫函式）', many(2), I(lambda a, b: a * a + b * b), '0 0|-3 4|-3 -4|0 5|1 1')
q('組合數（用階乘函式）', lambda g: g.n(0, g.n(0, 15)), I(comb), '0 0|1 1|15 0|15 15|15 7|5 1')
q('最小公倍數（用 gcd 函式）', two_gcd(100000), I(lcm), '1 1|5 5|12 4|4 12|1 9|100000 99999')
q('區間質數個數（用質數函式）', ranges, I(lambda a, b: len(span(a, b))), '1 1|2 2|8 10|1 2|7 7|24 28|9973 10000|3 5')
q('曼哈頓距離', many(4), I(lambda a, b, c, d: abs(a - c) + abs(b - d)), '5 5 5 9|-3 -4 3 4|3 4 -3 -4|1 9 9 1|2 0 0 2')
q('a 的 b 次方加 b 的 a 次方', many(2, 1, 10), I(lambda a, b: a**b + b**a), '1 1|2 2|10 10|3 2|5 1|10 9')
# ---- S2-6 搜尋與統計 ----
def between(g): a = g.l(g.n(1, 100), -1000, 1000); lo = g.i(-1000, 1000, near=a); g.need(lo <= g.i(-1000, 1000, near=[x for x in a if x >= lo]))
def tol(g): a = g.l(g.n(1, 100), -1000, 1000); g.i(-2000, 2000, near=[(a[0] + x) // 2 for x in a])
def last(a, t): return len(a) - a[::-1].index(t) if t in a else -1
q('線性搜尋', lst_x(), L(lambda a, t: y(t in a)), '1 5 5|1 5 4|3 1 2 3 1|3 1 2 3 3|3 -1 -2 -3 2|2 0 1 0|2 1 2 0')
q('大於門檻計數', lst_x(), L(lambda a, t: sum(x > t for x in a)), '1 5 5|1 5 4|1 5 6|3 -1 -2 -3 -2|3 0 0 1 0')
q('偶數總和', lst(), L(lambda a: sum(x for x in a if x % 2 == 0)), '1 2|1 0|3 -2 -4 1|2 -2 2')
q('最大值位置', lst(), L(lambda a: a.index(max(a)) + 1), '1 5|3 5 5 5|3 -3 -1 -2|3 1 9 9|3 1 2 9|2 0 -5')
q('出現次數', lst_x(tight=(-2, 2)), L(lambda a, t: a.count(t)), '1 5 5|1 5 4|3 0 0 1 0|3 -1 1 -1 1')
q('第一次出現的位置', lst_x(tight=(-3, 3)), L(lambda a, t: a.index(t) + 1 if t in a else -1), '1 5 5|1 5 4|3 1 2 1 1|3 1 2 3 3|3 1 0 0 0|2 1 2 0')
q('最後一次出現的位置', lst_x(tight=(-3, 3)), L(last), '1 5 5|1 5 4|3 1 2 1 1|3 1 2 3 1|3 0 0 1 0|2 1 2 0')
q('介於兩數之間的個數', between, L(lambda a, lo, hi: sum(lo <= x <= hi for x in a)), '1 5 5 5|1 5 1 4|1 5 6 9|3 -5 -3 -1 -4 -1|3 1 2 3 1 3|2 0 0 0 0')
q('最接近目標的數', tol, L(lambda a, t: min(a, key=lambda x: (abs(x - t), x))), '1 5 100|2 9 5 7|2 5 9 7|3 -5 5 9 0|3 1 2 3 2|2 100 -100 0|3 500 1000 900 0|2 4 20 18')
q('最大的偶數', lst(), L(lambda a: max([x for x in a if x % 2 == 0], default='none')), '1 5|1 0|3 -4 -2 9|2 -2 1|3 8 9 2|2 0 -2')
# ---- S2-7 位元與布林 ----
def bits(g):
    a = g.i(0, 10**9, near=[0] + P2)
    g.raw(lambda r, _: str(r.choice([r.randint(0, 10**9), a, a ^ 1 << r.randint(0, 12), r.randint(0, 40)]) % (10**9 + 1)), lambda t: (t == '0' or t.isdigit() and t[0] != '0') and int(t) <= 10**9)
PAIR = '0 0|0 5|5 0|1 2|7 7|1023 1024|1000000000 1|1000000000 999999999'
flags = lst(tight=(-1, 1))
q('位元 AND', bits, I(lambda a, b: a & b), PAIR)
q('位元 XOR', bits, I(lambda a, b: a ^ b), PAIR)
q('二進位中 1 的個數', lambda g: g.i(0, 10**9, near=[0] + P2), I(lambda n: f'{n:b}'.count('1')), '0|1|2|3|1023|1024|1000000000')
q('是否為 2 的冪', lambda g: g.i(1, 2**30, near=P2 + [12, 24, 2**30]), I(lambda n: y(n & (n - 1) == 0)), '1|2|3|4|12|1023|1024|1073741824')
q('全部為真', flags, L(lambda a: y(all(a))), '1 0|1 5|1 -5|2 0 1|2 1 0|3 -1 -2 -3|2 0 0|2 -1 1')
q('位元 OR', bits, I(lambda a, b: a | b), PAIR)
q('漢明距離', bits, I(lambda a, b: f'{a ^ b:b}'.count('1')), PAIR)
q('最低位的 1', lambda g: g.i(1, 10**9, near=P2 + [6, 12, 40, 96]), I(lambda n: n & -n), '1|2|3|6|8|40|1024|1000000000|999999999')
q('恰好一個為真', flags, L(lambda a: y(sum(x != 0 for x in a) == 1)), '1 0|1 5|1 -5|2 0 1|2 1 0|3 0 0 0|2 -1 1|3 1 0 1|3 0 0 -7')
q('第 k 個位元', lambda g: (g.i(0, 10**9, near=[0] + P2), g.i(0, 30, near=range(5))), I(lambda n, k: n >> k & 1), '0 0|1 0|2 0|2 1|1024 10|1024 9|1000000000 29|1000000000 30|7 3')
# ---- S2-8 前綴和 ----
def pre(a): return [0, *accumulate(a)]
def section(g): n = g.n(1, 100); g.l(n, -1000, 1000); C.lr(g, n)
def same_sum(g): a = g.l(g.n(1, 60), -1000, 1000, tight=(-3, 3)); g.i(-3000, 3000, near=[a[0], sum(a), sum(a[:2]), 0])
def reach(g): a = g.l(g.n(1, 100), -1000, 1000); g.i(-3000, 100000, near=[a[0], sum(a), sum(a[:3]), max(pre(a)[1:]), max(pre(a)[1:]) + 1])
def qs(x): a, r = arr(x); p = pre(a); return row(p[j] - p[i - 1] for i, j in pairs(ints(r[1:])))
def center(a): p = pre(a); return next((i for i in range(1, len(a) + 1) if p[i - 1] == p[-1] - p[i]), -1)
def windows(a, k): return [sum(a[i:i + k]) for i in range(len(a) - k + 1)]
q('建立前綴和', lst(), L(lambda a: row(accumulate(a))), '1 5|1 -5|3 0 0 0|3 1 -1 1')
q('區間和查詢', section, L(lambda a, l, r: sum(a[l - 1:r])), '1 5 1 1|3 1 2 3 1 1|3 1 2 3 3 3|3 1 2 3 1 3|3 -1 -2 -3 2 3')
q('最大區間和（固定長度）', lst_k(), L(lambda a, k: max(windows(a, k))), '1 -5 1|3 -3 -1 -2 1|3 -3 -1 -2 2|3 1 2 3 3|4 9 9 1 1 2|4 1 1 9 9 2')
q('和為定值的區間數', same_sum, L(lambda a, t: sum(sum(a[i:j]) == t for i in range(len(a)) for j in range(i + 1, len(a) + 1))), '1 5 5|1 5 4|3 0 0 0 0|4 1 -1 1 -1 0|3 -1 -2 -3 -3|3 1 2 3 6')
q('總和是否為正', lst(), L(lambda a: y(sum(a) > 0)), '1 0|1 1|1 -1|2 5 -5|3 -1 -1 3|3 1 1 -3')
q('多次區間和查詢', queries, qs, '1 5 1 1 1|3 1 2 3 2 3 3 1 1|3 -1 -2 -3 1 1 3|3 1 2 3 2 1 3 1 3')
q('平衡點', balance, L(center), '1 5|2 0 3|2 3 0|3 0 0 0|3 4 9 4|4 1 -1 5 0|2 1 1|3 2 -2 7')
q('帳戶最高餘額', lst(), L(lambda a: max(accumulate(a))), '1 5|1 -5|3 -5 -1 2|3 -1 -1 -1|3 5 -9 3|2 0 -1')
q('累計首次達標', reach, L(lambda a, t: next((i for i, s in enumerate(accumulate(a), 1) if s >= t), -1)), '1 5 5|1 5 6|1 5 4|3 1 2 3 6|3 1 2 3 7|3 5 -5 5 5|3 -1 -2 -3 -2|2 0 0 0')
q('由前綴和還原', lst(), L(lambda a: row(y - x for x, y in zip([0] + a, a))), '1 0|3 5 5 5|3 -1 -3 -6|3 5 3 9|2 0 7')
# ---- S3-1 排序 ----
def odd(g): n = g.n(1, 99); g.need(n % 2); g.l(n, -1000, 1000)
def again(g):
    n = g.n(1, 50); a = g.l(n, -1000, 1000, tight=(0, 3))
    if g.checking: g.l(n, -1000, 1000); return
    b = a[:]; g.r.shuffle(b); w = g.r.random()
    if w < .35: b[0] += g.r.choice([1, -1])
    elif w < .6: b[g.r.randrange(n)] = g.r.choice(a)
    for x in b: g.put(max(-1000, min(1000, x)))
def ab2(x): n = int(x[0]); return ints(x[1:n + 1]), ints(x[n + 1:])
def swaps(a): return sum(x > y for x, y in combinations(a, 2))
q('氣泡排序（遞增）', lst(), L(lambda a: row(sorted(a))), '1 5|4 4 3 2 1|3 -1 -10 5|3 9 10 2|4 5 5 1 1')
q('第 k 小的數', lst_k(), L(lambda a, k: sorted(a)[k - 1]), '1 5 1|3 5 5 1 3|3 5 5 1 2|3 -1 -5 -3 1|3 10 9 100 3')
q('由大到小排序', lst(), L(lambda a: row(sorted(a, reverse=True))), '1 5|4 1 2 3 4|3 -1 -10 5|3 9 10 2|4 5 5 1 1')
q('依絕對值排序', lst(tight=(-4, 4)), L(lambda a: row(sorted(a, key=abs))), '1 -5|3 -1 1 -1|3 1 -1 1|3 0 -9 5|4 -10 9 -8 7')
q('中位數', odd, L(lambda a: sorted(a)[len(a) // 2]), '1 5|3 5 1 5|3 -1 -9 -5|3 9 10 2|5 1 1 1 9 9')
q('氣泡排序的交換次數', lst(), L(swaps), '1 5|3 2 2 2|2 2 1|3 3 1 2|4 4 3 2 1|3 -1 -2 -1')
q('前 k 大的總和', lst_k(), L(lambda a, k: sum(sorted(a)[-k:])), '1 5 1|3 5 5 1 2|3 -1 -5 -3 2|3 -1 5 5 3|3 9 10 2 1')
q('依個位數排序', lst(0, 1000), L(lambda a: row(sorted(a, key=lambda x: x % 10))), '1 5|3 20 10 0|3 9 19 1|4 12 2 22 1|3 100 9 10')
q('偶數在前、奇數在後', lst(), L(lambda a: row(sorted(a, key=lambda x: (x % 2, x)))), '1 5|1 4|3 -1 -2 -3|4 9 10 7 8|4 0 -1 1 2')
q('是否為重新排列', again, lambda x: y(sorted(ab2(x)[0]) == sorted(ab2(x)[1])), '1 5 5|1 5 4|3 1 2 2 2 1 2|3 1 1 2 1 2 2|3 1 2 3 0 3 3|2 -1 1 1 -1|4 0 0 1 1 1 1 1 0')
# ---- S3-2 狀態機 ----
def nest(r, k, op='()'):
    s, d = '', 0
    while len(s) + d < 2 * k: 
        if d and r.random() < .5: s += op[1]; d -= 1
        else: s += op[0]; d += 1
    return s + op[1] * d
def deep(s): return max(accumulate([1 if c == '(' else -1 for c in s], initial=0))
def okp(s): v = list(accumulate([1 if c == '(' else -1 for c in s])); return min(v) >= 0 and v[-1] == 0
def paren(r, g):
    s = nest(r, g.count(1, 50)); w = r.random()
    if w < .2: s = s[::-1]
    elif w < .4: i = r.randrange(len(s)); s = s[:i] + r.choice('()') + s[i + 1:]
    elif w < .5: i = r.randrange(len(s)); s = s[:i] + s[i + 1:]
    return s or ')'
def streak(a, ok):
    best = k = 1
    for p, c in zip(a, a[1:]): k = k + 1 if ok(p, c) else 1; best = max(best, k)
    return best
def coins(g): [g.c(5, 10) for _ in range(g.n(1, 100))]
def top_lift(g): f = g.i(1, 50, near=[1, 2, 3, 5]); s = g.i(1, 50, near=[1, f]); g.need(s <= f); g.s(1, 100, 'UD' if g.checking or g.style < .4 else 'UUD' if g.style < .7 else 'UDD')
def ride(f, s, cmd):
    for c in cmd: s = min(f, s + 1) if c == 'U' else max(1, s - 1)
    return s
def robot(cmd):
    x = z = d = 0
    for c in cmd:
        if c == 'F': x += [0, 1, 0, -1][d]; z += [1, 0, -1, 0][d]
        else: d = (d + (1 if c == 'R' else 3)) % 4
    return row([x, z])
q('括號是否配對', lambda g: g.raw(paren, r'[()]{1,100}'), lambda x: y(okp(x[0])), '(|)|()|)(|())(|())|()()|(((())))|())(()')
q('最長連續相同字元', word(1, 100, AN), lambda x: streak(x[0], lambda p, c: p == c), 'a|aa|abab|abbb|aabbbcc|aab|1122233')
q('電梯樓層', lambda g: (g.i(-5, 50), g.s(1, 100, 'UD')), lambda x: int(x[0]) + x[1].count('U') - x[1].count('D'), '1 D|0 UD|-3 UUUUU|1 U|50 UUU')
q('紅綠燈循環', lambda g: (g.c('R', 'G', 'Y'), g.i(0, 10**6, near=range(8))), lambda x: 'RGY'[('RGY'.index(x[0]) + int(x[1])) % 3], 'R 0|G 0|Y 0|G 1|Y 1|Y 2|G 2|R 2|G 1000000|Y 999999')
q('連續三個 1', word(1, 100, '01'), lambda x: y('111' in x[0]), '1|0|11|111|1111|110110|0111|110111|1010101')
q('括號最大深度', lambda g: g.raw(lambda r, g: nest(r, g.count(1, 50)), lambda t: len(t) <= 100 and set(t) <= set('()') and okp(t)), lambda x: deep(x[0]), '()|((()))|()(())|(())()|(()(()))|()()()()')
q('最長連續遞增段', lst(tight=(-6, 6)), L(lambda a: streak(a, lambda p, c: c > p)), '1 5|3 5 5 5|4 1 2 3 4|4 9 1 2 3|4 1 2 3 0|3 -3 -2 -1|4 1 2 2 3')
q('自動販賣機', coins, lambda x: row(divmod(sum(ints(x[1:])), 15)), '1 5|1 10|2 10 5|2 10 10|3 5 5 5|3 10 10 10|4 5 5 5 5')
q('有頂樓的電梯', top_lift, lambda x: ride(int(x[0]), int(x[1]), x[2]), '1 1 U|1 1 UD|5 5 U|5 5 UD|3 1 DU|2 2 DDU|3 2 UUUD')
q('轉向機器人', word(1, 100, 'LRFF'), lambda x: robot(x[0]), 'F|L|LLF|RF|FRFRFRF|RRFF|LLLF|RRRF|LFLF')
# ---- S3-3 資料結構 ----
def pairs_ok(s):
    st = []
    for c in s:
        if c in '([{': st.append(c)
        elif not st or st.pop() + c not in ('()', '[]', '{}'): return False
    return not st
def joseph(n, k):
    p = 0
    for i in range(2, n + 1): p = (p + k) % i
    return p + 1
def ring(g): n = g.i(1, 1000, near=range(1, 12)); k = g.i(1, 1000, near=range(1, 12)); g.need(n * k <= 100000)
def square(g): n = g.n(1, 10); g.l(n * n, -100, 100)
def table(g): r = g.n(1, 10); c = g.n(1, 10); g.l(r * c, -100, 100)
def grid(x, n, c): v = ints(x); return [v[i * c:i * c + c] for i in range(n)]
def rpn(x):
    st = []
    for t in x:
        if t in '+-*': b, a = st.pop(), st.pop(); st.append(a + b if t == '+' else a - b if t == '-' else a * b)
        else: st.append(int(t))
    return st[0]
def postfix(g):
    n = 0; st = []
    if g.checking:
        for _ in range(len(g.d)):
            t = g.raw(None, r'[0-9]|[-+*]')
            if t in '+-*': g.need(len(st) >= 2); b, a = st.pop(), st.pop(); st.append(rpn([str(a), str(b), t]) if min(a, b) >= 0 else {'+': a + b, '-': a - b, '*': a * b}[t])
            else: st.append(int(t))
            g.need(abs(st[-1]) <= 10**9)
        g.need(len(st) == 1); return
    n = g.count(1, 20); left = n
    while left or len(st) > 1:
        if len(st) > 1 and (not left or g.r.random() < .5):
            t = g.r.choice('+--**'); b, a = st.pop(), st.pop(); st.append({'+': a + b, '-': a - b, '*': a * b}[t]); g.put(t); g.need(abs(st[-1]) <= 10**9)
        else: v = g.r.randint(0, 9); st.append(v); g.put(v); left -= 1
def queue(g):
    for _ in range(g.n(1, 50)):
        if g.c('IN', 'IN', 'OUT') == 'IN': g.i(1, 1000)
def line_up(x):
    a, i = [], 1
    while i < len(x):
        if x[i] == 'IN': a.append(x[i + 1]); i += 2
        else: a = a[1:]; i += 1
    return orx(a, 'empty')
def mode(s): return min(sorted(set(s)), key=lambda c: (-s.count(c), c))
q('括號檢查（堆疊）', lambda g: g.raw(C.bracket, r'[()\[\]{}]{1,100}'), lambda x: y(pairs_ok(x[0])), '(|)|()|([{}])|(]|(()|}{|())|{[}]|()[]{}|]')
q('字串反轉（堆疊）', W, lambda x: x[0][::-1], 'a|ab|aab|1230')
q('約瑟夫斯問題（佇列）', ring, I(joseph), '1 1|1 5|2 1|2 2|5 1|41 3|1000 1|3 1000|1000 100')
q('矩陣對角線和', square, lambda x: sum(r[i] for i, r in enumerate(grid(x[1:], int(x[0]), int(x[0])))), '1 5|1 -5|2 0 9 9 0|2 -1 5 5 -1|3 1 0 0 0 1 0 0 0 1')
q('眾數', lst(tight=(-3, 3)), L(mode), '1 5|3 3 2 1|4 5 5 1 1|3 -1 -2 -2|4 0 0 -1 -1|3 9 9 1')
q('後序式計算（堆疊）', postfix, rpn, '7|3 5 -|5 3 -|9 2 3 - -|2 3 * 4 +|1 2 + 3 4 + *|0 5 -|9 8 7 6 5 + + + +')
q('每一直行的總和', table, lambda x: row(map(sum, zip(*grid(x[2:], int(x[0]), int(x[1]))))), '1 1 5|1 3 1 2 3|3 1 1 2 3|2 2 -1 1 1 -1')
q('最常出現的字母（映射統計）', word(), lambda x: mode(x[0]), 'a|ab|ba|abb|zzaab|aabbb|zza')
q('排隊模擬（佇列）', queue, line_up, '1 OUT|1 IN 5|3 OUT IN 7 IN 7|4 IN 1 OUT OUT IN 2|3 IN 1 IN 2 IN 3|5 IN 1 IN 2 OUT OUT OUT')
q('兩條對角線的和', square, lambda x: (lambda n, m: sum(m[i][j] for i in range(n) for j in range(n) if i == j or i + j == n - 1))(int(x[0]), grid(x[1:], int(x[0]), int(x[0]))), '1 5|1 -5|2 1 1 1 1|3 0 9 0 9 5 9 0 9 0|3 1 0 1 0 0 0 1 0 1')
# ---- S3-4 遞迴 ----
@lru_cache(None)
def fib(n): return 1 if n < 3 else fib(n - 1) + fib(n - 2)
q('遞迴階乘', N(0, 20), I(factorial), '1|2|3|10|20')
q('費氏數列', N(1, 20), I(fib), '3|4|5|10|20')
q('遞迴求和', N(1, 300), I(lambda n: n * (n + 1) // 2), '1|2|3|300')
q('河內塔步數', N(0, 53), I(lambda n: 2**n - 1), '0|2|4|10|53')
q('遞迴最大公因數', two_gcd(10**6), I(gcd), '1 1|5 5|12 4|4 12|1 9|1000000 500000')
q('遞迴次方', lambda g: (g.i(-10, 10), g.i(0, 15, near=range(6))), I(lambda a, n: a**n), '0 0|0 5|-2 3|-2 4|7 1|10 15|-10 15|1 9')
q('遞迴數字和', N(0, 10**15), I(lambda n: sum(digits(n))), '9|10|505|999999999999999|1000000000000000')
q('遞迴反轉字串', W, lambda x: x[0][::-1], 'ab|aab|1230')
q('遞迴求偶數和', N(0, 100), I(lambda n: n * (n + 1)), '0|2|3|100')
q('遞迴轉二進位', lambda g: g.i(0, 10**9, near=[0] + P2), I(lambda n: f'{n:b}'), '0|2|3|8|255|256|1000000000')
# ---- S3-5 滑動視窗與雙指標 ----
def pair_sum(g): a = g.l(g.n(1, 100), -1000, 1000); g.i(-2000, 2000, near=[x + z for x, z in zip(a, a[1:] + a[:1])] + [2 * a[0]])
def limit(g): a = g.l(g.n(1, 100), 0, 1000, tight=(0, 5)); g.i(0, 100000, near=[0, a[0], sum(a), sum(a) - 1, sum(a) // 2, sum(a[:3]), 10])
def goal(g): a = g.l(g.n(1, 100), 1, 1000, tight=(1, 6)); g.i(1, 100000, near=[a[0], max(a), sum(a), sum(a) + 1, sum(a) // 2, sum(a[:3])])
def few(lo, hi): return lambda g: g.i(0, len(g.l(g.n(1, 100), lo, hi)), near=[0, 1, 2, 3])
def longest(a, ok): return max([j - i for i in range(len(a)) for j in range(i + 1, len(a) + 1) if ok(a[i:j])], default=0)
def runs(a, ok):
    best = k = 0
    for x in a: k = k + 1 if ok(x) else 0; best = max(best, k)
    return best
def at_most(a, bad, k):
    l = best = c = 0
    for r, x in enumerate(a):
        c += bad(x)
        while c > k: c -= bad(a[l]); l += 1
        best = max(best, r - l + 1)
    return best
def shortest(a, s):
    p = pre(a); return min((j - i for i in range(len(p)) for j in range(i + 1, len(p)) if p[j] - p[i] >= s), default=0)
q('最大連續 K 項和', lst_k(), L(lambda a, k: max(windows(a, k))), '1 -5 1|3 -3 -1 -2 1|3 -3 -1 -2 2|3 1 2 3 3|4 9 9 1 1 2|4 1 1 9 9 2')
q('最小連續 K 項和', lst_k(), L(lambda a, k: min(windows(a, k))), '1 5 1|3 3 1 2 1|3 3 1 2 2|3 1 2 3 3|4 1 1 9 9 2|4 9 9 1 1 2|3 500 900 700 2')
q('兩數之和（雙指標）', pair_sum, L(lambda a, t: y(any(x + z == t for x, z in combinations(a, 2)))), '1 5 10|1 5 5|2 5 5 10|3 3 1 2 6|3 5 1 -5 0|3 9 2 4 6|3 1 2 3 2|2 -3 -4 -7')
q('最長連續正數段', lst(), L(lambda a: runs(a, lambda x: x > 0)), '1 5|1 0|1 -5|5 1 0 2 3 0|3 1 2 3|4 1 2 0 5|3 -1 5 6')
q('和不超過 M 的最長連續段', limit, L(lambda a, m: at_most(a, lambda x: x, m)), '1 5 5|1 5 4|3 5 5 5 4|3 0 0 0 0|4 9 1 1 9 2|3 1 1 1 3|4 1 9 0 0 0|5 9 1 9 1 9 3')
q('最大連續 K 項的起點', lst_k(), L(lambda a, k: (lambda w: w.index(max(w)) + 1)(windows(a, k))), '1 -5 1|3 5 5 5 1|3 -3 -1 -2 1|3 1 2 3 3|4 0 0 0 0 2|3 -5 -4 -9 2')
q('總和達標的最短段', goal, L(shortest), '1 5 5|1 5 6|3 1 2 3 6|3 1 2 3 7|3 1 9 1 9|4 1 1 1 1 3|4 5 1 1 1 5|4 1 1 1 5 5|5 9 1 1 1 9 18')
q('合併兩個遞增清單（雙指標）', two_lists(sort=True), lambda x: row(sorted(sum(split2(x), []))), '1 5 1 3|1 3 1 5|2 1 2 2 1 2|3 7 8 9 1 1|1 9 3 1 2 3|2 -5 5 2 -9 9')
q('最多 k 個 0 的最長段', few(0, 1), L(lambda a, k: at_most(a, lambda x: x == 0, k)), '1 0 0|1 0 1|1 1 0|3 0 0 0 0|3 0 0 0 2|5 1 0 1 1 1 0|4 0 1 1 0 1|6 1 1 0 1 1 1 0')
q('最多k個奇數的最長段', few(0, 1000), L(lambda a, k: at_most(a, lambda x: x % 2, k)), '1 1 0|1 1 1|1 0 0|3 2 4 6 0|3 1 3 5 2|5 2 1 2 2 2 0|4 1 2 2 1 1')
# ---- S3-6 二分搜尋 ----
SR = lst_x(sort=True)
def ribbons(g): a = g.l(g.n(1, 50), 1, 100000); g.i(1, 1000, near=[len(a), 1, 2, 5, 50, len(a) + 1])
def cut(a, k):
    lo, hi = 0, max(a)
    while lo < hi:
        m = (lo + hi + 1) // 2; lo, hi = (m, hi) if sum(x // m for x in a) >= k else (lo, m - 1)
    return lo
def cbrt(n):
    k = round(n ** (1 / 3)) + 2
    while k**3 > n: k -= 1
    return k
q('二分搜尋（是否存在）', SR, L(lambda a, t: y(t in a)), '1 5 5|1 5 4|1 5 6|2 1 3 3|2 1 3 1|5 1 3 5 7 9 9|5 1 3 5 7 9 1|5 1 3 5 7 9 0|5 1 3 5 7 9 10')
q('插入位置', SR, L(lambda a, t: sum(x < t for x in a) + 1), '1 5 5|1 5 4|1 5 6|3 2 2 2 2|3 1 2 3 9|4 1 2 2 3 2|3 1 2 3 0')
q('第一個不小於 t', SR, L(lambda a, t: next((x for x in a if x >= t), 'none')), '1 5 5|1 5 4|1 5 6|3 2 2 2 2|3 1 2 3 9|3 1 2 3 0|3 -5 0 5 -1|3 -5 -3 0 -2')
q('整數平方根', lambda g: g.i(0, BIG, near=[0, 1, 2, 3, 4, 8, 99, 100, 10**12, 10**12 - 1]), I(isqrt), '0|1|2|3|4|8|9|99|1000000000000|999999999999')
q('小於等於 t 的個數', SR, L(lambda a, t: sum(x <= t for x in a)), '1 5 5|1 5 4|1 5 6|3 2 2 2 2|3 1 2 3 9|4 1 2 2 3 2|3 1 2 3 0')
q('第一次出現的位置（二分）', SR, L(lambda a, t: a.index(t) + 1 if t in a else -1), '1 5 5|1 5 4|1 5 6|3 2 2 2 2|3 1 3 5 4|4 1 2 2 3 2|3 1 2 3 1')
q('出現次數（二分）', SR, L(lambda a, t: a.count(t)), '1 5 5|1 5 4|1 5 6|3 2 2 2 2|4 1 1 2 3 1|4 1 2 3 3 3|3 1 2 3 9')
q('最後一個小於 t 的數', SR, L(lambda a, t: max([x for x in a if x < t], default='none')), '1 5 5|1 5 4|1 5 6|3 2 2 2 2|3 1 2 3 9|4 1 2 2 3 2|3 -5 0 5 5|3 -5 -3 0 0')
q('整數立方根', lambda g: g.i(0, 10**15, near=[0, 1, 7, 8, 9, 63, 64, 10**12, 10**12 - 1]), I(cbrt), '0|1|7|8|9|63|999999999999|1000000000000000')
q('裁切緞帶（二分答案）', ribbons, L(cut), '1 10 1|1 10 10|1 10 11|1 10 3|2 100000 1 1|3 1 1 1 3|3 1 1 1 4|2 5 9 2')
# ---- S4-1 貪婪 ----
def change(n): return n // 50 + n % 50 // 10 + n % 10 // 5 + n % 5
def spans(least):
    def f(g):
        for _ in range(g.n(1, 50)): s = g.i(-100 if least == 0 else 0, 1000, near=range(30)); g.i(s + least, 1100, near=range(s + least, s + 12))
    return f
def acts(x):
    end = k = 0
    for s, e in sorted(pairs(ints(x[1:])), key=lambda p: p[1]):
        if s >= end: end = e; k += 1
    return k
def nails(x):
    at, k = None, 0
    for s, e in sorted(pairs(ints(x[1:])), key=lambda p: p[1]):
        if at is None or s > at: at = e; k += 1
    return k
def cookies(x):
    a, b = map(sorted, split2(x)); k = 0
    for s in b: k += k < len(a) and s >= a[k]
    return k
def even(lo, hi, more=None):
    def f(g):
        n = g.n(2, 100); g.need(n % 2 == 0); a = g.l(n, lo, hi)
        if more: b = sorted(a); m = max(x + z for x, z in zip(b, b[::-1])); g.i(1, 2 * hi, near=[m, m - 1, m + 1])
    return f
def worst(a): b = sorted(a); return max(x + z for x, z in zip(b, b[::-1]))
def boats(g): a = g.l(g.n(1, 100), 1, 200); m = max(a); g.need(g.i(1, 400, near=[m, m + 1, m + min(a), 2 * m, m + sorted(a)[len(a) // 2]]) >= m)
def ship(a, lim):
    a = sorted(a); i, j, k = 0, len(a) - 1, 0
    while i <= j: i += a[i] + a[j] <= lim; j -= 1; k += 1
    return k
q('找零最少硬幣', lambda g: g.i(0, 10**9, near=range(101)), I(change), '0|1|4|5|9|10|49|50|66|1000000000')
q('活動選擇', spans(1), acts, '1 1 2|2 1 5 5 9|2 1 5 4 9|3 1 10 2 3 4 5|3 1 4 3 5 4 8|4 5 9 1 3 3 5 2 6|3 1 5 1 5 1 5')
q('分餅乾', two_lists(1, 100), cookies, '1 5 1 5|1 5 1 4|3 1 1 1 1 9|1 3 3 1 2 3|3 1 2 3 3 3 2 1|2 5 9 2 9 5|2 1 9 2 5 5')
q('排隊打水', lst(1, 1000), L(lambda a: sum(accumulate(sorted(a)[:-1]))), '1 5|2 9 1|3 5 5 5|3 9 1 5')
q('首尾配對的最大和', even(-1000, 1000), L(worst), '2 5 5|2 -5 -9|4 9 1 1 1|4 4 1 3 2|4 -1 -2 -3 -4|4 1 1 9 9')
q('最少船數', boats, L(ship), '1 5 5|2 5 5 10|2 5 5 9|3 1 1 9 9|4 1 2 9 10 11|3 5 5 5 10|4 1 1 1 1 9')
q('最少釘子', spans(0), nails, '1 5 5|2 1 2 2 4|2 1 2 3 4|3 1 10 2 3 4 5|3 0 0 0 0 0 5|3 1 9 1 9 1 9|2 -5 -1 -1 3')
q('最少總完成時間', lst(1, 1000), L(lambda a: sum(accumulate(sorted(a)))), '1 1|2 9 1|3 5 5 5|3 9 1 5')
q('首尾配對能否達標', even(1, 100, True), L(lambda a, lim: y(worst(a) <= lim)), '2 5 5 10|2 5 5 9|4 9 1 1 9 10|4 1 1 9 9 9|4 1 1 1 9 10|4 3 3 3 9 11|4 1 8 9 10 12')
q('多筆找零的硬幣總數', lst(0, 100000), L(lambda a: sum(map(change, a))), '1 0|1 4|2 45 5|3 50 50 50|2 100000 99999|3 5 5 5')
# ---- S4-2 動態規劃 ----
def ways(k):
    @lru_cache(None)
    def f(n): return 1 if n == 0 else 0 if n < 0 else sum(f(n - i) for i in range(1, k + 1))
    return f
def items(g):
    n = g.n(1, 20); g.i(1, 100, near=[5, 10, 30, 50])
    for _ in range(n): g.i(1, 100, near=range(1, 20)); g.i(1, 1000, near=range(1, 60))
def bag(x, again):
    f = [0] * (int(x[1]) + 1)
    for w, v in pairs(ints(x[2:])):
        for c in (range(w, len(f)) if again else range(len(f) - 1, w - 1, -1)): f[c] = max(f[c], f[c - w] + v)
    return f[-1]
def lis(a):
    f = []
    for i, z in enumerate(a): f.append(1 + max([f[j] for j in range(i) if a[j] < z], default=0))
    return max(f)
def field(lo, hi): return lambda g: (lambda r, c: g.l(r * c, lo, hi))(g.n(1, 10), g.n(1, 10))
def path(x, best):
    r, c = int(x[0]), int(x[1]); m = grid(x[2:], r, c)
    @lru_cache(None)
    def f(i, j): return m[i][j] + (best([f(*p) for p in ((i - 1, j), (i, j - 1)) if min(p) >= 0]) if i or j else 0)
    return f(r - 1, c - 1)
def money(g): n = g.n(1, 5); g.i(1, 200, near=[2, 6, 7, 11, 12, 30, 63, 100]); g.l(n, 1, 60, uniq=True, tight=(1, 12))
def fewest(x):
    f = [0] + [10**9] * int(x[1])
    for v in range(1, len(f)): f[v] = min([f[v - c] + 1 for c in ints(x[2:]) if c <= v], default=10**9)
    return f[-1] if f[-1] < 10**8 else -1
def kadane(a):
    best = s = a[0]
    for z in a[1:]: s = max(z, s + z); best = max(best, s)
    return best
def rob(a):
    p = b = 0
    for z in a: p, b = b, max(b, p + z)
    return b
q('爬樓梯', N(1, 45), I(ways(2)), '3|4|5|10|45')
q('0/1 背包', items, lambda x: bag(x, 0), '1 5 5 10|1 5 6 10|2 10 5 10 5 20|3 50 10 60 20 100 30 120|2 1 2 9 2 9|3 6 4 7 3 5 3 5|1 10 2 5')
q('最長遞增子序列', lst(-1000, 1000, n=(1, 50)), L(lis), '1 5|4 1 2 3 4|3 2 2 2|6 3 1 4 1 5 9|6 0 8 4 12 2 10|3 -3 -2 -1')
q('最小路徑和', field(0, 99), lambda x: path(x, min), '1 1 5|3 1 1 2 3|1 3 1 2 3|2 2 1 9 1 1|2 3 1 1 9 9 1 1|3 3 1 2 9 5 9 9 1 1 1')
q('湊硬幣最少枚數', money, fewest, '1 5 5|1 4 5|3 6 1 3 4|3 12 1 6 10|2 7 2 4|2 3 2 3|3 100 1 50 60|2 8 3 5')
q('爬樓梯（一次 1～3 階）', N(1, 35), I(ways(3)), '2|4|5|10|35')
q('最大連續子陣列和', lst(), L(kadane), '1 -5|3 -3 -1 -2|3 1 2 3|3 5 -9 6|3 5 -1 5|1 0|3 -1 0 -2')
q('最大路徑和', field(-99, 99), lambda x: path(x, max), '1 1 -5|3 1 -1 -2 -3|1 3 -1 -2 -3|2 2 -1 -9 -1 -1|2 3 1 1 9 9 1 1|2 2 -5 -4 -3 -2|3 3 0 5 0 1 0 0 90 0 0|3 3 0 0 0 0 99 0 0 0 0')
q('無限背包', items, lambda x: bag(x, 1), '1 5 5 10|1 5 6 10|1 10 3 5|2 10 5 10 5 20|2 7 4 5 3 3|2 6 5 10 2 4|1 10 2 5')
q('不相鄰取數', lst(0, 1000), L(rob), '1 5|1 0|2 1 9|3 1 9 1|4 9 1 1 9|3 0 0 0|5 5 1 1 5 1|4 2 1 1 2|3 9 10 9')
# ---- S4-3 回溯 ----
def subset(g): a = g.l(g.n(1, 12), 1, 100, tight=(1, 9)); g.i(1, 1300, near=[a[0], sum(a), sum(a) + 1, sum(a[::2]), sum(a[:3]), 2 * a[0]])
def sums(a): return [sum(s) for k in range(1, len(a) + 1) for s in combinations(a, k)]
def maze(top, chars='..#'):
    def f(g): r = g.n(1, top); c = g.n(1, top); [g.s(c, c, '.#' if g.checking else chars if g.style < .7 else '....#') for _ in range(r)]
    return f
def walks(x, moves):
    m, r, c = x[2:], int(x[0]), int(x[1]); seen = set()
    def go(i, j):
        if not (0 <= i < r and 0 <= j < c) or m[i][j] == '#' or (i, j) in seen: return 0
        if (i, j) == (r - 1, c - 1): return 1
        seen.add((i, j)); k = sum(go(i + a, j + b) for a, b in moves); seen.discard((i, j)); return k
    return go(0, 0)
def methods(x):
    f = [1] + [0] * int(x[1])
    for c in ints(x[2:]):
        for v in range(c, len(f)): f[v] += f[v - c]
    return f[-1]
def few_ways(g):
    n = g.n(1, 5); t = g.i(1, 100, near=[2, 5, 6, 10, 12, 20, 50]); a = g.l(n, 1, 50, uniq=True, tight=(1, 12)); g.need(methods([n, t, *a]) <= 500)
DOWN, FOUR = [(1, 0), (0, 1)], [(1, 0), (0, 1), (-1, 0), (0, -1)]
q('N 皇后解數', N(1, 8), I(lambda n: [1, 0, 0, 2, 10, 4, 40, 92][n - 1]), '2|3|5|6|7|8')
q('子集和是否可達', subset, L(lambda a, t: y(t in sums(a))), '1 5 5|1 5 4|1 5 10|3 1 2 4 7|3 1 2 4 8|3 2 2 2 4|3 5 5 9 14|3 2 4 6 5|3 5 4 3 7')
q('組合列舉計數', lambda g: g.n(0, g.n(0, 12)), I(comb), '0 0|1 0|1 1|12 0|12 12|12 6|12 1|7 3')
q('迷宮路徑數', maze(6), lambda x: walks(x, DOWN), '1 1 .|1 1 #|1 3 ...|1 3 .#.|2 2 #. ..|2 2 .. .#|2 2 .# #.|3 1 . . .|3 3 ... ... ...|6 6 ...... ...... ...... ...... ...... ......')
q('湊硬幣的方法數', few_ways, methods, '1 5 5|1 4 5|2 6 2 4|3 10 5 1 10|2 5 3 2|4 50 5 10 25 50|2 7 2 4')
q('列出全排列', N(1, 5), I(lambda n: row(sorted(''.join(p) for p in permutations('12345'[:n])))), '1|4|5')
q('子集和的個數', subset, L(lambda a, t: sums(a).count(t)), '1 5 5|1 5 4|4 1 1 1 1 2|3 1 2 4 7|3 2 4 6 5|12 1 1 1 1 1 1 1 1 1 1 1 1 6|3 1 2 3 3')
def nk(g): g.n(1, g.n(1, 7))
q('列出所有組合', nk, I(lambda n, k: row(''.join(p) for p in combinations('1234567'[:n], k))), '1 1|2 1|7 7|7 1|7 3|7 6|5 2')
q('迷宮所有路線（四方向）', maze(4), lambda x: walks(x, FOUR), '1 1 .|1 1 #|1 3 ...|1 3 .#.|2 2 #. ..|2 2 .. .#|3 3 ... ... ...|4 4 .... .... .... ....|3 4 .#.. .#.. ....|4 3 ... ##. ... .##')
q('產生所有合法括號', N(1, 5), I(lambda n: row(''.join(p) for p in product('()', repeat=2 * n) if okp(''.join(p)))), '3|4|5')
# ---- S4-4 圖論 ----
def adj(x):
    n, m = int(x[0]), int(x[1]); a = {i: [] for i in range(1, n + 1)}
    for u, v in pairs(ints(x[2:2 + 2 * m])): a[u].append(v); a[v].append(u)
    return a
def bfs(nb, s):
    d, todo = {s: 0}, [s]
    for u in todo:
        for v in nb(u):
            if v not in d: d[v] = d[u] + 1; todo.append(v)
    return d
def comps(nodes, nb):
    seen, r = set(), []
    for s in nodes:
        if s not in seen: c = bfs(nb, s); seen |= set(c); r.append(len(c))
    return r
def gc(x): a = adj(x); return comps(a, a.get)
def cells(x, land):
    p = {(i, j) for i, l in enumerate(x[2:]) for j, c in enumerate(l) if c in land}
    return p, lambda u: [v for a, b in FOUR if (v := (u[0] + a, u[1] + b)) in p]
def isles(x): p, nb = cells(x, '#'); return comps(sorted(p), nb)
def dist(x, s, t): a = adj(x); return bfs(a.get, s).get(t, -1)
def two_color(x):
    a, col = adj(x), {}
    for s in a:
        if s in col: continue
        for u, k in bfs(a.get, s).items(): col[u] = k % 2
    return all(col[u] != col[v] for u in a for v in a[u])
def trip(x):
    p, nb = cells(x, '.ST'); f = lambda c: next((i, l.index(c)) for i, l in enumerate(x[2:]) if c in l); return bfs(nb, f('S')).get(f('T'), -1)
def st(g):
    r = g.n(1, 10); c = g.n(1, 10); g.need(r * c > 1)
    if g.checking: rows = [g.s(c, c, '.#ST') for _ in range(r)]; t = ''.join(rows); g.need(t.count('S') == t.count('T') == 1); return
    m = [g.r.choice('...#' if g.style < .8 else '.##') for _ in range(r * c)]; s, t = g.r.sample(range(r * c), 2); m[s], m[t] = 'S', 'T'
    for i in range(r): g.put(''.join(m[i * c:i * c + c]))
def linked(g):
    n = g.n(1, 50)
    if g.checking: m = g.n(0, 200); e = [(g.i(1, n), g.i(1, n)) for _ in range(m)]; g.need(all(u != v for u, v in e) and len({frozenset(p) for p in e}) == m)
    else:
        e = {(min(p), max(p)) for p in ([g.r.randint(1, n), g.r.randint(1, n)] for _ in range(g.r.choice([0, n // 2, n, 2 * n]))) if p[0] != p[1]}
        if g.style < .5: e = {(i, i + 1) for i in range(1, n) if i != n // 2 or g.style < .25}
        g.put(len(e)); [(g.put(u), g.put(v)) for u, v in g.r.sample(sorted(e), len(e))]
def linked_st(g):
    if g.checking: linked(g); n = int(g.d[0]); g.i(1, n); g.i(1, n)
    else: linked(g); n = int(g.out[0]); g.put(g.r.randint(1, n)); g.put(g.r.randint(1, n))
def sea(g): r = g.n(1, 10); c = g.n(1, 10); [g.s(c, c, '.#' if g.checking or g.style < .5 else '.##') for _ in range(r)]
SEA = '1 1 #|1 1 .|3 3 #.# .#. #.#|3 3 ### #.# ###|3 3 ### ### ###|1 5 ####.|3 1 # . #|3 4 #..# ..## ####'
G0 = '1 0|2 0|2 1 1 2|4 3 1 2 2 3 3 1|5 4 1 2 2 3 3 4 4 5|5 2 2 3 4 5|4 3 4 3 3 2 2 1'
q('連通分量數', linked, lambda x: len(gc(x)), G0)
q('島嶼數量', sea, lambda x: len(isles(x)), SEA)
q('迷宮最短步數', st, trip, '1 2 ST|2 1 T S|1 3 S#T|1 3 T.S|3 3 S.. ##. T..|3 3 S.. ... ..T|3 3 S#. #.. ..T|3 4 S... .##. ..T.|4 4 S.#. .... .#.# ...T')
q('圖是否連通', linked, lambda x: y(len(gc(x)) == 1), G0 + '|4 2 1 2 2 4|4 3 1 2 2 4 1 4')
q('二分圖判斷', linked, lambda x: y(two_color(x)), G0 + '|5 5 1 2 2 3 3 4 4 5 5 1|6 6 1 2 2 3 3 4 4 5 5 6 6 1|5 3 3 4 4 5 5 3|4 4 1 2 2 3 3 1 3 4')
q('最大島嶼面積', sea, lambda x: max(isles(x), default=0), SEA + '|2 3 #.# #.#|3 3 #.. ..# .##')
q('從 1 到 N 的最短距離', linked, lambda x: dist(x, 1, int(x[0])), G0 + '|4 4 1 2 2 3 3 4 1 4|5 5 1 2 2 3 3 4 4 5 2 5')
q('最大的連通分量', linked, lambda x: max(gc(x)), G0)
q('各點到節點 1 的距離', linked, lambda x: (lambda a: row(bfs(a.get, 1).get(i, -1) for i in a))(adj(x)), G0 + '|4 4 1 2 2 3 3 4 1 4')
q('指定兩點是否相通', linked_st, lambda x: y(dist(x[:-2], int(x[-2]), int(x[-1])) >= 0), '1 0 1 1|2 0 1 2|2 0 2 2|2 1 1 2 2 1|5 2 2 3 4 5 2 3|5 2 2 3 4 5 3 4|4 3 1 2 2 3 3 4 4 1')
