# -*- coding: utf-8 -*-
"""§5 修正版：w:br 结构 + 符号差异归因"""
import _verify_lib as V
import re, sys
sys.stdout.reconfigure(encoding='utf-8')

MDL = V.MD_LINES
xml = V.XML
body = xml.split('<w:body>')[1]
raw_paras = re.findall(r'<w:p[ >].*?</w:p>', body, re.S)

BR = re.compile(r'<w:br\s*/>|<w:br>')
TAB = re.compile(r'<w:tab\s*/>|<w:tab>')
TXT = re.compile(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>', re.S)

def ptext(raw):
    """按 XML 出现顺序抽取文本，<w:br> → \\n, <w:tab> → \\t"""
    out = []
    pos = 0
    pat = re.compile(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>|<w:br\s*/>|<w:br>|<w:tab\s*/>|<w:tab>', re.S)
    for m in pat.finditer(raw):
        g = m.group(0)
        if g.startswith('<w:br'): out.append('\n')
        elif g.startswith('<w:tab'): out.append('\t')
        else: out.append(V.xesc(m.group(1)))
    return ''.join(out)

PTEXT = [(pi, ptext(r)) for pi, r in enumerate(raw_paras)]

print('=' * 88)
print('§5-A 修正版：w:br 换行结构')
print('=' * 88)

def show(prefix, label):
    for pi, t in PTEXT:
        if t.startswith(prefix):
            print('\n[%s] raw段序号=%d  <w:br>=%d  实际行数=%d' % (
                label, pi, raw_paras[pi].count('<w:br'), len(t.split('\n'))))
            for k, seg in enumerate(t.split('\n')):
                print('   行%-2d [%3d字] %s' % (k, len(seg), seg[:80]))
            return t, pi
    return None, -1

t1, pi1 = show('1. 一种计算机实现的全病管理数字孪生患者构建', '权1')
t8, pi8 = show('8. 一种计算机实现的全病管理数字孪生患者构建', '权8')

# 权1 逐行 md ↔ docx
print('\n[权1 逐行 md↔docx 严格对照]')
start = next(i for i in range(len(MDL)) if MDL[i].startswith('**1.**'))
md_c1 = [re.sub(r'^\*\*1\.\*\*\s*', '', MDL[start])] + [MDL[start + k] for k in range(1, 7)]
dl = t1.split('\n')
allok = True
for k in range(7):
    m = md_c1[k].replace('**', '')
    d = dl[k] if k < len(dl) else ''
    same = re.sub(r'\s+', '', m) == re.sub(r'\s+', '', d)
    allok &= same
    print('   行%-2d %s md=%3d字 docx=%3d字 | %s' % (k, '一致' if same else '★不一致',
          len(m), len(d), d[:58]))
print('   权1 七行全部一致: %s' % allok)

# 权8 逐行
print('\n[权8 逐行 md↔docx 严格对照]')
s8 = next(i for i in range(len(MDL)) if MDL[i].startswith('**8.**'))
md_c8 = [re.sub(r'^\*\*8\.\*\*\s*', '', MDL[s8])] + [MDL[s8 + k] for k in range(1, 7)]
dl8 = t8.split('\n')
allok8 = True
for k in range(7):
    m = md_c8[k].replace('**', '')
    d = dl8[k] if k < len(dl8) else ''
    same = re.sub(r'\s+', '', m) == re.sub(r'\s+', '', d)
    allok8 &= same
    print('   行%-2d %s md=%3d字 docx=%3d字 | %s' % (k, '一致' if same else '★不一致',
          len(m), len(d), d[:58]))
print('   权8 七行全部一致: %s' % allok8)

# 全局：所有含换行的段
print('\n[全局含换行 docx 段统计]')
n = 0
for pi, t in PTEXT:
    if '\n' in t:
        n += 1
        print('   raw段%-5d br=%-3d 行数=%-3d 样式=%-10s | %s' % (
            pi, raw_paras[pi].count('<w:br'), len(t.split('\n')),
            (re.search(r'<w:pStyle w:val="([^"]+)"', raw_paras[pi]) or [None, '-'])[1],
            t.split('\n')[0][:44]))
print('   合计 = %d 段' % n)

# md 中所有多行技术特征行 → docx 是否独立
print('\n[md 多行技术特征行 → docx 分段核对]')
groups = []
i = 0
while i < len(MDL):
    if re.match(r'^\*\*\d+\.\*\*', MDL[i]):
        grp = [MDL[i]]; j = i + 1
        while j < len(MDL) and MDL[j].strip() and not re.match(r'^\*\*\d+\.\*\*', MDL[j]) and not MDL[j].startswith('#') and not MDL[j].startswith('|'):
            grp.append(MDL[j]); j += 1
        groups.append((i + 1, grp)); i = j
    else:
        i += 1
tot = 0; ok = 0; bad = []
for ln, grp in groups:
    num = re.match(r'^\*\*(\d+)\.\*\*', grp[0]).group(1)
    # 找 docx 段
    hit = None
    for pi, t in PTEXT:
        if t.startswith('%s. ' % num) and '其特征在于' in t:
            hit = (pi, t); break
    if not hit:
        bad.append((num, ln, 'DOCX 未找到')); continue
    dl = hit[1].split('\n')
    for k, g in enumerate(grp):
        tot += 1
        m = re.sub(r'^\*\*\d+\.\*\*\s*', '', g).replace('**', '')
        d = dl[k] if k < len(dl) else ''
        if re.sub(r'\s+', '', m) == re.sub(r'\s+', '', d):
            ok += 1
        else:
            bad.append((num, ln + k, '行%d 不一致 md=%r docx=%r' % (k, m[:40], d[:40])))
print('   技术特征行总数 = %d   逐行一致 = %d   不一致 = %d' % (tot, ok, len(bad)))
for b in bad[:20]: print('      ★ 权%s md:%s %s' % b)

# ============================================================
print('\n' + '=' * 88)
print('§5-B 符号差异归因')
print('=' * 88)
# 只比较正文区（排除封面/目录 前 60 段）
BODY_START = 60
doc_body = '\n'.join(t for pi, t in PTEXT if pi >= BODY_START)
md_text = '\n'.join(MDL)
# md 去掉 markdown 语法
md_clean = re.sub(r'^#{1,6}\s*', '', md_text, flags=re.M)
md_clean = re.sub(r'^\|[\s:\-|]+\|$', '', md_clean, flags=re.M)
md_clean = md_clean.replace('**', '').replace('`', '')

print('   符号   md(清洗后)  docx(正文)   差')
for ch in ['（', '）', '·', '-', '—', '→', '"', '≠', '≈', '①', '《', '…', '≥', '×']:
    a = md_clean.count(ch); b = doc_body.count(ch)
    d = b - a
    print('   %-5s  %8d  %9d   %+d %s' % (ch, a, b, d, '' if d == 0 else '←需归因'))

# 逐个归因：找出 docx 多出的 （）和 ·
print('\n[· 差异归因：docx 多出的 · 出现在哪]')
for pi, t in PTEXT:
    n = t.count('·')
    if n >= 2:
        print('   raw段%-5d ·×%d  %s' % (pi, n, t[:88]))

print('\n[半角 - 差异归因]')
print('   md 中 - 主要来自表格分隔线与列表符号：')
print('   md 表格分隔行数 = %d' % len([l for l in MDL if re.match(r'^\|[\s:\-|]+\|$', l.strip())]))
print('   md 列表符号行数 = %d' % len([l for l in MDL if re.match(r'^\s*[-*]\s', l)]))
