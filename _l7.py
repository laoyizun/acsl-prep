#!/usr/bin/env python3
"""L7 · 布尔代数 ①（运算 + 真值表 + 有序对计数）"""
from _deck import *

A, B, C = ov('A'), ov('B'), ov('C')
S = []

# 01 封面
S.append(cover(
    'L7 · 第三轮知识点（一）',
    '布尔<span class="highlight">代数</span>',
    'ACSL Junior Contest 3 · Boolean Algebra · 运算 / 真值表 / 有序对计数',
    ['<b>AND / OR / NOT</b> 三个运算 —— 真值表就是一切',
     '<b>优先级</b>：NOT 最高，括号永远最高',
     '<b>有序对计数</b>：第三轮第 1 题的固定题型',
     '<b>巧算</b>：先化简再数，比硬枚举快 3 倍',
     '<b>6 年真题</b>：布尔代数 12 道全部收录'],
    '本课只讲「运算 + 数有序对」，化简留到 L8'))

# 02 第三轮地图
S.append(plain(
    '第三轮地图', 'Contest 3 考 <span class="highlight">3 个主题</span>',
    '三个主题各占 2 分，没有主次之分',
    card('🗺️ 第三轮的 6 分怎么分',
         table(['#', '主题', '考什么', '课次', '题号'], [
             ['1', '<b>布尔代数</b>', '化简 + 有序对计数', '<b>L7 / L8（今天）</b>', '第 1、2 题'],
             ['2', '数据结构', 'BST + 栈队列追踪', 'L9 / L10', '第 3、4 题'],
             ['3', '数组追踪', '二维数组改写统计', 'L11', '第 5、6 题'],
         ]) + note('放弃任何一个主题，最多只能拿 4/6 —— 没有能省的地方。'),
         'purple'),
    card('⚠️ 2024-2025 起的变化',
         p('短答题从 <b>5 题</b> 扩到 <b>6 题</b>，多出来的第 6 题是<b>数组追踪</b>。'
           '所以数组追踪变成了 <b>2 分</b>，和布尔代数、数据结构平起平坐。'),
         'amber', 10) +
    practice('今天的目标', p('把第 1 题（有序对计数）变成<b>3 分钟内必得分</b>。第 2 题（化简）L8 再打。', '14px'))))

# 03 题型全景
S.append(plain(
    '题型全景', '6 年真题 <span class="highlight">只出两种题</span>',
    '先看全貌，再逐个击破',
    card('🧩 题型 A · 有序对计数',
         p('英文原题：<code>How many ordered pairs make the following Boolean expression TRUE?</code>') +
         p('选项固定是 <b>A. 0　B. 1　C. 2　D. 3　E. 4</b>（2 个变量）；'
           '3 个变量时是 <b>0 ~ 8</b>。') +
         note('这是本课的重点 —— 也是第三轮第 1 题最常见的形态。'),
         'purple') +
    card('🧩 题型 B · 化简',
         p('英文原题：<code>Simplify the following Boolean expression:</code>') +
         p('5 个选项是 5 个不同的表达式，只有 1 个与原式<b>等价且最简</b>。'),
         'blue', 10),
    card('🔗 两种题是同一件事的两面',
         ul(['<b>计数题</b>的最快解法 = 先化简，化简成 <code>A</code> / <code>1</code> / <code>AB</code> 后直接数',
             '<b>化简题</b>的正确性验证 = 枚举真值表，两边逐行对照',
             '所以只要把「化简」练透，两种题一起拿下'])) +
    card('📅 6 年的题型分布',
         table(['年份', 'Q1', 'Q2'], [
             ['2019-20', '化简', '有序三元组为 FALSE'],
             ['2020-21', '化简', '有序对 → 2 个'],
             ['2021-22', '<b>有序对</b> → (0,0)', '化简'],
             ['2022-23', '化简', '化简（结果 0）'],
             ['2023-24', '<b>有序对</b> → 3 个', '化简'],
             ['2024-25', '<b>有序对</b> → 4 个', '化简'],
         ], fs='12.5px'),
         'amber', 10)))

