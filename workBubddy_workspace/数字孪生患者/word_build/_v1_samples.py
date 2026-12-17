# -*- coding: utf-8 -*-
"""§1 逐字保真抽样核对 v2 —— 剥离 md 语法标记后比对"""
import _verify_lib as V
import re, json

MDL = V.MD_LINES

def strip_md(t):
    t = re.sub(r'^#{1,6}\s*', '', t)          # 标题井号
    t = re.sub(r'^\*\*(.+?)\*\*', r'\1', t)   # 加粗前缀
    t = re.sub(r'\*\*(.+?)\*\*', r'\1', t)    # 行内加粗
    t = re.sub(r'`([^`]*)`', r'\1', t)        # 行内代码
    t = re.sub(r'^[-*]\s+', '', t)            # 无序列表
    t = re.sub(r'^\d+\.\s+', '', t)           # 有序列表
    return t.strip()

def strip_pipe(t):
    """md 表格行 → 单元格列表"""
    return [c.strip() for c in t.strip().strip('|').split('|')]

def find_heading(text, start=0):
    for i in range(start, len(MDL)):
        if MDL[i].strip() == text:
            return i
    return -1

ALLSTOPS = [MDL[i].strip() for i in range(len(MDL)) if MDL[i].startswith('#')]

def sec_range(head):
    s = find_heading(head)
    if s < 0: return None
    e = len(MDL)
    for j in range(s + 1, len(MDL)):
        t = MDL[j].strip()
        if t.startswith('#') and t != head:
            e = j; break
    return s + 1, e

S = []   # dict(cat, tag, frag, mdline, mode)

def add(cat, tag, frag, ln, mode='text'):
    S.append(dict(cat=cat, tag=tag, frag=frag, mdline=ln, mode=mode))

# ============ 1. 权项 ============
a, b = sec_range('# 第二部分 · 权利要求书（17 项定稿）')
cl = [(ln, MDL[ln - 1]) for ln in range(a, b) if re.match(r'^\*\*\d+\.\*\*', MDL[ln - 1])]
assert len(cl) == 17, 'claim count %d' % len(cl)
add('权项', '权1 引导句', strip_md(cl[0][1]), cl[0][0])
for k in range(1, 7):
    add('权1', '权1 步骤S%d' % k, strip_md(cl[k][1]), cl[k][0])
for k in range(7, 13):
    add('权8', '权8 第%d段' % (k - 6), strip_md(cl[k][1]), cl[k][0])
for idx in range(13, 17):
    add('权项', '权%d 全文' % (idx + 1), strip_md(cl[idx][1]), cl[idx][0])
for idx in range(1, 7):
    add('权项', '权%d 全文' % (idx + 1), strip_md(cl[idx][1]), cl[idx][0])

# ============ 2. 说明书五大板块 ============
for h, nxt in [('## 技术领域', '## 背景技术'), ('## 背景技术', '## 发明内容'),
               ('## 发明内容', '## 附图说明'), ('## 附图说明', '## 具体实施方式'),
               ('## 具体实施方式', '## 说明书摘要'), ('## 说明书摘要', None)]:
    r = sec_range(h)
    if not r: continue
    a2, b2 = r
    body = [(ln, MDL[ln - 1]) for ln in range(a2, b2)
            if MDL[ln - 1].strip() and not MDL[ln - 1].startswith('#')]
    if not body: continue
    add('说明书', h[3:] + ' 起句', strip_md(body[0][1]), body[0][0])
    add('说明书', h[3:] + ' 末句', strip_md(body[-1][1]), body[-1][0])
    if h == '## 说明书摘要':
        add('说明书', '摘要 全文', strip_md(body[0][1]), body[0][0])

# ============ 3. 检索 D1–D8 ============
a, b = sec_range('## 二、对比文件清单')
for ln in range(a, b):
    t = MDL[ln - 1]
    if t.startswith('| D'):
        cells = strip_pipe(t)
        if len(cells) > 1: add('检索', '%s 公开号' % cells[0], cells[1], ln, 'cell')
        add('检索', '%s 结论句' % cells[0], cells[-1], ln, 'cell')

