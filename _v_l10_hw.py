"""L10 作业 · 6 道 BST 真题验算

规则（与 L10 PPT 第 4 页一致）：第一个字母作根；大于当前节点往右；
小于或等于当前节点往左；遇空位落下。depth = 根到该节点的边数，根 = 0。

对每个字符串输出：
  · 节点总数（必须 = 字母数，含重复）
  · 中序遍历（必须升序）
  · 树 depth（最长链边数）
  · depth 3（第 4 层）的节点，从左到右
  · 单子节点（只有 1 个孩子）的字母清单与个数
并打印缩进树，供作业答案页使用。
"""
import sys


class Node:
    __slots__ = ('v', 'l', 'r')

    def __init__(self, v):
        self.v, self.l, self.r = v, None, None


def insert(root, v):
    if root is None:
        return Node(v)
    cur = root
    while True:
        if v > cur.v:
            if cur.r is None:
                cur.r = Node(v)
                return root
            cur = cur.r
        else:
            if cur.l is None:
                cur.l = Node(v)
                return root
            cur = cur.l


def build(s):
    root = None
    for ch in s:
        root = insert(root, ch)
    return root


def inorder(n, out):
    if n is None:
        return
    inorder(n.l, out)
    out.append(n.v)
    inorder(n.r, out)


def depth(n):
    if n is None:
        return -1
    return 1 + max(depth(n.l), depth(n.r))


def at_level(n, d, out):
    if n is None:
        return
    if d == 0:
        out.append(n.v)
        return
    at_level(n.l, d - 1, out)
    at_level(n.r, d - 1, out)


def singles(n, out):
    if n is None:
        return
    if (n.l is not None) + (n.r is not None) == 1:
        out.append(n.v)
    singles(n.l, out)
    singles(n.r, out)


def count(n):
    return 0 if n is None else 1 + count(n.l) + count(n.r)


def render(root):
    """缩进树，├─ / └─ 写法（和 L10 PPT 一致）。"""
    lines = [root.v]

    def sub(n, prefix):
        kids = [c for c in (n.l, n.r) if c is not None]
        for i, c in enumerate(kids):
            last = (i == len(kids) - 1)
            lines.append(prefix + ('└─ ' if last else '├─ ') + c.v)
            sub(c, prefix + ('   ' if last else '│  '))

    sub(root, '')
    return lines


CASES = [
    ('2019-2020 Q3', 'THECONSTITUTIONSTATE', 'depth', 8, None),
    ('2020-2021 Q3', 'SPACESHUTTLE', 'singles', 5, None),
    ('2021-2022 Q3', 'TOKYOOLYMPICS', 'level3', None, ['I', 'O', 'S']),
    ('2022-2023 Q3', 'KENTUCKYDERBY', 'level3', None, ['B', 'D', 'R', 'U']),
    ('2023-2024 Q3', 'DODGECARAVAN', 'depth', 5, None),
    ('2024-2025 Q3', 'EQUESTRIAN', 'singles', 3, None),
]


def main():
    fails = []
    print('=' * 72)
    for tag, s, kind, exp, exp_nodes in CASES:
        root = build(s)
        seq = []
        inorder(root, seq)
        d = depth(root)
        lv = []
        at_level(root, 3, lv)
        sg = []
        singles(root, sg)
        print(f'\n{tag} · {s}（{len(s)} 个字母）')
        print(f'   节点总数 = {count(root)}　{"✅" if count(root) == len(s) else "❌"}')
        print(f'   中序 = {"".join(seq)}　{"✅ 升序" if seq == sorted(seq) else "❌ 非升序"}')
        print(f'   depth = {d}')
        print(f'   depth 3（第 4 层）= {" ".join(lv) if lv else "（无）"}')
        print(f'   单子节点 = {", ".join(sg)}（{len(sg)} 个）')
        if kind == 'depth':
            ok = (d == exp)
            print(f'   官方答案 depth = {exp}　{"✅ 一致" if ok else "❌ 不一致"}')
        elif kind == 'singles':
            ok = (len(sg) == exp)
            print(f'   官方答案单子个数 = {exp}　{"✅ 一致" if ok else "❌ 不一致"}')
        else:
            ok = (lv == exp_nodes)
            print(f'   官方答案节点 = {exp_nodes}　{"✅ 一致" if ok else "❌ 不一致"}')
        fails.append(ok)
        print('   缩进树：')
        for line in render(root):
            print('      ' + line)


    # Part B · 15 字母练手（PPT「今天回去要做」第 2 条）
    print('\n' + '=' * 72)
    print('Part B · 15 字母练手（自编，无官方答案）')
    for w in ('CHARACTERISTICS', 'PROCRASTINATION'):
        root = build(w)
        seq = []
        inorder(root, seq)
        lv = []
        at_level(root, 3, lv)
        sg = []
        singles(root, sg)
        print(f'\n{w}（{len(w)} 个字母）')
        print(f'   节点总数 = {count(root)}　中序 = {"".join(seq)}　'
              f'{"✅ 升序" if seq == sorted(seq) else "❌"}')
        print(f'   depth = {depth(root)}　depth 3（第 4 层）= {" ".join(lv)}　'
              f'单子节点 = {", ".join(sg)}（{len(sg)} 个）')
        print('   缩进树：')
        for line in render(root):
            print('      ' + line)

    print('\n' + '=' * 72)
    root = build('DODGECARAVAN')
    p, chain = root, 0
    while p.l is not None:
        p = p.l
        chain += 1
    print(f'DODGECARAVAN 左链：{chain} 条边 / {chain + 1} 个节点 → depth = 边数 = {chain}'
          f'（按节点数会数成 {chain + 1}，差 1）')
    fails.append(chain == 5)

    print(f'\n{"全部 6 题与官方答案一致" if all(fails) else f"有 {fails.count(False)} 题不符"}')
    return 0 if all(fails) else 1


if __name__ == '__main__':
    sys.exit(main())

