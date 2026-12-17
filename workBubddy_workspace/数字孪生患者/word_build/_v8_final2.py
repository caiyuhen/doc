# -*- coding: utf-8 -*-
"""§8 最终版：br→newline 修正后的全量单元比对 + 结论"""
import _verify_lib as V
import re, sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')

MDL = V.MD_LINES
xml = V.XML
body = xml.split('<w:body>')[1]
raw_paras = re.findall(r'<w:p[ >].*?</w:p>', body, re.S)

PAT = re.compile(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>|<w:br\s*/>|<w:br>|<w:tab\s*/>|<w:tab>')
def ptext(raw):
    out = []
    for m in PAT.finditer(raw):
        g = m.group(0)
        if g.startswith('<w:br'): out.append('\n')
        elif g.startswith('<w:tab'): out.append('\t')
        else: out.append(V.xesc(m.group(1)))
    return ''.join(out)

PTEXT = [(pi, ptext(r), (re.search(r'<w:pStyle w:val="([^"]+)"', r) or [None, '-'])[1])
         for pi, r in enumerate(raw_paras)]
# 表格单元格也做 br→newline
def celltext(c):
    return PAT.sub(lambda m: '\n' if m.group(0).startswith('<w:br')
                   else ('\t' if m.group(0).startswith('<w:tab') else V.xesc(m.group(1))), c)

TBL = []
for bi, b in enumerate(V.BLOCKS):
    if b[0] == 'tbl':
        TBL.append((bi, [[celltext(c) for c in row] for row in b[1]]))

print('=' * 90)
print('§8-1 关键结论复核：系统110 是否为粘连')
print('=' * 90)
doc_all_nl = '\n'.join(t for pi, t, st in PTEXT)
for bi, g in TBL:
    for row in g:
        doc_all_nl += '\n' + '\t'.join(row)
print('   br→newline 后 "系统110" 出现 = %d 次（期望 0）' % doc_all_nl.count('系统110'))
print('   br→newline 后 "系统 110" 出现 = %d 次' % doc_all_nl.count('系统 110'))
print('   附图标记体系代码块（docx 段619 区域）：')
for pi, t, st in PTEXT:
    if t.startswith('100 数字孪生患者系统'):
        print('      raw段%d 样式=%s 行数=%d' % (pi, st, len(t.split('\n'))))
        for k, seg in enumerate(t.split('\n')):
            print('        行%-2d %s' % (k, seg[:78]))
        break

print('\n' + '=' * 90)
print('§8-2 全量单元比对（修正版）')
print('=' * 90)

def nu(s):
    s = s.replace('**', '').replace('`', '')
    s = re.sub(r'^#{1,6}\s*', '', s)
    s = re.sub(r'^>\s*', '', s)
    s = re.sub(r'^[-*+]\s+', '', s)
    s = re.sub(r'^\*\*\d+\.\*\*\s*', '', s)
    s = re.sub(r'^\d+\.\s+', '', s)
    return re.sub(r'\s+', '', s)

# md 单元
md_units = []
i = 0; in_code = False; code = []; cstart = 0
while i < len(MDL):
    L = MDL[i]
    if L.strip().startswith('```'):
        if not in_code:
            in_code = True; code = []; cstart = i + 2
        else:
            md_units.append(('code', '\n'.join(code), cstart)); code = []; in_code = False
        i += 1; continue
    if in_code:
        code.append(L); i += 1; continue
    if not L.strip(): i += 1; continue
    if re.match(r'^\|[\s:\-|]+\|$', L.strip()): i += 1; continue
    if L.startswith('|'):
        md_units.append(('row', L.strip().strip('|'), i + 1)); i += 1; continue
    if L.startswith('#'):
        md_units.append(('head', L, i + 1)); i += 1; continue
    md_units.append(('p', L, i + 1)); i += 1
if in_code: md_units.append(('code', '\n'.join(code), cstart))

# docx 正文单元（排除前言 0..63）
doc_units = []
for pi, t, st in PTEXT:
    if pi < 64: continue
    if st == 'SourceCode':
        doc_units.append(('code', t, pi)); continue
    for seg in t.split('\n'):
        if seg.strip(): doc_units.append(('p', seg, pi))
doc_join = '\n'.join(nu(t) for k, t, pi in doc_units)
doc_join_tab = '\n'.join(nu('\t'.join(row)) for bi, g in TBL for row in g)
ALLDOC = doc_join + '\n' + doc_join_tab

miss = []
for kind, txt, ln in md_units:
    n = nu(txt)
    if kind == 'row':
        cells = [nu(c) for c in txt.split('|')]
        bad = [c for c in cells if c and c not in ALLDOC]
        if bad: miss.append((kind, ln, txt, bad[0]))
    elif kind == 'code':
        lines = [nu(L) for L in txt.split('\n') if L.strip()]
        bad = [L for L in lines if L not in ALLDOC]
        if bad: miss.append((kind, ln, txt, bad[0]))
    else:
        if n and n not in ALLDOC:
            miss.append((kind, ln, txt, n))

print('   md 单元总数 = %d   未在 docx 找到 = %d' % (len(md_units), len(miss)))
print('   按类型: %s' % Counter(k for k, _, _, _ in miss))
for k, ln, txt, n in miss:
    print('      ★ %-5s md:%-5d %s' % (k, ln, n[:90]))

# 反向
md_join = '\n'.join(nu(t) for k, t, ln in md_units)
extra = [(pi, t) for k, t, pi in doc_units if k == 'p' and nu(t) and nu(t) not in md_join]
print('\n   反向：docx 正文段中 md 无对应 = %d' % len(extra))
for pi, t in extra[:10]:
    print('      raw段%-5d %s' % (pi, t[:80]))

print('\n' + '=' * 90)
print('§8-3 汇总指标')
print('=' * 90)
md_code_count = sum(1 for k, _, _ in md_units if k == 'code')
doc_code_count = sum(1 for k, _, _ in doc_units if k == 'code')
print('   md 单元: p=%d head=%d row=%d code=%d  合计=%d' % (
    sum(1 for k, _, _ in md_units if k == 'p'), sum(1 for k, _, _ in md_units if k == 'head'),
    sum(1 for k, _, _ in md_units if k == 'row'), md_code_count, len(md_units)))
print('   md 表格数 = %d   docx 表格数 = %d' % (len([1 for k, _, _ in md_units if k == 'row'] and
      [1 for i, L in enumerate(MDL) if L.startswith('|') and i + 1 < len(MDL) and re.match(r'^\|[\s:\-|]+\|$', MDL[i+1].strip())]), len(TBL)))
print('   md 代码块 = %d   docx SourceCode 段 = %d' % (md_code_count, doc_code_count))
print('   md 标题 = %d   docx 标题段 = %d' % (
    sum(1 for k, _, _ in md_units if k == 'head'),
    sum(1 for pi, t, st in PTEXT if st.startswith('Heading'))))
print('   md 正文字符(去标记) = %d   docx 正文纯文本字符 = %d' % (
    sum(len(nu(t)) for k, t, _ in md_units if k in ('p', 'head')),
    sum(len(nu(t)) for k, t, pi in doc_units)))
