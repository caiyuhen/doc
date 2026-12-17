# -*- coding: utf-8 -*-
"""§7 专项：水平分隔线、'-' 差异归因、附图标记、Heading 映射、样式覆盖、风险定位"""
import _verify_lib as V
import re, sys
sys.stdout.reconfigure(encoding='utf-8')

MDL = V.MD_LINES
xml = V.XML
body = xml.split('<w:body>')[1]
raw_paras = re.findall(r'<w:p[ >].*?</w:p>', body, re.S)

def ptext(raw):
    out = []
    for m in re.finditer(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>|<w:br\s*/>|<w:br>|<w:tab\s*/>|<w:tab>', raw, re.S):
        g = m.group(0)
        if g.startswith('<w:br'): out.append('\n')
        elif g.startswith('<w:tab'): out.append('\t')
        else: out.append(V.xesc(m.group(1)))
    return ''.join(out)

PTEXT = [(pi, ptext(r), (re.search(r'<w:pStyle w:val="([^"]+)"', r) or [None, '-'])[1]) for pi, r in enumerate(raw_paras)]

print('=' * 88)
print('§7-1 md 的 9 处 "---" 分隔线在 docx 中的处理')
print('=' * 88)
hr_md = [i + 1 for i, L in enumerate(MDL) if L.strip() == '---']
print('   md 中 "---" 行号: %s' % hr_md)
print('   docx 中是否有 pBdr（段落边框/水平线）: %d 处' % xml.count('<w:pBdr'))
print('   docx 中是否有 <w:pict>/<w:drawing>（图形）: pict=%d drawing=%d' % (
    xml.count('<w:pict'), xml.count('<w:drawing')))
# 查每个 --- 前后上下文
for ln in hr_md:
    ctx = [MDL[ln - 2].strip()[:40], MDL[ln].strip(), MDL[ln].strip()[:40]]
    print('   md:%-5d 前=%r  本行=%r  后=%r' % (ln, MDL[ln - 2].strip()[:38], MDL[ln - 1].strip()[:10], MDL[ln].strip()[:38]))

print('\n' + '=' * 88)
print('§7-2 半角 "-" 差异归因')
print('=' * 88)
md_clean = re.sub(r'^\|[\s:\-|]+\|$', '', '\n'.join(MDL), flags=re.M)
md_clean = re.sub(r'^#{1,6}\s*', '', md_clean, flags=re.M)
md_clean = md_clean.replace('**', '').replace('`', '')
doc_body = '\n'.join(t for pi, t, st in PTEXT if pi >= 64)
print('   md 清洗后 "-" = %d   docx 正文 "-" = %d' % (md_clean.count('-'), doc_body.count('-')))
# md 中 - 的来源
print('   md 中 "-" 来源分类：')
print('      表格分隔行残留: %d 行 × 平均 %d 个 = %d' % (
    len([L for L in MDL if re.match(r'^\|[\s:\-|]+\|$', L.strip())]),
    int(sum(L.count('-') for L in MDL if re.match(r'^\|[\s:\-|]+\|$', L.strip())) / max(1, len([L for L in MDL if re.match(r'^\|[\s:\-|]+\|$', L.strip())]))),
    sum(L.count('-') for L in MDL if re.match(r'^\|[\s:\-|]+\|$', L.strip()))))
print('      列表符号 "- ": %d 处' % len(re.findall(r'(?m)^\s*-\s', '\n'.join(MDL))))
print('      连接号/连字符（如 CDISC-OMOP、2026-11-03）: %d' % (
    md_clean.count('-') - sum(L.count('-') for L in MDL if re.match(r'^\|[\s:\-|]+\|$', L.strip())) - len(re.findall(r'(?m)^\s*-\s', '\n'.join(MDL)))))

print('\n' + '=' * 88)
print('§7-3 附图标记 100–163 逐个核对')
print('=' * 88)
# md 中标记出现次数
md_all = '\n'.join(MDL)
doc_all = V.PLAIN
print('   标记  md次数  docx次数   说明')
miss = []
for n in range(100, 164):
    a = len(re.findall(r'(?<!\d)%d(?!\d)' % n, md_all))
    b = len(re.findall(r'(?<!\d)%d(?!\d)' % n, doc_all))
    if a or b:
        flag = '一致' if a == b else '★差异★'
        if a != b: miss.append((n, a, b))
        print('   %-5d %5d   %5d   %s' % (n, a, b, flag))
print('   差异项: %s' % miss)

# 标记体系表 vs 说明书附图说明
print('\n[附图标记体系表 vs 说明书附图说明一致性]')
for bi, b in enumerate(V.BLOCKS):
    if b[0] == 'tbl':
        flat = ' '.join(' '.join(r) for r in b[1])
        if '数据接入与标准化模块' in flat and '100' in flat and '术语映射' in flat:
            print('   标记体系表 block=%d 行=%d' % (bi, len(b[1])))
            for ri, row in enumerate(b[1]):
                print('      %d: %s' % (ri, ' | '.join(c[:52] for c in row)))
            break

print('\n' + '=' * 88)
print('§7-4 Heading 层级映射核对')
print('=' * 88)
md_heads = [(i + 1, MDL[i]) for i in range(len(MDL)) if MDL[i].startswith('#')]
doc_heads = [(pi, t, st) for pi, t, st in PTEXT if st.startswith('Heading')]
print('   md 标题数 = %d   docx 标题段数 = %d' % (len(md_heads), len(doc_heads)))
print('   md 一级(#) = %d  二级(##) = %d  三级(###) = %d' % (
    len([1 for _, L in md_heads if L.startswith('# ')]),
    len([1 for _, L in md_heads if L.startswith('## ')]),
    len([1 for _, L in md_heads if L.startswith('### ')])))
from collections import Counter
print('   docx 样式分布: %s' % Counter(st for _, _, st in doc_heads))
# 逐标题比对
dh = [re.sub(r'\s+', '', t) for pi, t, st in doc_heads]
notfound = []
for ln, L in md_heads:
    key = re.sub(r'\s+', '', re.sub(r'^#{1,6}\s*', '', L))
    if key not in dh:
        notfound.append((ln, L))
print('   md 标题未在 docx 中找到 = %d' % len(notfound))
for ln, L in notfound:
    print('      ★ md:%-5d %s' % (ln, L[:70]))

print('\n' + '=' * 88)
print('§7-5 样式覆盖：docx 中是否有直接格式覆盖 styles.xml')
print('=' * 88)
for sid in ['Heading1', 'Heading2', 'Heading3', 'BodyText', 'FirstParagraph', 'Compact', 'SourceCode', 'Title', 'Subtitle']:
    r = re.search(r'<w:style [^>]*w:styleId="%s".*?</w:style>' % sid, V.STYLES, re.S)
    if not r:
        print('   %-16s ★ styles.xml 中缺失' % sid); continue
    rf = re.search(r'<w:rFonts([^>]*)/>', r.group(0))
    sz = re.search(r'<w:sz w:val="(\d+)"', r.group(0))
    col = re.search(r'<w:color w:val="([0-9A-Fa-f]+)"', r.group(0))
    print('   %-16s 字体=%s 字号=%s(半点) 颜色=%s' % (
        sid,
        (re.search(r'w:eastAsia="([^"]+)"', rf.group(1)).group(1) if rf and 'eastAsia' in rf.group(1) else '-'),
        sz.group(1) if sz else '-', col.group(1) if col else '-'))

print('\n[document.xml 中 rPr 直写覆盖统计]')
rpr = re.findall(r'<w:rPr>(.*?)</w:rPr>', xml, re.S)
print('   文档内 rPr 数 = %d，其中含 rFonts 的 = %d' % (len(rpr), len([x for x in rpr if 'rFonts' in x])))
from collections import Counter
print('   直写字体分布: %s' % Counter(
    re.search(r'w:eastAsia="([^"]+)"', x).group(1) for x in rpr if 'rFonts' in x and 'eastAsia' in x).most_common())

print('\n' + '=' * 88)
print('§7-6 风险定位坐标表')
print('=' * 88)
print('   段落序号 = document.xml body 中 <w:p> 出现序（0 起）')
print('   关键锚点:')
anchors = [
    ('权1（方法）', '1. 一种计算机实现的全病管理数字孪生患者构建'),
    ('权8（系统）', '8. 一种计算机实现的全病管理数字孪生患者构建'),
    ('权16（介质）', '16. 一种计算机可读存储介质'),
    ('权17', '17. 根据权利要求16所述'),
    ('摘要', '本发明公开一种基于全病管理的数字孪生患者构建'),
    ('D1 检索结论', 'CN122025133A'),
    ('F1/F6 关键观察', '关键观察：没有任何一份单独对比文件'),
    ('FTO 结论', '为什么结论只能是'),
    ('合规风险等级', '综合风险等级'),
    ('测算汇总', '测算项'),
]
for tag, key in anchors:
    hits = [(pi, st) for pi, t, st in PTEXT if key in t][:3]
    print('      %-14s %s' % (tag, hits))
