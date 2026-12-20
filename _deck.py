#!/usr/bin/env python3
"""第三/四轮课件构建器 · 共用模块

设计原则：
1. 页面外壳（CSS + nav + JS）直接从 L6.html 抽取，保证样式 100% 一致，不新增 CSS
2. 唯一改动：补上 :root 里缺失的 --green-deep（L6 引用了但没定义）
3. 内容用紧凑的 Python 数据表达，由 helper 生成与 L6 完全同构的标记
"""
import re
import pathlib

SRC = pathlib.Path('L6.html')

# ---------------------------------------------------------------- 外壳

def shell():
    s = SRC.read_text(encoding='utf-8')
    tag = '<body class="deck-page">'
    i = s.index(tag) + len(tag)
    j = s.index('<div class="nav">')
    head = s[:i]
    # 补上缺失的 CSS 变量（L6 用了 var(--green-deep) 但 :root 没定义）
    if '--green-deep' not in head:
        head = head.replace('  --green: #16a34a;', '  --green: #16a34a;\n  --green-deep: #047857;', 1)
    return head, '\n' + s[j:]


def build(num, title, sections):
    head, tail = shell()
    n = len(sections)
    head = re.sub(r'<title>.*?</title>',
                  f'<title>L{num} · {title} | ACSL Junior 备赛</title>', head, count=1)
    body = '\n\n'.join(sections)
    # 首页必须带 active，否则打开是白屏（L6 的 JS 初始化不会调用 show(0)）
    body = re.sub(r'<section class="slide([^"]*)"',
                  lambda m: f'<section class="slide{m.group(1)} active"'
                  if 'active' not in m.group(1) else m.group(0),
                  body, count=1)
    out = head + '\n' + body + tail
    out = re.sub(r'<span id="total">\d+</span>',
                 f'<span id="total">{n}</span>', out, count=1)
    pathlib.Path(f'L{num}.html').write_text(out, encoding='utf-8')
    print(f'✓ L{num}.html · {title} · {n} 页 · {len(out)} 字符')
    return n


# ---------------------------------------------------------------- 小工具

COL = {
    'purple': 'var(--purple)', 'amber': 'var(--amber)', 'red': 'var(--red)',
    'green': 'var(--green)', 'blue': 'var(--blue)', 'teal': 'var(--teal)',
}
H3 = dict(COL)
H3['green'] = 'var(--green-deep)'


def ov(x):
    """布尔代数上划线：NOT x"""
    return f'<span style="text-decoration:overline;">{x}</span>'


def card(title, inner='', color='purple', top=0):
    st = f'border-left:4px solid {COL[color]};'
    if top:
        st += f'margin-top:{top}px;'
    t = f'<h3 style="color:{H3[color]};">{title}</h3>' if title else ''
    return f'<div class="card" style="{st}">{t}{inner}</div>'


def practice(label, inner, top=0):
    st = f' style="margin-top:{top}px;"' if top else ''
    return f'<div class="practice"{st}><div class="label">{label}</div>{inner}</div>'


def code(text, cls='code-block'):
    return f'<div class="{cls}">{text}</div>'


def ul(items, fs='14px', lh='1.85'):
    lis = ''.join(f'<li>{x}</li>' for x in items)
    return f'<ul style="font-size:{fs}; line-height:{lh}; padding-left:20px; margin-top:6px;">{lis}</ul>'


def ol(items, fs='14px', lh='1.85'):
    lis = ''.join(f'<li>{x}</li>' for x in items)
    return f'<ol style="font-size:{fs}; line-height:{lh}; padding-left:20px; margin-top:6px;">{lis}</ol>'


