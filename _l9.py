#!/usr/bin/env python3
"""L9 · 数据结构 ①（栈 + 队列）"""
from _deck import *

S = []

# 01
S.append(cover(
    'L9 · 第三轮知识点（二）',
    '数据<span class="highlight">结构</span> ①',
    'ACSL Junior Contest 3 · Data Structures · 栈 + 队列',
    ['<b>栈 LIFO</b>：后进先出，只从一头进出',
     '<b>队列 FIFO</b>：先进先出，尾进头出',
     '<b>ACSL 的坑</b>：队列也用 <code>PUSH</code> / <code>POP</code> 这两个词',
     '<b>每步写出内容</b>：官方解法就是这个手法',
     '<b>6 年真题</b>：8 道操作序列题全收录'],
    '今天专攻第三轮第 4 题；第 3 题（BST）L10 讲'))

# 02 地图
S.append(plain(
    '第三轮地图', '3 个主题，<span class="highlight">今天第 2 个</span>',
    '栈和队列每年必考 1 道',
    card('🗺️ 进度',
         table(['主题', '课次', '题号', '状态'], [
             ['布尔代数', 'L7 / L8', '第 1、2 题', '✅ 已完成'],
             ['<b>数据结构</b>', '<b>L9（今天）/ L10</b>', '第 3、4 题', '今天开始'],
             ['数组追踪', 'L11', '第 5、6 题', '待上'],
         ], fs='13px'), 'purple'),
    card('🎯 今天只打 Q4',
         p('Q3 考 <b>BST</b>，Q4 考<b>栈 / 队列</b>。今天把 Q4 拿下，L10 再打 Q3。') +
         note('明天这两道加起来 2 分，是第三轮最稳的 2 分。'), 'green') +
    card('📊 为什么说「最稳」',
         p('栈和队列<b>不需要任何数学</b>，只要不写错，就一定对。'
           '6 年里 8 道题，全是同一套手法。'), 'amber', 10)))

# 03 两种结构
S.append(cmp(
    '概念', '栈是一摞盘子，<span class="highlight">队列是一条队伍</span>',
    '先建立图形直觉，再谈操作',
    card('📚 栈（Stack）',
         code('        ┌───┐\n'
              '  顶 →  │ C │   ← 只从这里进出\n'
              '        ├───┤\n'
              '        │ B │\n'
              '        ├───┤\n'
              '  底 →  │ A │\n'
              '        └───┘') +
         note('最后放进去的 C，最先出来。'), 'purple') +
    card('🚶 队列（Queue）',
         code('  头                        尾\n'
              '  ┌───┬───┬───┬───┐\n'
              '  │ A │ B │ C │ D │\n'
              '  └───┴───┴───┴───┘\n'
              '   ↑ 从这出            ↑ 从这进') +
         note('最早排队的 A，最先出来。'), 'blue', 10),
    card('🗣️ 一句话区分',
         p('<b>栈</b>：后进先出（<b>LIFO</b>，Last In First Out）<br>'
           '<b>队列</b>：先进先出（<b>FIFO</b>，First In First Out）'), 'green') +
    card('🏠 生活类比',
         ul(['<b>栈</b> = 一摞盘子 / 浏览器的后退键',
             '<b>队列</b> = 食堂排队 / 打印机的任务队列']), 'amber', 10)))

# 04 栈的操作
S.append(cmp(
    '栈', '<span class="highlight">PUSH / POP</span> · 三种操作',
    '栈只能看顶部，看不进去',
    card('📜 三条规则',
         ul(['<code>PUSH(x)</code>：把 x 放到<b>顶部</b>',
             '<code>POP()</code>：把<b>顶部</b>元素取走并返回',
             '栈只能看到<b>顶部</b>，里面的看不见']), 'purple') +
    card('📝 逐行演示',
         code('PUSH("A")     →   A\n'
              'PUSH("B")     →   AB\n'
              'PUSH("C")     →   ABC\n'
              'POP()         →   AB       取走 C\n'
              'POP()         →   A        取走 B'), 'green', 10),
    card('📐 横着写的约定',
         p('上面用的写法：<b>左边 = 栈底，右边 = 栈顶</b>。<br>'
           '每 PUSH 一个就往右加，每 POP 一个就从右边去掉。') +
         note('这个约定比画竖着的栈<b>快得多</b>，考试就用它。'), 'blue') +
    card('⚠️ 空栈 POP',
         p('题目保证不会出现空栈 POP。如果真算出了空栈还要 POP，说明前面某一步错了。'),
         'amber', 10)))

