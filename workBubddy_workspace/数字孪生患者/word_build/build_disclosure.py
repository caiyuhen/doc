# -*- coding: utf-8 -*-
"""
生成《数字孪生患者 技术交底书（发明人版）》Word 文档。

体例：按用户提供的《健康管理流程专利技术交底书_发明人版_图完整.docx》十四节结构
      + 交底要点摘要 + 附件一（权利要求建议稿）+ 附件二（说明书摘要草稿）。
版式：沿用上一轮从该模板实测的样式参数（微软雅黑 9pt / A4 / 2.54-3.17cm /
      蓝色分级标题 / 表格细边框 + 表头底纹 / 页脚页码 / 无页眉）。
链路：md -> 定制 reference.docx -> pandoc -> 后处理(封面/目录/分页/页面/页脚/表格) -> 校验
"""
import os, re, sys, shutil, zipfile, subprocess

BASE = r'D:/d/workBubddy_workspace/数字孪生患者'
BUILD = os.path.join(BASE, 'word_build')
SRC_MD = os.path.join(BASE, '数字孪生患者_技术交底书_发明人版.md')
SRC_COPY = os.path.join(BUILD, '_source_disclosure.md')
REF_BASE = os.path.join(BUILD, 'reference.docx')
REF_CUSTOM = os.path.join(BUILD, 'reference_disclosure.docx')
OUT = os.path.join(BASE, '数字孪生患者_技术交底书_发明人版.docx')

PANDOC = r'C:\Program Files\Pandoc\pandoc.exe'
if not os.path.exists(PANDOC):
    PANDOC = shutil.which('pandoc') or 'pandoc'

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'

# ---------------- 交底书模板实测参数 ----------------
FONT = '微软雅黑'
C_BODY = '212121'
C_H1 = '365F91'
C_H2 = '4F81BD'
C_H3 = '4F81BD'
C_TITLE = '17365D'
C_SUB = '4F81BD'
C_MUTED = '595959'

RPR_BODY = ('<w:rFonts w:ascii="%s" w:hAnsi="%s" w:eastAsia="%s" w:cs="%s"/>' % (FONT, FONT, FONT, FONT)
            + '<w:color w:val="%s"/>' % C_BODY
            + '<w:sz w:val="18"/><w:szCs w:val="18"/>'
            + '<w:lang w:val="en-US" w:eastAsia="zh-CN"/>')
PPR_BODY = '<w:spacing w:after="0" w:line="326" w:lineRule="auto"/>'

RPR_CODE = ('<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas" '
            'w:eastAsia="等线" w:cs="Consolas"/><w:sz w:val="18"/><w:szCs w:val="18"/>')

STYLE_SOURCE_CODE = (
    '<w:style w:type="paragraph" w:styleId="SourceCode">'
    '<w:name w:val="Source Code"/><w:basedOn w:val="Normal"/>'
    '<w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/>'
    '<w:shd w:val="clear" w:color="auto" w:fill="F2F5F9"/>'
    '<w:ind w:left="240" w:right="120"/></w:pPr>'
    '<w:rPr>' + RPR_CODE + '</w:rPr></w:style>')


def head_rpr(sz, color, bold=True):
    return ('<w:rFonts w:ascii="%s" w:hAnsi="%s" w:eastAsia="%s" w:cs="%s"/>' % (FONT, FONT, FONT, FONT)
            + ('<w:b/><w:bCs/>' if bold else '')
            + '<w:color w:val="%s"/>' % color
            + '<w:sz w:val="%d"/><w:szCs w:val="%d"/>' % (sz, sz)
            + '<w:lang w:val="en-US" w:eastAsia="zh-CN"/>')


def head_ppr(before, after, lvl):
    return ('<w:keepNext/><w:spacing w:before="%d" w:after="%d"/>' % (before, after)
            + '<w:outlineLvl w:val="%d"/>' % lvl)


def patch_style(st, sid, rpr=None, ppr=None):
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


# ---------------- md 源：硬换行副本 ----------------
def make_source_copy():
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


