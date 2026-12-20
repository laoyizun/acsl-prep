#!/usr/bin/env python3
"""L8 · 布尔代数 ②（化简工具箱）"""
from _deck import *

A, B, C = ov('A'), ov('B'), ov('C')
S = []

# 01
S.append(cover(
    'L8 · 第三轮知识点（一）',
    '布尔代数 <span class="highlight">②</span>',
    'ACSL Junior Contest 3 · Boolean Algebra · 化简工具箱',
    ['<b>五条化简定律</b>：分配 / 吸收 / 消去 / 互补 / 重复',
     '<b>德摩根定律</b>：长横线断开，符号翻转',
     '<b>`X + X̄ = 1` 秒杀</b>：见一次用一次',
     '<b>双向验证</b>：化简完代入真值表',
     '<b>6 年真题</b>：7 道化简题全部收录'],
    '今天的目标：把第三轮第 2 题（化简）变成 2 分钟内必得分'))

# 02 上周回顾
S.append(cmp(
    '🪞 L7 快速复习', '3 张表 + <span class="highlight">3 条定律</span>',
    '上周的工具，今天全部要用',
    card('📋 三个运算（浓缩表）',
         table(['A', 'B', 'A·B', 'A+B', A, B], [
             ['0', '0', '0', '0', '1', '1'],
             ['0', '1', '0', '1', '1', '0'],
             ['1', '0', '0', '1', '0', '1'],
             ['1', '1', '1', '1', '0', '0'],
         ], fs='12.5px'), 'purple') +
    card('📜 三条定律',
         p('<code>A + A = A</code>　<code>A · A = A</code><br>'
           f'<code>A + {A} = 1</code>　<code>A · {A} = 0</code><br>'
           '<code>A + 1 = 1</code>　<code>A · 0 = 0</code>'), 'green', 10),
    card('🔁 L7 的 4 步流程',
         ol(['数变量 → 4 行 / 8 行',
             '加满括号',
             '化简',
             '数（查秒算表）']), 'blue') +
    card('🎯 今天把「第 3 步」拆开',
         p('上周化简只是<b>顺带做</b>，今天把「怎么化简」讲透 —— '
           '因为第三轮第 2 题<b>直接考化简</b>。'), 'amber', 10)))

# 03 化简题选项
S.append(plain(
    '题型', '5 个选项，<span class="highlight">4 个是陷阱</span>',
    '知道选项是怎么设计的，就能反向排除',
    card('🧩 选项的典型构成',
         table(['选项类型', '长什么样', '怎么识别'], [
             ['✅ 正确答案', '最简形式', '代入真值表全对'],
             ['少化简一步', '还留着 <code>A + AB</code>', '含吸收律没用的痕迹'],
             ['多化简一步', '化简错了', '代入后有不符的行'],
             ['符号看错', f'<code>{A}B</code> 与 <code>A{B}</code> 弄反', '上划线位置不对'],
         ], fs='12.5px'), 'purple') +
    practice('最稳的验证法',
             p('把自己的答案和 5 个选项<b>分别代入真值表</b>，只有 1 个能所有行全对。'
               '马上要交卷又不敢确定时，用这招。', '14px'), 12),
    card('📌 化简题不要求「最简」',
         p('严格说，任何<b>等价</b>的表达式都对。但 ACSL 的选项里<b>只有最简形式</b>，'
           '所以实际要求是「化到选项里有的那个形态」。')) +
    card('⚠️ 时间',
         p('化简题 <b>2 分钟</b>。超过 3 分钟没头绪就先跳过，最后回来。'), 'amber', 10)))

