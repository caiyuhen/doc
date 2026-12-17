# -*- coding: utf-8 -*-
"""§6 全文档 diff + 符号差异归因 + 定位坐标"""
import _verify_lib as V
import re, sys, difflib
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

# ============ 6.1 前言区（封面/目录）定位 ============
print('=' * 88)
print('§6-1 前言区（封面/目录，md 中不存在，属新增版式）')
print('=' * 88)
# 找出第一个 Heading1
h1 = [pi for pi, t, st in PTEXT if st == 'Heading1']
print('   Heading1 段位置: %s' % h1[:12])
first_h1 = h1[0] if h1 else 60
pre = [t for pi, t, st in PTEXT if pi < first_h1 and t.strip()]
print('   第一个 Heading1 之前有 %d 个非空段（封面+目录）' % len(pre))
print('   前 14 段:')
for t in pre[:14]:
    print('      %s' % t[:78])

# ============ 6.2 符号差异归因 ============
print('\n' + '=' * 88)
print('§6-2 符号差异归因（全文 vs 正文区）')
print('=' * 88)
md_text = '\n'.join(MDL)
md_clean = re.sub(r'^\|[\s:\-|]+\|$', '', md_text, flags=re.M)
md_clean = re.sub(r'^#{1,6}\s*', '', md_clean, flags=re.M)
md_clean = md_clean.replace('**', '').replace('`', '')
doc_all = '\n'.join(t for pi, t, st in PTEXT)
doc_body = '\n'.join(t for pi, t, st in PTEXT if pi >= first_h1)

for ch in ['（', '）', '·', '"', '-']:
    print('   %-4s md=%-5d docx全文=%-5d docx正文=%-5d' % (
        ch, md_clean.count(ch), doc_all.count(ch), doc_body.count(ch)))

print('\n[正文区多出的 （）所在段]')
for pi, t, st in PTEXT:
    if pi < first_h1: continue
    # 与 md 中最长公共子串比较，找出 docx 独有的括号
    if '（' in t:
        pass
# 直接找：docx 正文中有但 md 中完全没有的段落
md_norm = re.sub(r'\s+', '', md_clean)
extra = []
for pi, t, st in PTEXT:
    if pi < first_h1: continue
    if not t.strip(): continue
    n = re.sub(r'\s+', '', t)
    if n and n not in md_norm:
        extra.append((pi, st, t))
print('   正文区中 md 无对应原文的段落数 = %d' % len(extra))
for pi, st, t in extra[:20]:
    print('      raw段%-5d %-12s %s' % (pi, st, t[:84]))

# ============ 6.3 逐段全量 diff ============
print('\n' + '=' * 88)
print('§6-3 逐段全量比对（正文区）：md 行 → docx 段')
print('=' * 88)

# 构造 md 的"期望段落序列"：去掉空行、表格行、代码围栏、标题井号
md_units = []   # (kind, text, mdline)
i = 0
in_code = False
code = []; cstart = 0
while i < len(MDL):
    L = MDL[i]
    if L.startswith('```'):
        if not in_code:
            in_code = True; code = []; cstart = i + 2
        else:
            md_units.append(('code', '\n'.join(code), cstart)); code = []; in_code = False
        i += 1; continue
    if in_code:
        code.append(L); i += 1; continue
    if not L.strip():
        i += 1; continue
    if L.startswith('|'):
        cells = [c.strip() for c in L.strip().strip('|').split('|')]
        if all(re.fullmatch(r':?-{2,}:?', c) for c in cells if c):
            i += 1; continue
        md_units.append(('row', '|'.join(cells), i + 1)); i += 1; continue
    if L.startswith('#'):
        md_units.append(('head', re.sub(r'^#{1,6}\s*', '', L), i + 1)); i += 1; continue
    md_units.append(('p', L, i + 1)); i += 1
print('   md 单元数 = %d   (段落/标题/表格行/代码块)' % len(md_units))

def norm_units(s):
    s = s.replace('**', '').replace('`', '')
    s = re.sub(r'^\*\*\d+\.\*\*\s*', '', s)
    s = re.sub(r'^#{1,6}\s*', '', s)
    s = re.sub(r'^[-*]\s+', '', s)
    s = re.sub(r'^\d+\.\s+', '', s)
    return re.sub(r'\s+', '', s)

# docx 正文单元
doc_units = []
for pi, t, st in PTEXT:
    if pi < first_h1: continue
    if not t.strip(): continue
    if st == 'SourceCode':
        doc_units.append(('code', t, pi)); continue
    for seg in t.split('\n'):
        if seg.strip():
            doc_units.append(('p', seg, pi))
print('   docx 正文单元数 = %d' % len(doc_units))

# 顺序对齐：用 md 单元文本在 docx 单元流中查找
doc_norm = [norm_units(t) for k, t, pi in doc_units]
doc_join = '\n'.join(doc_norm)

miss_units = []
for kind, txt, ln in md_units:
    n = norm_units(txt)
    if kind == 'row':
        # 表格行：拆成单元格逐个找
        cells = [norm_units(c) for c in txt.split('|')]
        bad = [c for c in cells if c and c not in doc_join]
        if bad:
            miss_units.append((kind, ln, txt, bad[0][:60]))
    else:
        if n and n not in doc_join:
            miss_units.append((kind, ln, txt, n[:60]))

print('\n   未在 docx 中找到的 md 单元 = %d / %d' % (len(miss_units), len(md_units)))
from collections import Counter
print('   按类型: %s' % Counter(k for k, _, _, _ in miss_units))
for k, ln, txt, n in miss_units[:30]:
    print('      ★ %-5s md:%-5d %s' % (k, ln, (txt[:70] if k != 'row' else n)))

# 反向：docx 有而 md 无
print('\n[反向检查：docx 正文单元中 md 无原文对应者]')
md_join = '\n'.join(norm_units(t) for k, t, ln in md_units)
extra_doc = []
for k, t, pi in doc_units:
    n = norm_units(t)
    if k == 'code':
        continue
    if n and n not in md_join:
        extra_doc.append((pi, k, t))
print('   = %d' % len(extra_doc))
for pi, k, t in extra_doc[:25]:
    print('      raw段%-5d %-5s %s' % (pi, k, t[:84]))
