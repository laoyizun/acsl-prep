import pymupdf, glob, os, re

BASE = "/Users/laoyizun/TRAE项目/算法类课程/参考资料/ACSL_Junior_初级_真题"

def chars_of(page):
    out = []
    d = page.get_text("rawdict")
    for blk in d['blocks']:
        if blk['type'] != 0:
            continue
        for ln in blk['lines']:
            for sp in ln['spans']:
                for ch in sp['chars']:
                    if ch['c'].strip() == '':
                        continue
                    out.append((ch['c'], ch['bbox']))
    return out

def hlines(page):
    segs = []
    for dr in page.get_drawings():
        for it in dr['items']:
            if it[0] == 'l':
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 0.8 and abs(b.x - a.x) > 2:
                    segs.append((min(a.x, b.x), max(a.x, b.x), a.y))
    return segs

def reconstruct(page, ymin=0, ymax=10000):
    chs = [c for c in chars_of(page) if ymin <= c[1][1] <= ymax]
    segs = [s for s in hlines(page) if ymin <= s[2] <= ymax]
    # 按行聚簇
    rows = {}
    for c, bb in chs:
        key = round(bb[1] / 6)
        rows.setdefault(key, []).append((c, bb))
    out_rows = []
    for key in sorted(rows):
        items = sorted(rows[key], key=lambda t: t[1][0])
        # 找该行字符上方的线段
        ys = [bb[3] for _, bb in items]
        top = min(bb[1] for _, bb in items)
        bot = max(bb[3] for _, bb in items)
        marks = [False] * len(items)
        for x0, x1, sy in segs:
            if not (top - 7 <= sy <= bot):
                continue
            for i, (c, bb) in enumerate(items):
                cx = (bb[0] + bb[2]) / 2
                if x0 - 1.5 <= cx <= x1 + 1.5:
                    marks[i] = True
        # 输出：连续标记段用 [..] 包裹
        s, i = '', 0
        while i < len(items):
            if marks[i]:
                j = i
                while j < len(items) and marks[j]:
                    j += 1
                s += '[' + ''.join(items[k][0] for k in range(i, j)) + ']'
                i = j
            else:
                s += items[i][0]
                i += 1
        out_rows.append(s)
    return out_rows

YEARS = ['2019-2020', '2020-2021', '2021-2022', '2022-2023', '2023-2024', '2024-2025']
for y in YEARS:
    p = os.path.join(BASE, y, '第三轮', 'c_3_jr.pdf')
    if not os.path.exists(p):
        print(f'!! 缺 {y}'); continue
    d = pymupdf.open(p)
    print('=' * 70)
    print(y)
    for pi in range(min(2, d.page_count)):
        rows = reconstruct(d[pi])
        keep = [r for r in rows if re.search(r'(Boolean|ordered pair|Simplify|)\s*$', r)
                and re.search(r'[A-C]', r)]
        # 只打印含 A/B/C 且不长于 60 的行
        for r in keep:
            if re.search(r'[ABC]', r) and len(r) <= 70 and not r.startswith('20'):
                print('  ', r)