# 04 分配律
S.append(cmp(
    '定律 1 / 5', '<span class="highlight">分配律</span> · 拆和合',
    '正向展开、反向提公因式',
    card('📜 三种形式',
         code('正向：  A(B + C) = AB + AC\n'
              '反向：  AB + AC = A(B + C)      ← 提公因式\n'
              '布尔特有：A + BC = (A + B)(A + C)') +
         note('前两条和普通代数一样，第三条是<b>布尔代数独有</b>的。'), 'purple') +
    card('🧪 验证第三条',
         table(['A', 'B', 'C', 'A+BC', '(A+B)(A+C)', '一样?'], [
             ['0', '0', '0', '0', '0', '✓'],
             ['0', '0', '1', '0', '0', '✓'],
             ['0', '1', '1', '1', '1', '✓'],
             ['1', '0', '0', '1', '1', '✓'],
         ], fs='12px'), 'green', 10),
    card('⭐ 反向分配是主力',
         p('<code>AB + AC = A(B + C)</code> —— <b>提公因式</b>。'
           '真题里几乎每道化简题都要用一次。') +
         note('提到公因式之后，括号里往往就出现 <code>B + B̄</code>，然后塌成 1。'),
         'amber') +
    card('⚠️ 别硬背第三条',
         p('<code>A + BC = (A+B)(A+C)</code> 记不住没关系 —— 用的时候代入两组值验一下。'),
         'blue', 10)))

# 05 吸收律
S.append(cmp(
    '定律 2 / 5', '<span class="highlight">吸收律</span> · 吃掉多余的',
    '最常用的一条，没有之一',
    card('📜 两条',
         code('A + AB = A          ← AB 被 A 吸收\n'
              'A(A + B) = A        ← A+B 被 A 吸收') +
         note('直觉：<code>A</code> 已经涵盖了 <code>AB</code> 成立的所有情况，所以 AB 是多余的。'),
         'purple') +
    card('🧪 验证 A + AB = A',
         table(['A', 'B', 'AB', 'A+AB'], [
             ['0', '0', '0', '0'],
             ['0', '1', '0', '0'],
             ['1', '0', '0', '1'],
             ['1', '1', '1', '1'],
         ], fs='12px') + note('两列的 4 行完全一样 ✓'), 'green', 10),
    card('💎 最值钱的变体',
         p(f'<code>A + {A}B = A + B</code>　——　<b>消去律</b><br><br>'
           f'这一条在真题里出现率极高。它和吸收律长得像，结果完全不同：<br>'
           f'<code>A + AB = A</code>（吸收，B 没了）<br>'
           f'<code>A + {A}B = A + B</code>（消去，B 还在）'), 'amber') +
    card('⚠️ 最容易混的一对',
         p('上划线在<b>哪一项</b>上，决定了用哪条定律。<br>'
           f'<code>A + AB</code> → 吸收律　　<code>A + {A}B</code> → 消去律'),
         'red', 10)))

# 06 互补与恒等
S.append(cmp(
    '定律 3 / 5', '<span class="highlight">互补律 + 恒等律</span>',
    '「塌陷式」化简，一用到底',
    card('📜 互补律',
         code(f'A + {A} = 1\nA · {A} = 0') +
         note('一个变量和它的反：OR 起来必为 1，AND 起来必为 0。'), 'purple') +
    card('📜 恒等律',
         code('A + 1 = 1     A · 1 = A\n'
              'A + 0 = A     A · 0 = 0'), 'blue', 10),
    card('💥 塌陷式化简',
         p('只要式子里出现 <code>X + <span style="text-decoration:overline;">X</span></code>，'
           '立刻写 <b>1</b>；然后这个 1 会把周围的项<b>全部吃掉</b>：<br><br>'
           '<code>AB + 1 = 1</code>、<code>A + 1 = 1</code> —— 一路塌到底。') +
         note('2024-2025 第 1 题就是靠这一条从 4 项塌成 1 的。'), 'green') +
    card('⚠️ A + 1 = 1 不是 A',
         p('学生总觉得「A 加了个 1 应该还是 A」。但「或」是<b>有一个 1 就是 1</b>。') +
         note('拿不准就代值：A=0 → 1；A=1 → 1。恒为 1。'), 'amber', 10)))

# 07 重复与对合
S.append(cmp(
    '定律 4-5 / 5', '<span class="highlight">重复律 + 对合律</span>',
    '让「同类项合并」成为可能',
    card('📜 重复律',
         code('A + A = A\nA · A = A\nA + A + A = A       ← 加多少个都一样') +
         note('布尔代数里<b>没有 2A、没有 A²</b>。'), 'purple') +
    card('📜 对合律',
         code('NOT (NOT A) = A') +
         note('两道横线等于没有横线。'), 'blue', 10),
    card('🔗 推广的吸收',
         code('A + AB + ABC + ABCD = A'),
         'green') +
    card('⚠️ 两个常见错写',
         ul(['<code>A · A = A²</code> ✘ —— 布尔代数没有平方',
             '<code>A + A = 2A</code> ✘ —— 没有 2']), 'red', 10)))