# 04 AND
S.append(cmp(
    '基础运算 1 / 3', '<span class="highlight">AND</span>（与）· 两个都是 1 才得 1',
    '写法和真值表都要背下来',
    card('📋 真值表',
         table(['A', 'B', 'A · B'], [
             ['0', '0', '0'], ['0', '1', '0'], ['1', '0', '0'],
             {'cells': ['1', '1', '<b>1</b>'], 'cls': 'hit'},
         ], fs='14px') +
         note('只有最后一行是 1 —— 这就是「与」的全部含义。'), 'purple') +
    card('✍️ 三种写法完全等价',
         p('<code>AB</code>　=　<code>A · B</code>　=　<code>A AND B</code>') +
         p('ACSL 最爱写 <b><code>AB</code></b> —— <b>省略乘号</b>，两个字母贴在一起就是 AND。'),
         'green', 10),
    card('🍽️ 生活类比',
         p('门禁要「刷卡 <b>AND</b> 刷脸」两样都过才开门 —— 少一样都进不去。'), 'blue') +
    card('⚠️ 最容易错的一点',
         p('<code>AB</code> 不是两位数「A 乘 B 得 AB」，是 <code>A AND B</code>。<br>'
           '看到 <code>AB</code> 就读成「A 与 B」。'), 'red', 10)))

# 05 OR
S.append(cmp(
    '基础运算 2 / 3', '<span class="highlight">OR</span>（或）· 有一个 1 就得 1',
    '最容易错的是把 + 当成加法',
    card('📋 真值表',
         table(['A', 'B', 'A + B'], [
             {'cells': ['0', '0', '<b>0</b>'], 'cls': 'hl'},
             ['0', '1', '1'], ['1', '0', '1'], ['1', '1', '1'],
         ], fs='14px') +
         note('只有第一行是 0 —— 「或」非常宽松。'), 'purple') +
    card('✍️ 写法', p('<code>A + B</code>　=　<code>A OR B</code>'), 'green', 10),
    card('🍽️ 生活类比',
         p('门禁「刷卡 <b>OR</b> 刷脸」—— 任意一样通过就能进。'), 'blue') +
    card('⚠️ + 不是加法',
         p('<code>1 + 1 = 1</code>，不是 2。布尔代数里<b>没有 2</b>，只有 0 和 1。<br><br>'
           '另外：<code>A + A = A</code>（不是 2A）、<code>A + 0 = A</code>、<code>A + 1 = 1</code>。'),
         'red', 10)))

# 06 NOT
S.append(cmp(
    '基础运算 3 / 3', '<span class="highlight">NOT</span>（非）· 取反',
    'ACSL 用上划线，这条横线会跟着你走到第四轮',
    card('📋 真值表',
         table(['A', 'NOT A'], [['0', '<b>1</b>'], ['1', '<b>0</b>']], fs='14px') +
         note('两行，互换而已。'), 'purple') +
    card('✍️ 三种写法',
         table(['写法', '样子', '说明'], [
             ['上划线', f'<b>{A}</b>', 'ACSL 官方用这个'],
             ['波浪线', '<code>~A</code>', '部分教材和代码里用'],
             ['英文', '<code>NOT A</code>', '题面里会说'],
         ], fs='13px'), 'green', 10),
    card('🔁 双重否定', p(f'NOT NOT A = A，写成 {ov("A")} 再套一道横线就回到 <code>A</code>。'), 'blue') +
    card('⭐ 两条救命的定律',
         p(f'<code>A · {A} = 0</code>　——　一个变量和它的反，不可能同时为真<br>'
           f'<code>A + {A} = 1</code>　——　一个变量和它的反，必有一个为真') +
         note('L8 的化简全靠这两条。'), 'amber', 10)))

