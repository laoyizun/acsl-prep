"""L11 作业 · 7 道数组追踪题验算

每题按作业题面的伪代码逐格模拟，输出中间值与最终答案。
一维题标 0-based / 1-based；二维题逐格打印修改前 → 修改后。
"""
import sys

fails = []


def title(t):
    print('\n' + '-' * 70)
    print(t)


# ---------------------------------------------------------------- 1
title('A1 · 真题 2024-2025 Q5 · 一维下标运算（0-based）')
arr = [2, 3, 4, 7, 6, 5, 1]
a = arr[3] - arr[5]
b = arr[6] + arr[1]
out = arr[a] * arr[b]
print(f'   arr = {arr}')
print(f'   a = arr(3) - arr(5) = {arr[3]} - {arr[5]} = {a}')
print(f'   b = arr(6) + arr(1) = {arr[6]} + {arr[1]} = {b}')
print(f'   arr(a) = arr({a}) = {arr[a]}　arr(b) = arr({b}) = {arr[b]}')
print(f'   output = {arr[a]} × {arr[b]} = {out}　（官方 24）')
fails.append(out == 24)

# ---------------------------------------------------------------- 2
title('A2 · 真题 2021-2022 Q5 · 二维生成 + 删十位 + 小于 6 归零')
g = [[0, 3, 6, 9], [2, 5, 8, 11], [4, 7, 10, 13], [6, 9, 12, 15]]
print('   原表：')
for r in g:
    print('     ', r)
step1 = [[x - 10 if x >= 10 else x for x in row] for row in g]
print('   删十位后：')
for r in step1:
    print('     ', r)
step2 = [[0 if x < 6 else x for x in row] for row in step1]
print('   <6 归零后：')
for r in step2:
    print('     ', r)
nz = sum(1 for row in step2 for x in row if x != 0)
zeros = 16 - nz
print(f'   零 {zeros} 个 / 非零 {nz} 个　（官方 10 个零 + 6 个非零）')
fails.append(nz == 6 and zeros == 10)

# ---------------------------------------------------------------- 3
title('A3 · 变式 2024-2025 Q6 同型 · 二维逐列比上一行（0-based）')
g = [[9, 4, 7, 2, 8],
     [3, 5, 6, 1, 9],
     [8, 2, 4, 9, 1]]
print('   表：')
for r in g:
    print('     ', r)
s = 0
hits = []
for x in range(1, 3):
    for y in range(0, 5):
        mark = g[x][y] < g[x - 1][y]
        if mark:
            s += 1
            hits.append(g[x][y])
        print(f'   x={x} y={y}: {g[x][y]} < {g[x - 1][y]} ? {mark}')
print(f'   s = {s}　命中的值 = {hits}')
fails.append(s == 6)

# ---------------------------------------------------------------- 4
title('A4 · 变式 2020-2021 Q5 同型 · 二维斐波那契 + 串联 if')
fib = [1, 1]
while len(fib) < 16:
    fib.append(fib[-1] + fib[-2])
g = [fib[i * 4:(i + 1) * 4] for i in range(4)]
print('   原表：')
for r in g:
    print('     ', r)
step1, step2 = [], []
for row in g:
    r1, r2 = [], []
    for x in row:
        y = x // 2 if x % 2 == 0 else x          # 串联：第一条用旧值
        z = y // 3 if y % 3 == 0 else y          # 第二条用刚改过的新值
        r1.append(y)
        r2.append(z)
    step1.append(r1)
    step2.append(r2)
print('   除 2 后：')
for r in step1:
    print('     ', r)
print('   再除 3 后：')
for r in step2:
    print('     ', r)
total = sum(sum(r) for r in step2)
print(f'   总和 = {total}')
# 抽两个格子演示「串联 ≠ 并列」
for v in (6, 144):
    s1 = v // 2 if v % 2 == 0 else v
    s2 = s1 // 3 if s1 % 3 == 0 else s1
    p1 = v // 2 if v % 2 == 0 else v
    p2 = p1 // 3 if (v % 2 != 0 and v % 3 == 0) else p1
    print(f'   串联 {v} → {s1} → {s2}；并列 {v} → {p1} → {p2}')
