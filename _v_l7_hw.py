"""L7 作业 · 12 道布尔代数题验算（真值表 / 有序对计数 / 优先级）

记号：~A = NOT A，& = AND，| = OR。所有结论由真值枚举得出，不手算。
对应 index.html · L7 作业：A1–A3 真题重做、B1–B4 真值表、C1–C3 计数、D1–D2 优先级 / 读题。
"""
import itertools
import re
import sys

NAMES = 'ABC'
fails = []


def ev(expr, env):
    e = expr
    for k, v in env.items():
        e = re.sub(rf'\b{k}\b', str(v), e)
    e = (e.replace('&', ' and ').replace('|', ' or ')
          .replace('^', ' != ').replace('~', ' not '))
    return int(bool(eval(e)))


def rows(expr, n):
    return [(c, ev(expr, dict(zip(NAMES[:n], c))))
            for c in itertools.product([0, 1], repeat=n)]


def sat(expr, n):
    return [c for c, v in rows(expr, n) if v]


def eq(a, b, n):
    return set(sat(a, n)) == set(sat(b, n))


def show_table(expr, n):
    for c, v in rows(expr, n):
        print(f'      {" ".join(str(x) for x in c)}  →  F = {v}')


print('=' * 72)
print('Part A · 真题重做')

print('\nA1 · 2024-2025 Q1 · A~B + ~(AB) + A　问：几个有序对为 TRUE')
e = 'A&~B|~(A&B)|A'
s = sat(e, 2)
print(f'   真值枚举 = {s}')
print(f'   个数 = {len(s)}　（官方 4）　{"✅" if len(s) == 4 else "❌"}')
fails.append(len(s) == 4)

print('\nA2 · 2023-2024 Q1 · A + B(~A + ~B)　问：几个有序对为 TRUE')
e = 'A|B&(~A|~B)'
s = sat(e, 2)
show_table(e, 2)
print(f'   为真的有序对 = {s}　个数 = {len(s)}　（官方 3）　{"✅" if len(s) == 3 else "❌"}')
fails.append(len(s) == 3)

print('\nA3 · 2021-2022 Q1 · ~A(AB + ~B)　问：哪个有序对为 TRUE')
e = '~A&(A&B|~B)'
s = sat(e, 2)
show_table(e, 2)
print(f'   为真的有序对 = {s}　（官方 (0,0)）　{"✅" if s == [(0, 0)] else "❌"}')
fails.append(s == [(0, 0)])

print('\n' + '=' * 72)
print('Part B · 真值表（2 变量 4 行 / 3 变量 8 行）')

B = [
    ('B1', '(A + B)·~A', '(A|B)&~A', 2, [0, 1, 0, 0]),
    ('B2', 'AB + C', 'A&B|C', 3, [0, 1, 0, 1, 0, 1, 1, 1]),
    ('B3', '~A(B + C)', '~A&(B|C)', 3, [0, 1, 1, 1, 0, 0, 0, 0]),
    ('B4', '(A + B)(A + ~B)', '(A|B)&(A|~B)', 2, [0, 0, 1, 1]),
]
for tag, text, expr, n, want in B:
    r = rows(expr, n)
    got = [v for _, v in r]
    print(f'\n{tag} · F = {text}')
    show_table(expr, n)
    print(f'   F 列 = {got}　期望 {want}　{"✅" if got == want else "❌"}')
    print(f'   为真个数 = {sum(got)}')
    fails.append(got == want)

print(f'\nB1 化简核对 (A|B)&~A ≡ ~A&B：'
      f'{"✅" if eq("(A|B)&~A", "~A&B", 2) else "❌"}')
print(f'B4 化简核对 (A|B)&(A|~B) ≡ A：'
      f'{"✅" if eq("(A|B)&(A|~B)", "A", 2) else "❌"}')
fails.append(eq('(A|B)&~A', '~A&B', 2) and eq('(A|B)&(A|~B)', 'A', 2))

print('\n' + '=' * 72)
print('Part C · 有序对计数')

C = [
    ('C1', 'AB + ~AB', 'A&B|~A&B', 2, 2, 'B'),
    ('C2', 'A + BC（3 变量）', 'A|(B&C)', 3, 5, None),
    ('C3', 'A + ~AB', 'A|~A&B', 2, 3, 'A|B'),
]
for tag, text, expr, n, want, simple in C:
    s = sat(expr, n)
    print(f'\n{tag} · {text}')
    print(f'   为真的有序{"对" if n == 2 else "三元组"} = {s}')
    print(f'   个数 = {len(s)}　期望 {want}　{"✅" if len(s) == want else "❌"}')
    if simple:
        ok = eq(expr, simple, n)
        print(f'   化简核对 ≡ {simple}：{"✅" if ok else "❌"}')
        fails.append(ok)
    fails.append(len(s) == want)

print('\n' + '=' * 72)
print('Part D · 优先级 / 读题')

print('\nD1 · A=1, B=0, C=0 求 A + BC 与 (A+B)C')
env = {'A': 1, 'B': 0, 'C': 0}
v1, v2 = ev('A|B&C', env), ev('(A|B)&C', env)
print(f'   A + BC   = 1 + (0·0) = {v1}')
print(f'   (A + B)C = (1 + 0)·0 = {v2}')
print(f'   两者不同 → 证明 AND 比 OR 先结合　{"✅" if v1 == 1 and v2 == 0 else "❌"}')
fails.append(v1 == 1 and v2 == 0)

print('\nD2 · A + B + ~C 哪个有序三元组让它为 FALSE')
e = 'A|B|~C'
s = sat(e, 3)
false_rows = [c for c, v in rows(e, 3) if not v]
print(f'   为真的三元组 {len(s)} 个 / 为假 {len(false_rows)} 个')
print(f'   为假的三元组 = {false_rows}　期望 [(0, 0, 1)]　'
      f'{"✅" if false_rows == [(0, 0, 1)] else "❌"}')
fails.append(false_rows == [(0, 0, 1)])

print('\n' + '=' * 72)
print('全部通过（12 / 12）' if all(fails) else f'有 {fails.count(False)} 题不符')
sys.exit(0 if all(fails) else 1)