# 07 三运算汇总
S.append(plain(
    '总结', '一张表 <span class="highlight">看完 3 个运算</span>',
    '这张表必须背下来，后面所有题都在查它',
    table(['A', 'B', 'A·B<br><span style="font-weight:400;font-size:11px;">AND</span>',
           'A+B<br><span style="font-weight:400;font-size:11px;">OR</span>',
           f'{A}<br><span style="font-weight:400;font-size:11px;">NOT</span>',
           f'{B}<br><span style="font-weight:400;font-size:11px;">NOT</span>',
           'A⊕B<br><span style="font-weight:400;font-size:11px;">XOR</span>'], [
        ['0', '0', '0', '0', '1', '1', '0'],
        ['0', '1', '0', '1', '1', '0', '1'],
        ['1', '0', '0', '1', '0', '1', '1'],
        ['1', '1', '1', '1', '0', '0', '0'],
    ], fs='15px'),
    card('📌 怎么用这张表',
         ul(['做题时<b>不存在「想一想」</b> —— 直接查表',
             '记不住就自己画：2 个变量永远只有 4 行',
             '这 4 行能推演出第三轮的所有题'])) +
    card('⚠️ Junior 组不考 XOR',
         p('<code>A⊕B</code>（异或）在 Junior 卷里<b>没出现过</b>，但见到要认识：'
           '「两个不一样才得 1」。'), 'amber', 10)))

# 08 优先级
S.append(cmp(
    '优先级', '先算谁？<span class="highlight">NOT &gt; AND &gt; OR</span>',
    '这是唯一需要死记的一条',
    card('📊 优先级从高到低',
         code('① 括号  ( )        ← 最高，永远最先算\n'
              '② NOT              ← 上划线 / ~ / NOT\n'
              '③ AND              ← AB / A·B\n'
              '④ OR               ← A+B') +
         note('同级的从左往右算。'), 'purple') +
    card('✅ 三个例子',
         table(['写法', '等于', '为什么'], [
             ['A + BC', 'A + (BC)', 'AND 比 OR 高'],
             [f'{A}B', f'({A})(B)', 'NOT 比 AND 高'],
             [f'A + {B} · C', f'A + (({B})(C))', '两层都不一样'],
         ], fs='13px'), 'green', 10),
    card('⚠️ AND 比 OR 高',
         p('这是<b>唯一</b>反直觉的地方。学生凭直觉会把 <code>A + BC</code> 读成 <code>(A + B)C</code>，'
           '这是错的。'), 'amber') +
    card('🛡️ 保命办法',
         p('拿不准就<b>加括号</b>。加括号永远不会改变原意，只会让你算对。<br><br>'
           '养成习惯：<b>看到没有括号的式子，先在心里补满括号。</b>'), 'red', 10)))

# 09 课堂练习
S.append(qa3(
    '课堂练习', '3 道 <span class="highlight">热身</span>', '先自己算，再展开答案',
    [
        (qcard('练习 1', 'A = <b>1</b>　B = <b>0</b>', '求 <code>A + B</code> 和 <code>AB</code><br>各等于多少？'),
         anscard(code('A + B = 1 + 0 = 1\nAB    = 1 · 0 = 0') + p('「或」有一个 1 就是 1；「与」有一个 0 就是 0。', '13px'))),
        (qcard('练习 2', f'A = <b>0</b>　B = <b>0</b>', f'求 <code>{A} + B</code> 和 <code>{A}{B}</code><br>各等于多少？'),
         anscard(code('~A + B  = 1 + 0 = 1\n~A · ~B = 1 · 1 = 1') + p('两个都是 0 时，它们的「反」都是 1。', '13px'))),
        (qcard('练习 3', 'A = <b>1</b>　B = <b>1</b>　C = <b>0</b>', '求 <code>A + BC</code> 和 <code>(A+B)C</code><br>各等于多少？'),
         anscard(code('A + BC  = 1 + (1·0) = 1 + 0 = 1\n(A+B)C = (1+1)·0 = 1·0  = 0') +
                 p('⚠️ 两个结果<b>不一样</b> —— 这就是优先级的差别。', '13px'))),
    ]))