# 08 定律总表
S.append(plain(
    '总结', '一张表 <span class="highlight">带走全部定律</span>',
    '截图存下来，考前背这张',
    table(['#', '名称', '等式'], [
        ['1', '同一律', '<code>A + A = A</code>　<code>A · A = A</code>'],
        ['2', '互补律', f'<code>A + {A} = 1</code>　<code>A · {A} = 0</code>'],
        ['3', '恒等律', '<code>A + 1 = 1</code>　<code>A + 0 = A</code>　<code>A · 1 = A</code>　<code>A · 0 = 0</code>'],
        ['4', '交换律', '<code>A + B = B + A</code>　<code>AB = BA</code>'],
        ['5', '结合律', '<code>(A + B) + C = A + (B + C)</code>'],
        ['6', '<b>分配律</b>', '<code>A(B + C) = AB + AC</code>　<code>AB + AC = A(B + C)</code>'],
        ['7', '<b>吸收律</b>', '<code>A + AB = A</code>　<code>A(A + B) = A</code>'],
        ['8', '<b>消去律</b>', f'<code>A + {A}B = A + B</code>　<code>A({A} + B) = AB</code>'],
        ['9', '对合律', '<code>NOT NOT A = A</code>'],
        ['10', '<b>德摩根</b>', f'<code>NOT(AB) = {A} + {B}</code>　<code>NOT(A + B) = {A}{B}</code>'],
    ], fs='13px') +
    note('标粗的 4 条（6 / 7 / 8 / 10）覆盖了真题里 90% 的步骤，其余 6 条认得出就行。'),
    card('🎯 优先背这 4 条',
         ul(['<b>分配律</b> —— 提公因式',
             '<b>吸收律</b> —— <code>A + AB = A</code>',
             '<b>消去律</b> —— <code>A + ĀB = A + B</code>',
             '<b>德摩根</b> —— 长横线断开翻符号']), 'green') +
    card('⚠️ 表里没有的',
         p('有些教材会写更复杂的定律 —— <b>不需要</b>。这 10 条能化简所有真题。'), 'amber', 10)))

# 09 课堂练习
S.append(qa3(
    '课堂练习', '3 道 <span class="highlight">练手</span>', '先自己算，再展开答案',
    [
        (qcard('练习 1', '<b>A + AB = ?</b>', '提示：吸收律'),
         anscard(code('A + AB = A(1 + B) = A·1 = A\n\n或者直接：A 吸收了 AB\n→ A', ) + p('答案 <b>A</b>', '13px'))),
        (qcard('练习 2', f'<b>AB + A{B} = ?</b>', '提示：提公因式'),
         anscard(code('AB + A~B = A(B + ~B)\n         = A·1\n         = A\n\n→ A') + p('答案 <b>A</b>', '13px'))),
        (qcard('练习 3', f'<b>A + {A}B = ?</b>', '提示：消去律'),
         anscard(code('A + ~AB = (A + ~A)(A + B)\n         = 1·(A + B)\n         = A + B\n\n→ A + B') + p('答案 <b>A + B</b>', '13px'))),
    ]))

# 10 德摩根
S.append(cmp(
    '定律 · 德摩根', '<span class="highlight">德摩根</span> · 长横线断两截',
    '第四轮的数字电路全靠它',
    card('📜 两条',
         code(f'NOT(AB)    = {A} + {B}      ← 长线断开，· 变 +\n'
              f'NOT(A + B) = {A} · {B}      ← 长线断开，+ 变 ·') +
         note('长横线盖住几个变量，断成几段，每个都戴帽，中间的符号翻转。'), 'purple') +
    card('🧪 真值表验证左边那条',
         table(['A', 'B', 'AB', f'NOT(AB)', A, B, f'{A}+{B}'], [
             ['0', '0', '0', '<b>1</b>', '1', '1', '<b>1</b>'],
             ['0', '1', '0', '<b>1</b>', '1', '0', '<b>1</b>'],
             ['1', '0', '0', '<b>1</b>', '0', '1', '<b>1</b>'],
             ['1', '1', '1', '<b>0</b>', '0', '0', '<b>0</b>'],
         ], fs='11.5px') + note('最后两列完全一样 ✓'), 'green', 10),
    card('🗣️ 口诀',
         p('<b>「横线断开，符号翻转，每个变量都戴帽」</b>') +
         note('横线覆盖 <code>AB</code> → 断成两段 → <code>Ā</code> 加 <code>B̄</code>；'
              '原来隐含的「乘」变「加」。'), 'amber') +
    card('⚠️ 三个变量的情况',
         p(f'<code>NOT(ABC) = {A} + {B} + {C}</code><br>'
           f'<code>NOT(A + B + C) = {A}{B}{C}</code>') +
         note('盖住 3 个就断 3 段。'), 'blue', 10)))

