"""主系列（老師題庫）S1～S4 的不完備程式，由 wrong.py 一起檢查。寫法：w(題名, 錯在哪裡, 程式)。"""
from itertools import accumulate, combinations
from math import comb, factorial, gcd, isqrt, prod

from common import ints, arr, row, prime, pairs
from main_cases import I, L, MAIN, ABC, y, windows, leap, aliquot, digits, streak, base, bfs, adj, gc, isles, cells, grid, worst, path, split2, okp, ispal, bag, nth, orx, pre, span

W = []
def w(title, why, f): assert title in MAIN, title; W.append(('主:' + title, why, f))
def first(x): return x[0]
def big(a, s=0): return max([s, *a])
def small(a, s=0): return min([s, *a])
def no(a): return lambda x: a   # 永遠輸出同一個答案
def cut_last(title, why='漏掉最後一個數'): w(title, why, lambda x: MAIN[title]([str(int(x[0]) - 1), *x[1:-1]]) if int(x[0]) > 1 else MAIN[title](x))
def cut_first(title): w(title, '漏掉第一個數', lambda x: MAIN[title]([str(int(x[0]) - 1), *x[2:]]) if int(x[0]) > 1 else MAIN[title](x))
def not_neg(title): w(title, '負數當成 0', lambda x: MAIN[title]([str(max(0, int(t))) if t.lstrip('-').isdigit() else t for t in x]))
def only_abs(title): w(title, '忽略負號', lambda x: MAIN[title]([t.lstrip('-') for t in x]))

# 會輸出固定幾種答案的題目：永遠答同一種都不行
for t, outs in {'奇偶判斷': '偶數 奇數', '正負零': '正數 負數 零', '閏年判斷': 'yes no', '成績等第': 'A B C D E', '能否組成三角形': 'yes no', '字典序比較': 'equal first second', '前綴判斷': 'yes no', '後綴判斷': 'yes no', '質數判斷': 'yes no', '完美數判斷': 'yes no',
                '盈數、完美數或虧數': '盈數 完美數 虧數', '迴文數': 'yes no', '阿姆斯壯數': 'yes no', '迴文判斷': 'yes no', '不分大小寫的迴文': 'yes no', '質數判斷函式': 'yes no', '線性搜尋': 'yes no', '是否為 2 的冪': 'yes no', '全部為真': 'yes no', '恰好一個為真': 'yes no',
                '第 k 個位元': '0 1', '總和是否為正': 'yes no', '是否為重新排列': 'yes no', '括號是否配對': 'yes no', '連續三個 1': 'yes no', '括號檢查（堆疊）': 'yes no', '兩數之和（雙指標）': 'yes no', '二分搜尋（是否存在）': 'yes no', '首尾配對能否達標': 'yes no', '子集和是否可達': 'yes no',
                '圖是否連通': 'yes no', '二分圖判斷': 'yes no', '指定兩點是否相通': 'yes no', '紅綠燈循環': 'R G Y'}.items():
    for o in outs.split(): w(t, f'永遠輸出 {o}', no(o))
# 清單題：少讀一個、負數處理錯
for t in ['清單總和', '清單最大值', '清單最小值', '偶數個數', '全距（最大減最小）', '高於平均的個數', '最大值與最小值', '奇數總和', '最大值出現幾次', '清單反轉', '清單排序', '第二大的值', '第二小的值', '排序並去除重複', '偶數總和', '最大值位置', '最大的偶數', '全部為真', '恰好一個為真',
          '建立前綴和', '總和是否為正', '平衡點', '帳戶最高餘額', '由前綴和還原', '氣泡排序（遞增）', '由大到小排序', '依絕對值排序', '氣泡排序的交換次數', '依個位數排序', '偶數在前、奇數在後', '最長連續遞增段', '自動販賣機', '眾數', '最長連續正數段', '排隊打水', '最少總完成時間', '多筆找零的硬幣總數',
          '最長遞增子序列', '最大連續子陣列和', '不相鄰取數']: cut_last(t); cut_first(t)
for t in ['清單總和', '清單最大值', '清單最小值', '全距（最大減最小）', '去掉最高與最低分', '最大值與最小值', '奇數總和', '讀到 0 為止的最大值', '清單排序', '第二大的值', '第二小的值', '偶數總和', '最大值位置', '介於兩數之間的個數', '最接近目標的數', '最大的偶數', '建立前綴和', '區間和查詢', '最大區間和（固定長度）',
          '和為定值的區間數', '總和是否為正', '平衡點', '帳戶最高餘額', '累計首次達標', '依絕對值排序', '最長連續遞增段', '最大連續 K 項和', '最小連續 K 項和', '最大連續 K 項的起點', '兩數之和（雙指標）', '最大連續子陣列和', '最大路徑和', '加倍', '攝氏轉華氏', '兩數的距離', '兩數最大', '三數最大', '三數最小',
          'a 到 b 的總和', '次方', '等比數列總和', '遞迴次方', '曼哈頓距離', '電梯樓層', '矩陣對角線和', '兩條對角線的和', '每一直行的總和', '逗號資料加總']:
    if t != '逗號資料加總': not_neg(t)
    if t not in ('依絕對值排序',): (only_abs(t) if t != '逗號資料加總' else w(t, '忽略負號', lambda x: MAIN['逗號資料加總']([x[0].replace('-', '')])))

