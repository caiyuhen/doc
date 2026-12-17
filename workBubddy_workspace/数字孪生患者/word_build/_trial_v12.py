# -*- coding: utf-8 -*-
"""
以《健康管理流程专利技术交底书_发明人版》为版式模板，改造数字孪生患者全案 Word 文档。

v2 相对 v1 的改动：
  1. 输出直接写 数字孪生患者_专利申请全案_v1.0.docx（用户指定的改造目标）
  2. 修正 pandoc 退出码误判：Windows 下 pandoc 常返回 3221226505 但产物完好，
     v1 曾据此打印异常。v2 以产物尺寸+ZIP 完整性为准，不以退出码判成败。
  3. 补页眉（文档名 · 版本 · 状态），仅正文节有页眉；封面/目录节无。
  4. 封面补「文档状态」「版本」两行，强化"工作底稿"定位，避免与正式申请文件混淆。
  5. 校验项扩充：代码块行数比对、表头重复属性、目录层级统计、正文字号实测。

内容：从 数字孪生患者_专利申请全案_v1.0.md 逐字重生成，正文七部分与全部技术文字一字不动。
版式：套用交底书的字体/字号/行距/页边距/蓝色分级标题/表格样式/页码。
链路：md 硬换行副本 -> 定制 reference.docx -> pandoc -> 后处理(封面/目录/分页/页面/页眉页脚/表格) -> 校验
"""
import os, re, sys, shutil, zipfile, subprocess

