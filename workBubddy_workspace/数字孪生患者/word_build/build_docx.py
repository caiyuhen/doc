# -*- coding: utf-8 -*-
"""
把 数字孪生患者_专利申请全案_v1.0.md 逐字保真地整合成 Word 文档。

原则：只做排版，不重新生成、不改写任何正文文字。
链路：定制 reference.docx 样式 -> pandoc 转换 -> 后处理(页面/页眉页脚/分部分分页/表格边框) -> 校验
"""
import os, re, sys, shutil, zipfile, subprocess

BASE = r'D:/d/workBubddy_workspace/数字孪生患者'
BUILD = os.path.join(BASE, 'word_build')
SRC_MD = os.path.join(BASE, '数字孪生患者_专利申请全案_v1.0.md')
SRC_COPY = os.path.join(BUILD, '_source_for_docx.md')
REF_BASE = os.path.join(BUILD, 'reference.docx')
REF_CUSTOM = os.path.join(BUILD, 'reference_custom.docx')
OUT = os.path.join(BASE, '数字孪生患者_专利申请全案_v1.0.docx')

PANDOC = r'C:\Program Files\Pandoc\pandoc.exe'
if not os.path.exists(PANDOC):
    PANDOC = shutil.which('pandoc') or 'pandoc'

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'

# ---------- 样式片段 ----------
RPR_BODY = ('<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" '
            'w:eastAsia="宋体" w:cs="Times New Roman"/>'
            '<w:sz w:val="24"/><w:szCs w:val="24"/>'
            '<w:lang w:val="en-US" w:eastAsia="zh-CN"/>')
PPR_BODY = '<w:spacing w:after="120" w:line="360" w:lineRule="auto"/>'

def head_rpr(sz):
    return ('<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" '
            'w:eastAsia="黑体" w:cs="Times New Roman"/>'
            '<w:b/><w:bCs/>' + '<w:sz w:val="%d"/><w:szCs w:val="%d"/>' % (sz, sz) +
            '<w:lang w:val="en-US" w:eastAsia="zh-CN"/>')

def head_ppr(before, after, lvl):
    return ('<w:keepNext/><w:spacing w:before="%d" w:after="%d"/>' % (before, after) +
            '<w:outlineLvl w:val="%d"/>' % lvl)

RPR_CODE = ('<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" '
            'w:eastAsia="等线" w:cs="Consolas"/><w:sz w:val="18"/><w:szCs w:val="18"/>')

STYLE_SOURCE_CODE = (
    '<w:style w:type="paragraph" w:styleId="SourceCode">'
    '<w:name w:val="Source Code"/><w:basedOn w:val="Normal"/>'
    '<w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/>'
    '<w:shd w:val="clear" w:color="auto" w:fill="F4F4F4"/>'
    '<w:ind w:left="240" w:right="120"/></w:pPr>'
    '<w:rPr>' + RPR_CODE + '</w:rPr></w:style>')


def patch_style(st, sid, rpr=None, ppr=None):
    """替换指定样式的 rPr / pPr，保留 name/basedOn/qFormat 等原有子元素。"""
    pat = re.compile(r'(<w:style\b[^>]*w:styleId="' + re.escape(sid) + r'"[^>]*>)(.*?)(</w:style>)', re.S)
    m = pat.search(st)
    if not m:
        return st
    body = re.sub(r'<w:rPr>.*?</w:rPr>', '', m.group(2), flags=re.S)
    body = re.sub(r'<w:pPr>.*?</w:pPr>', '', body, flags=re.S)
    add = ''
    if ppr:
        add += '<w:pPr>' + ppr + '</w:pPr>'
    if rpr:
        add += '<w:rPr>' + rpr + '</w:rPr>'
    return st[:m.start()] + m.group(1) + body + add + m.group(3) + st[m.end():]