# 10 真值表模板
S.append(cmp(
    '工具 1 / 3', '真值表 · <span class="highlight">万能解法</span>',
    '2 个变量 4 行，3 个变量 8 行',
    card('📋 2 个变量 · 4 行',
         table(['#', 'A', 'B'], [['1', '0', '0'], ['2', '0', '1'], ['3', '1', '0'], ['4', '1', '1']], fs='14px') +
         note('顺序 = 二进制计数：00 → 01 → 10 → 11。<b>不要乱跳</b>，跳了就会漏。'), 'purple') +
    card('📋 3 个变量 · 8 行',
         table(['#', 'A', 'B', 'C'], [
             ['1', '0', '0', '0'], ['2', '0', '0', '1'], ['3', '0', '1', '0'], ['4', '0', '1', '1'],
             ['5', '1', '0', '0'], ['6', '1', '0', '1'], ['7', '1', '1', '0'], ['8', '1', '1', '1'],
         ], fs='12.5px'), 'blue', 10),
    card('⏱️ 为什么值得画',
         ul(['2 个变量只有 4 种组合，<b>枚举一遍就知道答案</b>',
             '这就是「有序对计数」的标准解法',
             '化简算错时，真值表能兜底']),
         'green') +
    card('⏱️ 时间',
         p('2 个变量 <b>1 分钟</b>，3 个变量 <b>2 分钟</b>。'), 'amber', 10)))

# 11 真值表实战
S.append(cmp(
    '工具 1 · 演示', '用真值表 <span class="highlight">数有序对</span>',
    '照这个格式写，一道题 1 分钟',
    qcard('演示', f'How many ordered pairs make <b>A + {B}</b> TRUE?',
          '选项：A. 0　B. 1　C. 2　D. 3　E. 4') +
    anscard(
        table(['A', 'B', f'{B}', f'A + {B}', '真?'], [
            ['0', '0', '1', '1', '✅'],
            ['0', '1', '0', '0', ''],
            ['1', '0', '1', '1', '✅'],
            ['1', '1', '0', '1', '✅'],
        ], fs='12.5px') +
        p('4 行里 <b>3 行</b>为真 → 答案 <b>D. 3</b>', '13.5px')),
    card('📐 要点',
         ul(['先单独算一列 <b>NOT B</b>，再算整列',
             '每一行独立判断，不要跨行推理',
             '最后数 ✅ 的个数'])) +
    card('⚠️ 「有序」是什么意思',
         p('有序对是 <b>(A, B)</b> —— <code>(0,1)</code> 和 <code>(1,0)</code> 是<b>两个不同</b>的答案。<br><br>'
           '英文：2 个变量叫 <b>ordered pair</b>，3 个变量叫 <b>ordered triple</b>。'),
         'amber', 10)))

# 12 FALSE 怎么数
S.append(cmp(
    '工具 1 · 变体', '问 <span class="highlight">FALSE</span> 怎么办',
    '每年都有人栽在 TRUE / FALSE 上',
    card('🔀 两种做法', ol([
        '<b>总数减法</b>：数出为真的个数，用总数减（2 变量 4 个 / 3 变量 8 个）',
        '<b>加一层 NOT</b>：给整个表达式套上 NOT，再数为真的个数',
    ]) + note('推荐第一种 —— 不容易多错一层。'), 'purple') +
    card('📄 真题原型',
         qcard('2019-2020 Q2',
               'Which ordered triples make the following boolean expression <b>FALSE</b>?',
               '官方答案：<b>(1,1,0)</b>'),
         'blue', 10),
    card('⚠️ 三处要看清楚',
         ul(['<b>TRUE</b> 还是 <b>FALSE</b>',
             '<b>ordered pair</b>（2 个变量）还是 <b>ordered triple</b>（3 个变量）',
             '问<b>「多少个」</b>（选项是数字）还是<b>「哪个」</b>（选项是有序对）']),
         'amber') +
    card('✍️ 动作',
         p('读题第一件事：用笔把 <code>TRUE</code> / <code>FALSE</code> <b>圈出来</b>。<br>'
           '30 秒的事，能救回 1 分。'), 'red', 10)))

