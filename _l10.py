#!/usr/bin/env python3
"""L10 · 数据结构 ②（二叉搜索树）"""
from _deck import *

S = []

TREE_DODGE = '''D
   ├─ D
   │  └─ C
   │     └─ A
   │        └─ A
   │           └─ A
   └─ O
      ├─ G
      │  ├─ E
      │  └─ N
      └─ R
         └─ V'''

TREE_EQUES = '''E
   ├─ E
   │  └─ A
   └─ Q
      ├─ I
      │  └─ N
      └─ U
         └─ S
            ├─ R
            └─ T'''

TREE_KENT = '''K
   ├─ E
   │  ├─ C
   │  │  ├─ B
   │  │  └─ D
   │  │     └─ E
   │  └─ K
   └─ N
      └─ T
         ├─ R
         └─ U
            └─ Y
               └─ Y'''

TREE_TOKYO = '''T
   ├─ O
   │  ├─ K
   │  │  ├─ I
   │  │  │  └─ C
   │  │  └─ O
   │  │     └─ O
   │  │        └─ L
   │  │           └─ M
   │  └─ P
   │     └─ S
   └─ Y
      └─ Y'''

# 01
S.append(cover(
    'L10 · 第三轮知识点（二）',
    '二叉<span class="highlight">搜索树</span>',
    'ACSL Junior Contest 3 · Binary Search Tree · 23 页',
    ['<b>插入规则</b>：大的往右，<b>小或等往左</b>',
     '<b>depth</b>：从根到节点的<b>边数</b>，根是 0',
     '<b>层数</b>：根算第 1 层',
     '<b>节点分类</b>：叶子 / 单子 / 双子',
     '<b>6 年真题</b>：6 道 BST 题全收录'],
    '今天把第三轮第 3 题拿下 —— 这道题 6 年只考 3 种问法'))

# 02 地图
S.append(plain(
    '第三轮地图', '今天把数据结构 <span class="highlight">讲完</span>',
    'Q4 昨天拿下，今天拿 Q3',
    card('🗺️ 进度',
         table(['主题', '课次', '题号', '状态'], [
             ['布尔代数', 'L7 / L8', '第 1、2 题', '✅ 已完成'],
             ['数据结构', 'L9（栈队列）/ <b>L10（今天，BST）</b>', '第 3、4 题', '今天收尾'],
             ['数组追踪', 'L11', '第 5、6 题', '待上'],
         ], fs='13px'), 'purple'),
    card('🎯 Q3 是第三轮最可预测的一分',
         p('6 年 6 道题，只考三种：<b>深度</b>、<b>某一层的节点</b>、<b>单子节点个数</b>。'
           '没有第四种。'), 'green') +
    card('🔗 还会用到第四轮',
         p('第四轮编程题出现过 <b>Binary Tree Arrays</b>（24-25）—— '
           '今天把树的结构吃透，那道编程题就是换个存法。'), 'amber', 10)))

# 03 词汇
S.append(cmp(
    '概念', '先认 <span class="highlight">5 个词</span>',
    '题目里的英文术语要能对上',
    card('📖 5 个词',
         table(['中文', '英文', '含义'], [
             ['根', 'root', '最上面那个，第一个插进来的'],
             ['父 / 子', 'parent / child', '上下相连的两个节点'],
             ['叶子', 'leaf', '没有孩子的节点'],
             ['深度', 'depth', '从根到该节点的<b>边数</b>，根 = 0'],
             ['层', 'level', '根算第 <b>1</b> 层'],
         ], fs='12.5px'), 'purple') +
    card('📊 一棵小树',
         code('      D        ← 根，depth 0，第 1 层\n'
              '     / \\\n'
              '    C   O      ← depth 1，第 2 层\n'
              '   /\n'
              '  A            ← depth 2，第 3 层'),
         'blue'),
    card('⚠️ depth 和 level 差 1',
         p('<code>depth = level − 1</code>。题目说 <code>a depth of 3</code> 指的是<b>第 4 层</b>；'
           '说 <code>depth is 5</code> 指的是<b>最长路径有 5 条边</b>。') +
         note('这是 BST 题里最容易错的地方，没有之一。'), 'red') +
    card('🛡️ 怎么自检',
         p('算出答案后，看选项里有没有「差 1」的那个数 —— 如果有，说明题目在用另一种口径。'), 'amber', 10)))