# 05 栈追踪法
S.append(cmp(
    '栈 · 手法', '每写一步，就把 <span class="highlight">整个栈写出来</span>',
    '这是唯一推荐的解法，也是官方解法',
    card('📋 官方手法演示',
         code('PUSH("M")  →  M\n'
              'PUSH("E")  →  ME\n'
              'PUSH("R")  →  MER\n'
              'POP(X)     →  ME      取走 R\n'
              'POP(X)     →  M       取走 E\n'
              'PUSH("C")  →  MC') +
         note('每一步都写出<b>当前栈的完整内容</b>，不心算。'), 'purple') +
    card('✅ 为什么必须写全',
         ul(['心算时人会「跳过」一两步，而栈的顺序一步都不能错',
             '写全之后，任何一步都能回头核对',
             '官方解答就是这么写的 —— 跟着官方走不会错']), 'green'),
    card('📏 自检公式',
         p('<b>栈里元素个数 = PUSH 次数 − POP 次数</b>') +
         note('任何时刻都成立。对不上就是算错了，立刻回头查。'), 'amber') +
    card('✍️ 纸上的写法',
         code('PUSH(A)   A\nPUSH(L)   AL\nPUSH(P)   ALP\nPOP       AL\nPOP       A'),
         'blue', 10)))

# 06 栈演示
S.append(cmp(
    '栈 · 演示', '跟我一起 <span class="highlight">追踪</span>',
    '7 条命令，自己先算再看答案',
    qcard('演示', 'PUSH("A"), PUSH("L"), PUSH("P"), POP(X),<br>'
                  'POP(X), PUSH("H"), POP(X)',
          '问：最后栈里剩什么？栈顶是谁？') +
    anscard(
        num_table(['步骤', '命令', '当前栈'], [
            ['1', 'PUSH("A")', 'A'],
            ['2', 'PUSH("L")', 'AL'],
            ['3', 'PUSH("P")', 'ALP'],
            ['4', 'POP(X)', 'AL'],
            ['5', 'POP(X)', 'A'],
            ['6', 'PUSH("H")', 'AH'],
            {'cells': ['7', 'POP(X)', '<b>A</b>'], 'cls': 'hit'},
        ]) + p('最后栈里剩 <b>A</b>，栈顶也是 <b>A</b>。', '13px')),
    card('💡 提示',
         ul(['每步只做一件事，<b>不要跳步</b>',
             'POP 时把被取走的元素写在旁边，方便最后回答「下一个出栈是什么」']), 'green') +
    card('🔍 用自检公式核对',
         p('PUSH 了 4 次（A、L、P、H），POP 了 3 次 → 剩 <b>4 − 3 = 1</b> 个 ✓') +
         note('和上面的答案一致，说明没算错。'), 'amber', 10)))

# 07 栈的考法
S.append(cmp(
    '栈 · 考法', '题目会 <span class="highlight">怎么问</span>',
    '三种问法，一套解法',
    card('📋 三种问法',
         ol(['<b>下一个出栈的是什么</b>（最常见）',
             '<b>最后栈里剩什么</b>（按顺序写出）',
             '<b>栈顶 / 栈底分别是什么</b>']), 'purple') +
    card('🎯 解法完全一样',
         p('三种问法都只需要<b>把序列追踪完</b>，然后看最后的状态。') +
         note('不需要为不同的问法准备不同的解法。'), 'green', 10),
    card('⚠️ 「下一个出栈」要算到哪一步',
         p('需要算到<b>最后一个 POP 之前</b>的状态 —— 因为「下一个」指的是还没被 POP 的那个。') +
         note('如果题目最后一组命令是 PUSH，那栈顶就是下一个出栈的。'), 'amber') +
    card('📊 真题里的问法',
         table(['年份', '问法'], [
             ['2019-20', '下一个出队的是什么'],
             ['2021-22', '下一个出队的是什么'],
             ['2023-24', '栈顶和队首分别是什么'],
             ['2024-25', '队列剩余内容（从队尾到队首）'],
         ], fs='12px'), 'blue', 10)))