# 13 化简三条
S.append(cmp(
    '工具 2 / 3', '化简 · 先记住 <span class="highlight">3 条</span>',
    '这三条覆盖了真题里 80% 的化简步骤',
    card('📜 三条基本定律',
         table(['名称', '式子', '读法'], [
             ['同一律', '<code>A + A = A</code>　<code>A · A = A</code>', '同类项并成一个'],
             ['互补律', f'<code>A + {A} = 1</code>　<code>A · {A} = 0</code>', '变量和它的反'],
             ['恒等律', '<code>A + 1 = 1</code>　<code>A · 1 = A</code><br><code>A + 0 = A</code>　<code>A · 0 = 0</code>', '0 和 1 的特殊行为'],
         ], fs='12.5px'), 'purple') +
    card('⭐ 最值钱的一条',
         p(f'看到 <code>X + {ov("X")}</code> 立刻写 <b>1</b>；看到 <code>X · {ov("X")}</code> 立刻写 <b>0</b>。' +
           '真题里出现率极高。'), 'green', 10),
    card('⚠️ A + 1 = 1，不是 A',
         p('这是<b>最反直觉</b>的一条。「或」的规则是<b>有一个 1 就是 1</b>，所以 1 会把整个式子吃掉。') +
         note('2024-2025 第 1 题就是靠这一条塌成 1 的。'), 'amber') +
    card('🧠 记不住怎么办',
         p('代入两组值验一验。比如 <code>A + 1</code>：A=0 得 1，A=1 得 1 → 恒等于 1 ✓'), 'blue', 10)))

# 14 化简 vs 枚举
S.append(cmp(
    '工具 2 · 演示', '先化简，<span class="highlight">再数</span>',
    '两条路都要会 —— 化简算错时用真值表兜底',
    qcard('演示', f'How many ordered pairs make <b>A(AB + {B})</b> TRUE?',
          '选项：A. 0　B. 1　C. 2　D. 3　E. 4') +
    anscard(code(f'A(AB + ~B)\n= A·AB + A·~B      ← 分配律\n= AB + A~B          ← AA = A\n= A(B + ~B)         ← 提公因式 A\n= A·1               ← B + ~B = 1\n= A                 ← A·1 = A') +
            p('化简成 <code>A</code> → A=1 的两行都成立 → <b>C. 2</b>', '13px')),
    card('⏱️ 两种解法对比',
         table(['方法', '耗时', '可靠性'], [
             ['化简法', '<b>40 秒</b>', '高（但代数学错就全错）'],
             ['真值表', '90 秒', '极高（不会错，只是慢）'],
         ], fs='12.5px') +
         note('考试用化简，检查用真值表。'), 'purple') +
    card('✅ 化简结果只有这几种',
         table(['化简成', '为真的有序对'], [
             ['<code>1</code>', '全部（2 变量 4 / 3 变量 8）'],
             ['<code>0</code>', '一个都没有'],
             ['<code>A</code>', '2 个 / 4 个'],
             ['<code>AB</code>', '1 个 / 2 个'],
             ['<code>A + B</code>', '3 个 / 6 个'],
         ], fs='12.5px'), 'green', 10)))

# 15 四步流程
S.append(plain(
    '专项 · 流程', '4 步 <span class="highlight">拿下计数题</span>',
    '照这个顺序走，一道题 3 分钟',
    code('① 数变量个数\n   → 2 个写 4 行，3 个写 8 行；总数记住（4 或 8）\n\n'
         '② 加满括号\n   → 看清 NOT 盖住几个变量、AND 和 OR 的边界\n\n'
         '③ 化简\n   → 目标：变成  A / ~A / AB / A+B / 1 / 0  之一\n\n'
         '④ 数\n   → 1 对全部；0 对一个没有；A 对一半；AB 对 1 个\n'
         '   → 拿不准就画真值表逐行代入') +
    practice('顺序不能颠倒',
             p('很多人上来就画真值表，4 行写满才发现只要化简一步就出答案。<b>先看能不能化简</b>，'
               '化不动再枚举。', '14px'), 12),
    card('🔢 秒算表（必背）',
         table(['化简结果', '2 变量', '3 变量'], [
             ['<code>1</code>', '<b>4</b>', '<b>8</b>'],
             ['<code>0</code>', '<b>0</b>', '<b>0</b>'],
             ['<code>A</code>', '<b>2</b>', '<b>4</b>'],
             [f'<code>{A}</code>', '<b>2</b>', '<b>4</b>'],
             ['<code>AB</code>', '<b>1</b>', '<b>2</b>'],
             ['<code>A+B</code>', '<b>3</b>', '<b>6</b>'],
             ['<code>A+B+C</code>', '—', '<b>7</b>'],
         ], fs='12.5px'), 'green') +
    card('⚠️ 最容易漏的一格',
         p('<code>A</code> 有 <b>2</b> 个有序对：<code>(1,0)</code> 和 <code>(1,1)</code>。<br>'
           '很多人只想到 <code>(1,1)</code>，忘了 <code>B</code> 取什么都可以。'), 'amber', 10)))

