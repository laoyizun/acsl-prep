import re, os, sys

FILES = ['index.html', 'L1.html', 'L2.html', 'L3.html', 'L4.html', 'L5.html',
         'L6.html', 'L7.html', 'L8.html', 'L9.html', 'L10.html', 'L11.html',
         'T1.html', 'T2.html', 'T3.html']
VOID = {'br', 'img', 'hr', 'meta', 'link', 'input', 'source'}

def css_classes(s):
    css = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', s, flags=re.S))
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    return set(re.findall(r'\.([A-Za-z][\w-]*)', css))

def html_classes(s):
    out = set()
    for m in re.findall(r'class="([^"]+)"', s):
        out.update(m.split())
    return out

bad = 0
for f in FILES:
    if not os.path.exists(f):
        print(f'❌ 缺文件 {f}'); bad += 1; continue
    s = open(f, encoding='utf-8').read()
    problems = []

    # 1 标签配平
    for t in ['section', 'div', 'table', 'tr', 'td', 'th', 'ul', 'ol', 'li', 'p',
              'details', 'summary', 'h1', 'h2', 'h3', 'span', 'code', 'b', 'i',
              'strong', 'em', 'nav', 'style', 'script', 'main']:
        o = len(re.findall(rf'<{t}[\s>]', s))
        c = len(re.findall(rf'</{t}>', s))
        if o != c:
            problems.append(f'标签 <{t}> 开{o} 闭{c}')

    # 2 CSS 类双向
    undef = html_classes(s) - css_classes(s)
    if undef:
        problems.append(f'未定义 CSS 类 {sorted(undef)}')

    # 3 details 默认折叠
    if '<details open' in s:
        problems.append('存在 <details open>')

    # 4 页面特有
    if f != 'index.html':
        n_sec = len(re.findall(r'<section class="slide', s))
        m = re.search(r'<span id="total">(\d+)</span>', s)
        if m and int(m.group(1)) != n_sec:
            problems.append(f'total={m.group(1)} 与实际 slide {n_sec} 不符')
    if f.startswith('L') and f != 'L1.html':
        if '<div class="nav">' not in s:
            problems.append('缺 nav')
        if f in ('L7.html', 'L8.html', 'L9.html', 'L10.html', 'L11.html'):
            m = re.search(r'<title>(.*?)</title>', s)
            num = f[1:-5]
            if m and not m.group(1).startswith(f'L{num} · '):
                problems.append(f'title 不是 L{num} 开头: {m.group(1)}')

    # 5 index 的链接都要存在
    if f == 'index.html':
        for href in set(re.findall(r'href="([^"#]+\.html)"', s)):
            if not os.path.exists(href):
                problems.append(f'链接指向不存在的文件 {href}')

    if problems:
        print(f'❌ {f}')
        for p in problems:
            print(f'     {p}')
        bad += 1
    else:
        print(f'✅ {f}')

print('=' * 50)
# index 卡片编号
s = open('index.html', encoding='utf-8').read()
main_area = s[:s.find('📑 真题复习汇总')]
print('课程目录卡片:', re.findall(r'<div class="lesson-num">(L\d+)</div>', main_area))
tarea = s[s.find('📑 真题复习汇总'):s.find('📋 ACSL 中国区赛制速查')]
print('真题栏目卡片:', re.findall(r'<div class="lesson-num">(T\d+)</div>', tarea))
print(f'\n{"全部通过" if bad == 0 else str(bad) + " 个文件有问题"}')
sys.exit(1 if bad else 0)