def make_source_copy():
    """
    源 md 里有大量"换行即分段"的写法（权项 S1-S6、附图说明、附图标记清单、
    编制信息等）。标准 Markdown 会把相邻行并成一个段落，Word 里就糊成一团。

    这里生成一份临时转换副本：对连续普通文本行块，除末行外行尾加两个空格
    （Markdown 硬换行），让 pandoc 在段内输出 <w:br/>。
    只加空白控制符，不改任何文字；源 md 文件保持原样。
    """
    src = open(SRC_MD, encoding='utf-8').read()
    lines = src.split('\n')

    def is_plain(l):
        t = l.strip()
        if not t:
            return False
        if t.startswith('#') or t.startswith('|'):
            return False
        if t.startswith('```') or t.startswith('~~~'):
            return False
        if re.match(r'^(-{3,}|\*{3,}|_{3,})\s*$', t):
            return False
        if t.startswith('- ') or t.startswith('* ') or t.startswith('+ ') or t.startswith('> '):
            return False
        if re.match(r'^\d+\.\s', t) or t.startswith('!['):
            return False
        return True

    out, in_fence, i, n = [], False, 0, len(lines)
    while i < n:
        l = lines[i]
        if l.strip().startswith('```') or l.strip().startswith('~~~'):
            in_fence = not in_fence
            out.append(l)
            i += 1
            continue
        if in_fence or not is_plain(l):
            out.append(l)
            i += 1
            continue
        j = i
        while j < n and is_plain(lines[j]):
            j += 1
        block = lines[i:j]
        for k in range(len(block) - 1):
            block[k] = block[k].rstrip() + '  '
        out.extend(block)
        i = j

    open(SRC_COPY, 'w', encoding='utf-8', newline='').write('\n'.join(out))
    return SRC_COPY


def make_reference():
    zin = zipfile.ZipFile(REF_BASE, 'r')
    items = {n: zin.read(n) for n in zin.namelist()}
    infos = {i.filename: i for i in zin.infolist()}
    zin.close()

    st = items['word/styles.xml'].decode('utf-8')

    # 默认字体（docDefaults）：中文宋体、西文 Times New Roman、小四
    m = re.search(r'(<w:docDefaults>)(.*?)(</w:docDefaults>)', st, re.S)
    if m:
        body = re.sub(r'<w:rPrDefault>.*?</w:rPrDefault>',
                      '<w:rPrDefault><w:rPr>' + RPR_BODY + '</w:rPr></w:rPrDefault>',
                      m.group(2), flags=re.S)
        st = st[:m.start()] + m.group(1) + body + m.group(3) + st[m.end():]

    # 正文类样式（pandoc 正文主要落在 Compact 上，必须一起改）
    for sid in ['Normal', 'Compact', 'BodyText', 'FirstParagraph', 'BlockText',
                'Definition', 'DefinitionTerm', 'Abstract', 'Bibliography']:
        st = patch_style(st, sid, RPR_BODY, PPR_BODY)

    # 标题层级
    heads = {
        'Heading1': (32, 360, 180, 0), 'Heading2': (28, 280, 140, 1),
        'Heading3': (25, 200, 100, 2), 'Heading4': (24, 160, 80, 3),
        'Heading5': (24, 160, 80, 4), 'Heading6': (24, 160, 80, 5),
    }
    for sid, (sz, bef, aft, lvl) in heads.items():
        st = patch_style(st, sid, head_rpr(sz), head_ppr(bef, aft, lvl))
        st = patch_style(st, sid + 'Char', head_rpr(sz))

    # 标题页备用样式
    st = patch_style(st, 'Title', head_rpr(44),
                     '<w:jc w:val="center"/><w:spacing w:before="0" w:after="240"/>')
    st = patch_style(st, 'Subtitle', head_rpr(28), '<w:jc w:val="center"/>')
    st = patch_style(st, 'Author', RPR_BODY, '<w:jc w:val="center"/>')
    st = patch_style(st, 'Date', RPR_BODY, '<w:jc w:val="center"/>')
    st = patch_style(st, 'TOCHeading', head_rpr(32), head_ppr(240, 160, 0))

    # 行内等宽
    st = patch_style(st, 'VerbatimChar', RPR_CODE)
    st = patch_style(st, 'DefaultParagraphFont', RPR_BODY)

    # 代码块段落样式（参考文档原本没有这个 styleId）
    if 'w:styleId="SourceCode"' not in st:
        st = st.replace('</w:styles>', STYLE_SOURCE_CODE + '</w:styles>')

    items['word/styles.xml'] = st.encode('utf-8')

    zout = zipfile.ZipFile(REF_CUSTOM, 'w', zipfile.ZIP_DEFLATED)
    for n in infos:
        zout.writestr(infos[n], items[n])
    zout.close()
    return REF_CUSTOM


