# -*- coding: utf-8 -*-
"""Dump every block-level item of document.xml: paragraphs (with style/direct fmt/text)
and tables (with grid, tblPr, row/cell props)."""
import zipfile, sys, io
import xml.etree.ElementTree as ET

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
def q(t): return '{%s}%s' % (W, t)

TPL = r'D:/d/workBubddy_workspace/专利/健康管理专利请点交底/output/20260909-健康交底书-001/stage3/健康管理流程专利技术交底书_发明人版.docx'
z = zipfile.ZipFile(TPL)
doc = ET.fromstring(z.read('word/document.xml'))
rels = {}
rx = ET.fromstring(z.read('word/_rels/document.xml.rels'))
for r in rx:
    rels[r.get('Id')] = r.get('Target')

body = doc.find(q('body'))

def para_text(p):
    out = []
    for t in p.iter():
        if t.tag == q('t'):
            out.append(t.text or '')
        elif t.tag == q('tab'):
            out.append('\t')
        elif t.tag == q('br'):
            out.append('\n')
        elif t.tag == q('cr'):
            out.append('\n')
        elif t.tag == q('instrText'):
            out.append('{FIELD:%s}' % (t.text or ''))
        elif t.tag == q('drawing'):
            out.append('[[DRAWING]]')
        elif t.tag == q('pict'):
            out.append('[[PICT]]')
        elif t.tag == q('fldChar'):
            out.append('')
        elif t.tag == q('object'):
            out.append('[[OBJECT]]')
    return ''.join(out)

def has_break(p):
    for br in p.iter(q('br')):
        if br.get(q('type')) == 'page':
            return True
    return False

def pinfo(p):
    ppr = p.find(q('pPr'))
    bits = []
    style = None
    if ppr is not None:
        ps = ppr.find(q('pStyle'))
        if ps is not None:
            style = ps.get(q('val')); bits.append('pStyle=%s' % style)
        jc = ppr.find(q('jc'))
        if jc is not None: bits.append('jc=%s' % jc.get(q('val')))
        sp = ppr.find(q('spacing'))
        if sp is not None:
            bits.append('spacing=' + ','.join('%s=%s' % (k.split('}')[1], v) for k, v in sp.attrib.items()))
        ind = ppr.find(q('ind'))
        if ind is not None:
            bits.append('ind=' + ','.join('%s=%s' % (k.split('}')[1], v) for k, v in ind.attrib.items()))
        shd = ppr.find(q('shd'))
        if shd is not None:
            bits.append('shd=' + ','.join('%s=%s' % (k.split('}')[1], v) for k, v in shd.attrib.items()))
        pbdr = ppr.find(q('pBdr'))
        if pbdr is not None:
            bits.append('pBdr=' + ';'.join('%s(%s)' % (c.tag.split('}')[1], ','.join('%s=%s' % (k.split('}')[1], v) for k, v in c.attrib.items())) for c in pbdr))
        for tag in ('keepNext', 'keepLines', 'pageBreakBefore', 'widowControl'):
            e = ppr.find(q(tag))
            if e is not None: bits.append('%s=%s' % (tag, e.get(q('val'), '1')))
        numpr = ppr.find(q('numPr'))
        if numpr is not None:
            nid = numpr.find(q('numId')); lvl = numpr.find(q('ilvl'))
            bits.append('num(numId=%s,ilvl=%s)' % (nid.get(q('val')) if nid is not None else '-', lvl.get(q('val')) if lvl is not None else '-'))
        rpr = ppr.find(q('rPr'))
        if rpr is not None:
            rb = []
            if rpr.find(q('b')) is not None: rb.append('b')
            sz = rpr.find(q('sz'))
            if sz is not None: rb.append('sz=%s' % sz.get(q('val')))
            c = rpr.find(q('color'))
            if c is not None: rb.append('color=%s' % c.get(q('val')))
            f = rpr.find(q('rFonts'))
            if f is not None: rb.append('font=' + ','.join('%s=%s' % (k.split('}')[1], v) for k, v in f.attrib.items()))
            if rb: bits.append('pMark(' + ','.join(rb) + ')')
        tabs = ppr.find(q('tabs'))
        if tabs is not None:
            bits.append('tabs=' + str([(t.get(q('val')), t.get(q('pos'))) for t in tabs]))
    # run-level direct fmt of first non-empty run
    for r in p.findall(q('r')):
        t = ''.join((x.text or '') for x in r.findall(q('t')))
        if not t.strip():
            continue
        rpr = r.find(q('rPr'))
        if rpr is not None:
            rb = []
            f = rpr.find(q('rFonts'))
            if f is not None: rb.append('font=' + ','.join('%s=%s' % (k.split('}')[1], v) for k, v in f.attrib.items()))
            sz = rpr.find(q('sz'))
            if sz is not None: rb.append('sz=%s' % sz.get(q('val')))
            if rpr.find(q('b')) is not None: rb.append('b=' + rpr.find(q('b')).get(q('val'), '1'))
            if rpr.find(q('i')) is not None: rb.append('i')
            c = rpr.find(q('color'))
            if c is not None: rb.append('color=%s' % c.get(q('val')))
            shd = rpr.find(q('shd'))
            if shd is not None: rb.append('rShd=' + ','.join('%s=%s' % (k.split('}')[1], v) for k, v in shd.attrib.items()))
            hl = rpr.find(q('highlight'))
            if hl is not None: rb.append('hl=%s' % hl.get(q('val')))
            u = rpr.find(q('u'))
            if u is not None: rb.append('u=%s' % u.get(q('val')))
            if rb: bits.append('run[' + ','.join(rb) + ']')
        break
    # drawings
    for dr in p.iter(q('drawing')):
        ext = dr.find('.//{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent')
        blip = dr.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip')
        emb = blip.get('{%s}embed' % R) if blip is not None else None
        info = 'INLINE' if dr.find('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}inline') is not None else 'ANCHOR'
        bits.append('IMG(%s,%s,%sx%s twips, target=%s)' % (info, emb, ext.get('cx') if ext is not None else '?', ext.get('cy') if ext is not None else '?', rels.get(emb, '?')))
    if has_break(p): bits.append('PAGEBREAK')
    return style, bits

