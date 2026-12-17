# -*- coding: utf-8 -*-
"""Dump raw XML for specific paragraphs, look for code-like formatting, table details."""
import zipfile, sys, io, re
import xml.etree.ElementTree as ET
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
def q(t): return '{%s}%s' % (W, t)
TPL = r'D:/d/workBubddy_workspace/专利/健康管理专利请点交底/output/20260909-健康交底书-001/stage3/健康管理流程专利技术交底书_发明人版.docx'
z = zipfile.ZipFile(TPL)
d = z.read('word/document.xml').decode('utf-8')

def clean(s):
    return s.replace(' xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"','')

# split body into raw <w:p> / <w:tbl> chunks
chunks = re.findall(r'<w:(?:p|tbl)(?: [^>]*)?>.*?</w:(?:p|tbl)>', d, re.S)
print('raw chunk count:', len(chunks))
for i, c in enumerate(chunks):
    if '<w:drawing>' in c or '<w:tbl>' in c[:20]:
        pass
# print paragraph raw for image paragraphs
idx = 0
out = []
for m in re.finditer(r'<w:(p|tbl)(?: [^>]*)?>.*?</w:\1>', d, re.S):
    c = m.group(0)
    if 'drawing' in c:
        print('=== PARA WITH DRAWING (chunk %d) len=%d ===' % (idx, len(c)))
        print(clean(c)[:6000])
        print()
    idx += 1