# ---------- 后处理 ----------
BORDERS = ('<w:tblBorders>'
           '<w:top w:val="single" w:sz="4" w:color="808080"/>'
           '<w:left w:val="single" w:sz="4" w:color="808080"/>'
           '<w:bottom w:val="single" w:sz="4" w:color="808080"/>'
           '<w:right w:val="single" w:sz="4" w:color="808080"/>'
           '<w:insideH w:val="single" w:sz="4" w:color="808080"/>'
           '<w:insideV w:val="single" w:sz="4" w:color="808080"/>'
           '</w:tblBorders>')

SECTPR = ('<w:sectPr>'
          '<w:headerReference w:type="default" r:id="rIdHdr1"/>'
          '<w:footerReference w:type="default" r:id="rIdFtr1"/>'
          '<w:footnotePr><w:numRestart w:val="eachSect"/></w:footnotePr>'
          '<w:pgSz w:w="11906" w:h="16838"/>'
          '<w:pgMar w:top="1418" w:right="1418" w:bottom="1418" w:left="1701" '
          'w:header="720" w:footer="720" w:gutter="0"/>'
          '<w:cols w:space="720"/><w:docGrid w:linePitch="312"/>'
          '</w:sectPr>')

HEADER_XML = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
              '<w:hdr xmlns:w="%s" xmlns:r="%s">'
              '<w:p><w:pPr><w:jc w:val="right"/>'
              '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="4" w:color="999999"/></w:pBdr>'
              '<w:spacing w:after="0"/></w:pPr>'
              '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" '
              'w:eastAsia="宋体"/><w:sz w:val="18"/></w:rPr>'
              '<w:t>数字孪生患者 · 专利申请全案 v1.0</w:t></w:r></w:p></w:hdr>') % (W, R)

FOOTER_XML = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
              '<w:ftr xmlns:w="%s" xmlns:r="%s">'
              '<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="0"/></w:pPr>'
              '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:t xml:space="preserve">第 </w:t></w:r>'
              '<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
              '<w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
              '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
              '<w:r><w:t>1</w:t></w:r>'
              '<w:r><w:fldChar w:fldCharType="end"/></w:r>'
              '<w:r><w:t xml:space="preserve"> 页</w:t></w:r></w:p></w:ftr>') % (W, R)


def bold_header_runs(tr):
    out, pos = [], 0
    for m in re.finditer(r'<w:r\b[^>]*>.*?</w:r>', tr, re.S):
        out.append(tr[pos:m.start()])
        r = m.group(0)
        if '<w:rPr>' in r:
            r = r.replace('<w:rPr>', '<w:rPr><w:b/>', 1)
        else:
            r = re.sub(r'(<w:r\b[^>]*>)', r'\1<w:rPr><w:b/></w:rPr>', r, count=1)
        out.append(r)
        pos = m.end()
    out.append(tr[pos:])
    return ''.join(out)