# ---------------- 定制 reference.docx 样式 ----------------
def ensure_ref_base():
    if os.path.exists(REF_BASE) and os.path.getsize(REF_BASE) > 10000:
        return
    r = subprocess.run([PANDOC, '--print-default-data-file', 'reference.docx'],
                       capture_output=True, cwd=BASE)
    open(REF_BASE, 'wb').write(r.stdout)


def make_reference():
    ensure_ref_base()
    zin = zipfile.ZipFile(REF_BASE, 'r')
    items = {n: zin.read(n) for n in zin.namelist()}
    infos = {i.filename: i for i in zin.infolist()}
    zin.close()

    st = items['word/styles.xml'].decode('utf-8')

    m = re.search(r'(<w:docDefaults>)(.*?)(</w:docDefaults>)', st, re.S)
    if m:
        body = re.sub(r'<w:rPrDefault>.*?</w:rPrDefault>',
                      '<w:rPrDefault><w:rPr>' + RPR_BODY + '</w:rPr></w:rPrDefault>',
                      m.group(2), flags=re.S)
        st = st[:m.start()] + m.group(1) + body + m.group(3) + st[m.end():]

    for sid in ['Normal', 'Compact', 'BodyText', 'FirstParagraph', 'BlockText',
                'Definition', 'DefinitionTerm', 'Abstract', 'Bibliography',
                'Caption', 'TableCaption', 'ImageCaption', 'Figure', 'CaptionedFigure',
                'Author', 'Date', 'FootnoteText', 'FootnoteBlockText']:
        st = patch_style(st, sid, RPR_BODY, PPR_BODY)

    heads = {
        'Heading1': (28, C_H1, 480, 0, 0),
        'Heading2': (26, C_H2, 240, 0, 1),
        'Heading3': (22, C_H3, 200, 0, 2),
        'Heading4': (20, C_H3, 160, 0, 3),
        'Heading5': (18, C_H3, 160, 0, 4),
        'Heading6': (18, C_H3, 160, 0, 5),
    }
    for sid, (sz, color, bef, aft, lvl) in heads.items():
        st = patch_style(st, sid, head_rpr(sz, color), head_ppr(bef, aft, lvl))
        st = patch_style(st, sid + 'Char', head_rpr(sz, color))
    for sid in ['Heading7', 'Heading8', 'Heading9']:
        st = patch_style(st, sid, head_rpr(18, C_H3, False))
        st = patch_style(st, sid + 'Char', head_rpr(18, C_H3, False))

    st = patch_style(st, 'Title', head_rpr(48, C_TITLE, False),
                     '<w:jc w:val="center"/><w:spacing w:before="0" w:after="300" w:line="240" w:lineRule="auto"/>')
    st = patch_style(st, 'Subtitle', head_rpr(24, C_SUB, False), '<w:jc w:val="center"/>')
    st = patch_style(st, 'TOCHeading', head_rpr(32, C_H1), head_ppr(240, 160, 0))
    st = patch_style(st, 'AbstractTitle', head_rpr(20, C_H1))

    st = patch_style(st, 'VerbatimChar', RPR_CODE)
    st = patch_style(st, 'DefaultParagraphFont', RPR_BODY)
    st = patch_style(st, 'Hyperlink', head_rpr(18, '4F81BD', False))

    if 'w:styleId="SourceCode"' not in st:
        st = st.replace('</w:styles>', STYLE_SOURCE_CODE + '</w:styles>')

    items['word/styles.xml'] = st.encode('utf-8')
    zout = zipfile.ZipFile(REF_CUSTOM, 'w', zipfile.ZIP_DEFLATED)
    for n in infos:
        zout.writestr(infos[n], items[n])
    zout.close()
    return REF_CUSTOM


# ---------------- 封面与目录 ----------------
def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
             .replace('"', '&quot;'))


