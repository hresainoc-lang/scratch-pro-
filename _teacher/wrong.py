"""故意寫錯的「不完備程式」：python3 _teacher/wrong.py
模擬學生常見的漏洞（沒想到負數、0、只有一筆、邊界、重複…）。每一個都必須被測資擋下，否則就是測資不夠。"""
from collections import Counter
from itertools import accumulate, combinations
from math import isqrt
from common import ints, arr, row, yn, prime, pairs

W = []
def w(title, why, f): W.append((title, why, f))
def I(f): return lambda x: f(*ints(x))
def L(f): return lambda x: f(*(lambda a, r: (a, *ints(r)))(*arr(x)))
def big(a, start=0):
    for x in a: start = max(start, x)
    return start
def small(a, start=0):
    for x in a: start = min(start, x)
    return start
def windows(a, k): return [sum(a[i:i + k]) for i in range(len(a) - k + 1)]

for t in ['三數取大', '四數最大值']: w(t, '最大值從 0 開始，全負數會錯', lambda x: big(ints(x)))
w('三數取大', '只比前兩個', I(lambda a, b, c: max(a, b))); w('三數取大', '沒考慮中間最大', I(lambda a, b, c: max(a, c)))
w('三數取大', '一樣大時沒有輸出', I(lambda a, b, c: a if a > b and a > c else b if b > a and b > c else c if c > a and c > b else ''))
w('兩數取大', '一樣大時沒有輸出', I(lambda a, b: a if a > b else b if b > a else '')); w('兩數取大', '用絕對值比', I(lambda a, b: a if abs(a) > abs(b) else b))
w('較大值函式', '最大值從 0 開始', I(lambda a, b: max(a, b, 0)))
w('清單最大值', '最大值從 0 開始', L(big)); w('清單最大值', '漏看最後一項', L(lambda a: max(a[:-1] or a))); w('清單最大值', '漏看第一項', L(lambda a: max(a[1:] or a)))
w('最大與最小', '最大值從 0 開始', L(lambda a: row([big(a), min(a)]))); w('最大與最小', '最小值從 0 開始', L(lambda a: row([max(a), small(a)])))
w('最大與最小', '最小值從 999 開始', L(lambda a: row([max(a), small(a, 999)])))
w('最小值與位置', '最小值從 0 開始', L(lambda a: row([small(a), a.index(min(a)) + 1]))); w('最小值與位置', '取最後一次出現', L(lambda a: row([min(a), len(a) - a[::-1].index(min(a))])))
w('第二大的數', '最大和第二大從 0 開始', L(lambda a: (sorted(set(a) | {0}))[-2])); w('第二大的數', '沒去掉重複', L(lambda a: sorted(a)[-2]))
w('最高分人數', '全部 0 分時人數錯', L(lambda a: row([max(a), a.count(max(a)) if max(a) else 0])))
w('最大連續和', '全負數時輸出 0', L(lambda a: max(0, max(sum(a[i:j]) for i in range(len(a)) for j in range(i + 1, len(a) + 1)))))
w('最大連續和', '只取最大的一個', L(max)); w('最大連續和', '全部加起來', L(sum))
for t in ['固定長度最大和', '連續K天最高業績']:
    w(t, '最大和從 0 開始', L(lambda a, k: big(windows(a, k)))); w(t, '漏掉最後一個視窗', L(lambda a, k: max(windows(a, k)[:-1] or windows(a, k)))); w(t, '只看第一個視窗', L(lambda a, k: windows(a, k)[0]))
w('最省電的時段', '一樣少時取最後', L(lambda a, k: (lambda s: row([len(s) - s[::-1].index(min(s)), min(s)]))(windows(a, k))))
w('絕對值', '直接 a-b', I(lambda a, b: a - b)); w('絕對值', '直接 b-a', I(lambda a, b: b - a)); w('絕對值', '各自取絕對值再減', I(lambda a, b: abs(abs(a) - abs(b))))
w('距離函式', '各自取絕對值再減', I(lambda a, b: abs(abs(a) - abs(b)))); w('棋盤街道距離', '沒取絕對值', I(lambda a, b, c, e: c - a + e - b)); w('棋盤街道距離', '加完才取絕對值', I(lambda a, b, c, e: abs(a - c + b - e)))
w('正數負數或零', '0 當成正數', I(lambda n: 'Positive' if n >= 0 else 'Negative')); w('正數負數或零', '0 當成負數', I(lambda n: 'Positive' if n > 0 else 'Negative'))
for a, b in [(1, 99), (2, 100), (0, 100), (1, 101), (-9999, 100), (1, 9999)]: w('範圍判斷', f'寫成 {a}～{b}', I(lambda n, a=a, b=b: yn(a <= n <= b)))
w('是否及格', '60 分不及格', I(lambda n: 'Pass' if n > 60 else 'Fail')); w('是否及格', '59 分及格', I(lambda n: 'Pass' if n >= 59 else 'Fail'))
for k, c in [(90, 'A'), (80, 'B'), (70, 'C'), (60, 'D')]:
    def g(x, k=k):
        s = int(x[0]); return next((c for v, c in [(90, 'A'), (80, 'B'), (70, 'C'), (60, 'D')] if (s > v if v == k else s >= v)), 'F')
    w('成績等第', f'{k} 分邊界寫成大於', g)