def enhance_tables(doc):
    def repl(m):
        tbl = m.group(0)
        if '<w:tblBorders>' not in tbl:
            if re.search(r'<w:tblW\b[^>]*/>', tbl):
                tbl = re.sub(r'(<w:tblW\b[^>]*/>)', r'\1' + BORDERS, tbl, count=1)
            elif '<w:tblPr>' in tbl:
                tbl = tbl.replace('<w:tblPr>', '<w:tblPr>' + BORDERS, 1)
        trm = re.search(r'<w:tr\b[^>]*>.*?</w:tr>', tbl, re.S)
        if trm:
            tr = trm.group(0)
            if '<w:tblHeader' not in tr:
                if '<w:trPr>' in tr:
                    tr = tr.replace('<w:trPr>', '<w:trPr><w:tblHeader/>', 1)
                else:
                    tr = re.sub(r'(<w:tr\b[^>]*>)', r'\1<w:trPr><w:tblHeader/></w:trPr>', tr, count=1)
            if '<w:shd' not in tr:
                tr = tr.replace('<w:tcPr>', '<w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="EDEDED"/>')
            tr = bold_header_runs(tr)
            tbl = tbl[:trm.start()] + tr + tbl[trm.end():]
        return tbl
    return re.sub(r'<w:tbl\b[^>]*>.*?</w:tbl>', repl, doc, flags=re.S)


def postprocess(src, dst):
    zin = zipfile.ZipFile(src, 'r')
    names = zin.namelist()
    items = {n: zin.read(n) for n in names}
    infos = {i.filename: i for i in zin.infolist()}
    zin.close()

    doc = items['word/document.xml'].decode('utf-8')

    # 1) 七个部分各自另起一页（文档标题那个 H1 不加）
    parts = doc.split('</w:p>')
    breaks = 0
    for i, seg in enumerate(parts):
        if 'w:pStyle w:val="Heading1"' in seg and re.search(r'第[一二三四五六七]部分', seg):
            if '<w:pageBreakBefore' not in seg:
                seg = seg.replace('<w:pPr>', '<w:pPr><w:pageBreakBefore/>', 1)
                parts[i] = seg
                breaks += 1
    doc = '</w:p>'.join(parts)

    # 2) 页面设置 + 页眉页脚引用
    doc = re.sub(r'<w:sectPr\b[^>]*>.*?</w:sectPr>', SECTPR, doc, count=1, flags=re.S)

    # 3) 表格边框与表头
    doc = enhance_tables(doc)
    items['word/document.xml'] = doc.encode('utf-8')

    # 4) 新增页眉页脚部件
    items['word/header1.xml'] = HEADER_XML.encode('utf-8')
    items['word/footer1.xml'] = FOOTER_XML.encode('utf-8')

    ct = items['[Content_Types].xml'].decode('utf-8')
    add_ct = ''
    if '/word/header1.xml' not in ct:
        add_ct += '<Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>'
    if '/word/footer1.xml' not in ct:
        add_ct += '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
    items['[Content_Types].xml'] = ct.replace('</Types>', add_ct + '</Types>').encode('utf-8')

    rels = items['word/_rels/document.xml.rels'].decode('utf-8')
    add_rel = ''
    if 'rIdHdr1' not in rels:
        add_rel += '<Relationship Type="%s/header" Id="rIdHdr1" Target="header1.xml"/>' % R
    if 'rIdFtr1' not in rels:
        add_rel += '<Relationship Type="%s/footer" Id="rIdFtr1" Target="footer1.xml"/>' % R
    items['word/_rels/document.xml.rels'] = rels.replace('</Relationships>', add_rel + '</Relationships>').encode('utf-8')

    # 5) Word 打开时刷新页码域
    st = items['word/settings.xml'].decode('utf-8')
    if '<w:updateFields' not in st:
        st = st.replace('</w:settings>', '<w:updateFields w:val="true"/></w:settings>')
    items['word/settings.xml'] = st.encode('utf-8')

    zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
    for n in names:
        zout.writestr(infos[n], items[n])
    for n in ['word/header1.xml', 'word/footer1.xml']:
        if n not in names:
            zout.writestr(n, items[n])
    zout.close()
    return breaks


