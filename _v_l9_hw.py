"""L9 作业 · 8 道栈 / 队列操作序列题验算

每条命令都按 PPT 的约定逐步模拟：
  栈  ：左 = 底，右 = 顶；PUSH 加右边，POP 去右边
  队列：左 = 头（出），右 = 尾（进）；PUSH 加右边，POP 去左边
每题打印完整追踪表 + 自检（元素个数 = PUSH 次数 − POP 次数）。
"""
import sys

fails = []


def run(name, kind, cmds, question, expect, ask_direction=None):
    print('\n' + '-' * 72)
    print(f'{name} · {"栈（stack）" if kind == "stack" else "队列（queue）"}')
    print(f'   命令：{", ".join(cmds)}')
    cur = ''
    push = pop = 0
    steps = []
    for idx, c in enumerate(cmds, 1):
        if c.startswith('PUSH'):
            v = c[6]
            cur = cur + v
            push += 1
            shown = f'PUSH("{v}")'
        else:
            if kind == 'stack':
                taken = cur[-1]
                cur = cur[:-1]
            else:
                taken = cur[0]
                cur = cur[1:]
            pop += 1
            shown = f'POP(X) 取走 {taken}'
        steps.append((idx, shown, cur))
        print(f'   {idx:>2}  {shown:<16} → {cur if cur else "（空）"}')
    print(f'   自检：PUSH {push} 次 − POP {pop} 次 = {push - pop} 个，实际 {len(cur)} 个 '
          f'{"✅" if push - pop == len(cur) else "❌"}')
    if ask_direction:
        print(f'   剩余内容（{ask_direction}）= {" ".join(cur if ask_direction.startswith("队首") else cur[::-1])}')
    print(f'   题目：{question}')
    print(f'   答案：{expect}')
    fails.append(push - pop == len(cur))
    return cur


# 1 栈 · 最后剩什么
run('A1', 'stack',
    ['PUSH("D")', 'PUSH("A")', 'PUSH("T")', 'POP(X)', 'PUSH("A")', 'POP(X)', 'POP(X)'],
    '最后栈里剩什么（从左到右 = 从底到顶）？下一个出栈的是谁？', '剩 D；下一个出栈 = D')

# 2 队列 · 下一个出队
run('A2', 'queue',
    ['PUSH("B")', 'PUSH("A")', 'PUSH("K")', 'POP(X)', 'PUSH("E")', 'POP(X)', 'PUSH("R")'],
    '下一个出队的是谁？', 'K（队列剩 KER）')

# 3 栈 · 下一个出栈
run('A3', 'stack',
    ['PUSH("M")', 'PUSH("E")', 'PUSH("R")', 'POP(X)', 'PUSH("C")', 'PUSH("Y")',
     'POP(X)', 'POP(X)'],
    '下一个出栈的是谁？', 'E（栈剩 ME，栈顶 E）')

# 4 队列 · 剩余内容（队尾 → 队首）
run('A4', 'queue',
    ['PUSH("S")', 'PUSH("I")', 'PUSH("L")', 'PUSH("V")', 'PUSH("E")', 'PUSH("R")',
     'POP(X)', 'POP(X)'],
    '队列剩余内容，从队尾到队首怎么写？', 'R E V L', ask_direction='队尾→队首')

# 5 栈 + 队列 同时
print('\n' + '-' * 72)
print('A5 · 栈 + 队列 同时（2023-2024 Q4 同型）')
cmds = ['PUSH("A")', 'PUSH("L")', 'PUSH("P")', 'POP(X)', 'PUSH("H")', 'PUSH("I")',
        'POP(X)', 'PUSH("B")', 'POP(X)', 'POP(X)']
st, qu = '', ''
for idx, c in enumerate(cmds, 1):
    if c.startswith('PUSH'):
        v = c[6]
        st, qu = st + v, qu + v
        shown = f'PUSH("{v}")'
    else:
        st, qu = st[:-1], qu[1:]
        shown = 'POP(X)'
    print(f'   {idx:>2}  {shown:<12} 栈 {st:<6} 队列 {qu}')
print(f'   → 栈顶 = {st[-1]}，队首 = {qu[0]}（栈剩 {st}，队列剩 {qu}）')
fails.append(st[-1] == 'L' and qu[0] == 'I')

# 6 队列 · 长序列（20 条），下一个出队
run('A6', 'queue',
    ['PUSH("E")', 'PUSH("S")', 'PUSH("P")', 'POP(X)', 'PUSH("R")', 'PUSH("E")',
     'PUSH("S")', 'POP(X)', 'POP(X)', 'PUSH("S")', 'PUSH("O")', 'POP(X)',
     'PUSH("B")', 'PUSH("A")', 'POP(X)', 'PUSH("R")', 'POP(X)', 'POP(X)',
     'PUSH("S")', 'POP(X)'],
    '下一个出队的是谁？', 'B（队列剩 BARS，共 4 个元素）')

# 7 栈 · 9 条命令
run('A7', 'stack',
    ['PUSH("M")', 'PUSH("I")', 'PUSH("N")', 'POP(X)', 'PUSH("T")', 'PUSH("O")',
     'POP(X)', 'POP(X)', 'PUSH("W")'],
    '下一个出栈的是谁？栈里还剩几个元素？', '下一个出栈 = W，栈剩 M I W 共 3 个')

# 8 队列 · 剩余内容（队首 → 队尾）
run('A8', 'queue',
    ['PUSH("G")', 'PUSH("A")', 'PUSH("R")', 'POP(X)', 'PUSH("D")', 'PUSH("E")',
     'POP(X)', 'PUSH("N")', 'POP(X)'],
    '队列剩余内容，从队首到队尾怎么写？', 'D E N', ask_direction='队首→队尾')


# 9 手写 AQUARIUS 队列追踪（PPT 第 11 页官方追踪串）
print('\n' + '-' * 72)
print('B1 · 2021-2022 Q4 · AQUARIUS 队列（PPT 第 11 页官方追踪串）')
cmds = ['PUSH("A")', 'PUSH("Q")', 'PUSH("U")', 'POP(X)', 'PUSH("A")', 'PUSH("R")',
        'POP(X)', 'POP(X)', 'PUSH("I")', 'POP(X)', 'PUSH("U")', 'PUSH("S")']
cur, states = '', []
for c in cmds:
    if c.startswith('PUSH'):
        cur += c[6]
    else:
        cur = cur[1:]
    states.append(cur)
print('   追踪串：' + ' → '.join(states))
official = ['A', 'AQ', 'AQU', 'QU', 'QUA', 'QUAR', 'UAR', 'AR', 'ARI', 'RI', 'RIU', 'RIUS']
print(f'   官方追踪串：{" → ".join(official)}')
print(f'   完全一致：{"✅" if states == official else "❌"}')
print(f'   最后停在 {states[-1]}，队首 = {states[-1][0]}（官方答案 R）；命令 {len(cmds)} 条，'
      f'PUSH 8 − POP 4 = {len(states[-1])} 个 ✅')
fails.append(states == official and states[-1][0] == 'R')

print('\n' + '=' * 72)
print('全部追踪完成，自检全部通过' if all(fails) else '有自检不通过')
sys.exit(0 if all(fails) else 1)