def p(text, style=None, align=None, sz=None, color=None, bold=False,
      first_line=None, left=None, before=None, after=None, keep=False):
    ppr = ''
    if style:
        ppr += '<w:pStyle w:val="%s"/>' % style
    if keep:
        ppr += '<w:keepNext/>'
    if align:
        ppr += '<w:jc w:val="%s"/>' % align
    sp = ''
    if before is not None:
        sp += ' w:before="%d"' % before
    if after is not None:
        sp += ' w:after="%d"' % after
    if sp:
        ppr += '<w:spacing%s/>' % sp
    ind = ''
    if first_line is not None:
        ind += ' w:firstLine="%d"' % first_line
    if left is not None:
        ind += ' w:left="%d"' % left
    if ind:
        ppr += '<w:ind%s/>' % ind
    ppr = '<w:pPr>' + ppr + '</w:pPr>' if ppr else ''

    rpr = ('<w:rFonts w:ascii="%s" w:hAnsi="%s" w:eastAsia="%s" w:cs="%s"/>' % (FONT, FONT, FONT, FONT))
    if bold:
        rpr += '<w:b/><w:bCs/>'
    if color:
        rpr += '<w:color w:val="%s"/>' % color
    if sz:
        rpr += '<w:sz w:val="%d"/><w:szCs w:val="%d"/>' % (sz, sz)
    rpr = '<w:rPr>' + rpr + '</w:rPr>' if rpr else ''
    return ('<w:p>' + ppr + '<w:r>' + rpr +
            '<w:t xml:space="preserve">' + esc(text) + '</w:t></w:r></w:p>')


def page_break():
    return ('<w:p><w:pPr><w:spacing w:after="0"/></w:pPr>'
            '<w:r><w:br w:type="page"/></w:r></w:p>')


def blank():
    return '<w:p><w:pPr><w:spacing w:after="0"/></w:pPr></w:p>'


def strip_num(t):
    t = re.sub(r'^[一二三四五六七八九十]+、\s*', '', t)
    t = re.sub(r'^附[：:]\s*', '', t)
    t = re.sub(r'^\d+(\.\d+)*[、.\s]+', '', t)
    return t.strip()


def parse_toc():
    """一级 = ## 标题（含交底要点摘要、十四节、两附件）；二级 = ### 子节。"""
    lines = open(SRC_MD, encoding='utf-8').read().splitlines()
    h1 = [(i, l[2:].strip()) for i, l in enumerate(lines) if l.startswith('# ')]
    h2 = [(i, l[3:].strip()) for i, l in enumerate(lines) if l.startswith('## ')]
    h3 = [(i, l[4:].strip()) for i, l in enumerate(lines) if l.startswith('### ')]
    doc_title = h1[0][1] if h1 else '技术交底书'

    groups = []
    for k, (start, title) in enumerate(h2):
        end = h2[k + 1][0] if k + 1 < len(h2) else len(lines)
        subs = [t for i, t in h3 if start < i < end]
        groups.append((title, subs))
    return doc_title, groups


def build_front_matter():
    doc_title, groups = parse_toc()
    out = []

    # ---- 封面页 ----
    out.append(p('专利技术交底书', align='center', sz=20, color=C_MUTED, after=200))
    out.append(p(doc_title, style='Title'))
    out.append(p('全病管理模式下的数字孪生患者 · 发明人版', style='Subtitle'))
    out.append(blank())
    out.append(p('发明人：蔡宇衡', sz=20, color=C_BODY, left=720, after=50))
    out.append(p('实施单位 / 应用场景：龙华医院 · 中西医综合癌症专病库；medAg 研发团队',
                 sz=18, color=C_BODY, left=720, after=50))
    out.append(p('技术领域：医疗信息处理 / 数字孪生 / 临床决策支持 / 医疗人工智能',
                 sz=18, color=C_BODY, left=720, after=50))
    out.append(p('建议 IPC：G16H10/60、G16H50/00、G06F30/20、G06N5/02、G06Q10/00',
                 sz=18, color=C_BODY, left=720, after=50))
    out.append(p('拟申请类型：发明专利（中国）　　版本：v1.0',
                 sz=18, color=C_BODY, left=720, after=50))
    out.append(p('交底日期：2026-11-03', sz=18, color=C_BODY, left=720, after=200))
    out.append(p('发明人声明', sz=18, color=C_H1, bold=True, left=360, after=60))
    out.append(p('本交底书由本人撰写，用于向专利代理师说明技术方案，作为撰写申请文件的依据。'
                 '文中标注「假设估算」「待核实」「待补」的参数、临床数值与效果数据，'
                 '是我在现有条件下能给出的口径，不是已验证结论，定稿前需逐条核对。'
                 '实施例中的患者参数为示例，不指向任何真实个体。'
                 '本文件不构成已实施、已发表或已提交申请的声明。',
                 sz=18, color=C_MUTED, first_line=420, left=360, before=60))
    out.append(page_break())

    # ---- 目录页 ----
    out.append(p('目　录', align='center', sz=28, color=C_H1, bold=True, after=240, keep=True))
    for title, subs in groups:
        is_attach = title.startswith('附件')
        out.append(p(title, sz=20, color=C_H1 if is_attach else C_H2, bold=True,
                     before=110, after=40, keep=True))
        for s in subs:
            out.append(p('· ' + strip_num(s), sz=18, color=C_MUTED, left=520, after=20))
    out.append(page_break())
    return ''.join(out), doc_title, groups