fails.append(total == 1462)

# ---------------------------------------------------------------- 5
title('A5 · 变式 2023-2024 Q5 同型 · 问意图（最长连续递增段）')
val = [5, 7, 3, 4, 6, 8, 1, 2, 4, 5]   # val(0)..val(9)，1-based 使用
print(f'   val(0..9) = {val}')
t = 1
for x in range(1, 10):
    if val[x] < val[x - 1]:
        t = 1
        act = '重开'
    else:
        t += 1
        act = '累加'
    print(f'   x={x}: val({x})={val[x]} 与 val({x-1})={val[x-1]} 比较 → {act}，t={t}')
print(f'   output t = {t}')
runs, cur = [], 1
for x in range(1, 10):
    cur = 1 if val[x] < val[x - 1] else cur + 1
    runs.append(cur)
print(f'   连续递增段长度序列 = {runs} → 最长 = {max(runs)}')
fails.append(t == 4 and max(runs) == 4)

# ---------------------------------------------------------------- 6
title('A6 · 变式 2019-2020 Q5 同型 · 5×5 + 1-based + 三轮改写')
a = [[0] * 7 for _ in range(7)]          # 下标 1..5
for i in range(1, 6):
    for j in range(1, 6):
        a[i][j] = i * i + j
print('   第一轮 a(i,j) = i*i + j：')
for i in range(1, 6):
    print('     ', [a[i][j] for j in range(1, 6)])
for i in range(1, 6):
    for j in range(1, 6):
        if a[i][j] % 2 == 0:
            a[i][j] = a[i][j] // 2
print('   第二轮 偶数折半：')
for i in range(1, 6):
    print('     ', [a[i][j] for j in range(1, 6)])
for i in range(1, 6):
    for j in range(1, 6):
        if a[i][j] > 4:
            a[i][j] = a[i][j] - 4
print('   第三轮 大于 4 减 4：')
for i in range(1, 6):
    print('     ', [a[i][j] for j in range(1, 6)])
print(f'   a(1,5) = {a[1][5]}　a(5,5) = {a[5][5]}　和 = {a[1][5] + a[5][5]}')
print('   （下标 1~5，写 a(6,·) 就说明当成 0-based 数错了）')
fails.append(a[1][5] + a[5][5] == 14)

# ---------------------------------------------------------------- 7
title('A7 · 变式 2022-2023 Q5 同型 · 一维 + 嵌套循环计数（1-based）')
v = [0, 5, 2, 8, 3, 9, 1, 7, 4]     # v(1)..v(8)
s = 0
pairs = []
for i in range(1, 9):
    for j in range(i + 1, 9):
        if v[i] > v[j]:
            s += 1
            pairs.append((v[i], v[j]))
print(f'   v(1..8) = {v[1:]}')
print(f'   满足 v(i) > v(j) 且 i < j 的数对 = {pairs}')
print(f'   s = {s}（共比较 {8 * 7 // 2} 对）')
fails.append(s == len(pairs) and s == 14)


# ---------------------------------------------------------------- A4 官方口径复算
title('A4 附 · 用官方口径复算 2020-2021 Q5（求 63）')
f0 = [0, 1]
while len(f0) < 16:
    f0.append(f0[-1] + f0[-2])
res = []
for x in f0:
    y = x // 2 if x % 2 == 0 else x
    z = y // 3 if y % 3 == 0 else y
    res.append(z % 10)
print(f'   0、1 起的斐波那契前 16 项 = {f0}')
print(f'   三段（÷2 → ÷3 → 取个位）后 = {res}')
print(f'   求和 = {sum(res)}　（官方 63）　{"✅ 对上" if sum(res) == 63 else "❌ 对不上"}')
fails.append(sum(res) == 63)

print('\n' + '=' * 70)
print('全部通过（7 / 7 + 官方口径复算）' if all(fails) else f'有 {fails.count(False)} 题不符')
sys.exit(0 if all(fails) else 1)