# ============ 4. 特征比对表 F1/F6 ============
a, b = sec_range('## 三、特征比对表')
for ln in range(a, b):
    t = MDL[ln - 1]
    if t.startswith('| F'):
        cells = strip_pipe(t)
        if len(cells) > 1: add('支点', '特征比对 %s 特征列' % cells[0][:2], cells[1], ln, 'cell')
        if len(cells) > 2: add('支点', '特征比对 %s D1 列' % cells[0][:2], cells[2], ln, 'cell')
    elif t.startswith('关键观察'):
        add('支点', '关键观察段（F1/F6 支点）', strip_md(t), ln)

# ============ 5. 区别技术特征表 F1/F6/三元融合 ============
a, b = sec_range('### 与 D1/D3 的区别技术特征')
for ln in range(a, b):
    t = MDL[ln - 1]
    if t.startswith('| F1') or t.startswith('| F6') or t.startswith('| 三元融合'):
        cells = strip_pipe(t)
        for ci, cn in [(0, '特征'), (1, '针对对比文件'), (2, '技术效果')]:
            if ci < len(cells):
                add('支点', '%s·%s' % (cells[0][:4], cn), cells[ci], ln, 'cell')

# ============ 6. 8 幅附图布局描述 ============
for k in range(1, 9):
    r = sec_range('### 图%d 布局描述' % k)
    if not r: continue
    a2, b2 = r
    body = [(ln, MDL[ln - 1]) for ln in range(a2, b2) if MDL[ln - 1].strip()]
    if not body: continue
    add('附图', '图%d 布局标题' % k, strip_md(body[0][1]), body[0][0])
    add('附图', '图%d 布局首段' % k, strip_md(body[1][1]) if len(body) > 1 else strip_md(body[0][1]), body[1][0] if len(body) > 1 else body[0][0])
    add('附图', '图%d 布局末段' % k, strip_md(body[-1][1]), body[-1][0])

# 附图清单 / 附图说明
r = sec_range('## 一、附图清单')
if r:
    a2, b2 = r
    for ln in range(a2, b2):
        t = MDL[ln - 1]
        if t.startswith('|'):
            cells = strip_pipe(t)
            if all(re.fullmatch(r':?-{2,}:?', c) for c in cells if c): continue
            for ci, c in enumerate(cells):
                if c: add('附图', '附图清单 单元格', c, ln, 'cell')
        elif t.strip():
            add('附图', '附图清单 正文', strip_md(t), ln)

r = sec_range('## 二、附图说明')
if r:
    a2, b2 = r
    for ln in range(a2, b2):
        t = MDL[ln - 1]
        if t.strip() and not t.startswith('|'):
            add('附图', '附图说明 段', strip_md(t), ln)

# 附图标记体系
r = sec_range('## 四、附图标记体系（与权利要求书、说明书三方锁定）')
if r:
    a2, b2 = r
    for ln in range(a2, b2):
        t = MDL[ln - 1]
        if t.startswith('|'):
            cells = strip_pipe(t)
            if all(re.fullmatch(r':?-{2,}:?', c) for c in cells if c): continue
            for c in cells:
                if c: add('附图', '附图标记 单元格', c, ln, 'cell')
        elif t.strip() and not t.startswith('```'):
            add('附图', '附图标记 正文', strip_md(t), ln)

# ============ 7. 测算脚本输出 ============
for tag, key in [('价值tech', 'tech_score'), ('价值legal', 'legal_score'), ('价值econ', 'econ_score'),
                 ('价值综合', 'total_score'), ('新颖性', 'novelty_score'), ('创造性', 'creativity_score'),
                 ('布局密度', 'density_score'), ('FTO风险', 'fto_risk'), ('答复成功率', 'success_rate')]:
    for ln in range(len(MDL)):
        if key in MDL[ln]:
            add('测算', tag, MDL[ln].strip(), ln + 1); break