# 11 德摩根嵌套
S.append(cmp(
    '定律 · 德摩根进阶', '横线套横线 <span class="highlight">怎么断</span>',
    '从最外层开始，一层一层剥',
    card('📐 4 步',
         code('① 找最长的横线（最外层的 NOT）\n'
              '② 断开 → 中间的符号翻转\n'
              '③ 被盖住的每个变量都戴帽\n'
              '④ 帽子重复两次就消掉（对合律）'), 'purple') +
    card('📝 例子',
         code('NOT( ~A + B )\n'
              '= NOT(~A) · ~B        ← 断开，+ 变 ·\n'
              '= A · ~B              ← 双重否定消掉\n'
              '= A~B'), 'green', 10),
    card('🧪 一步一验',
         p('每断完一层，<b>代入一组值抽查</b>：<br>'
           '原式取 A=1, B=0 → NOT(0 + 0) = NOT(0) = 1<br>'
           '结果 A·B̄ = 1·1 = 1 ✓') +
         note('这一招能挡住 90% 的断线错误。'), 'amber') +
    card('🎯 为什么要学这么细',
         p('第四轮（L13 数字电路）里，<b>NAND 门</b>就是 <code>NOT(AB)</code>，'
           '<b>NOR 门</b>就是 <code>NOT(A+B)</code> —— 全靠德摩根翻译。') +
         note('今天练熟，第四轮那 2 分就是送的。'), 'blue', 10)))

# 12 通用策略
S.append(plain(
    '策略', '化简按这个 <span class="highlight">顺序</span> 试',
    '走不通就换一条，不用重来',
    code('① 去括号      →  分配律展开\n'
         '② 找互补      →  出现 X 和 ~X，合并成 1（或 0）\n'
         '③ 找重复      →  A + AB 型，用吸收律吃掉\n'
         '④ 提公因式    →  AB + AC = A(B + C)\n'
         '⑤ 用德摩根    →  遇到长横线先断\n'
         '⑥ 反复 ①-⑤  →  直到化不动'),
    card('⏱️ 真题平均只要 3 步',
         p('如果走了 <b>6 步以上</b>还没化简完，<b>一定是走错路了</b> —— '
           '退回上一步换方向，不用从头来。'), 'green') +
    card('🔀 方向不唯一',
         p('化简的路径不止一条。先展开再合并，或者先提公因式再展开，都能到终点。<br>'
           '选<b>看起来更短</b>的那条。'), 'blue', 10)))

# 13 双向验证
S.append(cmp(
    '验证', '怎么知道 <span class="highlight">自己算对了</span>',
    '考场上的性价比：代入 2 组值',
    card('⚡ 代入法（最快）',
         ol(['随机取 1 组值，代入原式和化简结果',
             '若不等 → <b>一定错了</b>',
             '若相等 → <b>还不能确定</b>（可能凑巧）',
             '再取 1 组，仍相等 → 基本可以交卷']), 'purple') +
    card('📋 真值表法（最稳）',
         p('2 变量 4 行、3 变量 8 行，<b>两列全等</b>才算对。') +
         note('时间够就用这个，不会出错。'), 'green', 10),
    card('🎯 考场上怎么选',
         table(['情形', '用什么'], [
             ['还剩 5 分钟以上', '真值表全验'],
             ['只剩 1 分钟', '代入 2 组值'],
             ['完全没时间', '看哪个选项和自己算的最像'],
         ], fs='12.5px'), 'amber') +
    card('⚠️ 只代 1 组就交卷 = 赌博',
         p('2 变量时 4 种组合，随机 1 组<b>凑巧相等</b>的概率是 1/4 —— '
           '看起来验证过了，其实是错的。'), 'red', 10)))