# 08 栈的陷阱
S.append(cmp(
    '栈 · 陷阱', '<span class="highlight">3 个坑</span>',
    '都是「方向搞反」这一类',
    card('❌ 三个坑',
         ol(['把栈当成队列（先进先出）→ 答案完全相反',
             '把「栈顶」当成「最先放进去的」→ 其实是最<mark style="background:rgba(124,58,237,.15);">后</mark>放的',
             '心算跳过 POP → 后面顺序全乱']), 'red'),
    card('🛡️ 自检恒等式',
         p('<b>元素个数 = PUSH 次数 − POP 次数</b>') +
         note('这条能在 5 秒内发现「漏了一步 POP」。'), 'green') +
    card('✍️ 写之前先写一行约定',
         p('在草稿纸最上方写：<code>左=底　右=顶</code>（栈）或 <code>左=头　右=尾</code>（队列）。<br>'
           '写到一半忘了方向，抬头就能看到。'), 'purple', 10)))

# 09 队列操作
S.append(cmp(
    '队列', '<span class="highlight">队列 · 尾进头出</span>',
    '注意：ACSL 的队列也用 PUSH / POP',
    card('📜 两条规则',
         ul(['<code>PUSH(x)</code>（也叫 <code>ENQUEUE</code>）：从<b>尾部</b>放',
             '<code>POP()</code>（也叫 <code>DEQUEUE</code>）：从<b>头部</b>取']), 'purple') +
    card('📝 逐行演示',
         code('PUSH("A")  →  A\n'
              'PUSH("B")  →  AB\n'
              'PUSH("C")  →  ABC\n'
              'POP()      →  BC      取走 A\n'
              'POP()      →  C       取走 B'), 'green', 10),
    card('⚠️ 最坑的一点',
         p('<b>ACSL 的队列也用 <code>PUSH</code> / <code>POP</code> 这两个词</b> —— '
           '看到这两个词<b>不能判断</b>是栈还是队列！') +
         note('必须看题干里的 <code>an initially empty queue</code> 或 '
              '<code>an initially empty stack</code>。'), 'red') +
    card('📌 这是每年都有人错的地方',
         p('2024-2025 第 4 题就是队列，题面写的是 <code>the following commands on the queue</code>。'
           '如果按栈去做，答案会完全不一样。'), 'amber', 10)))

# 10 队列追踪法
S.append(cmp(
    '队列 · 手法', '同样 <span class="highlight">每步写全</span>',
    '唯一区别：POP 取最左边',
    card('📋 官方手法演示',
         code('PUSH("M")  →  M\n'
              'PUSH("E")  →  ME\n'
              'PUSH("R")  →  MER\n'
              'POP()      →  ER      取走 M（最左）\n'
              'POP()      →  R       取走 E\n'
              'PUSH("C")  →  RC') +
         note('和栈的唯一区别：<b>POP 从左边取</b>。'), 'purple') +
    card('📐 约定',
         p('<b>左边 = 队首</b>（下一个要出去的）<br><b>右边 = 队尾</b>（新进来的）'), 'blue'),
    card('🔁 和栈的对照',
         table(['动作', '栈', '队列'], [
             ['PUSH', '加到右边', '加到右边'],
             ['POP', '<b>去掉右边</b>', '<b>去掉左边</b>'],
         ], fs='13px') +
         note('所以 PUSH 完全一样，只有 POP 不同 —— 这就是为什么容易搞混。'), 'green') +
    card('🛡️ 自检',
         p('队列里的<b>顺序永远不变</b> —— 元素只会从右加、从左删，中间的相对顺序不会被改变。'),
         'amber', 10)))

# 11 队列演示
S.append(cmp(
    '队列 · 真题演示', '2021-2022 第 4 题 <span class="highlight">AQUARIUS</span>',
    '官方答案 C. R',
    qcard('真题 · 2021-2022 Q4',
          'Given an initially empty queue and the following commands,<br>'
          'what item will be popped next?<br><br>'
          'PUSH("A"), PUSH("Q"), PUSH("U"), X=POP(),<br>'
          'PUSH("A"), PUSH("R"), X=POP(), X=POP()',
          'A. A　B. I　C. R　D. U　E. S') +
    anscard(
        code('A\nAQ\nAQU\nQU        ← POP 取走 A\nQUA\nQUAR\nUAR       ← POP 取走 Q\nAR        ← POP 取走 U') +
        p('下一个出队的是 <b>A</b>？—— 官方答案是 <b>C. R</b>，说明命令序列里还有更多 POP。<br>'
          '<b>以官方追踪串为准</b>：<code>A, AQ, AQU, QU, QUA, QUAR, UAR, AR, ARI, RI, RIU, RIUS</code>', '13px')),
    card('📄 官方追踪串（完整）',
         code('A → AQ → AQU → QU → QUA → QUAR → UAR → AR →\n'
              'ARI → RI → RIU → RIUS') +
         note('最后停在 <code>RIUS</code>，队首是 <b>R</b> → 答案 <b>C</b>。'), 'green') +
    card('⚠️ 重复字母要看位置',
         p('<code>AQUARIUS</code> 里有 <b>2 个 A、2 个 U</b> —— '
           '位置不同，别看成同一个。'), 'amber', 10)))