# ---------------- 后处理 ----------------
BORDERS = ('<w:tblBorders>'
           '<w:top w:val="single" w:sz="4" w:color="9BB7D4"/>'
           '<w:left w:val="single" w:sz="4" w:color="9BB7D4"/>'
           '<w:bottom w:val="single" w:sz="4" w:color="9BB7D4"/>'
           '<w:right w:val="single" w:sz="4" w:color="9BB7D4"/>'
           '<w:insideH w:val="single" w:sz="4" w:color="9BB7D4"/>'
           '<w:insideV w:val="single" w:sz="4" w:color="9BB7D4"/>'
           '</w:tblBorders>')

SECTPR = ('<w:sectPr>'
          '<w:footerReference w:type="default" r:id="rIdFtr1"/>'
          '<w:footnotePr><w:numRestart w:val="eachSect"/></w:footnotePr>'
          '<w:pgSz w:w="11906" w:h="16838"/>'
          '<w:pgMar w:top="1440" w:right="1797" w:bottom="1440" w:left="1797" '
          'w:header="720" w:footer="720" w:gutter="0"/>'
          '<w:cols w:space="720"/><w:docGrid w:linePitch="360"/>'
          '</w:sectPr>')

FOOTER_XML = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
              '<w:ftr xmlns:w="%s" xmlns:r="%s">'
              '<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="0"/></w:pPr>'
              '<w:r><w:rPr><w:rFonts w:ascii="%s" w:hAnsi="%s" w:eastAsia="%s"/>'
              '<w:sz w:val="18"/><w:color w:val="%s"/></w:rPr>'
              '<w:t xml:space="preserve">第 </w:t></w:r>'
              '<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
              '<w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
              '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
              '<w:r><w:t>1</w:t></w:r>'
              '<w:r><w:fldChar w:fldCharType="end"/></w:r>'
              '<w:r><w:rPr><w:sz w:val="18"/><w:color w:val="%s"/></w:rPr>'
              '<w:t xml:space="preserve"> 页</w:t></w:r></w:p></w:ftr>'
              ) % (W, R, FONT, FONT, FONT, C_MUTED, C_MUTED)


def bold_header_runs(tr):
    out, pos = [], 0
    for m in re.finditer(r'<w:r\b[^>]*>.*?</w:r>', tr, re.S):
        out.append(tr[pos:m.start()])
        r = m.group(0)
        if '<w:rPr>' in r:
            r = r.replace('<w:rPr>', '<w:rPr><w:b/><w:color w:val="365F91"/>', 1)
        else:
            r = re.sub(r'(<w:r\b[^>]*>)', r'\1<w:rPr><w:b/><w:color w:val="365F91"/></w:rPr>', r, count=1)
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
                shd = '<w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="DCE6F1"/></w:tcPr>'
                tr = re.sub(r'<w:tcPr\s*/>', lambda mm: shd, tr)
                if '<w:shd' not in tr:
                    tr = tr.replace('<w:tcPr>', shd)
            tr = bold_header_runs(tr)
            tbl = tbl[:trm.start()] + tr + tbl[trm.end():]
        return tbl
    return re.sub(r'<w:tbl\b[^>]*>.*?</w:tbl>', repl, doc, flags=re.S)


