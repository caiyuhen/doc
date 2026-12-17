# -*- coding: utf-8 -*-
"""探查两个 docx 的版式与结构，输出 UTF-8 文本，供迁移方案决策。"""
import zipfile, re, sys, os, collections
import xml.etree.ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

def q(t): return W + t

def text_of(el):
    return ''.join(t.text or '' for t in el.iter(q('t')))

def style_summary(z):
    if 'word/styles.xml' not in z.namelist():
        return []
    root = ET.fromstring(z.read('word/styles.xml'))
    out = []
    for s in root.findall(q('style')):
        sid = s.get(q('styleId'))
        typ = s.get(q('type'))
        name_el = s.find(q('name'))
        name = name_el.get(q('val')) if name_el is not None else ''
        based = s.find(q('basedOn'))
        based = based.get(q('val')) if based is not None else ''
        rpr = s.find(q('rPr'))
        ppr = s.find(q('pPr'))
        info = {'id': sid, 'type': typ, 'name': name, 'basedOn': based}
        if rpr is not None:
            f = rpr.find(q('rFonts'))
            if f is not None:
                info['fonts'] = {k.split('}')[-1]: v for k, v in f.attrib.items()}
            sz = rpr.find(q('sz'))
            if sz is not None: info['sz'] = sz.get(q('val'))
            szcs = rpr.find(q('szCs'))
            if szcs is not None: info['szCs'] = szcs.get(q('val'))
            if rpr.find(q('b')) is not None: info['bold'] = True
            c = rpr.find(q('color'))
            if c is not None: info['color'] = c.get(q('val'))
        if ppr is not None:
            for key in ('jc', 'spacing', 'ind', 'outlineLvl', 'numPr', 'keepNext', 'pBdr', 'shd'):
                e = ppr.find(q(key))
                if e is not None:
                    if key == 'outlineLvl':
                        info['outlineLvl'] = e.get(q('val'))
                    elif key == 'numPr':
                        ilvl = e.find(q('ilvl')); numid = e.find(q('numId'))
                        info['numPr'] = (ilvl.get(q('val')) if ilvl is not None else None,
                                         numid.get(q('val')) if numid is not None else None)
                    elif key in ('spacing', 'ind'):
                        info[key] = {k.split('}')[-1]: v for k, v in e.attrib.items()}
                    else:
                        info[key] = {k.split('}')[-1]: v for k, v in e.attrib.items()} if e.attrib else True
        out.append(info)
    return out

def sectpr_of(z):
    d = z.read('word/document.xml').decode('utf-8')
    m = re.search(r'<w:sectPr.*?</w:sectPr>', d, re.S)
    return m.group(0) if m else ''

def paragraphs(z, limit=200):
    root = ET.fromstring(z.read('word/document.xml'))
    body = root.find(q('body'))
    rows = []
    for i, p in enumerate(body.findall(q('p'))):
        ppr = p.find(q('pPr'))
        sid, outline, num, jc = '', '', '', ''
        if ppr is not None:
            ps = ppr.find(q('pStyle'))
            if ps is not None: sid = ps.get(q('val')) or ''
            ol = ppr.find(q('outlineLvl'))
            if ol is not None: outline = ol.get(q('val')) or ''
            np = ppr.find(q('numPr'))
            if np is not None:
                il = np.find(q('ilvl')); ni = np.find(q('numId'))
                num = 'num(%s,%s)' % (il.get(q('val')) if il is not None else '?',
                                      ni.get(q('val')) if ni is not None else '?')
            j = ppr.find(q('jc'))
            if j is not None: jc = j.get(q('val')) or ''
        t = text_of(p)
        rows.append((i, sid, outline, num, jc, t))
    return rows

def main(path, label):
    print('=' * 78)
    print('FILE:', label, path)
    print('exists:', os.path.exists(path), 'bytes:', os.path.getsize(path) if os.path.exists(path) else 0)
    if not os.path.exists(path):
        return
    z = zipfile.ZipFile(path)
    print('-' * 78)
    print('PARTS:', len(z.namelist()))
    print('  media:', [n for n in z.namelist() if n.startswith('word/media/')])
    print('  header/footer:', [n for n in z.namelist() if re.search(r'word/(header|footer)\d*\.xml', n)])
    print('  numbering:', 'word/numbering.xml' in z.namelist())
    print('  settings:', 'word/settings.xml' in z.namelist())
    print('-' * 78)
    print('SECTPR:', sectpr_of(z)[:1400])
    print('-' * 78)
    st = style_summary(z)
    print('STYLES total:', len(st))
    for s in st:
        print('  STYLE', s.get('id'), '| type=', s.get('type'), '| name=', s.get('name'),
              '| based=', s.get('basedOn'), '| fonts=', s.get('fonts'),
              '| sz=', s.get('sz'), '| bold=', s.get('bold'), '| color=', s.get('color'),
              '| outline=', s.get('outlineLvl'), '| jc=', s.get('jc'),
              '| spacing=', s.get('spacing'), '| ind=', s.get('ind'),
              '| numPr=', s.get('numPr'))
    print('-' * 78)
    doc = z.read('word/document.xml').decode('utf-8')
    print('TBL count:', doc.count('<w:tbl>'), '| drawing:', doc.count('<w:drawing>'),
          '| br:', doc.count('<w:br'), '| pageBreak:', doc.count('w:type="page"'))
    rows = paragraphs(z)
    print('PARAGRAPHS total:', len(rows))
    print('pStyle distribution:', collections.Counter(r[1] for r in rows).most_common(20))
    print('-' * 78)
    print('PARAGRAPH OUTLINE (first 160 non-empty):')
    shown = 0
    for (i, sid, outline, num, jc, t) in rows:
        if not t.strip():
            continue
        print('  [%03d] st=%-18s ol=%-2s %-12s | %s' % (i, sid or '(none)', outline, num, t[:88].replace('\n', ' ')))
        shown += 1
        if shown >= 160: break
    print('-' * 78)
    for n in z.namelist():
        if re.search(r'word/(header|footer)\d*\.xml', n):
            print('PART', n, 'TEXT:', text_of(ET.fromstring(z.read(n)))[:300])
    print()

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main(r'D:/d/workBubddy_workspace/专利/健康管理专利请点交底/output/20260909-健康交底书-001/stage3/健康管理流程专利技术交底书_发明人版_图完整.docx', 'TEMPLATE B (交底书)')
    main(r'D:/d/workBubddy_workspace/数字孪生患者/数字孪生患者_专利申请全案_v1.0.docx', 'TARGET A (全案)')