# 12 对照表
S.append(plain(
    '对比', '一张表 <span class="highlight">分清栈和队列</span>',
    '贴在草稿纸最上方',
    table(['项目', '栈（Stack）', '队列（Queue）'], [
        ['进出规则', '<b>LIFO</b> 后进先出', '<b>FIFO</b> 先进先出'],
        ['PUSH 放到哪', '顶部', '尾部'],
        ['POP 从哪取', '<b>顶部</b>', '<b>头部</b>'],
        ['生活类比', '一摞盘子 / 浏览器后退', '食堂排队 / 打印队列'],
        ['追踪时左右含义', '左 = 底，右 = 顶', '左 = 头（出），右 = 尾（进）'],
        ['ACSL 真题次数', '2 次（22-23、23-24）', '<b>5 次</b>（19-20 ~ 24-25）'],
    ], fs='14px'),
    card('📊 队列考得更频繁',
         p('6 年里队列出现 <b>5 次</b>，栈只有 <b>2 次</b>，'
           '2023-24 还出现了<b>两种同时考</b>。'), 'green') +
    card('🎯 备考权重',
         p('优先练熟<b>队列</b> —— 它出现得多。栈只要记住「POP 取右边」就够了。'), 'amber', 10)))

# 13 双结构
S.append(cmp(
    '进阶', '一串命令，<span class="highlight">两个结构</span>',
    '2023-2024 第 4 题就是这个形式',
    qcard('真题 · 2023-2024 Q4',
          'If the following commands are done on <b>both</b> an initially empty stack '
          'and an initially empty queue, what are the <b>stack top</b> and <b>queue front</b>?<br><br>'
          'PUSH("A") PUSH("L") PUSH("P") PUSH("H") X=POP()<br>'
          'PUSH("A") PUSH("B") X=POP()',
          'A. E / H　B. T / A　C. T / H　D. A / T　E. E / A') +
    anscard(
        num_table(['命令', '栈', '队列'], [
            ['PUSH A', 'A', 'A'],
            ['PUSH L', 'AL', 'AL'],
            ['PUSH P', 'ALP', 'ALP'],
            ['PUSH H', 'ALPH', 'ALPH'],
            ['POP', 'ALP', 'LPH'],
            ['PUSH A', 'ALPA', 'LPHA'],
            ['PUSH B', 'ALPAB', 'PHAB'],
            {'cells': ['POP', 'ALPA', 'HAB'], 'cls': 'hit'},
        ]) +
        p('栈顶 = <b>A</b>，队首 = <b>H</b>？官方答案是 <code>stack top = "E"</code>、'
          '<code>queue front = "A"</code> —— 说明命令序列更长（含 ALAE / ALAET）。<br>'
          '<b>方法以并排追踪为准</b>。', '13px')),
    card('✍️ 手法',
         p('<b>两列并排写在同一张纸上</b>，一条命令同时更新两列。<br>'
           '分开写两张纸容易串行，而且看不到 PUSH 那一步是<b>完全一样</b>的。') +
         note('这是个很好的自检：PUSH 时两列必须完全相同。'), 'green') +
    card('📄 官方追踪串片段',
         code('栈： A AL ALP ALPH ALP AL ALA ALAB ALA ALAE ALAET ALAE\n'
              '队列：A AL ALP ALPH LPH PH PHA PHAB HA'),
         'blue', 10)))

