# -*- coding: utf-8 -*-
"""§3 表格保真 + §4 代码块 + §5 段落结构（技术特征分行）"""
import _verify_lib as V
import re, json, sys
sys.stdout.reconfigure(encoding='utf-8')

MDL = V.MD_LINES

def strip_md(t):
    t = re.sub(r'^#{1,6}\s*', '', t)
    t = re.sub(r'^\*\*(.+?)\*\*', r'\1', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'\1', t)
    t = re.sub(r'`([^`]*)`', r'\1', t)
    t = re.sub(r'^[-*]\s+', '', t)
    t = re.sub(r'^\d+\.\s+', '', t)
    return t.strip()

# ---------------- md 表格 ----------------
md_tables = []
i = 0
while i < len(MDL):
    if MDL[i].startswith('|') and i + 1 < len(MDL) and re.match(r'^\|[\s:\-|]+\|$', MDL[i + 1].strip()):
        rows = []
        j = i
        while j < len(MDL) and MDL[j].startswith('|'):
            cells = [c.strip() for c in MDL[j].strip().strip('|').split('|')]
            if not all(re.fullmatch(r':?-{2,}:?', c) for c in cells if c):
                rows.append(cells)
            j += 1
        md_tables.append((i + 1, rows))
        i = j
    else:
        i += 1

doc_tables = [(bi, b[1]) for bi, b in enumerate(V.BLOCKS) if b[0] == 'tbl']

print('=' * 88)
print('§3 表格保真核对')
print('=' * 88)
print('md 表格数 = %d   docx 表格数 = %d   %s' % (
    len(md_tables), len(doc_tables), '一致' if len(md_tables) == len(doc_tables) else '★不一致★'))
print()

def cells_of(tbl):
    """返回单元格文本列表"""
    out = []
    for row in tbl:
        for c in row:
            out.append(c)
    return out

def nkey(c):
    return re.sub(r'\s+', '', c)

# 顺序 + 行数 + 表头 + 单元格内容
mismatch = []
matched = []
used = set()
for ti, (mln, mrows) in enumerate(md_tables):
    mhdr = [nkey(strip_md(c)) for c in mrows[0]] if mrows else []
    mbody = [r for r in mrows[1:]]
    # 在 docx 表中找表头匹配者
    cand = None
    for di, (bi, drows) in enumerate(doc_tables):
        if di in used: continue
        dhdr = [nkey(c) for c in drows[0]] if drows else []
        if dhdr == mhdr:
            cand = di; break
    if cand is None:
        mismatch.append((ti, mln, '表头未匹配', mhdr, None, None)); continue
    used.add(cand)
    bi, drows = doc_tables[cand]
    matched.append((ti, mln, cand, bi))
    if len(drows) != len(mrows):
        mismatch.append((ti, mln, '行数不一致 md=%d docx=%d' % (len(mrows), len(drows)), mhdr, cand, bi))
        continue
    # 逐单元格
    for ri, mr in enumerate(mrows):
        dr = drows[ri]
        if len(mr) != len(dr):
            mismatch.append((ti, mln, '第%d行列数 md=%d docx=%d' % (ri + 1, len(mr), len(dr)), mhdr, cand, bi)); continue
        for ci, mc in enumerate(mr):
            mc2 = nkey(strip_md(mc))
            dc = nkey(dr[ci])
            if mc2 != dc:
                mismatch.append((ti, mln, '第%d行第%d列内容不一致' % (ri + 1, ci + 1), mc, cand, bi))

print('[3.1] 表格匹配结果')
for ti, mln, di, bi in matched:
    print('   md表#%-2d(md:%-5d) ↔ docx表#%-2d(block:%-4d) 行数=%-3d 表头=%s' % (
        ti + 1, mln, di + 1, bi, len(doc_tables[di][1]), ' | '.join(c[:14] for c in md_tables[ti][1][0])))
print()
print('[3.2] 表格差异清单（%d 条）' % len(mismatch))
for m in mismatch:
    print('   md表#%-2d(md:%-5d) %s | %s' % (m[0] + 1, m[1], m[2], str(m[3])[:100]))

# 焦点表深度核对
print('\n[3.3] 重点表深度核对')
FOCUS = ['技术特征', '测算项', '独立权利要求', '专利号', '编号', '类别', '维度', '图号', '假设项', '项目']
for ti, mln, di, bi in matched:
    hdr = md_tables[ti][1][0]
    if not any(k in hdr for k in FOCUS): continue
    mrows = md_tables[ti][1]; drows = doc_tables[di][1]
    lost = 0
    for ri, mr in enumerate(mrows):
        for ci, mc in enumerate(mr):
            m2 = nkey(strip_md(mc)); d2 = nkey(drows[ri][ci]) if ci < len(drows[ri]) else ''
            if m2 != d2:
                lost += 1
                if lost <= 2:
                    print('   ★ md表#%d(md:%d) 行%d列%d' % (ti + 1, mln, ri + 1, ci + 1))
                    print('      md  : %s' % mc[:130])
                    print('      docx: %s' % drows[ri][ci][:130] if ci < len(drows[ri]) else '      docx: <列不存在>')
    print('   md表#%-2d(md:%-5d) 表头=%-34s 行=%-3d 差异单元格=%d' % (
        ti + 1, mln, '|'.join(hdr)[:34], len(mrows), lost))