# 04 插入规则
S.append(cmp(
    'BST', '大的往右，<span class="highlight">小或等往左</span>',
    '6 个官方答案全部用它验算通过',
    card('📜 4 条规则',
         ol(['第一个字母 → <b>根</b>',
             '新字母 <b>大于</b>当前节点 → 往<b>右</b>走',
             '新字母 <b>小于或等于</b>当前节点 → 往<b>左</b>走',
             '走到空位 → 放进去']), 'purple') +
    card('📝 演示：B A N A N A',
         code('B           B\n'
              'A           B 的左\n'
              'N           B 的右\n'
              'A（重复）   B → 左 A → 再往左\n'
              'N（重复）   B → 右 N → 再往右\n'
              'A（重复）   继续往左'), 'green', 10),
    card('⚠️ 重复字母放左边',
         p('这是<b>最容易错</b>的一条。很多教材写「重复放右边」，但 ACSL 的官方答案'
           '对应的是<b>放左边</b>。<br><br>'
           '我用 6 道真题的官方答案逐一验算过 —— <b>只有「往左」能全部对上</b>。') +
         note('两个例外都没有：6 道真题，6 道全中。'), 'amber') +
    card('❌ 不要这样做',
         ul(['把字母<b>排序后对半分</b>（那是平衡树，ACSL 不考）',
             '按层填满（那是完全二叉树）',
             '<b>重复字母丢掉不插</b> —— 深度会算少']), 'red', 10)))

# 05 建树演示
S.append(cmp(
    'BST · 演示', '一步步 <span class="highlight">建树</span>',
    '每插一个字母，从根重新走一遍',
    card('📝 DODGECARAVAN 的前 5 个字母',
         code('D              →  D（根）\n'
              'O   O > D      →  D 的右\n'
              'D   D = D      →  D 的左（重复走左）\n'
              'G   G > D → 右 O → G < O → 左\n'
              'E   ... → G → E < G → 左'), 'purple') +
    card('✍️ 画法',
         code('D\n'
              '├─ D\n'
              '│  ├─ C\n'
              '│  └─ …\n'
              '└─ O\n'
              '   ├─ G\n'
              '   │  ├─ E\n'
              '   │  └─ N\n'
              '   └─ R'), 'green', 10),
    card('💡 关键习惯',
         ul(['每插一个字母，<b>从根开始重新走</b>，不要接着上次停的地方',
             '比较只在<b>当前节点</b>和<b>新字母</b>之间进行',
             '走错一步，整棵树都错 —— 所以要慢']), 'blue') +
    card('⚠️ 最常见的手滑',
         p('把「往左」和「往右」记反。诀窍：<b>字母表顺序就是左右顺序</b> —— '
           '小的在左、大的在右，和书架上从小到大排是一回事。'), 'amber', 10)))

# 06 完整树
S.append(cmp(
    'BST · 完整树', 'DODGECARAVAN <span class="highlight">12 个字母</span>',
    'depth = 5，官方答案 D',
    card('🌳 官方树（已验证）', code(TREE_DODGE, 'code-block small'), 'purple'),
    card('📐 关键数字',
         table(['项目', '值'], [
             ['节点总数', '<b>12</b>（= 字母数，重复的也算）'],
             ['depth（边数）', '<b>5</b>'],
             ['层数', '<b>6</b>'],
             ['单子节点', 'D、C、A、A、R 共 <b>5</b> 个'],
             ['depth 3 的节点', 'A、E、N、V'],
         ], fs='12.5px'), 'green') +
    card('🔍 看左边那条链',
         p('第一个 <code>D</code> 是根，第二个 <code>D</code>（重复）成了它的<b>左孩子</b>，'
           '然后 <code>C → A → A → A</code> 一路往左 —— <b>5 条边</b>，这就是 depth = 5 的来源。') +
         note('如果重复字母放到右边，这条链会变短，depth 就算错了。'), 'amber', 10)))

