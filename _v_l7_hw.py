"""L7 作业 · A1/A2 真题 + B1–B8 自编题验算

记号：~A = NOT A，& = AND，| = OR
全部结论由真值枚举得出，不手算。
对应 index.html · L7 作业：Part A 的 A1 / A2，Part B 的 B1–B8。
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


print('=' * 70)
print('Part A · 真题')

print('\nA1 · 2022-2023 Q2 · (AB)(~A + ~B)  →  0')
s = sat('(A&B)&(~A|~B)', 2)
print(f'   为真的有序对 = {s}　个数 = {len(s)}　期望 0　{"✅" if s == [] else "❌"}')
fails.append(s == [])

print('\nA2 · 2021-2022 Q2 · A(B+C) + ~AB + ~BC  →  官方 D. B+C+AB / 最简 B+C')
STEPS = [
    ('A(B + C) + ~AB + ~BC',    'A&(B|C)|~A&B|~B&C'),
    ('= AB + AC + ~AB + ~BC',   'A&B|A&C|~A&B|~B&C'),
    ('= (AB + ~AB) + (AC + ~BC)', '(A&B|~A&B)|(A&C|~B&C)'),
    ('= B + AC + ~BC',          'B|A&C|~B&C'),
    ('= B + ~BC + AC',          'B|~B&C|A&C'),
    ('= (B + C) + AC',          '(B|C)|A&C'),
    ('= B + C',                 'B|C'),
]
ok_all = True
for i in range(len(STEPS) - 1):
    lab_a, a = STEPS[i]
    lab_b, b = STEPS[i + 1]
    ok = eq(a, b, 3)
    ok_all = ok_all and ok
    print(f'   {lab_b:<26} 与上一行等价：{"✅" if ok else "❌"}')
final = STEPS[-1][1]
o = STEPS[0][1]
print(f'   原式真值个数 = {len(sat(o, 3))}　（期望 6）')
print(f'   原式 ≡ 官方 D. B + C + AB：{"✅ 等价" if eq(o, "B|C|A&B", 3) else "❌ 不等价"}')
print(f'   原式 ≡ 最简 B + C：{"✅ 等价" if eq(o, "B|C", 3) else "❌ 不等价"}')
print(f'   AB 为冗余项，B + C + AB ≡ B + C：{"✅ 等价" if eq("B|C|A&B", "B|C", 3) else "❌ 不等价"}')
BAD = eq('A&C|~B&C', 'C', 3)
print(f'   旧链假等式 AC + ~BC = C：{"❌ 不成立（应删除）" if not BAD else "⚠️ 居然成立"}　'
      f'反例 (A,B,C)=(0,1,1) 左 {ev("A&C|~B&C", {"A": 0, "B": 1, "C": 1})} / 右 {ev("C", {"A": 0, "B": 1, "C": 1})}')
fails.append(ok_all and eq(o, 'B|C|A&B', 3) and eq(o, 'B|C', 3) and not BAD)

print('=' * 70)
print('Part B · 自编题')

print('\nB1 真值表 · 2 变量 · F = (A + B)·~A')
r = rows('(A|B)&~A', 2)
got = [v for _, v in r]
for (a, b), v in r:
    print(f'   A={a} B={b} → F={v}')
ok = got == [0, 1, 0, 0]
print(f'   F 列 = {got}　期望 [0, 1, 0, 0]　{"✅" if ok else "❌"}')
print(f'   等价化简核对 (A|B)&~A ≡ ~A&B：{"✅ 等价" if eq("(A|B)&~A", "~A&B", 2) else "❌ 不等价"}')
fails.append(ok and eq('(A|B)&~A', '~A&B', 2))

print('\nB2 真值表 · 3 变量 · F = AB + C')
r = rows('A&B|C', 3)
got = [v for _, v in r]
for (a, b, c), v in r:
    print(f'   A={a} B={b} C={c} → F={v}')
ok = got == [0, 1, 0, 1, 0, 1, 1, 1]
print(f'   F 列 = {got}　期望 [0, 1, 0, 1, 0, 1, 1, 1]　{"✅" if ok else "❌"}')
fails.append(ok)

print('\nB3 计数 · 2 变量 · AB + ~AB')
s = sat('A&B|~A&B', 2)
print(f'   为真的有序对 = {s}　个数 = {len(s)}　期望 2　{"✅" if len(s) == 2 else "❌"}')
print(f'   等价化简核对 AB + ~AB ≡ B：{"✅ 等价" if eq("A&B|~A&B", "B", 2) else "❌ 不等价"}')
fails.append(len(s) == 2 and eq('A&B|~A&B', 'B', 2))

print('\nB4 计数 · 3 变量 · A + BC')
s = sat('A|(B&C)', 3)
print(f'   为真的有序三元组 = {s}　个数 = {len(s)}　期望 5　{"✅" if len(s) == 5 else "❌"}')
fails.append(len(s) == 5)

print('\nB5 化简 · A + ~AB  →  A + B')
ok = eq('A|~A&B', 'A|B', 2)
print(f'   原式 {sat("A|~A&B", 2)} / 结果 {sat("A|B", 2)}　{"✅ 等价" if ok else "❌ 不等价"}')
fails.append(ok)

print('\nB6 化简 · AB + A~B  →  A')
ok = eq('A&B|A&~B', 'A', 2)
print(f'   原式 {sat("A&B|A&~B", 2)} / 结果 {sat("A", 2)}　{"✅ 等价" if ok else "❌ 不等价"}')
fails.append(ok)

print('\nB7 化简 · AB + ~AB + A~B  →  A + B')
ok = eq('A&B|~A&B|A&~B', 'A|B', 2)
print(f'   原式 {sat("A&B|~A&B|A&~B", 2)} / 结果 {sat("A|B", 2)}　{"✅ 等价" if ok else "❌ 不等价"}')
print(f'   原式为假的行 = {[c for c, v in rows("A&B|~A&B|A&~B", 2) if not v]}（应为 [(0,0)]）')
fails.append(ok)

print('\nB8 德摩根 · ~(~A + BC)  →  A(~B + ~C)')
ok = eq('~(~A|B&C)', 'A&(~B|~C)', 3)
print(f'   原式 {sat("~(~A|B&C)", 3)}')
print(f'   结果 {sat("A&(~B|~C)", 3)}　{"✅ 等价" if ok else "❌ 不等价"}')
fails.append(ok)

print('=' * 70)
print(f'{"全部通过（10 / 10）" if all(fails) else f"有 {fails.count(False)} 题未通过"}')
sys.exit(0 if all(fails) else 1)