# 16 真题 24-25 Q1
S.append(cmp(
    '专项 · 真题', '2024-2025 第 1 题 <span class="highlight">化简后恒为 1</span>',
    '官方答案 E. 4',
    qcard('真题 · 2024-2025 Q1',
          f'How many ordered pairs make the following Boolean expression <b>TRUE</b>?<br><br>'
          f'<b>A{B} + {ov("AB")} + A</b>',
          '选项：A. 0　B. 1　C. 2　D. 3　E. 4') +
    anscard(
        code(f'A~B + ~(AB) + A\n'
             f'= A~B + (~A + ~B) + A     ← 德摩根：~(AB) = ~A + ~B\n'
             f'= A~B + ~B + (~A + A)     ← 交换律，把互补的放一起\n'
             f'= A~B + ~B + 1            ← ~A + A = 1\n'
             f'= 1                       ← 1 把前面全吃了') +
        p('化简成 <b>1</b> → 4 个有序对<b>全部</b>成立 → <b>E. 4</b>', '13px')),
    card('🔑 关键一步',
         p(f'看到 <code>{A} + A</code> 就立刻写 <b>1</b>，然后<b>整个式子塌掉</b> —— '
           '这是本题唯一的难点。') +
         note('第二项是 <b>NOT(AB)</b>，长横线盖住两个字母，用德摩根断成 ~A + ~B。'), 'green') +
    card('❌ 干扰项分析',
         ul(['<b>A. 0</b> —— 以为一个都不成立',
             '<b>B / C / D</b> —— 化简中途卡住，靠枚举数错',
             '化简不出来的话，画 4 行真值表也能得 4 个 ✅']),
         'amber', 10)))

# 17 真题 23-24 Q1
S.append(cmp(
    '专项 · 真题', '2023-2024 第 1 题 <span class="highlight">化简成 A + B</span>',
    '官方答案 D. 3',
    qcard('真题 · 2023-2024 Q1',
          f'How many ordered pairs make the following Boolean expression <b>TRUE</b>?<br><br>'
          f'<b>A + B({A} + {B})</b>',
          '选项：A. 0　B. 1　C. 2　D. 3　E. 4') +
    anscard(
        code(f'A + B(~A + ~B)\n'
             f'= A + B~A + B~B        ← 分配律展开\n'
             f'= A + ~AB + 0          ← B·~B = 0\n'
             f'= A + ~AB              ← 去掉 0\n'
             f'= A + B                ← 消去律：A + ~AB = A + B') +
        p('化简成 <code>A + B</code> → 4 行里 3 行为真 → <b>D. 3</b>', '13px')),
    card('🔑 用了两条定律',
         ul([f'<code>B · {B} = 0</code> —— 互补律',
             f'<code>A + {A}B = A + B</code> —— <b>消去律</b>（L8 会重点讲）']),
         'green') +
    card('📋 直接画表验证',
         table(['A', 'B', 'A+B', '真?'], [
             ['0', '0', '0', ''],
             ['0', '1', '1', '✅'],
             ['1', '0', '1', '✅'],
             ['1', '1', '1', '✅'],
         ], fs='12px') + note('3 个 ✅ → D. 3 ✓'), 'blue', 10)))