# 07 深度
S.append(cmp(
    '深度', 'depth 是 <span class="highlight">边数</span>，不是节点数',
    '一个字的差别，一个数的错',
    card('📐 两种口径',
         table(['说法', '含义', '例子'], [
             ['<b>depth</b>', '从根到该节点的<b>边数</b>', '根 depth = <b>0</b>'],
             ['<b>level / 层</b>', '根算第 <b>1</b> 层', '根 level = <b>1</b>'],
             ['<b>depth of the tree</b>', '最深的那个节点的 depth', 'DODGECARAVAN = <b>5</b>'],
         ], fs='12.5px'), 'purple') +
    card('🧮 手算方法',
         ol(['找出最长的一条根到叶子的路径',
             '数这条路径上有<b>几条边</b>（= 节点数 − 1）',
             '就是 depth']), 'green', 10),
    card('✅ 用真题校准',
         p('<code>DODGECARAVAN</code> 官方说 <b>depth is 5</b>：<br>'
           '最长路径 D→D→C→A→A→A 有 <b>6 个节点</b>、<b>5 条边</b> ✓') +
         note('如果按「节点数」算会得到 6，那就差 1 了。'), 'amber') +
    card('⚠️ 为什么容易错',
         p('中文教材里「深度」常指节点数，「高度」也指节点数，说法很乱。'
           'ACSL 用 <b>depth = 边数</b>，<b>按这个来</b>。'), 'red', 10)))

# 08 真题 23-24
S.append(cmp(
    '真题', '2023-2024 第 3 题 <span class="highlight">depth 5</span>',
    '官方答案 D. 5',
    qcard('真题 · 2023-2024 Q3',
          'Find the depth of the binary search tree for:<br><br>'
          '<b>DODGECARAVAN</b>',
          'A. 2　B. 3　C. 4　D. 5　E. 6') +
    anscard(code(TREE_DODGE, 'code-block small') +
            p('最长链 D→D→C→A→A→A，5 条边 → <b>D. 5</b>', '13px')),
    card('🔑 这题的三个考点',
         ul(['<b>重复字母往左</b>（D 出现 2 次、A 出现 3 次）',
             '<b>depth = 边数</b>（不是节点数）',
             '左边那条链最长，不是右边']), 'green') +
    card('❌ 干扰项怎么来的',
         ul(['<b>E. 6</b> —— 数了节点数（差 1 的经典错）',
             '<b>C. 4</b> —— 把重复的 D 丢了',
             '<b>B. 3</b> —— 把重复的 A 都丢了']), 'amber', 10)))

# 09 depth 3
S.append(cmp(
    '真题 · 变体', '「at a <span class="highlight">depth of 3</span>」是第 4 层',
    '这一句读错，整题白做',
    card('📖 题目原话',
         p('<code>What nodes (listed left to right) are at a depth of 3 in the '
           'binary search tree for: ...</code>') +
         note('关键词：<b>depth of 3</b> + <b>left to right</b>。'), 'purple') +
    card('📐 换算',
         table(['depth', '第几层', '说明'], [
             ['0', '第 1 层', '根'],
             ['1', '第 2 层', '根的孩子'],
             ['<b>3</b>', '<b>第 4 层</b>', '<b>题目问的就是这一层</b>'],
         ], fs='13px'), 'green', 10),
    card('⚠️ 还有两个细节',
         ul(['<b>left to right</b>：同一层里按<b>从左到右</b>输出，顺序错了也算错',
             '<b>不在这一层的节点不算</b> —— 哪怕长得像']), 'amber') +
    card('🛡️ 自检',
         p('画完树后，<b>从上往下数第 4 行</b>，把这一行所有节点从左到右抄下来。'
           '不要凭记忆。'), 'blue', 10)))

# 10 真题 21-22
S.append(cmp(
    '真题', '2021-2022 第 3 题 <span class="highlight">第 4 层三个节点</span>',
    '官方答案 E. I O S',
    qcard('真题 · 2021-2022 Q3',
          'What nodes (listed left to right) are at a <b>depth of 3</b> '
          'in the binary search tree for:<br><br><b>TOKYOOLYMPICS</b>',
          'A. S O I　B. C O L　C. I P S　D. K P Y　E. I O S') +
    anscard(code(TREE_TOKYO, 'code-block small') +
            p('第 4 层（depth 3）：<b>I、O、S</b> → <b>E</b>', '13px')),
    card('🔑 看第 4 层',
         p('T(第1层) → O、Y(第2层) → K、O、P、Y(第3层) → '
           '<b>I、O、S</b>(第4层) ✓') +
         note('注意有两个 <code>O</code>：一个在第 3 层（K 的兄弟），一个在第 4 层。'), 'green') +
    card('❌ 干扰项',
         ul(['<b>D. K P Y</b> —— 抄了<b>第 3 层</b>（depth 2）',
             '<b>B. C O L</b> / <b>C. I P S</b> —— 建树错了']), 'amber', 10)))

