"""L8 作业 · 10 条定律 + 6 道真题化简 + 真值表模板验算

记号：~A = NOT A，& = AND，| = OR。全部用真值枚举判等价，不手算。
对应 index.html · L8 作业：Part A 定律默写、Part B 6 道真题化简、Part C 真值表模板。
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


print('=' * 72)
print('Part A · 10 条定律逐条枚举验证')

LAWS = [
    ('1 同一律', 'A + A = A', 'A|A', 'A', 2),
    ('1 同一律', 'A · A = A', 'A&A', 'A', 2),
    ('2 互补律', 'A + ~A = 1', 'A|~A', '1', 2),
    ('2 互补律', 'A · ~A = 0', 'A&~A', '0', 2),
    ('3 恒等律', 'A + 1 = 1', 'A|1', '1', 2),
    ('3 恒等律', 'A + 0 = A', 'A|0', 'A', 2),
    ('3 恒等律', 'A · 1 = A', 'A&1', 'A', 2),
    ('3 恒等律', 'A · 0 = 0', 'A&0', '0', 2),
    ('4 交换律', 'A + B = B + A', 'A|B', 'B|A', 2),
    ('4 交换律', 'AB = BA', 'A&B', 'B&A', 2),
    ('5 结合律', '(A+B)+C = A+(B+C)', '(A|B)|C', 'A|(B|C)', 3),
    ('6 分配律', 'A(B+C) = AB+AC', 'A&(B|C)', 'A&B|A&C', 3),
    ('6 分配律', 'AB+AC = A(B+C)', 'A&B|A&C', 'A&(B|C)', 3),
    ('6 分配律', 'A+BC = (A+B)(A+C)', 'A|(B&C)', '(A|B)&(A|C)', 3),
    ('7 吸收律', 'A + AB = A', 'A|(A&B)', 'A', 2),
    ('7 吸收律', 'A(A+B) = A', 'A&(A|B)', 'A', 2),
    ('8 消去律', 'A + ~AB = A + B', 'A|(~A&B)', 'A|B', 2),
    ('8 消去律', 'A(~A+B) = AB', 'A&(~A|B)', 'A&B', 2),
    ('9 对合律', 'NOT NOT A = A', '~~A', 'A', 2),
    ('10 德摩根', 'NOT(AB) = ~A + ~B', '~(A&B)', '~A|~B', 3),
    ('10 德摩根', 'NOT(A+B) = ~A · ~B', '~(A|B)', '~A&~B', 3),
]
for tag, text, a, b, n in LAWS:
    ok = eq(a, b, n)
    print(f'   {tag:<9} {text:<26} {"✅ 成立" if ok else "❌ 不成立"}')
    fails.append(ok)

print('\n' + '=' * 72)
print('Part B · 6 道真题化简')

print('\nB1 · 2021-2022 Q2 · A(B+C) + ~AB + ~BC（官方 B + C + AB）')
o = 'A&(B|C)|~A&B|~B&C'
print(f'   原式为真的三元组 = {sat(o, 3)}（{len(sat(o, 3))} 个）')
print(f'   ≡ 官方 B + C + AB：{"✅" if eq(o, "B|C|A&B", 3) else "❌"}')
print(f'   ≡ 最简 B + C：{"✅" if eq(o, "B|C", 3) else "❌"}')
print(f'   AB 是冗余项（B+C+AB ≡ B+C）：{"✅" if eq("B|C|A&B", "B|C", 3) else "❌"}')
fails.append(eq(o, 'B|C|A&B', 3) and eq(o, 'B|C', 3) and eq('B|C|A&B', 'B|C', 3))

print('\nB2 · 2022-2023 Q1 · (A+B) + AB + B（官方 A + B）')
o = '(A|B)|(A&B)|B'
print(f'   真值枚举 = {sat(o, 2)}')
print(f'   ≡ A + B：{"✅" if eq(o, "A|B", 2) else "❌"}')
fails.append(eq(o, 'A|B', 2))

print('\nB3 · 2022-2023 Q2 · (AB)(~A + ~B)（官方 0）')
o = '(A&B)&(~A|~B)'
s = sat(o, 2)
print(f'   为真的有序对 = {s}（{len(s)} 个）　{"✅" if s == [] else "❌"}')
fails.append(s == [])

print('\nB4 · 2024-2025 Q2 · A~B + ~(A(B + ~A))（官方 ~A + ~B）')
o = 'A&~B|~(A&(B|~A))'
print(f'   原式为真的三元组 = {sat(o, 3)}')
print(f'   ≡ ~A + ~B：{"✅" if eq(o, "~A|~B", 3) else "❌"}')
fails.append(eq(o, '~A|~B', 3))

print('\nB5 · 2023-2024 Q2 · 六项分组（原卷上划线待核，官方 C. A + B）')
lit = '~A|B|~C|~B|A|~C'
print(f'   若按 PDF 丢失上划线后的字面串（~A+B+~C+~B+A+~C）：真值 = {sat(lit, 3)}，'
      f'共 {len(sat(lit, 3))} 个 → 恒为 1，与官方 A+B 不符')
print('   → 结论：本题表达式必须对照原卷截图，课件只锁定「官方 A + B」与「分组凑互补」手法（待核）')
fails.append(len(sat(lit, 3)) == 8)

print('\nB6 · 2020-2021 Q2 · 化简成 A 后有几个有序对（官方 2 个：(1,1)、(1,0)）')
s = sat('A', 2)
print(f'   A 为真的有序对 = {s}　个数 = {len(s)}　{"✅" if len(s) == 2 else "❌"}')
print('   原式在 PDF 中上划线丢失 → 原式待核，只核对「化简成 A → 2 个」这一步')
fails.append(len(s) == 2)

print('\n' + '=' * 72)
print('Part C · 真值表模板')

print('\nC1 · 2 变量 4 行模板')
for c in itertools.product([0, 1], repeat=2):
    env = dict(zip('AB', c))
    print(f'   A={c[0]} B={c[1]} | A·B={ev("A&B", env)} | A+B={ev("A|B", env)} | ~A={ev("~A", env)}')
n2 = len(list(itertools.product([0, 1], repeat=2)))
print(f'   行数 = {n2}　{"✅" if n2 == 4 else "❌"}')
fails.append(n2 == 4)

print('\nC2 · 3 变量 8 行模板')
for c in itertools.product([0, 1], repeat=3):
    env = dict(zip('ABC', c))
    print(f'   A={c[0]} B={c[1]} C={c[2]} | A·B={ev("A&B", env)} | B+C={ev("B|C", env)} | ~C={ev("~C", env)}')
n3 = len(list(itertools.product([0, 1], repeat=3)))
print(f'   行数 = {n3}　{"✅" if n3 == 8 else "❌"}')
fails.append(n3 == 8)

print('\n' + '=' * 72)
print(f'定律 21 / 21 条成立，真题化简 4 道可核（B1–B4）全部等价，B5 / B6 原式待核'
      if all(fails) else f'有 {fails.count(False)} 项不符')
sys.exit(0 if all(fails) else 1)