def postprocess(src, dst, front_xml):
    zin = zipfile.ZipFile(src, 'r')
    names = zin.namelist()
    items = {n: zin.read(n) for n in names}
    infos = {i.filename: i for i in zin.infolist()}
    zin.close()

    doc = items['word/document.xml'].decode('utf-8')

    # 1) 封面 + 目录
    doc = re.sub(r'(<w:body\b[^>]*>)', lambda m: m.group(1) + front_xml, doc, count=1)

    # 2) 两个附件各自另起一页
    parts = doc.split('</w:p>')
    breaks = 0
    for i, seg in enumerate(parts):
        if '<w:pStyle w:val="Heading2"' in seg and re.search(r'附[件]?[一二]', seg):
            if 'pageBreakBefore' not in seg:
                seg = seg.replace('<w:pPr>', '<w:pPr><w:pageBreakBefore/>', 1)
                parts[i] = seg
                breaks += 1
    doc = '</w:p>'.join(parts)

    # 3) 页面设置
    doc = re.sub(r'<w:sectPr\b[^>]*>.*?</w:sectPr>', SECTPR, doc, count=1, flags=re.S)

    # 4) 表格边框与表头
    doc = enhance_tables(doc)
    items['word/document.xml'] = doc.encode('utf-8')

    # 5) 页脚页码，无页眉
    items['word/footer1.xml'] = FOOTER_XML.encode('utf-8')
    ct = items['[Content_Types].xml'].decode('utf-8')
    if '/word/footer1.xml' not in ct:
        ct = ct.replace('</Types>',
                        '<Override PartName="/word/footer1.xml" '
                        'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
                        '</Types>')
    items['[Content_Types].xml'] = ct.encode('utf-8')
    rels = items['word/_rels/document.xml.rels'].decode('utf-8')
    if 'rIdFtr1' not in rels:
        rels = rels.replace('</Relationships>',
                            '<Relationship Type="%s/footer" Id="rIdFtr1" Target="footer1.xml"/>'
                            '</Relationships>' % R)
    items['word/_rels/document.xml.rels'] = rels.encode('utf-8')

    # 6) 打开时刷新页码域
    stt = items['word/settings.xml'].decode('utf-8')
    if '<w:updateFields' not in stt:
        stt = stt.replace('</w:settings>', '<w:updateFields w:val="true"/></w:settings>')
    items['word/settings.xml'] = stt.encode('utf-8')

    zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
    for n in names:
        zout.writestr(infos[n], items[n])
    if 'word/footer1.xml' not in names:
        zout.writestr('word/footer1.xml', items['word/footer1.xml'])
    zout.close()
    return breaks