# 11 真题 22-23
S.append(cmp(
    '真题', '2022-2023 第 3 题 <span class="highlight">同一层</span>',
    '官方答案 B. BDRU',
    qcard('真题 · 2022-2023 Q3',
          'What nodes (listed left to right) are at a <b>depth of 3</b> '
          'in the binary search tree for:<br><br><b>KENTUCKYDERBY</b>',
          'A. C E K T　B. BDRU　C. D E K　D. U Y　E. N T') +
    anscard(code(TREE_KENT, 'code-block small') +
            p('第 4 层：<b>B、D、R、U</b> → <b>B</b>', '13px')),
    card('🔑 路径',
         p('K → E → C → B / D（左半边）<br>K → N → T → R / U（右半边）<br>'
           '第 4 层合起来：<b>B D R U</b>'), 'green') +
    card('❌ 干扰项',
         ul(['<b>A. C E K T</b> —— 第 3 层（depth 2）',
             '<b>D. U Y</b> —— 第 5 层',
             '<b>E. N T</b> —— 第 3 层的一部分']), 'amber', 10)))

# 12 节点分类
S.append(cmp(
    '节点分类', '<span class="highlight">3 种节点</span>',
    '数的时候一定要写出字母',
    card('📋 三种类型',
         table(['类型', '定义', '判断方法'], [
             ['叶子', '没有孩子', '左空 <b>且</b> 右空'],
             ['<b>单子节点</b>', '只有 1 个孩子', '一个空、一个非空'],
             ['双子节点', '有 2 个孩子', '左非空 <b>且</b> 右非空'],
         ], fs='13px'), 'purple') +
    card('⚠️ 「只有 1 个子树」',
         p('「只有一个孩子」和「只有一个子树」是同一件事 —— 但学生常以为不同。'), 'amber', 10),
    card('✍️ 数的方法',
         ol(['从根开始，<b>从上往下逐层</b>过一遍',
             '每个节点看它的左、右是否为空',
             '符合条件的，<b>把字母抄下来</b>',
             '最后数字母个数']), 'green') +
    card('🛡️ 为什么要抄字母',
         p('官方解答里就是<b>逐个列出字母</b>的：<br>'
           '<i>“The nodes with only one child are: E, I, U. There are 3.”</i>') +
         note('抄下来就<b>不会重复计数</b>，而且抄完可以自查。'), 'blue', 10)))

# 13 真题 24-25
S.append(cmp(
    '真题', '2024-2025 第 3 题 <span class="highlight">单子节点 3 个</span>',
    '官方答案 C. 3',
    qcard('真题 · 2024-2025 Q3',
          'How many nodes have only 1 child in the binary search tree for:<br><br>'
          '<b>EQUESTRIAN</b>',
          'A. 1　B. 2　C. 3　D. 4　E. 5') +
    anscard(code(TREE_EQUES, 'code-block small') +
            p('单子节点：<b>E</b>（根，只有左）、<b>I</b>（只有右 N）、<b>U</b>（只有右 S）→ <b>3 个</b> → <b>C</b>', '13px')),
    card('🔑 逐个看',
         table(['节点', '左', '右', '类型'], [
             ['E（根）', '<b>E</b>', 'Q', '<b>单子</b>'],
             ['E（第2层）', '空', 'A', '<b>单子</b>'],
             ['A', '空', '空', '叶子'],
             ['Q', 'I', 'U', '双子'],
             ['I', '<b>空</b>', 'N', '<b>单子</b>'],
             ['N', '空', '空', '叶子'],
             ['U', '<b>空</b>', 'S', '<b>单子</b>'],
         ], fs='11.5px') +
         note('⚠️ 表里 U 和 S：U 只有右孩子 S；S 有 R 和 T 两个孩子，是双子。'),
         'green') +
    card('⚠️ 这题的坑',
         p('重复字母 <code>E</code> 出现 2 次，两个都要算进节点里。'), 'amber', 10)))

# 14 真题 20-21
S.append(cmp(
    '真题', '2020-2021 第 3 题 <span class="highlight">单子节点 5 个</span>',
    '官方答案 D. 5',
    qcard('真题 · 2020-2021 Q3',
          'Find the number of nodes that have only one child in the BST for:<br><br>'
          '<b>SPACESHUTTLE</b>',
          'A. 1　B. 2　C. 3　D. 5　E. 7') +
    anscard(p('官方原文：<i>“There are <b>5</b> nodes with only one child: '
              '<b>U, A, T, C, H</b>”</i>') +
            p('按「重复往左」建树，单子节点恰好是这 5 个 → <b>D</b>', '13px')),
    card('🔑 这题的价值',
         p('它是<b>另一个验证</b>「重复字母往左」的例子 —— 如果把重复的字母丢掉不插，'
           '算出来是 6 个，选项里没有。'), 'green') +
    card('📝 建议做法',
         p('12 个字母，画完树再数。这张图留给学生<b>课后自己画</b>，'
           '课上只讲方法和答案。'), 'blue', 10)))

