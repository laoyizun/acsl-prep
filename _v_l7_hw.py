"""L7 作业 · 8 道自编题验算（真值表 / 计数 / 化简 / 德摩根）

记号：~A = NOT A，& = AND，| = OR
全部结论由真值枚举得出，不手算。
对应作业：index.html · L7 作业 Part B 的 B1–B8。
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
    out = []
    for combo in itertools.product([0, 1], repeat=n):
        env = dict(zip(NAMES[:n], combo))
        out.append((combo, ev(expr, env)))
    return out


def sat(expr, n):
    return [c for c, v in rows(expr, n) if v]


def eq(a, b, n):
    return set(sat(a, n)) == set(sat(b, n))


print('=' * 68)
print('B1 真值表 · 2 变量 · F = (A + B)·~A')
r = rows('(A|B)&~A', 2)
got = [v for _, v in r]
for (a, b), v in r:
    print(f'   A={a} B={b} → F={v}')
ok = got == [0, 1, 0, 0]
print(f'   F 列 = {got}　期望 [0, 1, 0, 0]　{"✅" if ok else "❌"}')
print(f'   等价化简核对 (A|B)&~A ≡ ~A&B：{"✅ 等价" if eq("(A|B)&~A", "~A&B", 2) else "❌ 不等价"}')
fails.append(ok and eq('(A|B)&~A', '~A&B', 2))

print('-' * 68)
print('B2 真值表 · 3 变量 · F = AB + C')
r = rows('A&B|C', 3)
got = [v for _, v in r]
for (a, b, c), v in r:
    print(f'   A={a} B={b} C={c} → F={v}')
ok = got == [0, 1, 0, 1, 0, 1, 1, 1]
print(f'   F 列 = {got}　期望 [0, 1, 0, 1, 0, 1, 1, 1]　{"✅" if ok else "❌"}')
fails.append(ok)

print('-' * 68)
print('B3 计数 · 2 变量 · AB + ~AB')
s = sat('A&B|~A&B', 2)
print(f'   为真的有序对 = {s}　个数 = {len(s)}　期望 2　{"✅" if len(s) == 2 else "❌"}')
print(f'   等价化简核对 AB + ~AB ≡ B：{"✅ 等价" if eq("A&B|~A&B", "B", 2) else "❌ 不等价"}')
fails.append(len(s) == 2 and eq('A&B|~A&B', 'B', 2))

print('-' * 68)
print('B4 计数 · 3 变量 · A + BC')
s = sat('A|(B&C)', 3)
print(f'   为真的有序三元组 = {s}　个数 = {len(s)}　期望 5　{"✅" if len(s) == 5 else "❌"}')
fails.append(len(s) == 5)

print('-' * 68)
print('B5 化简 · A + ~AB  →  A + B')
ok = eq('A|~A&B', 'A|B', 2)
print(f'   两边真值集合 原式 {sat("A|~A&B", 2)} / 结果 {sat("A|B", 2)}　{"✅ 等价" if ok else "❌ 不等价"}')
fails.append(ok)

print('-' * 68)
print('B6 化简 · AB + A~B  →  A')
ok = eq('A&B|A&~B', 'A', 2)
print(f'   两边真值集合 原式 {sat("A&B|A&~B", 2)} / 结果 {sat("A", 2)}　{"✅ 等价" if ok else "❌ 不等价"}')
fails.append(ok)

print('-' * 68)
print('B7 化简 · AB + ~AB + A~B  →  A + B')
ok = eq('A&B|~A&B|A&~B', 'A|B', 2)
print(f'   两边真值集合 原式 {sat("A&B|~A&B|A&~B", 2)} / 结果 {sat("A|B", 2)}　{"✅ 等价" if ok else "❌ 不等价"}')
print(f'   原式为假的行 = {[c for c, v in rows("A&B|~A&B|A&~B", 2) if not v]}（应为 [(0,0)]）')
fails.append(ok)

print('-' * 68)
print('B8 德摩根 · ~(~A + BC)  →  A(~B + ~C)')
ok = eq('~(~A|B&C)', 'A&(~B|~C)', 3)
print(f'   两边真值集合 原式 {sat("~(~A|B&C)", 3)}')
print(f'                结果 {sat("A&(~B|~C)", 3)}　{"✅ 等价" if ok else "❌ 不等价"}')
fails.append(ok)

print('=' * 68)
print(f'{"全部通过（8 / 8）" if all(fails) else f"有 {fails.count(False)} 题未通过"}')
sys.exit(0 if all(fails) else 1)