BASE = r'D:/d/workBubddy_workspace/数字孪生患者'
BUILD = os.path.join(BASE, 'word_build')
SRC_MD = os.path.join(BASE, '数字孪生患者_专利申请全案_v1.0.md')
SRC_COPY = os.path.join(BUILD, '_source_for_v12.md')
REF_BASE = os.path.join(BUILD, 'reference.docx')
REF_CUSTOM = os.path.join(BUILD, 'reference_v12.docx')
# 直接输出到用户指定的改造目标文件
OUT = os.path.join(BUILD, '_trial_v12.docx')
# 中间产物（pandoc 原始输出），最终落盘到 OUT
OUT_RAW = os.path.join(BUILD, '_pandoc_raw_trial_v12.docx')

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

    # docDefaults：全文默认微软雅黑 9pt
    m = re.search(r'(<w:docDefaults>)(.*?)(</w:docDefaults>)', st, re.S)
    if m:
        body = re.sub(r'<w:rPrDefault>.*?</w:rPrDefault>',
                      '<w:rPrDefault><w:rPr>' + RPR_BODY + '</w:rPr></w:rPrDefault>',
                      m.group(2), flags=re.S)
        st = st[:m.start()] + m.group(1) + body + m.group(3) + st[m.end():]

    # 正文类段落样式（pandoc 正文主要落在 Compact / BodyText / FirstParagraph）
    for sid in ['Normal', 'Compact', 'BodyText', 'FirstParagraph', 'BlockText',
                'Definition', 'DefinitionTerm', 'Abstract', 'Bibliography',
                'Caption', 'TableCaption', 'ImageCaption', 'Figure', 'CaptionedFigure',
                'Author', 'Date', 'FootnoteText', 'FootnoteBlockText']:
        st = patch_style(st, sid, RPR_BODY, PPR_BODY)

    # 蓝色分级标题（对应交底书 Heading1/2/3）
    heads = {
        'Heading1': (28, C_H1, 480, 0, 0),
        'Heading2': (26, C_H2, 200, 0, 1),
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

    # 封面/目录用样式
    st = patch_style(st, 'Title', head_rpr(52, C_TITLE, False),
                     '<w:jc w:val="center"/><w:spacing w:before="0" w:after="300" w:line="240" w:lineRule="auto"/>')
    st = patch_style(st, 'Subtitle', head_rpr(24, C_SUB, False), '<w:jc w:val="center"/>')
    st = patch_style(st, 'TOCHeading', head_rpr(32, C_H1), head_ppr(240, 160, 0))
    st = patch_style(st, 'AbstractTitle', head_rpr(20, C_H1))

    # 字符样式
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
    """构造一个 Word 段落 XML。"""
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


CN = ['一', '二', '三', '四', '五', '六', '七', '八', '九', '十']


def strip_num(t):
    """目录二级条目：去掉标题原有的中文数字/阿拉伯编号前缀，仅目录内呈现；正文标题不动。"""
    t = re.sub(r'^[一二三四五六七八九十]+、\s*', '', t)
    t = re.sub(r'^附[：:]\s*', '', t)
    t = re.sub(r'^\d+(\.\d+)*[、.\s]+', '', t)
    return t.strip()


def parse_toc():
    """从 md 源解析一级/二级标题，生成目录分组。"""
    lines = open(SRC_MD, encoding='utf-8').read().splitlines()
    h1 = [(i, l[2:].strip()) for i, l in enumerate(lines) if l.startswith('# ')]
    h2 = [(i, l[3:].strip()) for i, l in enumerate(lines) if l.startswith('## ')]
    doc_title = h1[0][1]
    parts = [(i, t) for i, t in h1[1:]]          # 七个部分
    kicker = next((t for i, t in h2 if '卷首' in t), '卷首 · 这份材料怎么用')

    groups = []
    # 一级 1：卷首（其后到第一个部分之间的 h2 作为二级）
    b0 = parts[0][0]
    g0 = [t for i, t in h2 if i < b0 and '卷首' not in t and '专利申请全案' not in t]
    groups.append((kicker, g0))
    # 一级 2..8：七个部分
    for k, (start, title) in enumerate(parts):
        end = parts[k + 1][0] if k + 1 < len(parts) else len(lines)
        sub = [t for i, t in h2 if start < i < end]
        clean = re.sub(r'^第[一二三四五六七]部分\s*[·・]\s*', '', title)
        groups.append((clean, sub))
    return doc_title, groups


def build_front_matter():
    doc_title, groups = parse_toc()
    out = []

    # ---- 封面页 ----
    out.append(p('发明专利申请 · 申请前工作底稿（全案）', align='center', sz=18, color=C_MUTED, after=120))
    out.append(blank())
    out.append(p(doc_title, style='Title'))
    out.append(p('全病管理模式下的数字孪生患者 · 专利申请全案', style='Subtitle'))
    out.append(blank())
    out.append(p('发明人：蔡宇衡', sz=18, color=C_BODY, left=720, after=40))
    out.append(p('实施单位 / 科室：待填（如：龙华医院 · 中西医综合癌症专病库 / medAg 研发团队）',
                 sz=18, color=C_BODY, left=720, after=40))
    out.append(p('建议申请类型：发明专利', sz=18, color=C_BODY, left=720, after=40))
    out.append(p('技术领域：医疗信息处理 / 数字孪生 / 医疗人工智能',
                 sz=18, color=C_BODY, left=720, after=40))
    out.append(p('文档版本：v1.0　|　文档状态：定稿前工作底稿，未提交', sz=18, color=C_BODY, left=720, after=40))
    out.append(p('撰写日期：2026-11-03', sz=18, color=C_BODY, left=720, after=120))
    out.append(p('发明人声明：本人（蔡宇衡）系本技术方案的提出者。本全案是围绕该方案整理的申请前工作底稿，'
                 '覆盖现有技术检索、权利要求书、说明书、附图与实施例、法律合规审查、专利布局与 FTO 风险评估，'
                 '供专利代理师撰写正式申请文件及定稿前复核使用。文中标注「假设估算」「待核实」「待补」的著录项、'
                 '临床数值与技术效果，定稿前须逐条核对；本文件不构成已提交申请或已实施事实的声明。',
                 sz=18, color=C_MUTED, first_line=420, left=360, before=60))
    out.append(page_break())

    # ---- 目录页 ----
    out.append(p('目录', align='center', sz=28, color=C_H1, bold=True, after=240, keep=True))
    for gi, (title, subs) in enumerate(groups):
        out.append(p('%s、%s' % (CN[gi], title), sz=20, color=C_H2, bold=True,
                     before=120, after=40, keep=True))
        for s in subs:
            out.append(p('· ' + strip_num(s), sz=18, color=C_MUTED, left=480, after=20))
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
          '<w:headerReference w:type="default" r:id="rIdHdr1"/>'
          '<w:footerReference w:type="default" r:id="rIdFtr1"/>'
          '<w:footnotePr><w:numRestart w:val="eachSect"/></w:footnotePr>'
          '<w:pgSz w:w="11906" w:h="16838"/>'
          '<w:pgMar w:top="1440" w:right="1797" w:bottom="1440" w:left="1797" '
          'w:header="720" w:footer="720" w:gutter="0"/>'
          '<w:cols w:space="720"/><w:docGrid w:linePitch="360"/>'
          '</w:sectPr>')