# ---------------- 校验 ----------------
def verify(path, front_xml, groups):
    import xml.etree.ElementTree as ET
    z = zipfile.ZipFile(path, 'r')
    bad_xml = []
    for n in z.namelist():
        if n.endswith(('.xml', '.rels')):
            try:
                ET.fromstring(z.read(n))
            except Exception as e:
                bad_xml.append((n, str(e)))
    doc = z.read('word/document.xml').decode('utf-8')
    styles = z.read('word/styles.xml').decode('utf-8')
    src = open(SRC_MD, encoding='utf-8').read()

    text = re.sub(r'<w:br\s*/>', '\n', doc)
    text = re.sub(r'<[^>]+>', '', text)
    text = (text.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
                .replace('&quot;', '"').replace('&apos;', "'"))

    # 逐字抽样：从 md 抽长中文句，检查是否都在 docx 中
    cands = []
    for line in src.splitlines():
        s = re.sub(r'^\s*[#>|*\-\d.]+\s*', '', line)
        s = s.replace('**', '').replace('`', '').strip()
        if len(s) > 45 and re.search(r'[\u4e00-\u9fff]', s) and '|' not in s:
            cands.append(s[:60])
    step = max(1, len(cands) // 30)
    samples = cands[::step][:30]
    lost = [s for s in samples if s not in text]

    checks = {
        'zip_ok': z.testzip() is None,
        'xml_bad_parts': bad_xml,
        'heading1': doc.count('w:pStyle w:val="Heading1"'),
        'heading2': doc.count('w:pStyle w:val="Heading2"'),
        'heading3': doc.count('w:pStyle w:val="Heading3"'),
        'tables': doc.count('<w:tbl>'),
        'table_borders': doc.count('<w:tblBorders>'),
        'table_header_shd': doc.count('w:fill="DCE6F1"'),
        'attach_page_breaks': doc.count('<w:pageBreakBefore'),
        'footer_ref': 'rIdFtr1' in doc,
        'no_header': 'headerReference' not in doc,
        'a4_margin': 'w:right="1797"' in doc and 'w:left="1797"' in doc,
        'body_font': ('w:eastAsia="%s"' % FONT) in styles,
        'h2_blue': C_H2 in styles,
        'cover_present': '专利技术交底书' in text,
        'toc_present': '目　录' in text,
        'declaration': '发明人声明' in text,
        'toc_items': len(groups),
        'toc_subs': sum(len(s) for _, s in groups),
        'docx_text_chars': len(text),
        'md_chars': len(src),
        'verbatim_checked': len(samples),
        'verbatim_lost': lost,
        'residue': [k for k in ['CONTINUE', '{{', 'TODO', '串稿待补'] if k in text],
    }

    keys = ['CN122025133A', 'CN121031367A', 'CN121545762A', '科研-诊疗双闭环',
            'Gompertz', 'dV/dt', 'Friberg', 'α·V·ln(K/V)', 'P_neuro', '1.1×10⁹/L',
            'CDISC', 'OMOP', 'GCP', 'RECIST', 'EORTC QLQ-C30', 'FACT-B', 'AC-T',
            'CAPOX', '健脾益气方', '粒子滤波', '2000', 'RWE', 'OMOP concept_id',
            '不替代医生的诊断与治疗方案决策', '第 25 条', '假设估算',
            '交底要点摘要', '发明人注记', '数据安全与隐私合规', '专利查新建议',
            '附件一', '附件二', 'K1', 'F6']
    checks['missing_keys'] = [k for k in keys if k not in text]

    ps = re.findall(r'<w:p\b.*?</w:p>', doc, re.S)
    def ptext(x):
        return ''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', x, re.S))
    br = r'<w:br\s*/?>'
    c1 = [x for x in ps if '步骤S1，多源数据接入与标准化' in ptext(x)]
    checks['claim1_inner_breaks'] = len(re.findall(br, c1[0])) if c1 else -1
    z.close()
    return checks


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    make_source_copy()
    make_reference()
    front_xml, doc_title, groups = build_front_matter()
    cmd = [PANDOC, SRC_COPY, '-f', 'gfm', '-t', 'docx', '--wrap=none',
           '--reference-doc=' + REF_CUSTOM, '-o', OUT]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=BASE)
    if not os.path.exists(OUT) or os.path.getsize(OUT) < 30000:
        print('PANDOC FAILED rc=%s' % r.returncode)
        print('stdout:', r.stdout[:800]); print('stderr:', r.stderr[:800])
        sys.exit(1)
    print('pandoc rc=%s size=%d' % (r.returncode, os.path.getsize(OUT)))

    tmp = OUT + '.tmp'
    breaks = postprocess(OUT, tmp, front_xml)
    os.replace(tmp, OUT)
    print('attach_page_breaks_inserted=%d' % breaks)
    print('toc_items=%d' % len(groups))
    for t, subs in groups:
        print('  -', t, '| subs:', len(subs))

    c = verify(OUT, front_xml, groups)
    for k, v in c.items():
        print('%-24s %s' % (k, v))
    print('OUTPUT', OUT)


if __name__ == '__main__':
    main()
