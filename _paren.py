"""报告每个 S.append( 块的括号收支，定位漏括号的行"""
import io, sys, tokenize

def report(path):
    src = open(path, encoding='utf-8').read()
    depth = 0
    start = None
    start_line = None
    toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
    for t in toks:
        if t.type == tokenize.OP:
            if t.string in '([{':
                if depth == 0:
                    # 顶层表达式起点
                    line = src.splitlines()[t.start[0] - 1]
                    if line.lstrip().startswith('S.append('):
                        start = t.start[0]
                        start_line = line.strip()[:60]
                depth += 1
            elif t.string in ')]}':
                depth -= 1
                if depth == 0 and start:
                    start = None
    if depth != 0:
        print(f'⚠️ 文件末尾仍有 {depth} 个未闭合括号')
        print(f'   起始于第 {start} 行：{start_line}')
    else:
        print('✓ 括号全部配平')

for p in sys.argv[1:]:
    print(f'--- {p}')
    report(p)