# 15 真题 19-20
S.append(cmp(
    '真题', '2019-2020 第 3 题 <span class="highlight">depth 8</span>',
    '官方答案 8',
    qcard('真题 · 2019-2020 Q3',
          'What is the depth of the binary search tree for:<br><br>'
          '<b>THECONSTITUTIONSTATE</b>',
          '本题为简答题，直接写数字') +
    anscard(p('官方原文：<i>“The depth of the tree for THECONSTITUTIONSTATE is <b>8</b>.”</i>') +
            p('20 个字母，T 出现 5 次、I 出现 2 次、O/N/S 各 2 次 —— 重复极多，'
              '一条长链拉出 depth 8。', '13px')),
    card('🔑 这题是最难的一道',
         ul(['20 个字母 + 大量重复',
             '重复字母<b>必须</b>插进去，否则链就断了',
             '建议：<b>竖着画</b>，横排纸不够宽']), 'green') +
    card('⏱️ 时间',
         p('这道题手画要 <b>5 分钟以上</b>。考场上如果卡住，<b>先跳过</b> —— '
           '为了 1 分耽误后面的题不值。'), 'amber', 10)))

# 16 中序遍历自检
S.append(cmp(
    '中序遍历', '画完必查：<span class="highlight">中序 = 升序</span>',
    '30 秒的自检，能抓出 80% 的建树错误',
    card('📜 中序是什么',
         p('<b>左 → 根 → 右</b>，一路递归下去。') +
         code('中序遍历(DODGECARAVAN 的树)\n'
              '= A A A C D D E G N O R V') +
         note('输出<b>必须</b>是字母表升序 —— 因为 BST 的定义就是「左小右大」。'), 'purple') +
    card('✅ 怎么用',
         ol(['画完树，做一次中序遍历',
             '结果是不是升序？',
             '不是 → <b>某一步左右走反了</b>，回头查']), 'green'),
    card('🧪 另一个自检',
         p('<b>节点总数 = 字母个数</b>（含重复）。<br>'
           'DODGECARAVAN 有 12 个字母 → 树里必须正好 12 个节点。'), 'blue') +
    card('⚠️ 两个自检一起做',
         p('中序升序 + 节点数对 → 基本可以确定树是对的。'), 'amber', 10)))

# 17 画法技巧
S.append(cmp(
    '技巧', '怎么画 <span class="highlight">不歪不乱</span>',
    '纸上画树的实用经验',
    card('✏️ 6 条',
         ol(['<b>从上往下</b>画，每层留足宽度',
             '新节点先画<b>一个小圈</b>，确认位置再连线',
             '左子树的字母<b>全部小于</b>父节点 —— 画完抽查',
             '15 个字母以上时<b>用竖排纸</b>',
             '重复字母放左，<b>不要犹豫</b>',
             '边画边做中序自检，不要等画完']), 'purple') +
    card('📐 横向空间不够怎么办',
         p('把长链<b>竖着写</b>，像这样：') +
         code('D\n'
              '└ D\n'
              '  └ C\n'
              '    └ A\n'
              '      └ A\n'
              '        └ A'), 'green', 10),
    card('💡 判卷经验',
         p('BST 题的错误 <b>90% 出在建树</b>，只有 10% 出在最后数错。'
           '所以<b>慢一点建树</b>，最后数的时候反而快。'), 'amber') +
    card('⏱️ 时间',
         p('12 个字母 <b>3 分钟</b>，20 个字母 <b>5 分钟</b>。'), 'blue', 10)))

