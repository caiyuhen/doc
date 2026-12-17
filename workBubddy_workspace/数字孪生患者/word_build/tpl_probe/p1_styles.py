# -*- coding: utf-8 -*-
"""Dump styles.xml: every style's full resolved formatting, ready to hardcode."""
import zipfile, sys, io
import xml.etree.ElementTree as ET

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
ns = {'w': W}
def q(t): return '{%s}%s' % (W, t)

TPL = r'D:/d/workBubddy_workspace/专利/健康管理专利请点交底/output/20260909-健康交底书-001/stage3/健康管理流程专利技术交底书_发明人版.docx'

z = zipfile.ZipFile(TPL)
root = ET.fromstring(z.read('word/styles.xml'))

def get_rpr_font(rpr):
    if rpr is None: return None
    f = rpr.find(q('rFonts'))
    if f is None: return None
    return {k.split('}')[1]: v for k, v in f.attrib.items()}

def get_rpr(rpr):
    if rpr is None: return {}
    d = {}
    f = get_rpr_font(rpr)
    if f: d['rFonts'] = f
    sz = rpr.find(q('sz')); szcs = rpr.find(q('szCs'))
    if sz is not None: d['sz'] = int(sz.get(q('val')))
    if szcs is not None: d['szCs'] = int(szcs.get(q('val')))
    if rpr.find(q('b')) is not None: d['b'] = rpr.find(q('b')).get(q('val'), '1')
    if rpr.find(q('bCs')) is not None: d['bCs'] = rpr.find(q('bCs')).get(q('val'), '1')
    if rpr.find(q('i')) is not None: d['i'] = rpr.find(q('i')).get(q('val'), '1')
    if rpr.find(q('u')) is not None: d['u'] = rpr.find(q('u')).get(q('val'))
    if rpr.find(q('strike')) is not None: d['strike'] = rpr.find(q('strike')).get(q('val'), '1')
    c = rpr.find(q('color'))
    if c is not None: d['color'] = c.get(q('val'))
    sp = rpr.find(q('spacing'))
    if sp is not None: d['rSpacing'] = dict((k.split('}')[1], v) for k, v in sp.attrib.items())
    shd = rpr.find(q('shd'))
    if shd is not None: d['rShd'] = dict((k.split('}')[1], v) for k, v in shd.attrib.items())
    hl = rpr.find(q('highlight'))
    if hl is not None: d['highlight'] = hl.get(q('val'))
    va = rpr.find(q('vertAlign'))
    if va is not None: d['vertAlign'] = va.get(q('val'))
    return d

def get_ppr(ppr):
    if ppr is None: return {}
    d = {}
    sp = ppr.find(q('spacing'))
    if sp is not None: d['spacing'] = dict((k.split('}')[1], v) for k, v in sp.attrib.items())
    ind = ppr.find(q('ind'))
    if ind is not None: d['ind'] = dict((k.split('}')[1], v) for k, v in ind.attrib.items())
    j = ppr.find(q('jc'))
    if j is not None: d['jc'] = j.get(q('val'))
    ol = ppr.find(q('outlineLvl'))
    if ol is not None: d['outlineLvl'] = int(ol.get(q('val')))
    shd = ppr.find(q('shd'))
    if shd is not None: d['shd'] = dict((k.split('}')[1], v) for k, v in shd.attrib.items())
    if ppr.find(q('keepNext')) is not None: d['keepNext'] = ppr.find(q('keepNext')).get(q('val'), '1')
    if ppr.find(q('keepLines')) is not None: d['keepLines'] = ppr.find(q('keepLines')).get(q('val'), '1')
    if ppr.find(q('pageBreakBefore')) is not None: d['pageBreakBefore'] = ppr.find(q('pageBreakBefore')).get(q('val'), '1')
    pbdr = ppr.find(q('pBdr'))
    if pbdr is not None:
        d['pBdr'] = {}
        for child in pbdr:
            d['pBdr'][child.tag.split('}')[1]] = dict((k.split('}')[1], v) for k, v in child.attrib.items())
    tabs = ppr.find(q('tabs'))
    if tabs is not None:
        d['tabs'] = [dict((k.split('}')[1], v) for k, v in t.attrib.items()) for t in tabs]
    rpr = ppr.find(q('rPr'))
    if rpr is not None: d['pPr/rPr'] = get_rpr(rpr)
    numpr = ppr.find(q('numPr'))
    if numpr is not None:
        nid = numpr.find(q('numId')); lvl = numpr.find(q('ilvl'))
        d['numPr'] = {'numId': nid.get(q('val')) if nid is not None else None,
                      'ilvl': lvl.get(q('val')) if lvl is not None else None}
    return d

docdef = root.find(q('docDefaults'))
print('=' * 100)
print('### docDefaults')
print('=' * 100)
if docdef is not None:
    rd = docdef.find(q('rPrDefault'))
    if rd is not None:
        print('rPrDefault:', get_rpr(rd.find(q('rPr'))))
    pd = docdef.find(q('pPrDefault'))
    if pd is not None:
        print('pPrDefault:', get_ppr(pd.find(q('pPr'))))

styles = root.findall(q('style'))
print()
print('total styles:', len(styles))
print()

# only report styles that are actually custom or standard-named (skip the huge latentStyles)
for st in styles:
    sid = st.get(q('styleId'))
    typ = st.get(q('type'))
    default = st.get(q('default'))
    custom = st.get(q('customStyle'))
    nm = st.find(q('name'))
    name = nm.get(q('val')) if nm is not None else ''
    bs = st.find(q('basedOn'))
    nxt = st.find(q('next'))
    link = st.find(q('link'))
    print('-' * 100)
    print('styleId=%s | type=%s | name=%s | default=%s | custom=%s' % (sid, typ, name, default, custom))
    print('  basedOn=%s next=%s link=%s' % (
        bs.get(q('val')) if bs is not None else None,
        nxt.get(q('val')) if nxt is not None else None,
        link.get(q('val')) if link is not None else None))
    if st.find(q('qFormat')) is not None: print('  qFormat: yes')
    if st.find(q('semiHidden')) is not None: print('  semiHidden: yes')
    if st.find(q('unhideWhenUsed')) is not None: print('  unhideWhenUsed: yes')
    ppr = get_ppr(st.find(q('pPr')))
    if ppr: print('  pPr:', ppr)
    rpr = get_rpr(st.find(q('rPr')))
    if rpr: print('  rPr:', rpr)
    tblpr = st.find(q('tblPr'))
    if tblpr is not None:
        print('  tblPr:', ET.tostring(tblpr, encoding='unicode')[:1500])
    tcpr = st.find(q('tcPr'))
    if tcpr is not None:
        print('  tcPr:', ET.tostring(tcpr, encoding='unicode')[:800])
