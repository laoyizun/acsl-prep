"""日常练习 F · 6 道计算题独立验算

F1 后缀 → 中缀（5 3 8 * + 4 -）
F2 前缀 → 中缀（* + 2 4 - 9 6）
F3 位运算组合（a = 10110, b = 01101）
F4 连锁位操作（01011 → RCIRC-2 → LSHIFT-1）+ 转十进制
F5 WHILE 累加（s < 30）
F6 嵌套 + 取模计数（j 从 i 开始）
"""
import sys

fails = []
PREC = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}


# ---------------- 表达式树工具 ----------------
class Node:
    __slots__ = ('op', 'l', 'r', 'v')

    def __init__(self, op=None, l=None, r=None, v=None):
        self.op, self.l, self.r, self.v = op, l, r, v


def from_postfix(tokens):
    st = []
    for t in tokens:
        if t in PREC:
            r = st.pop()
            l = st.pop()
            st.append(Node(t, l, r))
        else:
            st.append(Node(v=t))
    return st[0]


def from_prefix(tokens):
    it = iter(tokens)

    def build():
        t = next(it)
        if t in PREC:
            l = build()
            r = build()
            return Node(t, l, r)
        return Node(v=t)

    return build()


def ev(n):
    if n.v is not None:
        return int(n.v)
    a, b = ev(n.l), ev(n.r)
    return {'+': a + b, '-': a - b, '*': a * b, '/': a // b, '^': a ** b}[n.op]


def render(n, parent=0, right=False):
    if n.v is not None:
        return n.v
    p = PREC[n.op]
    s = f'{render(n.l, p, False)} {n.op} {render(n.r, p, True)}'
    need = p < parent or (p == parent and right)
    return f'({s})' if need else s


# ---------------- F1 ----------------
print('=' * 72)
print('F1 · 后缀 → 中缀：5 3 8 * + 4 -')
st = []
for t in ['5', '3', '8', '*', '+', '4', '-']:
    if t in PREC:
        r = st.pop()
        l = st.pop()
        sub = f'({l} {t} {r})'
        st.append(sub)
        print(f'   读 {t:<2} → 弹 {r}、{l} → 压入 {sub}')
    else:
        st.append(t)
        print(f'   读 {t:<2} → 压入 {t}　栈：{st}')
tree1 = from_postfix(['5', '3', '8', '*', '+', '4', '-'])
infix1 = render(tree1)
print(f'   中缀（最少括号）= {infix1}')
print(f'   求值 = {ev(tree1)}　（5 + 3×8 − 4 = 25）　{"✅" if ev(tree1) == 25 else "❌"}')
fails.append(infix1 == '5 + 3 * 8 - 4' and ev(tree1) == 25)

# ---------------- F2 ----------------
print('\n' + '=' * 72)
print('F2 · 前缀 → 中缀：* + 2 4 - 9 6')
stack = []
for t in reversed(['*', '+', '2', '4', '-', '9', '6']):
    if t in PREC:
        l = stack.pop()
        r = stack.pop()
        sub = f'({l} {t} {r})'
        stack.append(sub)
        print(f'   读 {t:<2} → 弹 {l}、{r} → 压入 {sub}')
    else:
        stack.append(t)
        print(f'   读 {t:<2} → 压入 {t}　栈：{stack}')
tree2 = from_prefix(['*', '+', '2', '4', '-', '9', '6'])
infix2 = render(tree2)
print(f'   中缀（最少括号）= {infix2}')
print(f'   求值 = {ev(tree2)}　（(2+4)×(9−6) = 18）　{"✅" if ev(tree2) == 18 else "❌"}')
fails.append(infix2 == '(2 + 4) * (9 - 6)' and ev(tree2) == 18)

# ---------------- F3 ----------------
print('\n' + '=' * 72)
print('F3 · 位运算组合：a = 10110，b = 01101（5 位）')
a, b = '10110', '01101'


def band(x, y):
    return ''.join('1' if p == q == '1' else '0' for p, q in zip(x, y))


def bor(x, y):
    return ''.join('1' if '1' in (p, q) else '0' for p, q in zip(x, y))


def bxor(x, y):
    return ''.join('1' if p != q else '0' for p, q in zip(x, y))


def bnot(x):
    return ''.join('1' if p == '0' else '0' for p in x)


orab = bor(a, b)
nota = bnot(a)
r1 = band(orab, nota)
lsh = a[1:] + '0'
r2 = bxor(a, lsh)
print(f'   a OR b          = {orab}')
print(f'   NOT a           = {nota}')
print(f'   (a OR b) AND NOT a = {r1}')
print(f'   LSHIFT-1 a      = {lsh}')
print(f'   a XOR (LSHIFT-1 a) = {r2}')
print(f'   期望 01001 / 11010　{"✅" if (r1, r2) == ("01001", "11010") else "❌"}')
fails.append((r1, r2) == ('01001', '11010'))

# ---------------- F4 ----------------
print('\n' + '=' * 72)
print('F4 · 连锁位操作：x = 01011 → RCIRC-2 → LSHIFT-1')
x = '01011'
rc2 = x[-2:] + x[:-2]
ls1 = rc2[1:] + '0'
print(f'   RCIRC-2 01011 → {rc2}　（低 2 位 {x[-2:]} 绕到最左）')
print(f'   LSHIFT-1 {rc2} → {ls1}　（最高位丢，低位补 0）')
print(f'   十进制 = {int(ls1, 2)}　（期望 20）　{"✅" if int(ls1, 2) == 20 else "❌"}')
fails.append(ls1 == '10100' and int(ls1, 2) == 20)

# ---------------- F5 ----------------
print('\n' + '=' * 72)
print('F5 · WHILE 追踪：s = 0, k = 1, while s < 30')
s_val, k = 0, 1
step = 0
print('   轮  s(前)  +k   s(后)  k(后)  继续?')
while s_val < 30:
    step += 1
    before = s_val
    s_val += k
    k += 2
    print(f'   {step:>2}  {before:>5}  {k-2:>2}  {s_val:>6}  {k:>6}  {"继续" if s_val < 30 else "退出"}')
print(f'   循环跑 {step} 轮，最后 s = {s_val}、k = {k}　输出 k, s = {k}, {s_val}')
fails.append((k, s_val) == (13, 36))

# ---------------- F6 ----------------
print('\n' + '=' * 72)
print('F6 · 嵌套 + 取模：for i = 1..6, for j = i..6, (i+j)%3==0')
t, hits = 0, []
for i in range(1, 7):
    row = []
    for j in range(i, 7):
        if (i + j) % 3 == 0:
            t += 1
            hits.append((i, j))
            row.append(f'{i}+{j}')
    print(f'   i={i}: 命中 {row if row else "无"}　累计 t={t}')
print(f'   命中数对 = {hits}')
print(f'   t = {t}　（共比较 {6 * 7 // 2} 对）')
fails.append(t == 7)

print('\n' + '=' * 72)
print('全部通过（6 / 6）' if all(fails) else f'有 {fails.count(False)} 题不符')
sys.exit(0 if all(fails) else 1)