# 18 真题 21-22 Q1
S.append(cmp(
    '专项 · 真题', '2021-2022 第 1 题 <span class="highlight">选项是有序对</span>',
    '官方答案 A. (0,0)',
    qcard('真题 · 2021-2022 Q1',
          f'Which ordered pair makes the following Boolean expression <b>TRUE</b>?<br><br>'
          f'<b>{A}(AB + {B})</b>',
          'A. (0,0)　B. (0,1)　C. (1,0)　D. (1,1)　E. (0,2)'),
    card('⚠️ 这题的选项不是数字',
         p('问「<b>哪个</b>」时选项是具体的<b>有序对</b>，问「<b>多少个</b>」时选项是数字 —— '
           '读题时先看清楚。') +
         note('题面里 <code>ordered pair</code> 前面是 <b>which</b> 还是 <b>how many</b>，决定了解法。'),
         'amber') +
    card('💡 换成代入法更快',
         p('选项只有 4 个有序对时，<b>逐个代进去算</b>往往比化简快 —— '
           '尤其是不确定自己化简对不对的时候。'), 'blue', 10)))

S.append(cmp(
    '专项 · 真题', '2021-2022 第 1 题 <span class="highlight">逐步化简</span>',
    '两个变量都必须为 0',
    card('📐 化简过程',
         code(f'~A(AB + ~B)\n'
              f'= ~A·AB + ~A·~B     ← 分配律\n'
              f'= 0 + ~A~B          ← ~A·A = 0\n'
              f'= ~A~B              ← 去掉 0') +
         note('结果 <code>~A~B</code>：A 为 0 <b>且</b> B 为 0 才成立。'), 'purple') +
    card('✅ 代入验证',
         table(['(A,B)', f'{A}{B}', '真?'], [
             {'cells': ['(0,0)', '1', '<b>✅</b>'], 'cls': 'hit'},
             ['(0,1)', '0', ''],
             ['(1,0)', '0', ''],
             ['(1,1)', '0', ''],
         ], fs='12.5px'), 'green', 10),
    card('🎯 结论',
         p('只有 <code>(0,0)</code> 使表达式为真 → 官方答案 <b>A. (0,0)</b>。') +
         note('注意：这和「有多少个」题的答案是同一个数（1 个），只是问法不同。'),
         'blue')))

# 19 真题 22-23 Q2
S.append(cmp(
    '专项 · 真题', '2022-2023 第 2 题 <span class="highlight">化简成 0</span>',
    '官方答案 A. 0',
    qcard('真题 · 2022-2023 Q2', f'Simplify the following Boolean expression:<br><br>'
                                  f'<b>(AB)({A} + {B})</b>',
          '选项里有一个是 <b>0</b> —— 别不敢选') +
    anscard(
        code(f'(AB)(~A + ~B)\n'
             f'= AB~A + AB~B        ← 分配律\n'
             f'= 0 + 0              ← A·~A = 0，B·~B = 0\n'
             f'= 0') +
        p('化简成 <b>0</b> → 一个有序对都不成立 → <b>A. 0</b>', '13px')),
    card('🔑 为什么一定是 0',
         p(f'<code>AB</code> 要求 A 和 B <b>都为 1</b>；<br>'
           f'<code>{A} + {B}</code> 要求 A 和 B <b>至少一个为 0</b>。<br><br>'
           '两个要求<b>互相矛盾</b>，所以永远为假。'), 'green') +
    card('⚠️ 学生最不敢选的答案',
         p('化简成 <b>0</b> 是完全正常的 —— 说明电路/表达式自相矛盾。'
           '每年都有人因为「总得有几个成立吧」而选错。'), 'amber', 10)))