def p(text, fs='14px', lh='1.8', mt=4, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<p{c} style="font-size:{fs}; line-height:{lh}; margin-top:{mt}px;">{text}</p>'


def note(text):
    return f'<p style="font-size:13.5px; color:var(--muted); margin-top:6px;">{text}</p>'


TR_HEAD = 'background:rgba(124,58,237,.08);'


def table(headers, rows, fs='13px', cls='', hcls=None, pad='3px 6px'):
    """rows: list of list[str] 或 {'cells':[...], 'cls':'hit'}"""
    th = ''.join(f'<th style="padding:4px 6px;">{h}</th>' for h in headers)
    out = [f'<tr style="{TR_HEAD}">{th}</tr>']
    for r in rows:
        if isinstance(r, dict):
            cells, rc = r['cells'], r.get('cls', '')
            rcls = f' class="{rc}"' if rc else ''
        else:
            cells, rcls = r, ''
        tds = []
        for c in cells:
            tds.append(f'<td style="padding:{pad};">{c}</td>')
        out.append(f'<tr{rcls}>{"".join(tds)}</tr>')
    c = f' class="{cls}"' if cls else ''
    return f'<table{c} style="font-size:{fs}; width:100%; border-collapse:collapse;">' + ''.join(out) + '</table>'


def num_table(headers, rows, fs='12.5px', step_head='步骤', pad='3px 5px'):
    """追踪表：首列 step，其余 num 右对齐"""
    th = f'<th class="step">{step_head}</th>' + ''.join(
        f'<th style="padding:4px;">{h}</th>' for h in headers[1:])
    out = [f'<tr style="{TR_HEAD}">{th}</tr>']
    for r in rows:
        if isinstance(r, dict):
            cells, rc = r['cells'], r.get('cls', '')
            rcls = f' class="{rc}"' if rc else ''
        else:
            cells, rcls = r, ''
        tds = [f'<td class="step">{cells[0]}</td>']
        for i, c in enumerate(cells[1:], 1):
            tds.append(f'<td class="num" style="padding:{pad};">{c}</td>')
        out.append(f'<tr{rcls}>{"".join(tds)}</tr>')
    return f'<table class="trace-table" style="font-size:{fs}; width:100%; border-collapse:collapse;">' + ''.join(out) + '</table>'


def qcard(tag, expr, qnote):
    return (f'<div class="card q-card"><div class="qa-tag">{tag}</div>'
            f'<div class="qa-expr">{expr}</div>'
            f'<div class="q-note">{qnote}</div></div>')


def anscard(inner, top=8, label='展开答案 · Show Answer'):
    return (f'<div class="card ans-card" style="margin-top:{top}px;"><details>'
            f'<summary style="cursor:pointer; padding:9px 14px; font-weight:700; font-size:14px; '
            f'color:var(--green-deep); background:rgba(22,163,74,.07); border-radius:8px;">{label}</summary>'
            f'<div class="ans-body">{inner}</div></details></div>')


# ---------------------------------------------------------------- 版式

def cover(kicker, h1, sub, points, foot=''):
    lis = ''.join(f'<li>{x}</li>' for x in points)
    f = f'<p style="font-size:14px; color:var(--muted); margin-top:14px;">{foot}</p>' if foot else ''
    return f'''<section class="slide title-slide">
  <div class="left">
    <div class="kicker">{kicker}</div>
    <h1>{h1}</h1>
    <p class="subtitle">{sub}</p>
    <div class="card" style="border-left:4px solid var(--purple); text-align:left; max-width:860px; margin-top:10px;">
      <h3 style="color:var(--purple);">🎯 本课重点</h3>
      <ol style="font-size:15px; line-height:1.85; padding-left:22px; margin-top:6px;">{lis}</ol>
    </div>{f}
  </div>
</section>'''


def plain(kicker, h2, sub, left, right, wide=False):
    w = ' wide' if wide else ''
    r = f'\n  <div class="right">{right}</div>' if right else ''
    return f'''<section class="slide{w}">
  <div class="left">
    <div class="kicker">{kicker}</div>
    <h2>{h2}</h2>
    <p class="subtitle">{sub}</p>
    {left}
  </div>{r}
</section>'''


def cmp(kicker, h2, sub, left, right):
    return f'''<section class="slide compact compare">
  <div class="head">
    <div class="kicker">{kicker}</div>
    <h2>{h2}</h2>
    <p class="subtitle">{sub}</p>
  </div>
  <div class="left">
    {left}
  </div>
  <div class="right">
    {right}
  </div>
</section>'''


def qa3(kicker, h2, sub, cols):
    """三栏题目页：cols = [(题目卡, 答案卡), ...]"""
    names = ['qa-colA', 'qa-colB', 'qa-colC']
    body = ''
    for (q, a), nm in zip(cols, names):
        body += f'  <div class="qa-col {nm}">{q}{a}</div>\n'
    return f'''<section class="slide compact qa3">
  <div class="head">
    <div class="kicker">{kicker}</div>
    <h2>{h2}</h2>
    <p class="subtitle">{sub}</p>
  </div>
{body}</section>'''