w('閏年判斷', '只看 4', I(lambda y: yn(y % 4 == 0))); w('閏年判斷', '漏掉 400', I(lambda y: yn(y % 4 == 0 and y % 100 != 0))); w('閏年判斷', '只看 400', I(lambda y: yn(y % 400 == 0)))
w('能不能圍成三角形', '只檢查一組', I(lambda a, b, c: yn(a + b > c))); w('能不能圍成三角形', '漏一組', I(lambda a, b, c: yn(a + b > c and b + c > a))); w('能不能圍成三角形', '漏另一組', I(lambda a, b, c: yn(a + b > c and a + c > b))); w('能不能圍成三角形', '漏第三組', I(lambda a, b, c: yn(a + c > b and b + c > a))); w('能不能圍成三角形', '用大於等於', I(lambda a, b, c: yn(2 * max(a, b, c) <= a + b + c)))
w('倍數判斷', '反過來除', I(lambda a, b: yn(b % a == 0)))
for t in ['質數判斷', '判斷質數', '質數函式']: w(t, '1 當成質數', I(lambda n: yn(n == 1 or prime(n)))); w(t, '2 不是質數', I(lambda n: yn(n != 2 and prime(n)))); w(t, '奇數都當質數', I(lambda n: yn(n == 2 or n % 2 == 1 and n > 1))); w(t, '漏掉平方數', I(lambda n: yn(prime(n) or prime(isqrt(n)) and isqrt(n)**2 == n))); w(t, '只試 2、3、5、7', I(lambda n: yn(n > 1 and all(n % p or n == p for p in (2, 3, 5, 7)))))
w('質數個數', '把 1 算進去', I(lambda n: 1 + sum(map(prime, range(n + 1))))); w('質數個數', '不含 N', I(lambda n: sum(map(prime, range(n)))))
w('四捨五入', '無條件捨去', I(lambda a, b: a // b)); w('四捨五入', '無條件進位', I(lambda a, b: -(-a // b))); w('四捨五入', '剛好 .5 捨去', I(lambda a, b: -((b - 2 * a) // (2 * b))))
w('無條件進位', '固定多一艘', I(lambda a, b: a // b + 1)); w('校外教學租車', '固定多一輛', I(lambda a, b: row([a // b + 1, (a // b + 1) * b - a])))
w('三科平均', '無條件捨去', I(lambda *a: sum(a) // 3)); w('平均數', '無條件捨去', L(lambda a: sum(a) // len(a))); w('高於平均的人數', '平均先四捨五入', L(lambda a: sum(x > (2 * sum(a) + len(a)) // (2 * len(a)) for x in a))); w('高於平均的人數', '包含等於', L(lambda a: sum(x * len(a) >= sum(a) for x in a)))
w('只加正數', '加絕對值', L(lambda a: sum(map(abs, a)))); w('只加正數', '全部都加', L(sum)); w('立方', '負數變正', I(lambda n: abs(n)**3)); w('平方', '乘 2', I(lambda n: n * 2)); w('立方', '乘 3', I(lambda n: n * 3))
for t in ['階乘', '階乘函式', '遞迴階乘']: w(t, '從 0 乘起', I(lambda n: 0)); w(t, '少乘一個', I(lambda n: __import__('math').factorial(max(n - 1, 0))))
for t in ['階乘函式', '遞迴階乘']: w(t, '0 階乘輸出 0', I(lambda n: __import__('math').factorial(n) if n else 0))
w('遞迴次方', '0 次方錯', I(lambda a, n: a**n if n else 0)); w('組合數', 'K=0 輸出 0', I(lambda n, k: __import__('math').comb(n, k) if k else 0))
for t in ['數位和', '遞迴數位和']: w(t, '只加兩位', I(lambda n: n % 10 + n // 10 % 10))
w('數根', '只加一次', lambda x: sum(ints(x[0]))); w('數根', '9 的倍數變 0', I(lambda n: n % 9)); w('取十位數字', '直接除以 10', I(lambda n: n // 10)); w('數字反轉', '保留開頭的 0', lambda x: x[0][::-1])
w('迴文判斷', '只比頭尾', lambda x: yn(x[0][0] == x[0][-1])); w('雙指標迴文', '只比頭尾', lambda x: yn(x[0][0] == x[0][-1])); w('迴文數', '只比頭尾', lambda x: yn(x[0][0] == x[0][-1]))
for t in ['是否在清單裡']: w(t, '只比最後一項', L(lambda a, x: yn(a[-1] == x))); w(t, '只比第一項', L(lambda a, x: yn(a[0] == x))); w(t, '漏掉最後一項', L(lambda a, x: yn(x in a[:-1])))
for t in ['線性搜尋', '尋找位置']: w(t, '取最後一次', L(lambda a, x: len(a) - a[::-1].index(x) if x in a else 0)); w(t, '找不到輸出 -1', L(lambda a, x: a.index(x) + 1 if x in a else -1)); w(t, '漏掉最後一項', L(lambda a, x: a.index(x) + 1 if x in a[:-1] else 0))
w('第一個超過標準', '用大於等於', L(lambda a, x: next((i for i, v in enumerate(a, 1) if v >= x), 0))); w('計算出現次數', '找到就停', L(lambda a, x: int(x in a)))
w('讀到0為止', '遇到負數就停', lambda x: sum(ints(x[:next(i for i, v in enumerate(ints(x)) if v <= 0)]))); w('缺考不計', '0 也算人數', lambda x: row([len(x) - 1, sum(ints(x[:-1]))])); w('缺考不計', '把 -1 加進總分', lambda x: row([sum(v not in ('0', '-1') for v in x), sum(ints(x))]))
w('超過目標的次方', '要嚴格大於', I(lambda n: 2**n.bit_length())); w('存錢計畫', '要嚴格超過', I(lambda n: next(k for k in range(1, 999) if k * (k + 1) // 2 > n)))
w('三次登入機會', '只能猜兩次', lambda x: x[1:3].index(x[0]) + 1 if x[0] in x[1:3] else 'Locked'); w('三次登入機會', '取最後猜對的', lambda x: max([i for i in (1, 2, 3) if x[i] == x[0]], default='Locked'))
w('日期拆解', '保留補的 0', lambda x: x[0].split('-')); w('逗號數列求和', '漏掉最後一段', lambda x: sum(ints(x[0].split(',')[:-1]))); w('逗號數列求和', '忽略負號', lambda x: sum(map(abs, ints(x[0].split(','))))); w('用逗號分割', '漏掉最後一段', lambda x: x[0].split(',')[:-1] or [''])
w('序號分組', '剛好整除時多一個減號', lambda x: ''.join(c + ('-' if i % 3 == 2 else '') for i, c in enumerate(x[0]))); w('刪除指定的數', '只刪第一個', lambda x: (lambda a, v: row(a[:a.index(v)] + a[a.index(v) + 1:] if v in a else a))(arr(x)[0], int(x[-1])))
def skipdel(x):
    a, v, i = arr(x)[0], int(x[-1]), 0
    while i < len(a):
        if a[i] == v: a.pop(i)
        i += 1
    return row(a)
w('刪除指定的數', '從前往後刪會跳過', skipdel)
w('凱薩密碼', '超過 z 沒繞回', lambda x: ''.join(chr(ord(c) + int(x[1])) for c in x[0])); w('連續壓縮', '次數只有一位數', lambda x: __import__('re').sub(r'(.)\1*', lambda m: m[1] + str(len(m[0]))[-1], x[0])); w('字母重組', '只看有沒有出現', lambda x: yn(set(x[0]) == set(x[1]))); w('字母重組', '只看長度', lambda x: yn(len(x[0]) == len(x[1]))); w('字母重組', '不看長度', lambda x: yn(not Counter(x[0]) - Counter(x[1])))
w('子字串出現次數', '沒算重疊', lambda x: x[0].count(x[1])); w('最常出現的字母', '同次數取後面', lambda x: (lambda c: f'{c} {x[0].count(c)}')(max(list(dict.fromkeys(x[0]))[::-1], key=x[0].count)))
w('眾數', '同次數取較大', L(lambda a: max(sorted(set(a), reverse=True), key=a.count))); w('班長選舉', '同票取較大', lambda x: (lambda a: row([max(sorted(set(a), reverse=True), key=a.count), max(map(a.count, a))]))(ints(x[2:])))
w('最大公因數', '試到較小數減 1', I(lambda a, b: max([i for i in range(1, min(a, b)) if a % i == b % i == 0], default=1))); w('最小公倍數', '直接相乘', I(lambda a, b: a * b)); w('質因數分解', '重複的只寫一次', I(lambda n: row(p for p in range(2, n + 1) if n % p == 0 and prime(p))))
w('區間倍數個數', '左端沒減 1', I(lambda a, b, k: b // k - a // k)); w('2的次方判斷', '只看偶數', I(lambda n: yn(n % 2 == 0))); w('2的次方判斷', '1 判成 No', I(lambda n: yn(n > 1 and n & n - 1 == 0))); w('互斥或', '直接相加', I(lambda a, b: a + b)); w('互斥或', '做成 OR', I(lambda a, b: a | b))
w('一段的總和', '漏掉第 L 項', L(lambda a, l, r: sum(a[l:r]))); w('平衡位置', '包含自己', L(lambda a: next((i + 1 for i in range(len(a)) if sum(a[:i + 1]) == sum(a[i + 1:])), 0))); w('平衡位置', '沒看頭尾', L(lambda a: next((i + 1 for i in range(1, len(a) - 1) if sum(a[:i]) == sum(a[i + 1:])), 0)))
def bubble(a, k):
    for _ in range(k):
        for i in range(len(a) - 1):
            if a[i] > a[i + 1]: a[i], a[i + 1] = a[i + 1], a[i]
    return row(a)
w('由小到大排序', '只跑一輪', L(lambda a: bubble(a, 1))); w('由小到大排序', '少跑一輪', L(lambda a: bubble(a, len(a) - 2))); w('由小到大排序', '負數用絕對值排', L(lambda a: row(sorted(a, key=abs)))); w('由小到大排序', '去掉重複', L(lambda a: row(sorted(set(a))))); w('由大到小排序', '去掉重複', L(lambda a: row(sorted(set(a), reverse=True))))
w('最接近的兩數', '只比原本相鄰的', L(lambda a: min(abs(x - y) for x, y in zip(a, a[1:])))); w('最接近的兩數', '最小差從 999 開始', L(lambda a: min(999, min(abs(x - y) for x, y in combinations(a, 2))))); w('中位數', '沒有排序', L(lambda a: a[len(a) // 2])); w('逆序對', '相等也算', L(lambda a: sum(x >= y for x, y in combinations(a, 2))))
w('成績排行榜', '同分時後輸入的在前', lambda x: [' '.join(p) for p in sorted(pairs(x[1:])[::-1], key=lambda p: -int(p[1]))])
w('小括號配對', '只數個數', lambda x: yn(x[0].count('(') == x[0].count(')'))); w('小括號配對', '最後沒檢查剩下的', lambda x: yn(min(accumulate(1 if c == '(' else -1 for c in x[0])) >= 0)); w('多種括號配對', '只數個數', lambda x: yn(all(x[0].count(a) == x[0].count(b) for a, b in ('()', '[]', '{}'))))
w('最長連續1', '只在讀到 0 時更新', lambda x: max(map(len, x[0].split('0')[:-1]), default=0)); w('紅綠燈時間', '第 30 秒還是綠燈', I(lambda t: 'Green' if t % 60 <= 30 else 'Yellow' if t % 60 < 35 else 'Red')); w('紅綠燈時間', '沒有循環', I(lambda t: 'Green' if t < 30 else 'Yellow' if t < 35 else 'Red'))
w('自動販賣機', '剛好 15 不出貨', L(lambda a: (lambda s: row([(s - 1) // 15, s - (s - 1) // 15 * 15]))(sum(a)))); w('機器人轉向', '只看左右差', lambda x: 'N' if x[0].count('L') == x[0].count('R') else 'E')
w('兩數之和', '同一個數用兩次', L(lambda a, s: yn(any(x + y == s for x in a for y in a)))); w('兩數之和', '只看相鄰', L(lambda a, s: yn(any(x + y == s for x, y in zip(a, a[1:]))))); w('刪一字變迴文', '只看原字串', lambda x: yn(x[0] == x[0][::-1])); w('把零移到最後', '順便排序', L(lambda a: row(sorted(v for v in a if v) + [0] * a.count(0)))); w('把零移到最後', '只留正數', L(lambda a: row([v for v in a if v > 0] + [0] * sum(v <= 0 for v in a))))
w('達標的最短區間', '要嚴格超過', L(lambda a, s: min((j - i for i in range(len(a)) for j in range(i + 1, len(a) + 1) if sum(a[i:j]) > s), default=0)))
for t in ['整數平方根']: w(t, '四捨五入', I(lambda n: round(n**.5))); w(t, '完全平方數少 1', I(lambda n: isqrt(max(n - 1, 0))))
w('整數立方根', '用小數次方', I(lambda n: int(n**(1 / 3)))); w('最接近的數', '一樣近取較大', L(lambda a, x: min(a, key=lambda v: (abs(v - x), -v)))); w('最接近的數', '只看左邊', L(lambda a, x: max([v for v in a if v <= x], default=a[0])))
w('最少硬幣數進階', '用貪婪', lambda x: (lambda a, t: (lambda r: r)(greedy(a, t)))(*(lambda a, r: (a, int(r[0])))(*arr(x))))
def greedy(a, t):
    k = 0
    for c in sorted(a, reverse=True): k += t // c; t %= c
    return -1 if t else k
def by(key):
    def f(x):
        end = k = 0
        for s, e in sorted(pairs(ints(x[1:])), key=key):
            if s >= end: end = e; k += 1
        return k
    return f
w('最多活動數', '依開始時間選', by(lambda p: p[0])); w('最多活動數', '選最短的', by(lambda p: p[1] - p[0])); w('不相鄰取數', '只比奇數項與偶數項', L(lambda a: max(sum(a[::2]), sum(a[1::2])))); w('最長遞增子序列', '可以相等', L(lambda a: (lambda f: max(f))([f for f in lnds(a)]))); w('最長遞增子序列', '只看連續', L(lambda a: max(map(len, runs(a)))))
def lnds(a):
    f = []
    for i, x in enumerate(a): f.append(1 + max([f[j] for j in range(i) if a[j] <= x], default=0))
    return f
def runs(a):
    r = [[a[0]]]
    for x in a[1:]:
        if x > r[-1][-1]: r[-1].append(x)
        else: r.append([x])
    return r
w('多次買賣股票', '只買賣一次', L(lambda a: max([0] + [y - x for x, y in combinations(a, 2)]))); w('分配餅乾', '沒有排序', lambda x: (lambda a, b: sum(p <= q for p, q in zip(a, b)))(arr(x)[0], arr(arr(x)[1])[0])); w('兩個櫃台', '沒有排序', L(lambda a: (lambda: sum(list(accumulate(a[::2])) + list(accumulate(a[1::2]))))()))
w('島嶼數量', '數陸地格數', lambda x: ''.join(x[2:]).count('1')); w('最短行車距離', '只看直達道路', lambda x: next((z for u, v, z in pairs(ints(x[2:]), 3) if {u, v} == {1, int(x[0])}), -1)); w('最大的轉運站', '一樣多取較大', lambda x: (lambda c, n: (lambda k: row([k, c[k]]))(max(range(n, 0, -1), key=lambda i: c[i])))(Counter(ints(x[2:])), int(x[0])))

def main():
    import build_cases, demos, build, wrong_main
    sol = {p.get('key', p['title']): p for _, _, ps in build_cases.groups() for p in ps}
    miss, cache, all_ = [], {}, W + wrong_main.W
    for title, why, f in all_:
        p = sol.get(title) or dict(title=title, ex=[], solve=demos.SOLVE[title])
        cs = cache.get(title) or cache.setdefault(title, build_cases.cases(p)); caught = 0
        for i, o in cs:
            try: caught += build.answer(dict(solve=f), ' '.join(i)) != o
            except Exception: caught += 1  # 當掉也算沒過
        if caught < 1: miss.append(f'{title}：{why}')
    print(len(all_), '個不完備程式，涵蓋', len({t for t, *_ in all_}), '題，沒擋下', len(miss)); print('\n'.join(miss))
    return not miss

if __name__ == '__main__': raise SystemExit(not main())