# ---- S1 ----
w('時分轉秒', '小時當 60 秒', I(lambda h, m: h * 60 + m * 60)); w('時分轉秒', '分鐘沒換算', I(lambda h, m: h * 3600 + m)); w('長方形周長', '算成面積', I(lambda a, b: a * b)); w('長方形周長', '括號錯：2×w+h', I(lambda a, b: 2 * a + b))
w('應找的錢', '沒乘數量', I(lambda p, u, n: p - u)); w('計程車車資', '全部相乘', I(lambda b, k, d: (b + k) * d)); w('正方體表面積與體積', '順序相反', I(lambda a: row([a**3, 6 * a * a]))); w('正方體表面積與體積', '只算四面', I(lambda a: row([4 * a * a, a**3])))
w('攝氏轉華氏', '先除再捨去', I(lambda c: c // 5 * 9 + 23)); w('加倍', '平方', I(lambda n: n * n)); w('整數商', '四捨五入', I(lambda a, b: (2 * a + b) // (2 * b))); w('整數商', '無條件進位', I(lambda a, b: -(-a // b)))
w('十位數字', '只除以 10', I(lambda n: n // 10)); w('百位數字', '只除以 100', I(lambda n: n // 100)); w('百位數字', '取十位', I(lambda n: n // 10 % 10)); w('個位數字', '不到 10 輸出 0', I(lambda n: n % 10 if n > 9 else 0)); w('絕對值', '直接加負號', I(lambda n: -n)); w('絕對值', '原樣輸出', I(lambda n: n))
w('三位數反轉', '保留開頭的 0', lambda x: x[0][::-1]); w('兩數的距離', '直接 a-b', I(lambda a, b: a - b)); w('兩數的距離', '直接 b-a', I(lambda a, b: b - a)); w('兩數的距離', '各自取絕對值再減', I(lambda a, b: abs(abs(a) - abs(b))))
w('幾點鐘', '只減一次 24', I(lambda h, k: h + k - 24 if h + k >= 24 else h + k)); w('幾點鐘', '出現 24 點', I(lambda h, k: (h + k) % 24 or 24)); w('幾點鐘', '用 12 小時制', I(lambda h, k: (h + k) % 12)); w('分糖果（商與餘數）', '順序相反', I(lambda a, b: row([a % b, a // b])))
w('正負零', '0 當成正數', I(lambda n: '正數' if n >= 0 else '負數')); w('正負零', '0 當成負數', I(lambda n: '正數' if n > 0 else '負數')); w('奇偶判斷', '負奇數判錯', I(lambda n: '奇數' if n > 0 and n % 2 else '偶數'))
w('兩數最大', '一樣大沒輸出', I(lambda a, b: a if a > b else b if b > a else '')); w('三數最大', '只比前兩個', I(lambda a, b, c: max(a, b))); w('三數最大', '只比頭尾', I(lambda a, b, c: max(a, c))); w('三數最大', '從 0 開始比', I(lambda *a: big(a)))
w('三數最大', '一樣大沒輸出', I(lambda a, b, c: a if a > b and a > c else b if b > a and b > c else c if c > a and c > b else '')); w('三數最小', '一樣小沒輸出', I(lambda a, b, c: a if a < b and a < c else b if b < a and b < c else c if c < a and c < b else '')); w('三數最小', '從 0 開始比', I(lambda *a: small(a)))
w('閏年判斷', '只看 4', I(lambda n: y(n % 4 == 0))); w('閏年判斷', '漏掉 400', I(lambda n: y(n % 4 == 0 and n % 100))); w('閏年判斷', '只看 400', I(lambda n: y(n % 400 == 0)))
LV = [(90, 'A'), (80, 'B'), (70, 'C'), (60, 'D')]
for k, _ in LV: w('成績等第', f'{k} 分邊界寫成大於', I(lambda s, k=k: next((c for v, c in LV if (s > v if v == k else s >= v)), 'E')))
w('Fizz Buzz', '先判斷 3', I(lambda n: 'Fizz' if n % 3 == 0 else 'Buzz' if n % 5 == 0 else n)); w('Fizz Buzz', '5 的倍數沒輸出', I(lambda n: 'FizzBuzz' if n % 15 == 0 else 'Fizz' if n % 3 == 0 else n)); w('Fizz Buzz', '輸出兩次', I(lambda n: 'Fizz' * (n % 3 == 0) + 'Buzz' * (n % 5 == 0)))
w('能否組成三角形', '只檢查一組', I(lambda a, b, c: y(a + b > c))); w('能否組成三角形', '漏一組', I(lambda a, b, c: y(a + b > c and b + c > a))); w('能否組成三角形', '漏另一組', I(lambda a, b, c: y(a + b > c and a + c > b))); w('能否組成三角形', '漏第三組', I(lambda a, b, c: y(a + c > b and b + c > a))); w('能否組成三角形', '用大於等於', I(lambda a, b, c: y(2 * max(a, b, c) <= a + b + c)))
def days(n, m, lp=leap, big_=(1, 3, 5, 7, 8, 10, 12)): return 28 + lp(n) if m == 2 else 31 if m in big_ else 30
w('這個月有幾天', '閏年只看 4', I(lambda n, m: days(n, m, lambda n: n % 4 == 0))); w('這個月有幾天', '漏掉 400', I(lambda n, m: days(n, m, lambda n: n % 4 == 0 and n % 100 != 0))); w('這個月有幾天', '二月固定 28', I(lambda n, m: days(n, m, lambda n: 0))); w('這個月有幾天', '單數月都 31', I(lambda n, m: days(n, m, leap, (1, 3, 5, 7, 9, 11))))
for m in (1, 3, 5, 7, 8, 10, 12): w('這個月有幾天', f'{m} 月當成 30 天', I(lambda n, k, m=m: 30 if k == m else days(n, k)))
w('1 到 N 的總和', '少加 N', I(lambda n: n * (n - 1) // 2)); w('階乘', '從 0 乘起', no('0')); w('階乘', '少乘一個', I(lambda n: factorial(n - 1))); w('次方', '0 次方輸出底數', I(lambda m, n: m**n if n else m)); w('次方', '底數乘次數', I(lambda m, n: m * n)); w('次方', '多乘一次', I(lambda m, n: m**(n + 1)))
w('偶數和', '少加 N', I(lambda n: sum(range(2, n, 2)))); w('奇數和', '少加 N', I(lambda n: sum(range(1, n, 2)))); w('倍數計數', '加起來', I(lambda n: sum(range(3, n + 1, 3)))); w('倍數計數', '不含 N', I(lambda n: (n - 1) // 3)); w('a 到 b 的總和', '少加 b', I(lambda a, b: sum(range(a, b)))); w('a 到 b 的總和', '從 1 加起', I(lambda a, b: sum(range(1, b + 1))))
w('3 或 5 的倍數總和', '15 的倍數加兩次', I(lambda n: sum(range(0, n + 1, 3)) + sum(range(0, n + 1, 5)))); w('3 或 5 的倍數總和', '只加同時是兩者的', I(lambda n: sum(range(0, n + 1, 15)))); w('3 或 5 的倍數總和', '不含 N', I(lambda n: sum(i for i in range(n) if i % 3 == 0 or i % 5 == 0))); w('平方和', '加完再平方', I(lambda n: (n * (n + 1) // 2) ** 2)); w('平方和', '少加 N', I(lambda n: sum(i * i for i in range(n))))
w('等比數列總和', '少一項', I(lambda a, r, n: sum(a * r**k for k in range(n - 1)))); w('等比數列總和', '公比 1 時除以 0', I(lambda a, r, n: a * (r**n - 1) // (r - 1))); w('等比數列總和', '只輸出最後一項', I(lambda a, r, n: a * r ** (n - 1)))
w('字串串接', '當成數字相加', lambda x: int(x[0]) + int(x[1]) if (x[0] + x[1]).isdigit() else x[0] + x[1]); w('字串串接', '順序相反', lambda x: x[1] + x[0]); w('重複字串', '多接一次', lambda x: x[0] * (int(x[1]) + 1)); w('計算字母 a', '只看有沒有', lambda x: int('a' in x[0])); w('計算字母 a', '漏看最後一字', lambda x: x[0][:-1].count('a')); w('計算字母 a', '漏看第一字', lambda x: x[0][1:].count('a'))
w('取最後一個字元', '取倒數第二個', lambda x: x[0][-2:][0]); w('首尾字元', '只有一字時只輸出一次', lambda x: x[0] if len(x[0]) == 1 else x[0][0] + x[0][-1]); w('密碼遮蔽', '固定 6 個星號', no('******')); w('比較長的字串', '一樣長取第二個', lambda x: x[0] if len(x[0]) > len(x[1]) else x[1]); w('比較長的字串', '用字典順序比', lambda x: max(x)); w('刪除字母 a', '只刪第一個', lambda x: x[0].replace('a', '', 1))
w('去掉最高與最低分', '最高分全部去掉', L(lambda a: sum(v for v in a if min(a) < v < max(a)))); w('去掉最高與最低分', '只去掉最高', L(lambda a: sum(a) - max(a))); w('去掉最高與最低分', '最低從 0 開始', L(lambda a: sum(a) - max(a) - small(a)))
w('高於平均的個數', '包含等於', L(lambda a: sum(v * len(a) >= sum(a) for v in a))); w('高於平均的個數', '平均無條件進位', L(lambda a: sum(v > -(-sum(a) // len(a)) for v in a))); w('奇數總和', '數個數', L(lambda a: sum(v % 2 for v in a))); w('奇數總和', '漏掉負奇數', L(lambda a: sum(v for v in a if v > 0 and v % 2)))
w('最大值出現幾次', '最大值從 0 開始', L(lambda a: a.count(big(a)))); w('最大值出現幾次', '永遠 1 次', no('1')); w('偶數個數', '0 不算偶數', L(lambda a: sum(v % 2 == 0 and v != 0 for v in a))); w('清單最小值', '從 0 開始', L(small)); w('清單最小值', '從 999 開始', L(lambda a: small(a, 999)))
w('累加到超過門檻', '達到就停', I(lambda t, s: -(-t // s))); w('對半到 1 的步數', '1 也算一步', I(int.bit_length)); w('第一個平方超過 N', '等於也算', I(lambda n: isqrt(max(n - 1, 0)) + (n > 0))); w('讀到 0 為止求和', '遇到負數就停', lambda x: sum(ints(x[:next((i for i, t in enumerate(x) if int(t) <= 0))]))); w('讀到 0 為止的最大值', '把 0 也算進去', lambda x: max(ints(x)))
w('冰雹數列步數', '把開頭也算一步', lambda x: MAIN['冰雹數列步數'](x) + 1); w('冰雹數列最高點', '沒算開頭的 n', lambda x: (lambda h: max(h[1:] or [1]))(__import__('main_cases').hail(int(x[0])))); w('存錢達標', '要超過才停', I(lambda t: MAIN['存錢達標']([str(t + 1)]))); w('猜數字次數', '沒算猜中那次', lambda x: x[1:].index(x[0])); w('2 的次方超過 N', '等於就停', I(lambda n: (n - 1).bit_length() if n else 0))
w('取子字串', '多取一個字', lambda x: x[0][int(x[1]):int(x[2]) + 1]); w('取子字串', '從 1 開始算', lambda x: x[0][max(0, int(x[1]) - 1):int(x[2])]); w('字典序比較', '用長度比', lambda x: 'equal' if len(x[0]) == len(x[1]) else 'first' if len(x[0]) < len(x[1]) else 'second'); w('字典序比較', '只比第一個字', lambda x: 'equal' if x[0][0] == x[1][0] else 'first' if x[0] < x[1] else 'second')
w('取第 k 段', '從 0 開始算', lambda x: (x[0].split(',') + [''])[int(x[1])]); w('取第 k 段', '取第 k 個字', lambda x: x[0][int(x[1]) - 1]); w('前綴判斷', '只看有沒有出現', lambda x: y(x[1] in x[0])); w('前綴判斷', '只比第一個字', lambda x: y(x[0][0] == x[1][0])); w('後綴判斷', '只看有沒有出現', lambda x: y(x[1] in x[0])); w('後綴判斷', '只比最後一字', lambda x: y(x[0][-1] == x[1][-1])); w('前綴判斷', '比較短的長度', lambda x: y(x[0].startswith(x[1]) or x[1].startswith(x[0]))); w('後綴判斷', '反過來也算', lambda x: y(x[0].endswith(x[1]) or x[1].endswith(x[0])))
w('計算單字數', '數空白', lambda x: len(x) - 1); w('逗號資料加總', '只加頭尾', lambda x: (lambda v: v[0] + v[-1])(ints(x[0].split(',')))); w('最長的單字', '一樣長取最後', lambda x: max(x[::-1], key=len)); w('最長的單字', '取第一個', first); w('最長的單字', '取最後一個', lambda x: x[-1]); w('最長的單字', '只輸出長度', lambda x: max(map(len, x)))
w('號碼遮罩', '多遮一個', lambda x: x[0][:int(x[1])] + '*' * (len(x[0]) - int(x[1]) + 1)); w('號碼遮罩', '遮前面', lambda x: '*' * int(x[1]) + x[0][int(x[1]):]); w('首字母縮寫', '取最後的字母', lambda x: ''.join(v[-1] for v in x)); w('首字母縮寫', '只取前三個', lambda x: ''.join(v[0] for v in x[:3]))
w('插入元素', '位置從 1 開始', L(lambda a, p, v: row(a[:max(p - 1, 0)] + [v] + a[max(p - 1, 0):]))); w('插入元素', '蓋掉原本的數', L(lambda a, p, v: row(a[:p] + [v] + a[p + 1:]))); w('刪除指定值', '只刪第一個', L(lambda a, v: orx((lambda b: (v in b and b.remove(v), b)[1])(a[:]), 'empty'))); w('刪除指定值', '邊走邊刪會跳過', L(lambda a, v: orx([z for i, z in enumerate(a) if z != v or i and a[i - 1] == v and (i < 2 or a[i - 2] != v)], 'empty')))
w('刪除指定值', '沒輸出 empty', L(lambda a, v: row(z for z in a if z != v))); w('刪除指定位置', '位置從 1 開始', L(lambda a, p: orx(a[:max(p - 1, 0)] + a[max(p - 1, 0) + 1:], 'empty'))); w('刪除指定位置', '把同樣的值都刪掉', L(lambda a, p: orx([z for z in a if z != a[p]], 'empty'))); w('刪除指定位置', '沒輸出 empty', L(lambda a, p: row(a[:p] + a[p + 1:])))
w('第二大的值', '沒去掉重複', L(lambda a: sorted(a)[-2] if len(a) > 1 else 'none')); w('第二大的值', '從 0 開始比', L(lambda a: nth(a + [0], 1, True))); w('第二小的值', '沒去掉重複', L(lambda a: sorted(a)[1] if len(a) > 1 else 'none')); w('排序並去除重複', '只排序', L(lambda a: row(sorted(a)))); w('排序並去除重複', '重複的全刪', L(lambda a: row(z for z in sorted(a) if a.count(z) == 1)))
for t in ['清單排序', '氣泡排序（遞增）', '排序並去除重複']: w(t, '當成文字排序', L(lambda a, t=t: row(sorted(set(a) if '重複' in t else a, key=str))))
w('氣泡排序（遞增）', '只跑一輪', L(lambda a: row(bubble(a, 1)))); w('氣泡排序（遞增）', '少跑一輪', L(lambda a: row(bubble(a, max(0, len(a) - 2)))))
def bubble(a, k):
    a = a[:]
    for _ in range(k):
        for j in range(len(a) - 1):
            if a[j] > a[j + 1]: a[j], a[j + 1] = a[j + 1], a[j]
    return a
w('合併兩個清單並排序', '沒有排序', lambda x: row(sum(split2(x), []))); w('合併兩個清單並排序', '去掉重複', lambda x: row(sorted(set(sum(split2(x), []))))); w('合併兩個遞增清單（雙指標）', '沒接上剩下的', lambda x: (lambda a, b: row(sorted(z for z in a + b if z <= min(a[-1], b[-1]))))(*split2(x))); w('合併兩個遞增清單（雙指標）', '直接相接', lambda x: row(sum(split2(x), []))); w('合併兩個遞增清單（雙指標）', '去掉重複', lambda x: row(sorted(set(sum(split2(x), [])))))
w('插入後保持遞增', '都放最後', L(lambda a, v: row(a + [v]))); w('插入後保持遞增', '比全部大時沒放', L(lambda a, v: row(sorted(a + [v]) if v <= a[-1] else a)))
# ---- S2 ----
for t in ['最大公因數', '最大公因數函式', '遞迴最大公因數']: w(t, '輸出較小的數', I(min)); w(t, '永遠是 1', no('1')); w(t, '只做一次餘數', I(lambda a, b: a % b or b))
for t in ['最小公倍數', '最小公倍數（用 gcd 函式）']: w(t, '直接相乘', I(lambda a, b: a * b)); w(t, '輸出較大的數', I(max))
for t in ['質數判斷', '質數判斷函式']: w(t, '1 當成質數', I(lambda n: y(n == 1 or prime(n)))); w(t, '2 不是質數', I(lambda n: y(n != 2 and prime(n)))); w(t, '奇數都當質數', I(lambda n: y(n == 2 or n % 2 and n > 1))); w(t, '漏掉平方數', I(lambda n: y(prime(n) or prime(isqrt(n)) and isqrt(n)**2 == n))); w(t, '只試 2、3、5、7', I(lambda n: y(n > 1 and all(n % p or n == p for p in (2, 3, 5, 7)))))
w('因數個數', '平方根算兩次', I(lambda n: sum(2 for i in range(1, isqrt(n) + 1) if n % i == 0))); w('因數個數', '漏掉自己', lambda x: MAIN['因數個數'](x) - 1); w('因數個數', '漏掉 1', lambda x: MAIN['因數個數'](x) - 1); w('完美數判斷', '1 當成完美數', I(lambda n: y(n == 1 or aliquot(n) == n))); w('完美數判斷', '總和大於等於', I(lambda n: y(aliquot(n) >= n))); w('完美數判斷', '只認得 6 和 28', I(lambda n: y(n in (6, 28))))
w('盈數、完美數或虧數', '把自己算進去', I(lambda n: '盈數' if aliquot(n) + n > n else '虧數')); w('約分', '沒約分', lambda x: x[0] + '/' + x[1]); w('約分', '分母 1 省略', I(lambda a, b: a // b if a % b == 0 else f'{a // gcd(a, b)}/{b // gcd(a, b)}')); w('約分', '只除以 2', I(lambda a, b: f'{a // 2}/{b // 2}' if a % 2 == b % 2 == 0 else f'{a}/{b}'))
w('三個數的最小公倍數', '直接相乘', I(lambda a, b, c: a * b * c)); w('三個數的最小公倍數', '相乘除以三數公因數', I(lambda a, b, c: a * b * c // gcd(a, b, c))); w('三個數的最小公倍數', '取最大', I(max)); w('下一個質數', '包含 n 自己', I(lambda n: n if prime(n) else MAIN['下一個質數']([str(n)]))); w('下一個質數', '只找奇數', I(lambda n: MAIN['下一個質數']([str(max(n, 2))]))); w('下一個質數', '輸出 n+2', I(lambda n: n + 2))
w('兩數的公因數個數', '輸出最大公因數', I(gcd)); w('兩數的公因數個數', '漏掉 1', lambda x: MAIN['兩數的公因數個數'](x) - 1)
for t in ['各位數字和', '遞迴數字和']: w(t, '只加兩位', I(lambda n: n % 10 + n // 10 % 10)); w(t, '漏掉最高位', I(lambda n: sum(digits(n)[1:]) if n > 9 else n))
w('數位根', '只加一次', lambda x: sum(ints(x[0]))); w('數位根', '只加兩次', lambda x: sum(ints(str(sum(ints(x[0])))))); w('數位根', '9 的倍數變 0', I(lambda n: n % 9)); w('位數個數', '10 的次方少一位', I(lambda n: len(str(n - 1)) if n > 1 else 1)); w('反轉數字', '保留開頭的 0', lambda x: x[0][::-1])
for t in ['十進位轉二進位', '遞迴轉二進位']: w(t, '順序相反', I(lambda n: f'{n:b}'[::-1])); w(t, '少最高位', I(lambda n: f'{n:b}'[1:] or n))
w('遞迴轉二進位', '0 沒輸出', I(lambda n: f'{n:b}' if n else '')); w('十進位轉 b 進位', '0 沒輸出', I(lambda n, b: base(n, b) if n else '')); w('十進位轉 b 進位', '永遠二進位', I(lambda n, b: f'{n:b}')); w('十進位轉 b 進位', '順序相反', I(lambda n, b: base(n, b)[::-1])); w('迴文數', '只比頭尾', lambda x: y(x[0][0] == x[0][-1]))
for t in ['二進位中1的個數', '二進位中 1 的個數']: w(t, '數十進位的 1', lambda x: x[0].count('1')); w(t, '數 0 的個數', I(lambda n: f'{n:b}'.count('0'))); w(t, '位數', I(int.bit_length))
w('阿姆斯壯數', '永遠用 3 次方', I(lambda n: y(sum(d**3 for d in digits(n)) == n))); w('阿姆斯壯數', '一位數不算', I(lambda n: y(n > 9 and sum(d ** len(str(n)) for d in digits(n)) == n))); w('各位數字乘積', '跳過 0', I(lambda n: prod(d or 1 for d in digits(n)))); w('各位數字乘積', '從 0 乘起', no('0')); w('各位數字乘積', '用加的', I(lambda n: sum(digits(n))))
w('質數個數', '把 1 算進去', I(lambda n: 1 + len(span(1, n)))); w('質數個數', '不含 N', I(lambda n: len(span(1, n - 1)))); w('質數總和', '把 1 算進去', I(lambda n: 1 + sum(span(1, n)))); w('質數總和', '不含 N', I(lambda n: sum(span(1, n - 1)))); w('質數總和', '數個數', I(lambda n: len(span(1, n)))); w('完全平方數個數', '不含 N', I(lambda n: isqrt(n - 1))); w('乘法表某列之和', '乘到 10', I(lambda n: 55 * n)); w('印星號', '少一個', I(lambda n: '*' * (n - 1)))
w('乘法表中的偶數', '以為一半是偶數', I(lambda n: n * n // 2)); w('乘法表中的偶數', '不重複計算', I(lambda n: sum(i * j % 2 == 0 for i in range(1, n + 1) for j in range(i, n + 1)))); w('乘法表總和', '只加一半', I(lambda n: sum(i * j for i in range(1, n + 1) for j in range(i, n + 1)))); w('乘法表總和', '只加到 9', I(lambda n: (min(n, 9) * (min(n, 9) + 1) // 2) ** 2))
w('區間內的質數', '1 當成質數', I(lambda a, b: orx([n for n in range(a, b + 1) if n == 1 or prime(n)], 'none'))); w('區間內的質數', '不含 b', I(lambda a, b: orx(span(a, b - 1), 'none'))); w('區間內的質數', '不含 a', I(lambda a, b: orx(span(a + 1, b), 'none'))); w('區間內的質數', '沒輸出 none', I(lambda a, b: row(span(a, b)))); w('區間質數個數（用質數函式）', '1 當成質數', I(lambda a, b: len(span(a, b)) + (a == 1))); w('區間質數個數（用質數函式）', '不含 b', I(lambda a, b: len(span(a, b - 1)))); w('區間質數個數（用質數函式）', '不含 a', I(lambda a, b: len(span(a + 1, b))))
w('孿生質數', 'p+2 超過 N 也算', I(lambda n: sum(prime(p + 2) for p in span(1, n)))); w('孿生質數', '1 當成質數', I(lambda n: MAIN['孿生質數']([str(n)]) + (n >= 3))); w('列出完美數', '1 當成完美數', I(lambda n: orx([k for k in range(1, n + 1) if k == 1 or aliquot(k) == k], 'none'))); w('列出完美數', '不含 N', I(lambda n: orx([k for k in range(1, n) if aliquot(k) == k], 'none'))); w('列出完美數', '沒輸出 none', I(lambda n: row(k for k in range(1, n + 1) if aliquot(k) == k)))
w('迴文判斷', '只比頭尾', lambda x: y(x[0][0] == x[0][-1])); w('不分大小寫的迴文', '沒轉大小寫', lambda x: y(ispal(x[0]))); w('不分大小寫的迴文', '只比頭尾', lambda x: y(x[0][0].lower() == x[0][-1].lower())); w('母音個數', '只看有幾種', lambda x: len(set(x[0]) & set('aeiou')))
for v in 'aeiou': w('母音個數', f'漏掉 {v}', lambda x, v=v: sum(c in 'aeiou' and c != v for c in x[0])); w('母音變星號', f'漏掉 {v}', lambda x, v=v: ''.join('*' if c in 'aeiou' and c != v else c for c in x[0]))
w('轉大寫', '只改第一個字', lambda x: x[0].capitalize()); w('轉大寫', '大小寫互換', lambda x: x[0].swapcase()); w('轉大寫', '原樣輸出', first); w('大小寫互換', '全部大寫', lambda x: x[0].upper()); w('大小寫互換', '全部小寫', lambda x: x[0].lower()); w('大小寫互換', '數字不見', lambda x: ''.join(c for c in x[0].swapcase() if c.isalpha())); w('大小寫互換', '原樣輸出', first)
w('凱撒密碼', 'z 之後沒繞回來', lambda x: ''.join(chr(ord(c) + int(x[1])) for c in x[0])); w('凱撒密碼', '往前移', lambda x: ''.join(ABC[(ABC.index(c) - int(x[1])) % 26] for c in x[0])); w('去除重複字元', '只刪相鄰重複', lambda x: ''.join(c for i, c in enumerate(x[0]) if i == 0 or x[0][i - 1] != c)); w('去除重複字元', '保留最後一次', lambda x: ''.join(dict.fromkeys(x[0][::-1]))[::-1]); w('去除重複字元', '重複的全刪', lambda x: ''.join(c for c in x[0] if x[0].count(c) == 1)); w('指定字元計數', '只看有沒有', lambda x: int(x[1] in x[0]))
for t in ['階乘函式', '遞迴階乘']: w(t, '0! 輸出 0', I(lambda n: factorial(n) if n else 0)); w(t, '少乘一個', I(lambda n: factorial(max(n - 1, 0))))
w('平方函式', '乘 2', I(lambda n: 2 * n)); w('平方和（函式呼叫函式）', '加完再平方', I(lambda a, b: (a + b)**2)); w('組合數（用階乘函式）', 'k=0 輸出 0', I(lambda n, k: comb(n, k) if k else 0)); w('組合數（用階乘函式）', '忘了除以 k!', I(lambda n, k: factorial(n) // factorial(n - k))); w('曼哈頓距離', '沒取絕對值', I(lambda a, b, c, d: c - a + d - b)); w('曼哈頓距離', '加完才取絕對值', I(lambda a, b, c, d: abs(a - c + b - d))); w('曼哈頓距離', '座標配錯', I(lambda a, b, c, d: abs(a - b) + abs(c - d))); w('a 的 b 次方加 b 的 a 次方', '算成兩倍', I(lambda a, b: 2 * a**b))
for t in ['線性搜尋', '二分搜尋（是否存在）']: w(t, '只比最後一項', L(lambda a, t: y(a[-1] == t))); w(t, '只比第一項', L(lambda a, t: y(a[0] == t))); w(t, '漏掉最後一項', L(lambda a, t: y(t in a[:-1]))); w(t, '漏掉第一項', L(lambda a, t: y(t in a[1:])))
w('大於門檻計數', '包含等於', L(lambda a, t: sum(v >= t for v in a))); w('最大值位置', '取最後一次', L(lambda a: len(a) - a[::-1].index(max(a)))); w('最大值位置', '從 0 算', L(lambda a: a.index(max(a)))); w('最大值位置', '從 0 開始比', L(lambda a: a.index(max(a)) + 1 if max(a) > 0 else 0)); w('出現次數', '只看有沒有', L(lambda a, t: int(t in a)))
for t in ['第一次出現的位置', '第一次出現的位置（二分）']: w(t, '取最後一次', L(lambda a, t: len(a) - a[::-1].index(t) if t in a else -1)); w(t, '找不到輸出 0', L(lambda a, t: a.index(t) + 1 if t in a else 0)); w(t, '從 0 算', L(lambda a, t: a.index(t) if t in a else -1))
w('最後一次出現的位置', '取第一次', L(lambda a, t: a.index(t) + 1 if t in a else -1)); w('最後一次出現的位置', '找不到輸出 0', L(lambda a, t: len(a) - a[::-1].index(t) if t in a else 0))
w('介於兩數之間的個數', '不含 a', L(lambda a, p, r: sum(p < v <= r for v in a))); w('介於兩數之間的個數', '不含 b', L(lambda a, p, r: sum(p <= v < r for v in a))); w('最接近目標的數', '一樣近取前面', L(lambda a, t: min(a, key=lambda v: abs(v - t)))); w('最接近目標的數', '一樣近取較大', L(lambda a, t: min(a, key=lambda v: (abs(v - t), -v)))); w('最接近目標的數', '只找比較小的', L(lambda a, t: max([v for v in a if v <= t], default=min(a))))
w('最大的偶數', '從 0 開始比', L(lambda a: big([v for v in a if v % 2 == 0]) if any(v % 2 == 0 for v in a) else 'none')); w('最大的偶數', '最大值不是偶數就 none', L(lambda a: 'none' if max(a) % 2 else max(a))); w('最大的偶數', '沒有時輸出 0', L(lambda a: max([v for v in a if v % 2 == 0], default=0)))
OPS = {'位元 AND': lambda a, b: a & b, '位元 OR': lambda a, b: a | b, '位元 XOR': lambda a, b: a ^ b}
for t in OPS:
    for u, f in OPS.items():
        if u != t: w(t, f'做成{u}', I(f))
    w(t, '直接相加', I(lambda a, b: a + b)); w(t, '只看最後 8 位', I(lambda a, b, f=OPS[t]: f(a % 256, b % 256)))
w('漢明距離', '兩個 1 的個數相減', I(lambda a, b: abs(f'{a:b}'.count('1') - f'{b:b}'.count('1')))); w('漢明距離', '較短的位數沒比', I(lambda a, b: sum(p != r for p, r in zip(f'{a:b}'[::-1], f'{b:b}'[::-1])))); w('是否為 2 的冪', '1 不算', I(lambda n: y(n > 1 and n & n - 1 == 0))); w('是否為 2 的冪', '偶數就算', I(lambda n: y(n % 2 == 0 or n == 1))); w('最低位的 1', '輸出最高位', I(lambda n: 1 << n.bit_length() - 1)); w('最低位的 1', '輸出第幾位', I(lambda n: (n & -n).bit_length())); w('最低位的 1', '奇偶判斷', I(lambda n: 1 if n % 2 else 2))
w('第 k 個位元', '從左邊算', I(lambda n, k: int((f'{n:b}' + '0' * 31)[k]))); w('第 k 個位元', '從第 1 位算', I(lambda n, k: n >> max(k - 1, 0) & 1)); w('全部為真', '負數當成假', L(lambda a: y(all(v > 0 for v in a)))); w('全部為真', '有一個真就算', L(lambda a: y(any(a)))); w('恰好一個為真', '至少一個', L(lambda a: y(any(a)))); w('恰好一個為真', '負數當成假', L(lambda a: y(sum(v > 0 for v in a) == 1))); w('恰好一個為真', '只認得 1', L(lambda a: y(a.count(1) == 1))); w('恰好一個為真', '總和等於 1', L(lambda a: y(sum(a) == 1)))
w('區間和查詢', '少加第 l 個', L(lambda a, l, r: sum(a[l:r]))); w('區間和查詢', '少加第 r 個', L(lambda a, l, r: sum(a[l - 1:r - 1]))); w('多次區間和查詢', '只回答第一組', lambda x: MAIN['多次區間和查詢'](x).split()[0]); w('多次區間和查詢', '少加第 l 個', lambda x: (lambda a, r: row(sum(a[i:j]) for i, j in pairs(ints(r[1:]))))(*arr(x)))
for t in ['最大區間和（固定長度）', '最大連續 K 項和']: w(t, '最大和從 0 開始', L(lambda a, k: big(windows(a, k)))); w(t, '漏掉最後一段', L(lambda a, k: max(windows(a, k)[:-1] or windows(a, k)))); w(t, '只看第一段', L(lambda a, k: windows(a, k)[0])); w(t, '取最大的 k 個', L(lambda a, k: sum(sorted(a)[-k:])))
w('最小連續 K 項和', '最小和從 0 開始', L(lambda a, k: small(windows(a, k)))); w('最小連續 K 項和', '最小和從 999 開始', L(lambda a, k: small(windows(a, k), 999))); w('最小連續 K 項和', '漏掉最後一段', L(lambda a, k: min(windows(a, k)[:-1] or windows(a, k)))); w('最大連續 K 項的起點', '一樣大取最後', L(lambda a, k: (lambda v: len(v) - v[::-1].index(max(v)))(windows(a, k)))); w('最大連續 K 項的起點', '從 0 算', L(lambda a, k: (lambda v: v.index(max(v)))(windows(a, k)))); w('最大連續 K 項的起點', '最大和從 0 開始', L(lambda a, k: (lambda v: v.index(max(v)) + 1 if max(v) > 0 else 1)(windows(a, k)))); w('最大連續 K 項的起點', '輸出最大和', L(lambda a, k: max(windows(a, k))))
w('和為定值的區間數', '找到一段就停', L(lambda a, t: int(any(sum(a[i:j]) == t for i in range(len(a)) for j in range(i + 1, len(a) + 1))))); w('和為定值的區間數', '超過就不再加（只適合正數）', L(lambda a, t: sum(1 for i in range(len(a)) for j in range(i + 1, len(a) + 1) if sum(a[i:j]) == t and all(sum(a[i:k]) < t for k in range(i + 1, j))))); w('和為定值的區間數', '漏掉只有一個數的段', L(lambda a, t: sum(sum(a[i:j]) == t for i in range(len(a)) for j in range(i + 2, len(a) + 1))))
w('總和是否為正', '0 也算', L(lambda a: y(sum(a) >= 0))); w('總和是否為正', '最大值大於 0 就算', L(lambda a: y(max(a) > 0))); w('平衡點', '取最後一個', L(lambda a: next((i for i in range(len(a), 0, -1) if sum(a[:i - 1]) == sum(a[i:])), -1))); w('平衡點', '不檢查頭尾', L(lambda a: next((i for i in range(2, len(a)) if sum(a[:i - 1]) == sum(a[i:])), -1))); w('平衡點', '把自己算進左邊', L(lambda a: next((i for i in range(1, len(a) + 1) if sum(a[:i]) == sum(a[i:])), -1)))
w('帳戶最高餘額', '從 0 開始比', L(lambda a: big(accumulate(a)))); w('帳戶最高餘額', '輸出最後餘額', L(sum)); w('帳戶最高餘額', '只加存入的', L(lambda a: sum(v for v in a if v > 0))); w('累計首次達標', '要超過才算', L(lambda a, t: next((i for i, s in enumerate(accumulate(a), 1) if s > t), -1))); w('累計首次達標', '沒累加', L(lambda a, t: next((i for i, s in enumerate(a, 1) if s >= t), -1))); w('累計首次達標', '只看總和', L(lambda a, t: len(a) if sum(a) >= t else -1)); w('累計首次達標', '沒達標輸出 0', L(lambda a, t: next((i for i, s in enumerate(accumulate(a), 1) if s >= t), 0)))
w('由前綴和還原', '第一項沒輸出', L(lambda a: row(q - p for p, q in zip(a, a[1:])))); w('由前綴和還原', '差取絕對值', L(lambda a: row([a[0]] + [abs(q - p) for p, q in zip(a, a[1:])])))
# ---- S3 ----
w('第 k 小的數', '去掉重複再數', L(lambda a, k: (sorted(set(a)) + ['none'] * k)[k - 1])); w('第 k 小的數', '第 k 大', L(lambda a, k: sorted(a)[-k])); w('由大到小排序', '由小到大', L(lambda a: row(sorted(a)))); w('依絕對值排序', '一樣時負數在前', L(lambda a: row(sorted(a, key=lambda v: (abs(v), v))))); w('依絕對值排序', '一樣時順序相反', L(lambda a: row(sorted(a[::-1], key=abs)))); w('依絕對值排序', '輸出絕對值', L(lambda a: row(sorted(map(abs, a)))))
w('中位數', '沒排序', L(lambda a: a[len(a) // 2])); w('中位數', '算平均', L(lambda a: sum(a) // len(a))); w('氣泡排序的交換次數', '相等也換', L(lambda a: sum(p >= r for p, r in combinations(a, 2)))); w('氣泡排序的交換次數', '只數相鄰', L(lambda a: sum(p > r for p, r in zip(a, a[1:])))); w('前 k 大的總和', '去掉重複', L(lambda a, k: sum(sorted(set(a))[-k:]))); w('前 k 大的總和', '輸出第 k 大', L(lambda a, k: sorted(a)[-k])); w('前 k 大的總和', '只加正數', L(lambda a, k: sum(v for v in sorted(a)[-k:] if v > 0)))
w('依個位數排序', '一樣時由小到大', L(lambda a: row(sorted(a, key=lambda v: (v % 10, v))))); w('依個位數排序', '直接排序', L(lambda a: row(sorted(a)))); w('偶數在前、奇數在後', '沒有排序', L(lambda a: row(sorted(a, key=lambda v: v % 2)))); w('偶數在前、奇數在後', '奇數在前', L(lambda a: row(sorted(a, key=lambda v: (1 - v % 2, v))))); w('是否為重新排列', '比總和', lambda x: (lambda n: y(sum(ints(x[1:n + 1])) == sum(ints(x[n + 1:]))))(int(x[0]))); w('是否為重新排列', '只看有哪些數', lambda x: (lambda n: y(set(x[1:n + 1]) == set(x[n + 1:])))(int(x[0]))); w('是否為重新排列', '要順序也相同', lambda x: (lambda n: y(x[1:n + 1] == x[n + 1:]))(int(x[0])))
w('括號是否配對', '只比個數', lambda x: y(x[0].count('(') == x[0].count(')'))); w('括號是否配對', '最後沒檢查剩下的', lambda x: y(min(accumulate(1 if c == '(' else -1 for c in x[0])) >= 0)); w('最長連續相同字元', '數最多的字', lambda x: max(map(x[0].count, x[0]))); w('最長連續相同字元', '漏掉最後一段', lambda x: (lambda r: max(r[:-1] or [1]))(runs_len(x[0]))); w('最長連續相同字元', '只看最後一段', lambda x: runs_len(x[0])[-1])
def runs_len(s):
    r = [1]
    for p, c in zip(s, s[1:]):
        if p == c: r[-1] += 1
        else: r.append(1)
    return r
w('電梯樓層', '不能低於 1 樓', lambda x: (lambda s: s)(__import__('functools').reduce(lambda s, c: s + 1 if c == 'U' else max(1, s - 1), x[1], int(x[0])))); w('有頂樓的電梯', '沒有上下限', lambda x: int(x[1]) + x[2].count('U') - x[2].count('D')); w('有頂樓的電梯', '沒管頂樓', lambda x: __import__('functools').reduce(lambda s, c: s + 1 if c == 'U' else max(1, s - 1), x[2], int(x[1]))); w('有頂樓的電梯', '沒管 1 樓', lambda x: __import__('functools').reduce(lambda s, c: min(int(x[0]), s + 1) if c == 'U' else s - 1, x[2], int(x[1]))); w('有頂樓的電梯', '最後才修正', lambda x: max(1, min(int(x[0]), int(x[1]) + x[2].count('U') - x[2].count('D'))))
w('紅綠燈循環', '順序相反', lambda x: 'RGY'[('RGY'.index(x[0]) - int(x[1])) % 3]); w('紅綠燈循環', '都從紅燈開始', lambda x: 'RGY'[int(x[1]) % 3]); w('連續三個 1', '數全部的 1', lambda x: y(x[0].count('1') >= 3)); w('連續三個 1', '剛好三個才算', lambda x: y(any(len(p) == 3 for p in x[0].split('0')))); w('連續三個 1', '兩個就算', lambda x: y('11' in x[0])); w('括號最大深度', '數左括號', lambda x: x[0].count('(')); w('括號最大深度', '數最長的連續 (', lambda x: max(map(len, x[0].split(')')))) 
w('最長連續遞增段', '相等也算', L(lambda a: streak(a, lambda p, c: c >= p))); w('最長連續遞增段', '找不連續的', L(lambda a: MAIN['最長遞增子序列']([str(len(a)), *map(str, a)]))); w('自動販賣機', '超過就不找', lambda x: (lambda m, k: row([k, m]))(*__import__('functools').reduce(lambda s, c: (0, s[1] + 1) if s[0] + c >= 15 else (s[0] + c, s[1]), ints(x[1:]), (0, 0)))); w('自動販賣機', '只輸出杯數', lambda x: sum(ints(x[1:])) // 15)
w('轉向機器人', '左右相反', lambda x: MAIN['轉向機器人']([x[0].translate(str.maketrans('LR', 'RL'))])); w('轉向機器人', '沒有轉向', lambda x: row([0, x[0].count('F')])); w('轉向機器人', 'x、y 相反', lambda x: row(MAIN['轉向機器人'](x).split()[::-1]))
w('括號檢查（堆疊）', '只比每種個數', lambda x: y(all(x[0].count(a) == x[0].count(b) for a, b in ('()', '[]', '{}')))); w('括號檢查（堆疊）', '不檢查種類', lambda x: y(okp(''.join('(' if c in '([{' else ')' for c in x[0])))); w('括號檢查（堆疊）', '最後沒檢查剩下的', lambda x: y(left_ok(x[0]))); w('括號檢查（堆疊）', '每種分開檢查', lambda x: y(all(okp('(' + ''.join('(' if c == a else ')' for c in x[0] if c in a + b) + ')') for a, b in ('()', '[]', '{}'))))
def left_ok(s):
    st = []
    for c in s:
        if c in '([{': st.append(c)
        elif not st or st.pop() + c not in ('()', '[]', '{}'): return False
    return True
w('約瑟夫斯問題（佇列）', '少數一個', I(lambda n, k: MAIN['約瑟夫斯問題（佇列）']([str(n), str(k + 1)]))); w('約瑟夫斯問題（佇列）', '永遠最後一個', first); w('矩陣對角線和', '算成另一條', lambda x: (lambda n: sum(r[n - 1 - i] for i, r in enumerate(grid(x[1:], n, n))))(int(x[0]))); w('矩陣對角線和', '全部加起來', lambda x: sum(ints(x[1:]))); w('兩條對角線的和', '中心加兩次', lambda x: (lambda n: sum(r[i] + r[n - 1 - i] for i, r in enumerate(grid(x[1:], n, n))))(int(x[0]))); w('兩條對角線的和', '只加主對角線', lambda x: MAIN['矩陣對角線和'](x)); w('兩條對角線的和', '偶數也扣中心', lambda x: (lambda n, m: sum(m[i][i] + m[i][n - 1 - i] for i in range(n)) - m[n // 2][n // 2])(int(x[0]), grid(x[1:], int(x[0]), int(x[0]))))
w('眾數', '並列取先出現', L(lambda a: max(a, key=a.count))); w('眾數', '並列取最大', L(lambda a: max(sorted(a, reverse=True), key=a.count))); w('眾數', '輸出次數', L(lambda a: max(map(a.count, a)))); w('最常出現的字母（映射統計）', '並列取先出現', lambda x: max(x[0], key=x[0].count)); w('最常出現的字母（映射統計）', '並列取最後', lambda x: max(sorted(x[0], reverse=True), key=x[0].count)); w('最常出現的字母（映射統計）', '取最小的字母', lambda x: min(x[0]))
w('後序式計算（堆疊）', '減法左右相反', lambda x: rpn2(x)); w('後序式計算（堆疊）', '減法當加法', lambda x: MAIN['後序式計算（堆疊）'](['+' if t == '-' else t for t in x])); w('後序式計算（堆疊）', '由左到右直接算', lambda x: rpn3(x))
def rpn2(x):
    st = []
    for t in x:
        if t in '+-*': b, a = st.pop(), st.pop(); st.append(a + b if t == '+' else b - a if t == '-' else a * b)
        else: st.append(int(t))
    return st[0]
def rpn3(x):
    n = [int(t) for t in x if t.isdigit()]; r = n[0]
    for v, t in zip(n[1:], [t for t in x if not t.isdigit()]): r = r + v if t == '+' else r - v if t == '-' else r * v
    return r
w('每一直行的總和', '算成橫列', lambda x: row(map(sum, grid(x[2:], int(x[0]), int(x[1]))))); w('排隊模擬（佇列）', '從後面離開', lambda x: line(x, True, -1)); w('排隊模擬（佇列）', '空隊伍 OUT 後少收一人', lambda x: line(x, False, 0)); w('排隊模擬（佇列）', '沒輸出 empty', lambda x: MAIN['排隊模擬（佇列）'](x).replace('empty', ''))
def line(x, safe, end):
    a, i, owe = [], 1, 0
    while i < len(x):
        if x[i] == 'IN':
            if owe: owe -= 1
            else: a.append(x[i + 1])
            i += 2
        else:
            if a: a.pop(end)
            elif not safe: owe += 1
            i += 1
    return orx(a, 'empty')
w('費氏數列', '差一項', I(lambda n: MAIN['費氏數列']([str(n + 1)]))); w('遞迴求和', '少加 n', I(lambda n: n * (n - 1) // 2)); w('河內塔步數', '忘了減 1', I(lambda n: 2**n)); w('河內塔步數', '用 2n-1', I(lambda n: 2 * n - 1)); w('遞迴次方', '0 次方輸出底數', I(lambda a, n: a**n if n else a)); w('遞迴次方', '底數乘次數', I(lambda a, n: a * n)); w('遞迴求偶數和', '加到 n', I(lambda n: sum(range(0, n + 1, 2)))); w('遞迴求偶數和', 'n=0 輸出 2', I(lambda n: n * (n + 1) or 2))
w('兩數之和（雙指標）', '同一個數用兩次', L(lambda a, t: y(any(p + r == t for p in a for r in a)))); w('兩數之和（雙指標）', '重複的數不算', L(lambda a, t: y(any(p + r == t for p, r in combinations(set(a), 2))))); w('兩數之和（雙指標）', '只看相鄰', L(lambda a, t: y(any(p + r == t for p, r in zip(a, a[1:]))))); w('兩數之和（雙指標）', '沒排序就用雙指標', L(lambda a, t: y(twoptr(a, t))))
def twoptr(a, t):
    i, j = 0, len(a) - 1
    while i < j:
        s = a[i] + a[j]
        if s == t: return True
        if s < t: i += 1
        else: j -= 1
    return False
w('最長連續正數段', '0 也算正數', L(lambda a: MAIN['最長連續正數段']([str(len(a)), *[str(v + (v == 0)) for v in a]]))); w('最長連續正數段', '數全部正數', L(lambda a: sum(v > 0 for v in a))); w('最長連續正數段', '最後一段沒比', L(lambda a: MAIN['最長連續正數段']([str(len(a)), *map(str, strip_end(a))])))
def strip_end(a):
    a = a[:]; i = len(a) - 1
    while i >= 0 and a[i] > 0: a[i] = 0; i -= 1
    return a
T5 = '和不超過 M 的最長連續段'; w(T5, '要小於 M', L(lambda a, m: MAIN[T5]([str(len(a)), *map(str, a), str(m - 1)]) if m else 0)); w(T5, '至少輸出 1', L(lambda a, m: max(1, MAIN[T5]([str(len(a)), *map(str, a), str(m)])))); w(T5, '只從頭開始', L(lambda a, m: sum(s <= m for s in accumulate(a)))); w(T5, '挑最小的幾個', L(lambda a, m: sum(s <= m for s in accumulate(sorted(a)))))
T7 = '總和達標的最短段'; w(T7, '要大於 S', L(lambda a, s: MAIN[T7]([str(len(a)), *map(str, a), str(s + 1)]))); w(T7, '不存在輸出 N', L(lambda a, s: MAIN[T7]([str(len(a)), *map(str, a), str(s)]) or len(a))); w(T7, '只從頭開始', L(lambda a, s: next((i for i, v in enumerate(accumulate(a), 1) if v >= s), 0))); w(T7, '挑最大的幾個', L(lambda a, s: next((i for i, v in enumerate(accumulate(sorted(a, reverse=True)), 1) if v >= s), 0)))
for t in ['最多 k 個 0 的最長段', '最多k個奇數的最長段']: w(t, '當成 k-1 個', L(lambda a, k, t=t: MAIN[t]([str(len(a)), *map(str, a), str(max(0, k - 1))]))); w(t, '當成 k+1 個', L(lambda a, k, t=t: MAIN[t]([str(len(a)), *map(str, a), str(k + 1)]))); w(t, 'k 永遠當 1', L(lambda a, k, t=t: MAIN[t]([str(len(a)), *map(str, a), '1'])))
w('最多 k 個 0 的最長段', '數全部的 1 加 k', L(lambda a, k: min(len(a), sum(a) + k)))
w('插入位置', '放在相同值後面', L(lambda a, t: sum(v <= t for v in a) + 1)); w('插入位置', '從 0 算', L(lambda a, t: sum(v < t for v in a))); w('插入位置', '不能放最後', L(lambda a, t: min(len(a), sum(v < t for v in a) + 1))); w('第一個不小於 t', '要大於 t', L(lambda a, t: next((v for v in a if v > t), 'none'))); w('第一個不小於 t', '沒輸出 none', L(lambda a, t: next((v for v in a if v >= t), a[-1]))); w('第一個不小於 t', '輸出位置', L(lambda a, t: next((i for i, v in enumerate(a, 1) if v >= t), 'none')))
w('整數平方根', '四捨五入', I(lambda n: isqrt(n) + (n > isqrt(n) * (isqrt(n) + 1)))); w('整數平方根', '要小於 n', I(lambda n: isqrt(n - 1) if n else 0)); w('整數平方根', '除以 2', I(lambda n: n // 2)); w('整數立方根', '要小於 n', I(lambda n: MAIN['整數立方根']([str(max(0, n - 1))]))); w('整數立方根', '平方根', I(isqrt)); w('小於等於 t 的個數', '不含等於', L(lambda a, t: sum(v < t for v in a))); w('出現次數（二分）', '只看有沒有', L(lambda a, t: int(t in a))); w('最後一個小於 t 的數', '包含等於', L(lambda a, t: max([v for v in a if v <= t], default='none'))); w('最後一個小於 t 的數', '沒輸出 none', L(lambda a, t: max([v for v in a if v < t], default=a[0]))); w('最後一個小於 t 的數', '輸出 t-1', L(lambda a, t: t - 1 if any(v < t for v in a) else 'none'))
w('裁切緞帶（二分答案）', '全部接起來再分', L(lambda a, k: sum(a) // k)); w('裁切緞帶（二分答案）', '裁不出輸出 1', L(lambda a, k: max(1, MAIN['裁切緞帶（二分答案）']([str(len(a)), *map(str, a), str(k)])))); w('裁切緞帶（二分答案）', '輸出最短那條', L(lambda a, k: min(a)))
# ---- S4 ----
w('找零最少硬幣', '全部用 1 元', first); w('找零最少硬幣', '沒用 5 元', I(lambda n: n // 50 + n % 50 // 10 + n % 10)); w('找零最少硬幣', '沒用 50 元', I(lambda n: n // 10 + n % 10 // 5 + n % 5)); w('多筆找零的硬幣總數', '先全部加起來再找', L(lambda a: MAIN['找零最少硬幣']([str(sum(a))])))
def by(key, edge=lambda s, e: s >= e):
    def f(x):
        end = k = 0
        for s, e in sorted(pairs(ints(x[1:])), key=key):
            if edge(s, end): end = e; k += 1
        return k
    return f
w('活動選擇', '依開始時間選', by(lambda p: p[0])); w('活動選擇', '選最短的', by(lambda p: p[1] - p[0])); w('活動選擇', '時間相接不算', by(lambda p: p[1], lambda s, e: s > e or e == 0)); w('活動選擇', '沒有排序', by(lambda p: 0)); w('最少釘子', '端點相同也要兩根', lambda x: nail(x, lambda s, at: s >= at)); w('最少釘子', '依開始點排', lambda x: nail(x, lambda s, at: s > at, 0)); w('最少釘子', '每段一根', first)
def nail(x, far, k=1):
    at, n = None, 0
    for s, e in sorted(pairs(ints(x[1:])), key=lambda p: p[k]):
        if at is None or far(s, at): at = e; n += 1
    return n
w('分餅乾', '沒有排序', lambda x: (lambda a, b: sum(p <= r for p, r in zip(a, b)))(*split2(x))); w('分餅乾', '要大於胃口', lambda x: MAIN['分餅乾']([x[0], *[str(int(v) + 1) for v in split2(x)[0]], *x[int(x[0]) + 1:]])); w('分餅乾', '一塊給很多人', lambda x: (lambda a, b: sum(v <= max(b) for v in a))(*split2(x)))
w('排隊打水', '算進自己的時間', L(lambda a: sum(accumulate(sorted(a))))); w('排隊打水', '沒有排序', L(lambda a: sum(accumulate(a[:-1])))); w('最少總完成時間', '沒有排序', L(lambda a: sum(accumulate(a)))); w('最少總完成時間', '沒算自己', L(lambda a: sum(accumulate(sorted(a)[:-1])))); w('首尾配對的最大和', '沒有排序', L(lambda a: max(p + r for p, r in zip(a, a[::-1])))); w('首尾配對的最大和', '只看最小加最大', L(lambda a: min(a) + max(a))); w('首尾配對的最大和', '相鄰配對', L(lambda a: sum(sorted(a)[-2:]))); w('首尾配對的最大和', '從 0 開始比', L(lambda a: max(0, worst(a))))
w('首尾配對能否達標', '要小於 L', L(lambda a, m: y(worst(a) < m))); w('首尾配對能否達標', '只看最小加最大', L(lambda a, m: y(min(a) + max(a) <= m))); w('首尾配對能否達標', '沒有排序', L(lambda a, m: y(max(p + r for p, r in zip(a, a[::-1])) <= m))); w('首尾配對能否達標', '看平均', L(lambda a, m: y(2 * sum(a) <= m * len(a)))); w('最少船數', '兩人一船', L(lambda a, m: (len(a) + 1) // 2)); w('最少船數', '總重除以載重', L(lambda a, m: -(-sum(a) // m))); w('最少船數', '要小於 L', L(lambda a, m: MAIN['最少船數']([str(len(a)), *map(str, a), str(m - 1)]) if m > max(a) else len(a))); w('最少船數', '一船可以超過兩人', L(lambda a, m: many_ship(a, m)))
def many_ship(a, m):
    k, r = 0, 0
    for v in sorted(a):
        if v > r: k += 1; r = m
        r -= v
    return k
w('爬樓梯', '差一項', I(lambda n: MAIN['爬樓梯']([str(n + 1)]))); w('爬樓梯', '就是 n', first); w('爬樓梯（一次 1～3 階）', '只爬 1、2 階', lambda x: MAIN['爬樓梯'](x)); w('0/1 背包', '可以重複拿', lambda x: bag(x, 1)); w('無限背包', '每件只拿一次', lambda x: bag(x, 0)); w('0/1 背包', '先拿最貴的', lambda x: take(x, lambda p: -p[1])); w('0/1 背包', '先拿最划算的', lambda x: take(x, lambda p: -p[1] / p[0])); w('無限背包', '先拿最划算的', lambda x: take(x, lambda p: -p[1] / p[0], 1)); w('0/1 背包', '不管重量', lambda x: sum(ints(x[3::2])))
def take(x, key, many=0):
    left, s = int(x[1]), 0
    for c, v in sorted(pairs(ints(x[2:])), key=key):
        k = left // c if many else int(c <= left); left -= k * c; s += k * v
    return s
w('最長遞增子序列', '可以相等', L(lambda a: lnds(a))); w('最長遞增子序列', '只看連續', L(lambda a: streak(a, lambda p, c: c > p))); w('最長遞增子序列', '看到更大就接', L(lambda a: 1 + sum(a[i] > max(a[:i]) for i in range(1, len(a)))))
def lnds(a):
    f = []
    for i, v in enumerate(a): f.append(1 + max([f[j] for j in range(i) if a[j] <= v], default=0))
    return max(f)
for t, best in [('最小路徑和', min), ('最大路徑和', max)]:
    w(t, '每步選眼前最好的', lambda x, b=best: step(x, b)); w(t, '只走邊邊', lambda x, b=best: (lambda m: b(sum(m[0]) + sum(r[-1] for r in m[1:]), sum(r[0] for r in m) + sum(m[-1][1:])))(grid(x[2:], int(x[0]), int(x[1])))); w(t, '全部加起來', lambda x: sum(ints(x[2:]))); w(t, '大小相反', lambda x, b=best: path(x, max if b is min else min))
def step(x, best):
    r, c = int(x[0]), int(x[1]); m = grid(x[2:], r, c); i = j = 0; s = m[0][0]
    while (i, j) != (r - 1, c - 1):
        i, j = best([p for p in ((i + 1, j), (i, j + 1)) if p[0] < r and p[1] < c], key=lambda p: m[p[0]][p[1]]); s += m[i][j]
    return s
def greedy(x):
    t, k = int(x[1]), 0
    for c in sorted(ints(x[2:]), reverse=True): k += t // c; t %= c
    return -1 if t else k
w('湊硬幣最少枚數', '先用最大面額', greedy); w('湊硬幣最少枚數', '湊不出輸出 0', lambda x: max(0, MAIN['湊硬幣最少枚數'](x))); w('湊硬幣最少枚數', '每種只能用一次', lambda x: min([k for k in range(1, int(x[0]) + 1) for c in combinations(ints(x[2:]), k) if sum(c) == int(x[1])], default=-1)); w('最大連續子陣列和', '全負數輸出 0', L(lambda a: max(0, int(MAIN['最大連續子陣列和']([str(len(a)), *map(str, a)]))))); w('最大連續子陣列和', '只取最大的一個', L(max)); w('最大連續子陣列和', '全部加起來', L(sum)); w('最大連續子陣列和', '所有正數相加', L(lambda a: sum(v for v in a if v > 0) or max(a)))
w('不相鄰取數', '只比奇數項與偶數項', L(lambda a: max(sum(a[::2]), sum(a[1::2])))); w('不相鄰取數', '先拿最大的', L(lambda a: rob2(a))); w('不相鄰取數', '全部都拿', L(sum))
def rob2(a):
    a, s = a[:], 0
    while a and max(a) >= 0: i = a.index(max(a)); s += a[i]; a[max(0, i - 1):i + 2] = [-1] * len(a[max(0, i - 1):i + 2])
    return s
w('子集和是否可達', '只看連續的一段', L(lambda a, t: y(any(sum(a[i:j]) == t for i in range(len(a)) for j in range(i + 1, len(a) + 1))))); w('子集和是否可達', '同一個數可以重複用', L(lambda a, t: y(int(MAIN['湊硬幣的方法數']([str(len(a)), str(t), *map(str, a)])) > 0))); w('子集和是否可達', '總和夠大就算', L(lambda a, t: y(sum(a) >= t))); w('子集和是否可達', '先拿大的', L(lambda a, t: y((lambda r: r == 0)(__import__('functools').reduce(lambda r, v: r - v if v <= r else r, sorted(a, reverse=True), t)))))
w('子集和的個數', '一樣的數只算一次', L(lambda a, t: len({c for k in range(1, len(a) + 1) for c in combinations(sorted(a), k) if sum(c) == t}))); w('子集和的個數', '找到一種就停', L(lambda a, t: int(MAIN['子集和是否可達']([str(len(a)), *map(str, a), str(t)]) == 'yes'))); w('組合列舉計數', '順序不同也算', I(lambda n, k: factorial(n) // factorial(n - k))); w('組合列舉計數', 'k=0 輸出 0', I(lambda n, k: comb(n, k) if k else 0)); w('N 皇后解數', '沒檢查斜線', I(factorial)); w('N 皇后解數', '找到一種就停', I(lambda n: int(n not in (2, 3))))
w('迷宮路徑數', '沒管障礙', I(lambda *a: 0) if 0 else lambda x: comb(int(x[0]) + int(x[1]) - 2, int(x[0]) - 1)); w('迷宮路徑數', '起點障礙沒檢查', lambda x: MAIN['迷宮路徑數']([*x[:2], '.' + x[2][1:], *x[3:]])); w('迷宮路徑數', '終點障礙沒檢查', lambda x: MAIN['迷宮路徑數']([*x[:-1], x[-1][:-1] + '.'])); w('迷宮路徑數', '只看走不走得到', lambda x: min(1, MAIN['迷宮路徑數'](x))); w('迷宮所有路線（四方向）', '只往右往下', lambda x: MAIN['迷宮路徑數'](x)); w('迷宮所有路線（四方向）', '起點障礙沒檢查', lambda x: MAIN['迷宮所有路線（四方向）']([*x[:2], '.' + x[2][1:], *x[3:]])); w('迷宮所有路線（四方向）', '終點障礙沒檢查', lambda x: MAIN['迷宮所有路線（四方向）']([*x[:-1], x[-1][:-1] + '.'])); w('迷宮所有路線（四方向）', '只看走不走得到', lambda x: min(1, MAIN['迷宮所有路線（四方向）'](x)))
def orders(x):
    f = [1] + [0] * int(x[1])
    for v in range(1, len(f)): f[v] = sum(f[v - c] for c in ints(x[2:]) if c <= v)
    return f[-1]
w('湊硬幣的方法數', '順序不同也算', orders); w('湊硬幣的方法數', '每種只能用一次', lambda x: sum(sum(c) == int(x[1]) for k in range(1, int(x[0]) + 1) for c in combinations(ints(x[2:]), k))); w('湊硬幣的方法數', '湊不出輸出 -1', lambda x: MAIN['湊硬幣的方法數'](x) or -1); w('列出所有組合', '可以重複選', I(lambda n, k: row(''.join(map(str, c)) for c in __import__('itertools').combinations_with_replacement(range(1, n + 1), k)))); w('列出所有組合', '順序不同也列', I(lambda n, k: row(''.join(map(str, c)) for c in __import__('itertools').permutations(range(1, n + 1), k)))); w('產生所有合法括號', '順序相反', lambda x: row(MAIN['產生所有合法括號'](x).split()[::-1])); w('列出全排列', '順序相反', lambda x: row(MAIN['列出全排列'](x).split()[::-1]))
w('連通分量數', '用 N-M', I(lambda n, m, *_: n - m)); w('連通分量數', '沒算孤立點', lambda x: sum(c > 1 for c in gc(x))); w('最大的連通分量', '只看節點 1', lambda x: len(bfs(adj(x).get, 1))); w('最大的連通分量', '最多鄰居加 1', lambda x: 1 + max(map(len, adj(x).values()))); w('圖是否連通', '邊數夠就算', I(lambda n, m, *_: y(m >= n - 1))); w('圖是否連通', '每點都有邊就算', lambda x: y(int(x[0]) == 1 or all(adj(x).values()))); w('圖是否連通', '只看 1 和 N', lambda x: y(int(x[0]) in bfs(adj(x).get, 1))); w('圖是否連通', '只看節點 1 的鄰居', lambda x: y(len(adj(x)[1]) == int(x[0]) - 1))
def one_way(x):
    n, m = int(x[0]), int(x[1]); a = {i: [] for i in range(1, n + 1)}
    for u, v in pairs(ints(x[2:2 + 2 * m])): a[u].append(v)
    return a
T = '從 1 到 N 的最短距離'; w(T, '只建單向邊', lambda x: bfs(one_way(x).get, 1).get(int(x[0]), -1)); w(T, '輸出邊數', lambda x: x[1]); w(T, '走不到輸出 0', lambda x: max(0, MAIN[T](x))); w(T, '只看直達', lambda x: 0 if x[0] == '1' else 1 if int(x[0]) in adj(x)[1] else -1); w('各點到節點 1 的距離', '只建單向邊', lambda x: (lambda a: row(bfs(a.get, 1).get(i, -1) for i in a))(one_way(x))); w('各點到節點 1 的距離', '走不到輸出 0', lambda x: MAIN['各點到節點 1 的距離'](x).replace('-1', '0'))
w('指定兩點是否相通', '只建單向邊', lambda x: y(int(x[-1]) in bfs(one_way(x[:-2]).get, int(x[-2])))); w('指定兩點是否相通', '只看有沒有直接相連', lambda x: y(int(x[-1]) in adj(x[:-2])[int(x[-2])] or x[-1] == x[-2])); w('指定兩點是否相通', '同一點輸出 no', lambda x: y(x[-1] != x[-2] and MAIN['指定兩點是否相通'](x) == 'yes')); w('二分圖判斷', '有環就不行', lambda x: y(int(x[1]) == int(x[0]) - len(gc(x)))); w('二分圖判斷', '邊數是偶數', lambda x: y(int(x[1]) % 2 == 0)); w('二分圖判斷', '只檢查節點 1 那一塊', lambda x: (lambda a, d: y(all(d[u] % 2 != d[v] % 2 for u in d for v in a[u])))(adj(x), bfs(adj(x).get, 1)))
w('二分圖判斷', '只找三角形', lambda x: (lambda a: y(not any(v in a[u] and t in a[u] and t in a[v] for u in a for v in a[u] for t in a[v])))(adj(x)))
def diag(x):
    p, _ = cells(x, '#'); return __import__('main_cases').comps(sorted(p), lambda u: [v for a in (-1, 0, 1) for b in (-1, 0, 1) if (v := (u[0] + a, u[1] + b)) in p])
w('島嶼數量', '斜的也算相連', lambda x: len(diag(x))); w('島嶼數量', '數陸地格數', lambda x: ''.join(x[2:]).count('#')); w('島嶼數量', '只看左右', lambda x: sum(1 for l in x[2:] for s in l.split('.') if s)); w('最大島嶼面積', '斜的也算相連', lambda x: max(diag(x), default=0)); w('最大島嶼面積', '數全部陸地', lambda x: ''.join(x[2:]).count('#')); w('最大島嶼面積', '只看左右', lambda x: max(len(s) for l in x[2:] for s in l.split('.'))); w('最大島嶼面積', '沒有陸地輸出 1', lambda x: max(isles(x), default=1)); w('最大島嶼面積', '第一座島', lambda x: (isles(x) or [0])[0])
def spot(x, c): return next((i, l.index(c)) for i, l in enumerate(x[2:]) if c in l)
w('迷宮最短步數', '直線距離', lambda x: (lambda s, t: abs(s[0] - t[0]) + abs(s[1] - t[1]))(spot(x, 'S'), spot(x, 'T'))); w('迷宮最短步數', '走不到輸出 0', lambda x: max(0, MAIN['迷宮最短步數'](x))); w('迷宮最短步數', '把起點算一步', lambda x: MAIN['迷宮最短步數'](x) + 1)
w('迷宮最短步數', '只往右往下', lambda x: (lambda p: bfs(lambda u: [v for v in ((u[0] + 1, u[1]), (u[0], u[1] + 1)) if v in p], spot(x, 'S')).get(spot(x, 'T'), -1))(cells(x, '.ST')[0]))
w('分鐘轉秒', '乘 100', I(lambda m: m * 100)); w('分鐘轉秒', '小時換秒', I(lambda m: m * 3600)); w('長方形面積', '算成周長', I(lambda a, b: 2 * (a + b))); w('長方形面積', '相加', I(lambda a, b: a + b)); w('總價', '相加', I(lambda a, b: a + b)); w('總價', '數量 0 輸出單價', I(lambda a, b: a * b if b else a))
w('餘數', '輸出商', I(lambda a, b: a // b)); w('餘數', '反過來除', I(lambda a, b: b % a if a else 0)); w('餘數', '不夠分輸出 0', I(lambda a, b: a % b if a >= b else 0)); w('字串長度', '從 0 算', lambda x: len(x[0]) - 1); w('字串長度', '數有幾種字', lambda x: len(set(x[0]))); w('取首字元', '取最後一個', lambda x: x[0][-1])
for t in ['反轉字串', '字串反轉（堆疊）', '遞迴反轉字串']: w(t, '原樣輸出', first); w(t, '漏掉第一個字', lambda x: x[0][:0:-1]); w(t, '只換頭尾', lambda x: x[0][-1] + x[0][1:-1] + x[0][0] if len(x[0]) > 1 else x[0])