def verify(path):
    z = zipfile.ZipFile(path, 'r')
    bad = z.testzip()
    doc = z.read('word/document.xml').decode('utf-8')
    styles = z.read('word/styles.xml').decode('utf-8')
    src = open(SRC_MD, encoding='utf-8').read()

    text = re.sub(r'<w:br\s*/>', '\n', doc)   # 段内硬换行先还原成换行，避免误判粘连
    text = re.sub(r'<[^>]+>', '', text)
    text = (text.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
                .replace('&quot;', '"').replace('&apos;', "'"))

    checks = {
        'zip_ok': bad is None,
        'heading1': doc.count('w:pStyle w:val="Heading1"'),
        'heading2': doc.count('w:pStyle w:val="Heading2"'),
        'heading3': doc.count('w:pStyle w:val="Heading3"'),
        'tables': doc.count('<w:tbl>'),
        'table_borders': doc.count('<w:tblBorders>'),
        'code_blocks': doc.count('w:pStyle w:val="SourceCode"'),
        'page_breaks': doc.count('<w:pageBreakBefore'),
        'header_ref': 'rIdHdr1' in doc,
        'footer_ref': 'rIdFtr1' in doc,
        'a4': 'w:w="11906"' in doc,
        'sourcecode_style': 'w:styleId="SourceCode"' in styles,
        'cn_font': 'w:eastAsia="宋体"' in styles,
        'head_font': 'w:eastAsia="黑体"' in styles,
        'docx_text_chars': len(text),
        'md_chars': len(src),
    }

    ps = re.findall(r'<w:p\b.*?</w:p>', doc, re.S)
    def ptext(x):
        return ''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', x, re.S))
    br = r'<w:br\s*/?>'
    c1 = [x for x in ps if '一种计算机实现的全病管理数字孪生患者构建与动态决策支持方法' in ptext(x)]
    dr = [x for x in ps if '图1：总体架构图' in ptext(x)]
    sc = [x for x in ps if 'w:pStyle w:val="SourceCode"' in x]
    checks['line_breaks_total'] = len(re.findall(br, doc))
    checks['claim1_inner_breaks'] = len(re.findall(br, c1[0])) if c1 else -1
    checks['drawing_inner_breaks'] = len(re.findall(br, dr[0])) if dr else -1
    checks['code_inner_breaks'] = sum(len(re.findall(br, x)) for x in sc)
    checks['still_glued'] = '系统110' in text  # 期望 False：附图标记清单应逐行独立

    keys = ['CN122025133A', 'CN121031367A', '科研-诊疗双闭环', 'Gompertz', 'Friberg',
            'α·V·ln(K/V)', '1.1×10⁹/L', 'CDISC', 'OMOP', '张正法', '17 项',
            '不替代医生的诊断与治疗方案决策', 'P_neuro', '待补检']
    checks['missing_keys'] = [k for k in keys if k not in text]
    checks['residue'] = [k for k in ['CONTINUE', '{{', 'TODO', '串稿待补'] if k in text]
    z.close()
    return checks


def main():
    make_source_copy()
    make_reference()
    cmd = [PANDOC, SRC_COPY, '-f', 'gfm', '-t', 'docx', '--wrap=none',
           '--reference-doc=' + REF_CUSTOM, '-o', OUT]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=BASE)
    if not os.path.exists(OUT) or os.path.getsize(OUT) < 50000:
        print('PANDOC FAILED rc=%s' % r.returncode)
        print('stdout:', r.stdout[:800])
        print('stderr:', r.stderr[:800])
        sys.exit(1)
    print('pandoc rc=%s  size=%d' % (r.returncode, os.path.getsize(OUT)))

    tmp = OUT + '.tmp'
    breaks = postprocess(OUT, tmp)
    os.replace(tmp, OUT)
    print('page_breaks_inserted=%d' % breaks)

    c = verify(OUT)
    for k, v in c.items():
        print('%-22s %s' % (k, v))
    print('OUTPUT', OUT)


if __name__ == '__main__':
    main()