def table_info(tbl, idx):
    out = []
    tblpr = tbl.find(q('tblPr'))
    if tblpr is not None:
        out.append(ET.tostring(tblpr, encoding='unicode').replace('xmlns:ns0="http://schemas.openxmlformats.org/wordprocessingml/2006/main"', '').replace('ns0:', ''))
    grid = tbl.find(q('tblGrid'))
    if grid is not None:
        cols = [c.get(q('w')) for c in grid.findall(q('gridCol'))]
        out.append('grid(%d)=%s' % (len(cols), ','.join(cols)))
    rows = tbl.findall(q('tr'))
    out.append('rows=%d' % len(rows))
    for ri, tr in enumerate(rows[:3]):
        trpr = tr.find(q('trPr'))
        tbits = []
        if trpr is not None:
            tbits.append(ET.tostring(trpr, encoding='unicode').replace('xmlns:ns0="http://schemas.openxmlformats.org/wordprocessingml/2006/main"', '').replace('ns0:', ''))
        cells = tr.findall(q('tc'))
        cellinfo = []
        for tc in cells:
            tcpr = tc.find(q('tcPr'))
            cd = ''
            if tcpr is not None:
                cd = ET.tostring(tcpr, encoding='unicode').replace('xmlns:ns0="http://schemas.openxmlformats.org/wordprocessingml/2006/main"', '').replace('ns0:', '')
            txt = ' / '.join(para_text(p).replace('\n', ' ') for p in tc.findall(q('p')))
            pst = []
            for p in tc.findall(q('p')):
                ppr = p.find(q('pPr'))
                if ppr is not None:
                    ps = ppr.find(q('pStyle'))
                    pst.append(ps.get(q('val')) if ps is not None else 'Normal')
                else:
                    pst.append('Normal')
            cellinfo.append('CELL{%s} pStyle=%s' % (cd, '/'.join(pst)))
            cellinfo.append('  text=%r' % txt[:160])
        out.append('  ROW%d trPr=%s' % (ri, ' | '.join(tbits)))
        for c in cellinfo:
            out.append('    ' + c)
    return '\n'.join(out)

i = 0
for child in body:
    if child.tag == q('p'):
        style, bits = pinfo(child)
        txt = para_text(child)
        print('[P%04d] style=%s | %s' % (i, style, ' ; '.join(bits)))
        print('      TEXT: %r' % txt)
        i += 1
    elif child.tag == q('tbl'):
        print('[T%04d] === TABLE ===' % i)
        print(table_info(child, i))
        print()
        i += 1
    elif child.tag == q('sectPr'):
        print('[SECTPR] %s' % ET.tostring(child, encoding='unicode').replace('xmlns:ns0="http://schemas.openxmlformats.org/wordprocessingml/2006/main"', '').replace('ns0:', ''))
