# -*- coding: utf-8 -*-
"""§4 深查：代码块逐行差异定位"""
import _verify_lib as V
import re, sys
sys.stdout.reconfigure(encoding='utf-8')

MDL = V.MD_LINES

md_codes = []
in_code = False; buf = []; start = 0
for ln in range(len(MDL)):
    if MDL[ln].startswith('```'):
        if not in_code:
            in_code = True; buf = []; start = ln + 2
        else:
            md_codes.append((start, buf)); in_code = False
        continue
    if in_code: buf.append(MDL[ln])

# docx SourceCode 段
src = [(i, t) for i, t, st in V.PT if st == 'SourceCode']

def nk(s):
    return re.sub(r'\s+', '', s)

# 按顺序配对：md 块 vs docx SourceCode 段
print('md 代码块 = %d ; docx SourceCode 段 = %d' % (len(md_codes), len(src)))
print()
# 用整体内容做顺序配对
print('=' * 88)
print('§4-A 代码块逐块配对与逐行比对')
print('=' * 88)

si = 0
pairs = []
for ci, (start, buf) in enumerate(md_codes):
    mtext = '\n'.join(buf)
    # 在剩余 docx 源段中找最佳
    best = None
    for k in range(si, len(src)):
        i, t = src[k]
        score = 0
        for L in buf:
            if L.strip() and nk(L)[:26] and nk(L)[:26] in nk(t):
                score += 1
        if best is None or score > best[0]:
            best = (score, k, i, t)
    if best and best[0] >= max(1, len([L for L in buf if L.strip()]) * 0.4):
        pairs.append((ci + 1, start, buf, best[2], best[3]))
        si = best[1] + 1
    else:
        pairs.append((ci + 1, start, buf, -1, ''))

for ci, start, buf, di, dt in pairs:
    nonblank = [L for L in buf if L.strip()]
    print('\n--- 代码块#%d  md:%d  行数=%d  非空=%d  →  docx段=%s  段长=%d ---' % (
        ci, start, len(buf), len(nonblank), di, len(dt)))
    if di < 0:
        print('   ★★ 未在 docx SourceCode 段中找到对应')
        for L in buf[:4]: print('      md: %r' % L[:100])
        continue
    dtn = nk(dt)
    lost = []
    for j, L in enumerate(buf):
        if not L.strip(): continue
        if nk(L) not in dtn:
            lost.append((j, L))
    print('   逐行命中 %d/%d  未命中 %d 行' % (len(nonblank) - len(lost), len(nonblank), len(lost)))
    for j, L in lost[:6]:
        print('      ★ 行%-2d md : %r' % (j, L[:110]))
        # 在 docx 全文找是否有近似行
        cands = [t for i, t in V.PT if L.strip()[:12] and L.strip()[:12] in t and st_ok(t)] if False else []
        # 找最相似
        import difflib
        bestr = (0, '')
        for i, t, st in V.PT:
            r = difflib.SequenceMatcher(None, nk(L), nk(t)).quick_ratio()
            if r > bestr[0]: bestr = (r, t)
        print('         近似docx(%.2f): %r' % (bestr[0], bestr[1][:110]))