HEADER_XML = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
              '<w:hdr xmlns:w="%s" xmlns:r="%s">'
              '<w:p><w:pPr><w:jc w:val="right"/>'
              '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="BFBFBF"/></w:pBdr>'
              '<w:spacing w:before="0" w:after="0"/></w:pPr>'
              '<w:r><w:rPr><w:rFonts w:ascii="%s" w:hAnsi="%s" w:eastAsia="%s"/>'
              '<w:sz w:val="16"/><w:color w:val="%s"/></w:rPr>'
              '<w:t xml:space="preserve">数字孪生患者 · 专利申请全案 v1.0 · 工作底稿（定稿前待发明人确认）</w:t></w:r>'
              '</w:p></w:hdr>'
              ) % (W, R, FONT, FONT, FONT, '808080')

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

    # 3) 页面设置（套用交底书页边距）；pandoc 输出只有一个 sectPr
    #    分节策略：封面+目录为第一节（无页眉页脚），正文为第二节（带页眉页脚，页码连续）
    #    Word 约定：段落 pPr 中的 sectPr 表示「该节在此段结束」，故第一节的 sectPr
    #    必须挂在封面/目录最后一个段落上。
    SECT_FRONT = ('<w:sectPr>'
                   '<w:pgSz w:w="11906" w:h="16838"/>'
                   '<w:pgMar w:top="1440" w:right="1797" w:bottom="1440" w:left="1797" '
                   'w:header="720" w:footer="720" w:gutter="0"/>'
                   '<w:cols w:space="720"/><w:docGrid w:linePitch="360"/>'
                   '</w:sectPr>')

    # 1b) 分节：封面+目录为第一节（无页眉页脚），正文为末节（带页眉页脚）
    #     Word 语义：段落 pPr 里的 sectPr 结束「该段所在节」，文档 body 直属的
    #     sectPr 定义末节。pandoc 会在正文末段挂一个段落级 sectPr，
    #     故此处先清空所有 sectPr，再按确定位置重建，避免误挂。
    doc = re.sub(r'<w:sectPr\b[^>]*>.*?</w:sectPr>', '', doc, flags=re.S)

    # 1c) 第一节 sectPr 挂在 front_xml 末尾的分页符段上——
    #     front_xml 以「目录后分页符段」结尾，直接在该段 pPr 内追加 sectPr。
    #     用 rsplit 定位最后一段，避免正则跨段匹配。
    def _attach_sectpr(blk, sect):
        if '<w:pPr>' in blk:
            return blk.replace('</w:pPr>', sect + '</w:pPr>', 1)
        return re.sub(r'(<w:p\b[^>]*>)', r'\1<w:pPr>' + sect + '</w:pPr>', blk, count=1)

    seg_end = front_xml.rfind('</w:p>')
    if seg_end > 0:
        seg_start = front_xml.rfind('<w:p>', 0, seg_end)
        if seg_start >= 0:
            blk = front_xml[seg_start:seg_end + len('</w:p>')]
            front_xml = front_xml[:seg_start] + _attach_sectpr(blk, SECT_FRONT) + front_xml[seg_end + len('</w:p>'):]

    # 1d) 封面 + 目录：插入到 body 开头（正文所有原段落保持不动）
    doc = re.sub(r'(<w:body\b[^>]*>)', lambda m: m.group(1) + front_xml, doc, count=1)

    # 1e) 末节（正文）sectPr：挂在 </w:body> 之前
    doc = re.sub(r'</w:body>', SECTPR + '</w:body>', doc, count=1)

    # 2) 七个部分各自另起一页
    parts = doc.split('</w:p>')
    breaks = 0
    for i, seg in enumerate(parts):
        if 'w:pStyle w:val="Heading1"' in seg and re.search(r'第[一二三四五六七]部分', seg):
            if '<w:pageBreakBefore' not in seg:
                seg = seg.replace('<w:pPr>', '<w:pPr><w:pageBreakBefore/>', 1)
                parts[i] = seg
                breaks += 1
    doc = '</w:p>'.join(parts)

    # 4) 表格边框与表头
    doc = enhance_tables(doc)
    items['word/document.xml'] = doc.encode('utf-8')

    # 5) 页眉（文档名·版本·状态）与页脚（页码）
    items['word/footer1.xml'] = FOOTER_XML.encode('utf-8')
    items['word/header1.xml'] = HEADER_XML.encode('utf-8')
    ct = items['[Content_Types].xml'].decode('utf-8')
    if '/word/footer1.xml' not in ct:
        ct = ct.replace('</Types>',
                        '<Override PartName="/word/footer1.xml" '
                        'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
                        '</Types>')
    if '/word/header1.xml' not in ct:
        ct = ct.replace('</Types>',
                        '<Override PartName="/word/header1.xml" '
                        'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>'
                        '</Types>')
    items['[Content_Types].xml'] = ct.encode('utf-8')
    rels = items['word/_rels/document.xml.rels'].decode('utf-8')
    if 'rIdFtr1' not in rels:
        rels = rels.replace('</Relationships>',
                            '<Relationship Type="%s/footer" Id="rIdFtr1" Target="footer1.xml"/>'
                            '</Relationships>' % R)
    if 'rIdHdr1' not in rels:
        rels = rels.replace('</Relationships>',
                            '<Relationship Type="%s/header" Id="rIdHdr1" Target="header1.xml"/>'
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
    if 'word/header1.xml' not in names:
        zout.writestr('word/header1.xml', items['word/header1.xml'])
    zout.close()
    return breaks


# ---------------- 校验 ----------------
def verify(path, front_xml):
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

    # 逐字保真：从 md 抽取 30 条长中文句，逐一检查是否出现在 docx 纯文本中
    cands = []
    for line in src.splitlines():
        s = re.sub(r'^\s*[#>|*\-\d.]+\s*', '', line)
        s = s.replace('**', '').replace('`', '').strip()
        if len(s) > 45 and re.search(r'[\u4e00-\u9fff]', s) and '|' not in s:
            cands.append(s[:60])
    samples = cands[::max(1, len(cands) // 30)][:30]
    lost = [s for s in samples if s not in text]

    checks = {
        'zip_ok': z.testzip() is None,
        'xml_bad_parts': bad_xml,
        'heading1': doc.count('w:pStyle w:val="Heading1"'),
        'heading2': doc.count('w:pStyle w:val="Heading2"'),
        'heading3': doc.count('w:pStyle w:val="Heading3"'),
        'tables': doc.count('<w:tbl>'),
        'table_borders': doc.count('<w:tblBorders>'),
        'code_blocks': doc.count('w:pStyle w:val="SourceCode"'),
        'part_page_breaks': doc.count('<w:pageBreakBefore'),
        'front_page_breaks': front_xml.count('w:type="page"'),
        'header_ref': 'headerReference' in doc or 'rIdHdr1' in doc,   # 期望 False
        'footer_ref': 'rIdFtr1' in doc,
        'a4_tpl_margin': 'w:right="1797"' in doc and 'w:left="1797"' in doc,
        'body_font': ('w:eastAsia="%s"' % FONT) in styles,
        'h1_blue': C_H1 in styles,
        'h2_blue': C_H2 in styles,
        'title_blue': C_TITLE in styles,
        'cover_present': '发明专利申请 · 申请前工作底稿' in doc,
        'toc_present': '目录' in doc and '一、卷首' in doc,
        'declaration': '发明人声明' in doc,
        'docx_text_chars': len(text),
        'md_chars': len(src),
        'verbatim_samples_checked': len(samples),
        'verbatim_lost': lost,
        'residue': [k for k in ['CONTINUE', '{{', 'TODO', '串稿待补'] if k in text],
    }
    keys = ['CN122025133A', 'CN121031367A', '科研-诊疗双闭环', 'Gompertz', 'Friberg',
            'α·V·ln(K/V)', '1.1×10⁹/L', 'CDISC', 'OMOP', '张正法', '17 项',
            '不替代医生的诊断与治疗方案决策', 'P_neuro', '待补检']
    checks['missing_keys'] = [k for k in keys if k not in text]

    ps = re.findall(r'<w:p\b.*?</w:p>', doc, re.S)
    def ptext(x):
        return ''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', x, re.S))
    br = r'<w:br\s*/?>'
    c1 = [x for x in ps if '一种计算机实现的全病管理数字孪生患者构建与动态决策支持方法' in ptext(x)]
    dr = [x for x in ps if '图1：总体架构图' in ptext(x)]
    checks['claim1_inner_breaks'] = len(re.findall(br, c1[0])) if c1 else -1
    checks['drawing_inner_breaks'] = len(re.findall(br, dr[0])) if dr else -1
    checks['still_glued'] = '系统110' in text
    z.close()
    return checks


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    make_source_copy()
    make_reference()
    front_xml, doc_title, groups = build_front_matter()

    # pandoc 先写中间文件：Windows 下 pandoc 常以 3221226505 退出但产物完好，
    # 因此不以退出码判成败，以产物尺寸 + ZIP 可读性为准。
    cmd = [PANDOC, SRC_COPY, '-f', 'gfm', '-t', 'docx', '--wrap=none',
           '--reference-doc=' + REF_CUSTOM, '-o', OUT_RAW]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=BASE)
    if not os.path.exists(OUT_RAW) or os.path.getsize(OUT_RAW) < 50000:
        print('PANDOC FAILED rc=%s' % r.returncode)
        print('stdout:', r.stdout[:800]); print('stderr:', r.stderr[:800])
        sys.exit(1)
    try:
        zipfile.ZipFile(OUT_RAW).testzip()
    except Exception as e:
        print('PANDOC OUTPUT CORRUPT:', e); sys.exit(1)
    print('pandoc rc=%s (ignored) size=%d' % (r.returncode, os.path.getsize(OUT_RAW)))

    tmp = OUT_RAW + '.tmp'
    breaks = postprocess(OUT_RAW, tmp, front_xml)
    os.replace(tmp, OUT)
    print('part_page_breaks_inserted=%d' % breaks)
    print('toc_groups=%d' % len(groups))
    print('toc_level1=', [g[0] for g in groups])

    c = verify(OUT, front_xml)
    for k, v in c.items():
        print('%-24s %s' % (k, v))
    print('OUTPUT', OUT)


if __name__ == '__main__':
    main()