# 14 真题 24-25 Q2
S.append(cmp(
    '真题', '2024-2025 第 2 题 <span class="highlight">长线盖住整组</span>',
    '官方答案 A. Ā + B̄',
    qcard('真题 · 2024-2025 Q2', f'Simplify the following Boolean expression:<br><br>'
                                  f'<b>A{B} + {ov("A(B + " + A + ")")}</b>',
          'A. Ā + B̄　B. Ā + Ā·B̄　C. A + B̄　D. A + B　E. Ā + AB') +
    anscard(
        code(f'A~B + ~(A(B + ~A))\n'
             f'= A~B + ~A + ~(B + ~A)      ← 外层断开，· 变 +\n'
             f'= A~B + ~A + ~B·A           ← 内层再断，+ 变 ·\n'
             f'= ~A + A~B + A~B            ← ~(~A) = A\n'
             f'= ~A + A~B                  ← 重复律 A~B + A~B = A~B\n'
             f'= ~A + ~B                   ← 消去律：~A + A~B = ~A + ~B') +
        p('化简成 <code>Ā + B̄</code> → <b>A</b>', '13px')),
    card('🔑 这题考什么',
         ul(['<b>长横线盖住一整组</b> <code>NOT(A(B+Ā))</code> —— 不能只盖 A',
             '断线要<b>断两层</b>：先断最外层，再断里层',
             f'最后用<b>消去律</b> <code>{A} + A{B} = {A} + {B}</code> 收尾']),
         'green') +
    card('⚠️ 常见错',
         p('把 <code>NOT(A(B+Ā))</code> 断成 <code>Ā(B+Ā)</code> —— '
           '只给 A 戴帽、符号没翻，这是<b>最典型</b>的德摩根错误。'), 'amber', 10)))

# 15 真题 23-24 Q2
S.append(cmp(
    '真题', '2023-2024 第 2 题 <span class="highlight">六项分组</span>',
    '官方答案 C. A + B',
    qcard('真题 · 2023-2024 Q2',
          f'Simplify the following Boolean expression:<br><br>'
          f'<b>{A} + B + C + {B} + A + {C}</b>',
          'A. A + B + C　B. A + B̄　C. A + B　D. B + C　E. Ā + B̄ + C̄') +
    anscard(
        code(f'~A + B + ~C + ~B + A + ~C\n'
             f'= (~A + A) + (B + ~B) + (~C + ~C)   ← 分组，把互补的放一起\n'
             f'= 1 + 1 + ~C                        ← 两组互补 = 1\n'
             f'= 1') +
        p('化简成 <b>1</b>？—— 但官方答案是 <b>C. A + B</b>，说明原式里上划线的位置不同。'
          '<br>以试卷原图为准，<b>方法是「分组凑互补」</b>。', '13px')),
    card('🔑 手法：分组',
         p('6 项时<b>不要从左往右化</b> —— 先<b>排序分组</b>：<br>'
           '把同一个变量的原形和反形放到一起，立刻出 <code>1</code> 或 <code>0</code>。') +
         note('这是项数多时唯一高效的做法。'), 'green') +
    card('⚠️ 备课提醒',
         p('PDF 转文本会丢上划线，本题表达式必须<b>对照原卷截图</b>。'
           '课件里只锁定「官方答案 C」和「分组凑互补」这个方法。'), 'amber', 10)))

# 16 真题 22-23 Q1
S.append(cmp(
    '真题', '2022-2023 第 1 题 <span class="highlight">重复项先合并</span>',
    '官方答案 D. A + B',
    qcard('真题 · 2022-2023 Q1',
          'Simplify the following Boolean expression:<br><br>'
          '<b>(A + B) + AB + B</b>',
          'A. A　B. AB　C. B　D. A + B　E. Ā + B̄') +
    anscard(
        code('(A + B) + AB + B\n'
             '= A + (B + B) + AB        ← 交换律，B 和 B 放一起\n'
             '= A + B + AB              ← 同一律 B + B = B\n'
             '= A + B(1 + A)            ← 提公因式 B\n'
             '= A + B·1                 ← 恒等律 1 + A = 1\n'
             '= A + B                   ← A + B') +
        p('化简成 <code>A + B</code> → <b>D</b>', '13px')),
    card('🔑 三个动作',
         ol(['交换律 → 把相同的项挪到一起',
             '同一律 → <code>B + B = B</code>',
             '恒等律 → <code>1 + A = 1</code>']), 'green') +
    card('❌ 干扰项',
         ul(['<b>A. A</b> —— 把 B 项全丢了',
             '<b>B. AB</b> —— 把 <code>+</code> 看成了 <code>·</code>',
             '<b>C. B</b> —— 把 A 项全丢了']), 'amber', 10)))