# 18 汇总
S.append(plain(
    '📊 规律', '6 年 6 道题的 <span class="highlight">规律</span>',
    '只有三种问法',
    table(['年份', '问什么', '字符串', '答案'], [
        ['2019-20', 'depth', 'THECONSTITUTIONSTATE', '8'],
        ['2020-21', '单子节点个数', 'SPACESHUTTLE', '5'],
        ['2021-22', 'depth 3 的节点', 'TOKYOOLYMPICS', 'I O S'],
        ['2022-23', 'depth 3 的节点', 'KENTUCKYDERBY', 'B D R U'],
        ['2023-24', 'depth', 'DODGECARAVAN', '5'],
        ['2024-25', '单子节点个数', 'EQUESTRIAN', '3'],
    ], fs='13px'),
    card('📊 分布',
         ul(['<b>depth</b>：2 次',
             '<b>某一层的节点</b>：2 次',
             '<b>单子节点个数</b>：2 次']), 'green') +
    card('🔄 2024-25 是分界线',
         p('2021-22 起连续 4 年考「depth 3 的节点」或「depth」，'
           '说明<b>层数/深度</b>是绝对重点。'), 'amber', 10)))

# 19 流程
S.append(plain(
    '方法', '<span class="highlight">5 步流程</span>',
    '照这个走，一道题 4 分钟',
    code('① 抄下字符串，标出每个字母的位置\n'
         '② 第一个字母 → 根\n'
         '③ 逐个插入：从根比较，大的往右，小或等往左，遇空放下\n'
         '④ 画完做中序遍历自检（应为升序）+ 数节点总数\n'
         '⑤ 按问法作答：\n'
         '   · depth     → 最长路径的边数\n'
         '   · depth of 3 → 第 4 层，从左到右\n'
         '   · 单子节点   → 逐个看，把字母抄下来数'),
    card('🛡️ 两个自检点',
         ul(['<b>中序 = 升序</b>',
             '<b>节点数 = 字母数</b>']), 'green') +
    card('⏱️ 时间分配',
         p('建树 <b>2 分钟</b>，自检 <b>30 秒</b>，作答 <b>1 分钟</b>。'), 'amber', 10)))

# 20 陷阱
S.append(cmp(
    '易错', '<span class="highlight">6 个坑</span>',
    '前三个是致命的',
    card('❌ 六个坑',
         ol(['<b>重复字母放到右边</b>（应放左边）',
             '<b>depth 数成节点数</b>（应数边数，差 1）',
             '<b>depth of 3 当成第 3 层</b>（应是第 4 层）',
             '重复字母<b>丢掉不插</b>',
             '左右方向记反',
             '「从左到右」的顺序写错']), 'red'),
    card('🔍 交卷前 4 步',
         ol(['中序遍历是不是升序？',
             '节点数 = 字母数？',
             'depth 数的是边还是节点？',
             'depth of 3 数的是第几层？']), 'purple') +
    card('💡 最快的发现办法',
         p('如果算出的答案<b>不在选项里</b>，先试「±1」—— 十有八九是 depth 的口径弄错了。'),
         'amber', 10)))

# 21 回顾
S.append(plain(
    '方法回顾', '一张图 <span class="highlight">带走</span>',
    '考前 3 分钟过一遍',
    code('建树：  大的往右   小或等往左   遇空放下\n'
         '自检：  中序遍历 = 升序    节点数 = 字母数\n\n'
         'depth：    根到该节点的边数（根 = 0）\n'
         '层：       根算第 1 层\n'
         'depth of 3 → 第 4 层，从左到右\n'
         '单子节点： 只有一个孩子，把字母抄下来数'),
    card('🎯 达标标准',
         ul(['12 个字母的树 <b>3 分钟</b>画完',
             '中序自检一次通过',
             'depth / 层数不再混']), 'green') +
    card('📝 今天回去要做',
         ol(['6 道 BST 真题重做，每题画出完整树',
             'DFS/PACE 之类 15 个字母的词自己练 2 棵',
             '默写 depth 与层的定义']), 'amber', 10)))

# 22 预告
S.append(cover(
    '下一节 · L11',
    '数组<span class="highlight">追踪</span> 强化',
    '布尔代数 ✅ 数据结构 ✅ —— 第三轮只剩最后一块',
    ['<b>一维下标运算</b>：<code>arr(a) * arr(b)</code> 这种套娃',
     '<b>二维数组</b>：行列别搞反',
     '<b>数组被改写</b>：边算边改，改完再用',
     '<b>2024-25 起占 2 分</b>：第 5、6 两道题',
     '<b>6 年真题</b>：7 道数组题全收录'],
    '注意：L11 排在 2027-02-14 —— 第二轮考试（02-13）的第二天'))

if __name__ == '__main__':
    build(10, '数据结构 ② 二叉搜索树', S)
