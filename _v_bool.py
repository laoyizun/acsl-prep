"""布尔代数真题表达式还原 + 验算（第三轮 Q1/Q2）

PDF 转文本会丢上划线，以下表达式由官方解答的化简链反推，
再用真值枚举验证「化简结果」与「有序对个数」是否与官方答案一致。
记号：~A = NOT A，& = AND，| = OR，^ = XOR
"""
import itertools, re

def ev(expr, env):
    e = expr
    for k, v in env.items():
        e = re.sub(rf'\b{k}\b', str(v), e)
    e = e.replace('&', ' and ').replace('|', ' or ').replace('^', ' != ').replace('~', ' not ')
    return int(bool(eval(e)))

def sat(expr, nvars):
    names = 'ABC'[:nvars]
    outs = []
    for combo in itertools.product([0, 1], repeat=nvars):
        env = dict(zip(names, combo))
        if ev(expr, env):
            outs.append(combo)
    return outs

CASES = [
    # (年份, 题号, 表达式, 变量数, 官方结论, 校验方式)
    ('2021-2022', 'Q1', '~A&(A&B|~B)',      2, '(0,0)',        'eq',  [(0, 0)]),
    ('2021-2022', 'Q2', 'A&(B|C)|~A&B|~B&C', 3, 'B+C+AB',      'sat', None),
    ('2022-2023', 'Q1', '(A|B)|A&B|B',       2, 'A+B',          'sat', None),
    ('2022-2023', 'Q2', '(A&B)&(~A|~B)',     2, '0',            'sat', []),
    ('2023-2024', 'Q1', 'A|B&(~A|~B)',       2, '3 个有序对',    'cnt', 3),
    ('2024-2025', 'Q1', 'A&~B|~(A&B)|A',     2, '1 → 4 个',      'cnt', 4),
    ('2024-2025', 'Q2', 'A&~B|~(A&(B|~A))',  2, '~A+~B',        'sat', None),
]

print('=' * 66)
for year, q, expr, n, want, mode, target in CASES:
    got = sat(expr, n)
    if mode == 'eq':
        ok = got == target
        print(f'{year} {q}  {expr:<24} 为真的有序对 {got}  期望 {target}  {"✅" if ok else "❌"}')
    elif mode == 'cnt':
        ok = len(got) == target
        print(f'{year} {q}  {expr:<24} 为真个数 {len(got)}  期望 {target}  {"✅" if ok else "❌"}  {got}')
    else:
        print(f'{year} {q}  {expr:<24} 为真 {got}  期望化简 {want}')

# 逐项核对化简结果
print('\n化简结果核对：')
CHK = [
    ('2021-2022 Q2', 'A&(B|C)|~A&B|~B&C', 'B|C|(A&B)'),
    ('2022-2023 Q1', '(A|B)|A&B|B',       'A|B'),
    ('2022-2023 Q2', '(A&B)&(~A|~B)',     '0'),
    ('2023-2024 Q1', 'A|B&(~A|~B)',       'A|B'),
    ('2024-2025 Q1', 'A&~B|~(A&B)|A',     '1'),
    ('2024-2025 Q2', 'A&~B|~(A&(B|~A))',  '~A|~B'),
]
for name, a, b in CHK:
    n = 2 if 'C' not in a else 3
    sa, sb = set(sat(a, n)), set(sat(b, n))
    print(f'  {name}: {"✅ 等价" if sa == sb else "❌ 不等价"}  （真值个数 {len(sa)}）')