r = sec_range('## 一、测算汇总表')
if r:
    a2, b2 = r
    for ln in range(a2, b2):
        t = MDL[ln - 1]
        if t.startswith('|'):
            cells = strip_pipe(t)
            if all(re.fullmatch(r':?-{2,}:?', c) for c in cells if c): continue
            for c in cells:
                if c: add('测算', '汇总表 单元格', c, ln, 'cell')

# FTO 章节
for h in ['### 4.2 FTO 结论', '### 4.3 风险专利清单', '### 4.4 逐件分析（重点 D1）',
          '### 4.5 规避设计建议', '### 4.6 许可需求评估']:
    r = sec_range(h)
    if not r:
        add('测算', '缺节 ' + h, '', 0); continue
    a2, b2 = r
    n = 0
    for ln in range(a2, b2):
        t = MDL[ln - 1]
        if t.startswith('|'):
            cells = strip_pipe(t)
            if all(re.fullmatch(r':?-{2,}:?', c) for c in cells if c): continue
            for c in cells:
                if c: add('测算', h[3:] + ' 表单元格', c, ln, 'cell')
        elif t.strip():
            n += 1
            if n <= 2: add('测算', h[3:] + ' 正文', strip_md(t), ln)

# ============ 8. 合规 ============
for h in ['## 一、合规审查结论', '## 二、客体适格（专利法第2条、第25条）',
          '## 三、充分公开（专利法第26条第3款）', '## 四、权利要求清楚、完整与支持（专利法第26条第4款）',
          '## 五、修改超范围（专利法第33条）', '## 六、问题清单（按17项对齐）',
          '## 七、法律依据引用（检索日期 2026-11-03，以最新官方文本为准）', '## 八、风险提示',
          '## 九、修改建议（落到动作）', '## 十、合规风险等级与红线情形（否决条件）']:
    r = sec_range(h)
    if not r:
        add('合规', '缺节 ' + h, '', 0); continue
    a2, b2 = r
    n = 0
    for ln in range(a2, b2):
        t = MDL[ln - 1]
        if t.startswith('|'):
            cells = strip_pipe(t)
            if all(re.fullmatch(r':?-{2,}:?', c) for c in cells if c): continue
            for c in cells:
                if c: add('合规', h[3:12] + ' 表单元格', c, ln, 'cell')
        elif t.strip():
            n += 1
            if n <= 3: add('合规', h[3:14] + ' 正文', strip_md(t), ln)

# ============ 9. 布局方案表 ============
r = sec_range('### 3.3 布局方案')
if r:
    a2, b2 = r
    for ln in range(a2, b2):
        t = MDL[ln - 1]
        if t.startswith('|'):
            cells = strip_pipe(t)
            if all(re.fullmatch(r':?-{2,}:?', c) for c in cells if c): continue
            for c in cells:
                if c: add('布局', '布局方案 单元格', c, ln, 'cell')

# ============ 执行比对 ============
results = []
for r in S:
    frag = r['frag']
    if not frag:
        r['hit'] = False; r['loc'] = []; results.append(r); continue
    ok = V.in_docx(frag)
    loc = V.find_paras(frag, 2) if ok else []
    r['hit'] = ok
    r['loc'] = [(i, st) for i, st, _ in loc]
    results.append(r)

print('=' * 90)
print('§1 逐字保真抽样核对 —— 样本数 %d' % len(results))
print('=' * 90)
miss = [r for r in results if not r['hit']]
print('命中 %d / 缺失 %d' % (len(results) - len(miss), len(miss)))
print()
cur = None
for r in results:
    if r['cat'] != cur:
        cur = r['cat']; print('\n--- %s ---' % cur)
    mark = '[命中]' if r['hit'] else '[缺失]'
    print('  %s %-26s md:%-5d %s' % (mark, r['tag'], r['mdline'], r['frag'][:46]))
    if not r['hit']:
        print('        片段: ' + repr(r['frag'][:190]))

json.dump(results, open('_verify_samples.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\n[Saved] _verify_samples.json')