# 20 陷阱 1
S.append(cmp(
    '陷阱 1 / 3', 'AND 比 OR <span class="highlight">高</span>',
    '没有括号时，先 AND 后 OR',
    card('❌ 错误读法',
         code('A + BC  被读成  (A + B)C') +
         p('这是最常见的第一类错误 —— 因为日常语言里「A 加上 B 和 C」的顺序感很强。'),
         'red') +
    card('✅ 正确读法',
         code('A + BC  =  A + (BC)') +
         p('「AND 结合得更紧」，所以 BC 先算出来，再和 A 做 OR。'), 'green', 10),
    card('🧪 用一组值区分',
         table(['A', 'B', 'C', 'A+(BC)', '(A+B)C', '一样?'], [
             ['0', '1', '0', '0', '0', '一样'],
             ['1', '0', '1', '1', '1', '一样'],
             ['0', '0', '1', '0', '0', '一样'],
             {'cells': ['1', '1', '0', '<b>1</b>', '<b>0</b>', '<b>✘ 不一样</b>'], 'cls': 'hl'},
         ], fs='12px'), 'blue') +
    card('🛡️ 动作',
         p('做题第一步永远是<b>给表达式加满括号</b>。加了括号再算，错不了。'), 'amber', 10)))

# 21 陷阱 2&3
S.append(cmp(
    '陷阱 2-3 / 3', '<span class="highlight">A + 1 = 1</span> 与读题细节',
    '这两条每年都扣分',
    card('❌ 坑 ② A + 1 写成 A',
         p('<code>A + 1</code>：A=0 时得 1，A=1 时得 1 → <b>恒等于 1</b>。<br><br>'
           '学生直觉觉得「A 加了个 1 应该还是 A」，但「或」的规则是<b>有一个 1 就是 1</b>。'),
         'red') +
    card('❌ 坑 ③ 读题漏细节',
         ul(['问 <b>TRUE</b> 还是问 <b>FALSE</b>',
             '问 <b>多少个</b>（选项数字）还是 <b>哪个</b>（选项有序对）',
             '是 <b>ordered pair</b>（2 变量）还是 <b>ordered triple</b>（3 变量）']),
         'red', 10),
    card('📋 考场自检 3 条（30 秒）',
         ol(['变量几个？→ 总数是 4 还是 8',
             '问真还是问假？',
             '选项是数字还是有序对？']), 'purple') +
    card('📊 6 年真题的「假」题',
         p('2019-2020 第 2 题问的是 <b>FALSE</b>，答案是 <code>(1,1,0)</code>。'
           '如果按「问真」去做，会得到 7 个 —— 选项里根本没有。') +
         note('选项里找不到自己的答案时，第一反应应该是「我是不是看反了」。'), 'amber', 10)))

# 22 方法回顾
S.append(plain(
    '方法回顾', '一张图 <span class="highlight">带走</span>',
    '考前 3 分钟过一遍',
    code('① 数变量   →  2 个：4 行    3 个：8 行\n'
         '② 加括号   →  看清 NOT 盖住谁、AND 的边界在哪\n'
         '③ 化简     →  目标：A / ~A / AB / A+B / 1 / 0\n'
         '④ 数       →  查秒算表，或画真值表逐行代入\n'
         '⑤ 对照选项 →  不在选项里，回头检查 TRUE/FALSE 和变量个数'),
    card('⏱️ 达标标准',
         ul(['真值表：<b>1 分钟</b>画完 4 行',
             '化简：<b>2 分钟</b>出结果',
             '计数：<b>3 分钟</b>出答案']), 'green') +
    card('📝 今天回去要做',
         ol(['课后作业：6 年真题 12 道布尔代数题，限时 30 分钟',
             '真值表模板默写 3 遍（2 变量 + 3 变量）',
             '记熟 3 条基本定律和秒算表']), 'amber', 10)))

# 23 L8 预告
S.append(cover(
    '下一节 · L8',
    '布尔代数 <span class="highlight">②</span>',
    'L7 学了「数有序对」，L8 专攻「化简」—— 第三轮第 2 题',
    ['<b>五条化简定律</b>：分配律 / 吸收律 / 消去律 / 互补律 / 重复律',
     '<b>德摩根定律</b>：长横线断开，符号翻转',
     '<b>双向验证</b>：化简完代入真值表核对',
     '<b>6 年真题</b>：7 道化简题全部刷完',
     '<b>今天学的是基础</b>：L8 的每一步都要用到']))

if __name__ == '__main__':
    build(7, '布尔代数 ① 运算 + 真值表 + 有序对计数', S)