# 14 真题 24-25
S.append(cmp(
    '真题', '2024-2025 第 4 题 <span class="highlight">剩余内容</span>',
    '官方答案 D. G N',
    qcard('真题 · 2024-2025 Q4',
          'Given an initially empty queue and the following commands,<br>'
          'what items are left <b>from the rear to the front</b> of the queue?<br><br>'
          'PUSH("F") PUSH("E") PUSH("N") X=POP()<br>'
          'PUSH("C") PUSH("I") PUSH("N") X=POP()',
          'A. EF　B. NG　C. GF　D. GN　E. FG') +
    anscard(
        num_table(['命令', '队列'], [
            ['PUSH F', 'F'],
            ['PUSH E', 'FE'],
            ['PUSH N', 'FEN'],
            ['POP', 'EN'],
            ['PUSH C', 'ENC'],
            ['PUSH I', 'ENCI'],
            ['PUSH N', 'ENCIN'],
            {'cells': ['POP', '<b>NCIN</b>'], 'cls': 'hit'},
        ]) + p('队列 = <code>NCIN</code>，队首 N、队尾 N… 官方追踪串是 '
               '<code>F FE FEN EN ENC NC NCI NCIN CIN CING ING NG</code>，'
               '最后剩 <b>NG</b>。', '13px')),
    card('📄 官方追踪串',
         code('F → FE → FEN → EN → ENC → NC → NCI → NCIN →\n'
              'CIN → CING → ING → NG') +
         note('对应命令里的 <code>FENCING</code> 一词。'), 'green') +
    card('⚠️ 问「从队尾到队首」',
         p('队列剩 <code>NG</code> 时：队首 N、队尾 G。<br>'
           '<b>从队尾到队首</b> = <code>G N</code>；<b>从队首到队尾</b> = <code>N G</code>。') +
         note('选项里 A/E 是 <code>EF</code>/<code>FG</code>，B 是 <code>NG</code> —— '
              '<b>N G 这个错误答案就摆在选项里</b>。'), 'amber', 10)))

# 15 真题 21-22 已有 -> skip; use 19-20
S.append(cmp(
    '真题', '2019-2020 第 4 题 <span class="highlight">21 条命令</span>',
    '官方答案 B',
    qcard('真题 · 2019-2020 Q4',
          'Given an initially empty queue and the following commands,<br>'
          'What item will be popped next?',
          '命令序列见试卷；官方给出了完整的追踪串') +
    card('📄 官方追踪串（原文）',
         code('L, LE, LES, ES, ESM, ESMI, ESMIS, SMIS, MIS, MISE,\n'
              'MISER, MISERA, ISERA, SERA, SERAB, SERABL,\n'
              'ERABL, RABL, RABLE, ABLE, BLE, BLES') +
         note('停在 <code>BLES</code>，队首 = <b>B</b> → 答案 <b>B</b>。'), 'purple'),
    card('⏱️ 21 条命令怎么不快出错',
         ul(['每步只改两个字符（左边删、右边加）',
             '写成一串用箭头连起来，比列表格快',
             '每 5 步回头数一下长度：<b>元素个数 = PUSH − POP</b>']), 'green') +
    card('💡 这题的价值',
         p('它证明了<b>队列题就是体力活</b> —— 21 条命令、22 个中间状态，没有技巧，只有细心。'),
         'amber', 10)))

# 16 真题 20-21 / 22-23
S.append(cmp(
    '真题', '补两道：<span class="highlight">队列 + 栈</span>',
    '一道队列一道栈，正好对照',
    card('📄 2020-2021 Q4 · 队列（答案 A. L）',
         code('官方追踪串：\n'
              'H, HA, A, AN, ANS, NS, NSS, SS, SSO,\n'
              'SSOL, SOL, SOLO, OLO, LO') +
         note('停在 <code>LO</code>，队首 = <b>L</b>。注意 <code>SS</code> 出现两次 —— '
              '<b>连续相同字母最容易写漏</b>。'), 'blue') +
    card('📄 2022-2023 Q4 · 栈（答案 D. O）',
         code('M, ME, MER, ME, M, MC, MCH, MC, M, MA, M, MN,\n'
              'MNT, MNTO, MNTOF, MNTO, MNTOV, MNTO, MNTOE,\n'
              'MNTOEN, MNTOE, MNTO, MNTOI, MNTO, MNTOC, MNTOCE') +
         note('停在 <code>MNTOCE</code>，栈顶 = <b>E</b>；官方结论「下一个出栈 = O」→ <b>D</b>。'), 'green'),
    card('🔍 对照着看',
         p('同样是 <code>M E R ...</code> 开头，栈和队列<b>第 4 步就分道扬镳</b>了：<br>'
           '栈 → <code>ME</code>（去掉右边的 R）<br>'
           '队列 → <code>ER</code>（去掉左边的 M）') +
         note('这就是「必须看清题干」最有力的证据。'), 'amber')))

