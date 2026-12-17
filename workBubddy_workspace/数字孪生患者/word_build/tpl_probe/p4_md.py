# -*- coding: utf-8 -*-
"""Analyze the full-case md: headings, tables, code blocks, image/drawing descriptions."""
import sys, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

MD = r'D:/d/workBubddy_workspace/数字孪生患者/数字孪生患者_专利申请全案_v1.0.md'
txt = open(MD, encoding='utf-8').read()
lines = txt.split('\n')
print('total lines:', len(lines), 'chars:', len(txt))

print('\n===== HEADINGS =====')
for i, l in enumerate(lines):
    m = re.match(r'^(#{1,6})\s+(.*)$', l)
    if m:
        print('%5d  L%d  %s' % (i, len(m.group(1)), m.group(2)[:90]))

print('\n===== TABLE BLOCKS =====')
# a table = consecutive lines starting with |
i = 0
tbl = 0
rows_total = 0
while i < len(lines):
    if lines[i].lstrip().startswith('|'):
        j = i
        while j < len(lines) and lines[j].lstrip().startswith('|'):
            j += 1
        block = lines[i:j]
        tbl += 1
        # header row
        hdr = [c.strip() for c in block[0].strip().strip('|').split('|')] if block else []
        ncols = len(hdr)
        rows = len([b for b in block if not re.match(r'^\s*\|[\s\-:|]+\|\s*$', b)]) - 1
        rows_total += max(rows, 0)
        first_text = next((b.strip().strip('|')[:60] for b in block[2:3] if b.strip()), '')
        print('T%02d  line=%5d  cols=%d  datarows=%d  hdr=%s | %s' % (tbl, i, ncols, max(rows,0), hdr[:4], first_text))
        i = j
    else:
        i += 1
print('tables:', tbl, 'total data rows:', rows_total)

print('\n===== CODE FENCES =====')
i = 0
blk = 0
while i < len(lines):
    if lines[i].strip().startswith('```'):
        lang = lines[i].strip()[3:].strip()
        j = i + 1
        while j < len(lines) and not lines[j].strip().startswith('```'):
            j += 1
        body = lines[i+1:j]
        first = next((b for b in body if b.strip()), '')[:80]
        blk += 1
        print('C%02d  line=%5d  lang=%-12s lines=%3d  first=%r' % (blk, i, lang or '(none)', len(body), first))
        i = j + 1
    else:
        i += 1
print('code blocks:', blk)

print('\n===== FIGURE / DRAWING MENTIONS =====')
pat = re.compile(r'(图\s*\d+|附图|布局描述|绘制要求|制图|示意)')
cnt = 0
for i, l in enumerate(lines):
    if pat.search(l):
        cnt += 1
        if cnt <= 60:
            print('%5d  %s' % (i, l[:130]))
print('total matching lines:', cnt)

print('\n===== 附图章节 heading context =====')
for i, l in enumerate(lines):
    if re.match(r'^#{1,6}\s*.*(附图|实施例|具体实施)', l):
        print('%5d  %s' % (i, l))