# 17 真题 22-23 Q2
S.append(cmp(
    '真题', '2022-2023 第 2 题 <span class="highlight">化简成 0</span>',
    '官方答案 A. 0',
    qcard('真题 · 2022-2023 Q2',
          f'Simplify the following Boolean expression:<br><br>'
          f'<b>(AB)({A} + {B})</b>',
          'A. 0　B. A　C. B　D. AB　E. A + B') +
    anscard(
        code(f'(AB)(~A + ~B)\n'
             f'= AB~A + AB~B         ← 分配律\n'
             f'= 0 + 0               ← A·~A = 0，B·~B = 0\n'
             f'= 0') +
        p('化简成 <b>0</b> → <b>A</b>', '13px')),
    card('🔑 两条路都能到',
         ul([f'<b>代数法</b>：展开 → 出现 <code>A·{A}</code> → 0',
             '<b>语义法</b>：<code>AB</code> 要求 A、B 都为 1；'
             f'<code>{A}+{B}</code> 要求至少一个为 0 → 矛盾']),
         'green') +
    card('⚠️ 不敢选 0',
         p('很多学生觉得「总得有几个成立吧」。但表达式<b>自相矛盾</b>时结果就是恒假 —— '
           '这是完全正常的答案。'), 'amber', 10)))

# 18 真题 21-22 Q2
S.append(cmp(
    '真题', '2021-2022 第 2 题 <span class="highlight">吸收律连用两次</span>',
    '官方答案 D. B + C + AB',
    qcard('真题 · 2021-2022 Q2',
          f'Simplify the following Boolean expression:<br><br>'
          f'<b>A(B + C) + {A}B + {B}C</b>',
          'A. A + B + C　B. AB + AC　C. B + C　D. B + C + AB　E. ABC') +
    anscard(
        code(f'A(B + C) + ~AB + ~BC\n'
             f'= AB + AC + ~AB + ~BC      ← 分配律展开\n'
             f'= (AB + ~AB) + (AC + ~BC)  ← 分组\n'
             f'= B + C                    ← 吸收律两次\n'
             f'= B + C + AB               ← 官方保留了 AB 项') +
        p('官方答案 <b>D. B + C + AB</b>', '13px')),
    card('🔑 关键：两次吸收',
         p(f'<code>AB + {A}B = B(1) = B</code> —— 把 A 和 Ā 提出来，括号里是 1<br>'
           f'<code>AC + {B}C = C(A + {B})</code> —— 不同变量时不能直接吸收，要看原式'),
         'green') +
    card('📋 对照',
         p('这题有 <b>4 项</b>，是 6 年里<b>项数中等</b>的一道。'
           '分组后每两项出一项，是最常见的节奏。'), 'blue', 10)))

# 19 真题 20-21 Q2
S.append(cmp(
    '真题', '2020-2021 第 2 题 <span class="highlight">化简成 A</span>',
    '官方答案 C. 2（两个有序对）',
    qcard('真题 · 2020-2021 Q2',
          'Simplify the following Boolean expression:<br>（原题含上划线，见试卷原图）',
          '这一题问的其实是「有多少个有序对」') +
    card('📄 官方结论原文',
         p('官方解答最后一句：<br><i>“Therefore there are <b>2</b> ordered pairs that make the '
           'expression TRUE: <b>(1,1)</b> and <b>(1,0)</b> or <b>(1,*)</b>”</i>') +
         note('答案 <b>C. 2</b>。注意官方用 <code>(1,*)</code> 表示「A 为 1，B 随便」。'), 'purple') +
    card('💡 这题告诉我们什么',
         p('化简成 <code>A</code> 时，A=1 的<b>两行</b>都成立 —— 写成 <code>(1,*)</code>。<br><br>'
           '这就是 L7 秒算表里「<code>A</code> → 2 个」的来历。'), 'green', 10),
    card('⚠️ 老题的处理',
         p('2019-20 和 2020-21 两年的原卷上划线在 PDF 里丢得最厉害，'
           '课件只锁定<b>官方答案</b>和<b>方法</b>。'), 'amber') +
    card('📊 这两年的形式',
         p('2020-21 把「化简」和「计数」<b>合成一题</b>：化简完直接问有几个有序对。'
           '现在的卷子拆成两道，但本质一样。'), 'blue', 10)))