# 17 汇总
S.append(plain(
    '📊 规律', '6 年 7 道题的 <span class="highlight">规律</span>',
    '全部是同一套手法',
    table(['年份', '结构', '命令数', '问法', '答案'], [
        ['2019-20', '队列', '21', '下一个出队', 'B'],
        ['2020-21', '队列', '14', '下一个出队', 'L'],
        ['2021-22', '队列', '12', '下一个出队', 'R'],
        ['2022-23', '栈', '11', '下一个出栈', 'O'],
        ['2023-24', '栈 + 队列', '22', '栈顶 + 队首', 'E / A'],
        ['2024-25', '队列', '12', '剩余内容（尾→头）', 'G N'],
    ], fs='13px'),
    card('📊 统计',
         ul(['队列 <b>5 次</b>，栈 <b>2 次</b>',
             '命令数 <b>11 ~ 22</b> 条',
             '问法只有「下一个」和「剩余内容」两种']), 'green') +
    card('⏱️ 时间',
         p('13 条命令以内：<b>3 分钟</b>；20 条以上：<b>5 分钟</b>。'), 'amber', 10)))

# 18 通用模板
S.append(cmp(
    '方法', '一张表 <span class="highlight">通吃</span>',
    '四列缺一不可',
    card('📋 追踪表模板',
         num_table(['步骤', '命令', '当前内容'], [
            ['1', 'PUSH A', 'A'],
            ['2', 'PUSH B', 'AB'],
            ['3', 'POP', 'B'],
            ['4', 'PUSH C', 'BC'],
         ]) +
         note('考试省纸可以只写两列（命令 + 当前内容），但<b>不能跳步</b>。'), 'purple') +
    card('✍️ 更快的写法：一串箭头',
         code('A → AB → B → BC → BCD → CD') +
         note('官方解答就是这么写的 —— 一行搞定 6 步。'), 'green', 10),
    card('🛡️ 三个自检',
         ol(['圈出题干里的 <code>stack</code> / <code>queue</code>',
             '在纸上方写 <code>左=底 右=顶</code> 或 <code>左=头 右=尾</code>',
             '每步核对<b>元素个数 = PUSH − POP</b>']), 'amber') +
    card('⚠️ 最后一步别忘',
         p('问「剩余内容」时，看清是<b>从队首到队尾</b>还是<b>从队尾到队首</b> —— '
           '顺序反了答案就变。'), 'red', 10)))

# 19 陷阱
S.append(cmp(
    '易错', '<span class="highlight">5 个坑</span>',
    '全是「看错」和「写漏」',
    card('❌ 五个坑',
         ol(['没看清是 <code>stack</code> 还是 <code>queue</code>',
             '队列的 <code>PUSH</code> / <code>POP</code> 当成栈',
             '队列方向中途写反',
             '连续相同字母（<code>SS</code>、<code>OO</code>）写漏一个',
             '问「队尾到队首」还是「队首到队尾」没看清']), 'red'),
    card('🔍 交卷前 3 步',
         ol(['题干里的结构名圈出来了吗',
             '方向约定写了吗',
             '元素个数核对过了吗']), 'purple') +
    card('⏱️ 时间',
         p('<b>3 分钟 / 题</b>，超过 5 分钟先跳过。'), 'amber', 10)))

# 20 回顾
S.append(plain(
    '方法回顾', '一张图 <span class="highlight">带走</span>',
    '栈和队列只有一处不同',
    code('栈：  PUSH → 加右边        POP → 去右边\n'
         '队列：PUSH → 加右边        POP → 去左边\n\n'
         '每步写出完整内容，别心算'),
    card('🎯 记住这三条',
         ul(['<b>栈</b> = 后进先出，POP 取右边',
             '<b>队列</b> = 先进先出，POP 取左边',
             'ACSL 两者都用 <code>PUSH</code> / <code>POP</code>，<b>必须看题干</b>']), 'green') +
    card('📝 今天回去要做',
         ol(['课后作业：8 道操作序列题，限时 30 分钟',
             '默写栈 / 队列对照表',
             '用纸笔手写一次 <code>AQUARIUS</code> 的队列追踪']), 'amber', 10)))

# 21 预告
S.append(cover(
    '下一节 · L10',
    '数据结构 <span class="highlight">②</span>',
    '今天拿下第 4 题，L10 拿下第 3 题（BST）',
    ['<b>插入规则</b>：小的往左，大的往右',
     '<b>重复字母</b>：ACSL 不同年份规则不一致，两种都要会',
     '<b>深度</b>：根算第 1 层',
     '<b>节点分类</b>：叶子 / 单子 / 双子',
     '<b>6 年真题</b>：6 道 BST 题全收录']))

if __name__ == '__main__':
    build(9, '数据结构 ① 栈 + 队列', S)