# ---------------- §4 代码块 ----------------
print('\n' + '=' * 88)
print('§4 代码块与命令输出核对')
print('=' * 88)
md_codes = []
i = 0
in_code = False; buf = []; start = 0
for ln in range(len(MDL)):
    if MDL[ln].startswith('```'):
        if not in_code:
            in_code = True; buf = []; start = ln + 2
        else:
            md_codes.append((start, buf)); in_code = False
        continue
    if in_code: buf.append(MDL[ln])
if in_code: md_codes.append((start, buf))

print('md 代码块数 = %d' % len(md_codes))
# docx 侧：找 SourceCode 样式段
src_paras = [(i, t, st) for i, t, st in V.PT if st == 'SourceCode']
print('docx SourceCode 样式段数 = %d' % len(src_paras))
print()
for ci, (start, buf) in enumerate(md_codes):
    md_text = '\n'.join(buf)
    # 在 docx 中找
    found = []
    for i, t, st in V.PT:
        if V.norm(md_text)[:40] and V.norm(md_text)[:40] in V.norm(t):
            found.append((i, st, len(t)))
    # 也检查是否被拆成多段
    lines_hit = sum(1 for L in buf if L.strip() and V.norm(L) in V.PLAIN)
    print('   代码块#%-2d md:%-5d 行数=%-3d  命中段=%s  逐行命中=%d/%d' % (
        ci + 1, start, len(buf), found[:2] if found else '★未命中★',
        lines_hit, len([L for L in buf if L.strip()])))

# 代码块样式统计
from collections import Counter
print('\n[4.2] docx 段落样式分布')
print('  ', Counter(st for i, t, st in V.PT if st).most_common())

# 检查代码块内的缩进是否保留
print('\n[4.3] 代码块缩进/对齐保留检查')
for ci, (start, buf) in enumerate(md_codes):
    indented = [L for L in buf if L.startswith(' ') or L.startswith('\t')]
    if not indented: continue
    ok = 0
    for L in indented[:3]:
        if V.norm(L) in V.PLAIN: ok += 1
    print('   代码块#%-2d md:%-5d 缩进行数=%-3d 前3条命中=%d' % (ci + 1, start, len(indented), ok))

# ---------------- §5 段落结构 ----------------
print('\n' + '=' * 88)
print('§5 段落结构核对（技术特征分行）')
print('=' * 88)

# 权1 在 docx 中：段175，是否用 <w:br/> 分行
xml = V.XML
body = xml.split('<w:body>')[1]
paras_raw = re.findall(r'<w:p[ >].*?</w:p>', body, re.S)
print('[5.1] 权1 技术特征分行')
for pi, raw in enumerate(paras_raw):
    t = V.xesc(''.join(re.findall(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>', raw, re.S)))
    if t.startswith('1. 一种计算机实现的全病管理数字孪生患者构建'):
        nbr = raw.count('<w:br')
        parts = t.split('\n')
        print('   权1 所在段落 raw序号=%d  <w:br> 数=%d  可见换行数=%d  段样式=%s' % (
            pi, nbr, len(parts) - 1,
            (re.search(r'<w:pStyle w:val="([^"]+)"', raw) or [None, '-'])[1]))
        for k, seg in enumerate(t.split('\n')):
            print('      行%-2d [%3d字] %s' % (k, len(seg), seg[:72]))
        break

print('\n[5.2] 权8 模块分行')
for pi, raw in enumerate(paras_raw):
    t = V.xesc(''.join(re.findall(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>', raw, re.S)))
    if t.startswith('8. 一种计算机实现的全病管理数字孪生患者构建与动态决策支持系统'):
        print('   <w:br> 数=%d' % raw.count('<w:br'))
        for k, seg in enumerate(t.split('\n')):
            print('      行%-2d [%3d字] %s' % (k, len(seg), seg[:72]))
        break

# 附图布局段（"- 整体布局：..."）分行检查
print('\n[5.3] 附图布局段分行检查（md 中为独立 md 行）')
md_layout = [(ln + 1, MDL[ln]) for ln in range(len(MDL))
              if MDL[ln].startswith('- ') and ('布局' in MDL[ln] or '连接关系' in MDL[ln] or '元素' in MDL[ln])]
print('   md 附图布局/连接关系行数 = %d' % len(md_layout))
# docx 侧：找这些行是否独立成段
indep = 0; glued = []
for ln, txt in md_layout:
    core = nkey(txt[2:])
    hit = None
    for i, t, st in V.PT:
        if nkey(txt[2:]) in nkey(t):
            hit = (i, t); break
    if hit:
        # 是否该段只含这一条（前后无其他布局行）
        i, t = hit
        seg = t.split('\n')
        if len([s for s in seg if s.strip()]) == 1:
            indep += 1
        else:
            glued.append((ln, txt[:44], i, len(seg)))
    else:
        glued.append((ln, txt[:44], -1, 0))
print('   独立成段 = %d / %d' % (indep, len(md_layout)))
for g in glued[:14]:
    print('      ★ md:%-5d %s | docx段=%s 段内行数=%s' % g)

# 全局：粘连检查
print('\n[5.4] 全局粘连检查（段落含多个 md 行）')
multi = []
for i, t, st in V.PT:
    if t.count('\n') >= 1:
        multi.append((i, st, t.count('\n'), t[:50]))
print('   含换行的段落数 = %d' % len(multi))
for m in multi[:20]:
    print('      段%-4d 样式=%-12s 行数=%d | %s' % m)