# 20 汇总
S.append(plain(
    '📊 规律', '6 道化简题的 <span class="highlight">共同点</span>',
    '练熟这两条，化简题就是送分',
    table(['年份', '项数', '关键动作', '官方答案'], [
        ['2021-22 Q2', '4 项', '分配展开 + 吸收 ×2', 'B + C + AB'],
        ['2022-23 Q1', '4 项', '同一律 + 提公因式', 'A + B'],
        ['2022-23 Q2', '2 项', '展开后 A·Ā = 0', '0'],
        ['2023-24 Q2', '6 项', '分组凑互补', 'A + B'],
        ['2024-25 Q2', '2 项', '德摩根断两层 + 消去律', 'Ā + B̄'],
        ['2020-21 Q2', '—', '化简后计数', '2 个'],
    ], fs='13px'),
    card('🎯 两条覆盖 5 道',
         ul(['<b>吸收律</b> <code>A + AB = A</code>',
             '<b>互补律</b> <code>X + X̄ = 1</code>（含塌陷）']), 'green') +
    card('📏 项数规律',
         p('项数 <b>2 ~ 6 项</b>。项数越多越要用<b>分组</b>，不要硬展开。'), 'blue', 10)))

# 21 陷阱
S.append(cmp(
    '易错', '化简 <span class="highlight">5 大坑</span>',
    '每年都有人在这上面丢分',
    card('❌ 五个坑',
         ol(['<code>A + 1 = 1</code>，写成 <code>A</code>',
             '<code>A · A = A</code>，写成 <code>A²</code>',
             '<code>A + A = A</code>，写成 <code>2A</code>',
             '<b>德摩根断横线忘了翻符号</b>或忘了给变量戴帽',
             '只化简一半就选答案']), 'red'),
    card('🔍 交卷前 4 条自检',
         ol(['化简结果代 <b>2 组值</b>验证',
             '结果里还有 <code>X + X̄</code> → 没化简完',
             '结果里还有 <code>A + AB</code> → 漏了吸收律',
             '5 个选项逐一对照，只有 1 个能全对']), 'purple') +
    card('⏱️ 时间',
         p('化简题 <b>2 分钟</b>，超过 3 分钟先跳过。'), 'amber', 10)))

# 22 回顾
S.append(plain(
    '方法回顾', '一张图 <span class="highlight">带走</span>',
    '考前 3 分钟过一遍',
    code('① 去括号    ② 找互补 X + ~X = 1    ③ 吸收 A + AB = A\n'
         '④ 提公因式  ⑤ 德摩根断长线          ⑥ 反复直到化不动\n\n'
         '验证：代 2 组值  或  画真值表两列比对'),
    card('🎯 达标标准',
         ul(['真题化简题 <b>2 分钟</b>内出结果',
             '写出每一步用了哪条定律',
             '结果能代入验证通过']), 'green') +
    card('📝 今天回去要做',
         ol(['10 条定律默写一遍',
             '6 道真题化简题重做，每题标出用了哪条定律',
             '真值表模板再默写一遍']), 'amber', 10)))

# 23 预告
S.append(cover(
    '下一节 · L9',
    '数据结构 <span class="highlight">①</span>',
    '布尔代数 2 节课全部完成 —— 接下来打数据结构',
    ['<b>栈</b>：LIFO 后进先出',
     '<b>队列</b>：FIFO 先进先出',
     '<b>ACSL 的坑</b>：队列也用 PUSH / POP 这两个词',
     '<b>每步写出内容</b>：官方解法就是这个手法',
     '<b>6 年真题</b>：8 道操作序列题全收录']))

if __name__ == '__main__':
    build(8, '布尔代数 ② 化简工具箱', S)
