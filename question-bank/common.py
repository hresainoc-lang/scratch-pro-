"""題目共用的輸入說明與參考解答小工具。"""
def ints(d): return [int(x) for x in d]
def arr(d):
    """第一個值是 N，接著 N 個整數；回傳（清單, 剩下的字串）。"""
    n = int(d[0]); return ints(d[1:n + 1]), d[n + 1:]
def row(a): return ' '.join(map(str, a))
def yn(c): return 'Yes' if c else 'No'
def prime(n): return n > 1 and all(n % i for i in range(2, int(n ** .5) + 1))
def pairs(a, k=2): return [tuple(a[i:i + k]) for i in range(0, len(a), k)]

NUMS = '第一行一個整數 N（1 ≤ N ≤ 100），接著 N 行，每行一個整數。'
def nums(more='', n='1 ≤ N ≤ 100', each='一個整數'):
    return f'第一行一個整數 N（{n}），接著 N 行，每行{each}' + (f'；{more}。' if more else '。')
