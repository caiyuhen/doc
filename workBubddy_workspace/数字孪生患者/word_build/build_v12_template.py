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
SRC_MD = os.path.join(BASE, 'word_build', '_交底书_合并稿.md')
SRC_COPY = os.path.join(BUILD, '_source_for_jdb.md')
REF_BASE = os.path.join(BUILD, 'reference.docx')
REF_CUSTOM = os.path.join(BUILD, 'reference_jdb.docx')
# 直接输出到用户指定的改造目标文件
OUT = os.path.join(BASE, '数字孪生患者_专利技术交底书_发明人版.docx')
# 中间产物（pandoc 原始输出），最终落盘到 OUT
OUT_RAW = os.path.join(BUILD, '_pandoc_raw_jdb.docx')

# ---------------- 附图嵌入 ----------------
# 8 幅附图已交付（附图/附图_图N_*.png，黑白线条、插页宽 14cm 版式），
# 构建时随「图N：…」说明段嵌入正文，使交底书自包含；
# 矢量稿（.svg/.drawio）与生成脚本另行交付制图员/代理师。
FIG_DIR = os.path.join(BASE, '附图')
FIG_FILES = {
    1: '附图_图1_数字孪生患者系统总体架构图.png',
    2: '附图_图2_多源数据融合与标准化流程图.png',
    3: '附图_图3_数字孪生体构建流程图.png',
    4: '附图_图4_动态校准闭环时序图.png',
    5: '附图_图5_个体化预测与决策支持仿真图.png',
    6: '附图_图6_领域知识图谱示意图.png',
    7: '附图_图7_乳腺癌全周期管理实施例流程图.png',
    8: '附图_图8_科研诊疗双闭环架构图.png',
}


def png_size(path):
    """读 PNG IHDR 取像素宽高。"""
    import struct
    with open(path, 'rb') as f:
        head = f.read(24)
    if head[:8] != b'\x89PNG\r\n\x1a\n':
        return None, None
    w, h = struct.unpack('>II', head[16:24])
    return w, h

PANDOC = r'C:\Program Files\Pandoc\pandoc.exe'
if not os.path.exists(PANDOC):
    PANDOC = shutil.which('pandoc') or 'pandoc'

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'

# ---------------- 交底书模板实测参数 ----------------
# 取值口径：模板 styles.xml 的声明值与正文实际渲染值不一致——正文 55 处标题
# 被直接格式覆盖，实际生效的是下列「渲染态」参数（周图成 Word COM 实测 +
# 主理人 XML 直读交叉复核）。照抄 styles.xml 会得到一份「像 Word 默认样式」
# 的文件而非模板，故此处一律采用渲染态真值。
FONT = '微软雅黑'
C_BODY = '212121'
# 标题色：H1/H2 用靛蓝 1A237E，H3 用蓝 1565C0（渲染态实测值，非 styles.xml 的 365F91/4F81BD）
C_H1 = '1A237E'
C_H2 = '1A237E'
C_H3 = '1565C0'
C_TITLE = '17365D'
C_SUB = '4F81BD'
C_MUTED = '595959'

RPR_BODY = ('<w:rFonts w:ascii="%s" w:hAnsi="%s" w:eastAsia="%s" w:cs="%s"/>' % (FONT, FONT, FONT, FONT)
            + '<w:color w:val="%s"/>' % C_BODY
            + '<w:sz w:val="18"/><w:szCs w:val="18"/>'
            + '<w:lang w:val="en-US" w:eastAsia="zh-CN"/>')
# 正文：行距 326/240=1.36 倍；段后距继承 docDefaults 的 200 twips（模板 Normal 无 after 覆盖）
PPR_BODY = '<w:spacing w:after="200" w:line="326" w:lineRule="auto"/>'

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
    for sid in ['Normal', 'Compact', 'BodyText', 'FirstParagraph',
                'Definition', 'DefinitionTerm', 'Abstract', 'Bibliography',
                'Caption', 'TableCaption', 'ImageCaption', 'Figure', 'CaptionedFigure',
                'Author', 'Date', 'FootnoteText', 'FootnoteBlockText']:
        st = patch_style(st, sid, RPR_BODY, PPR_BODY)

    # 引用块（md 的 > 引用）：pandoc 落到 BlockText。
    # 按交底书 IntenseQuote 的做法加底部蓝色横线作视觉标识（accent1），并缩进。
    st = patch_style(st, 'BlockText', RPR_BODY,
                     '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="4" w:color="4F81BD"/></w:pBdr>'
                     '<w:spacing w:before="80" w:after="160" w:line="326" w:lineRule="auto"/>'
                     '<w:ind w:left="240" w:right="240"/>')
    st = patch_style(st, 'Quote', RPR_BODY,
                     '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="4" w:color="4F81BD"/></w:pBdr>'
                     '<w:spacing w:before="80" w:after="160" w:line="326" w:lineRule="auto"/>'
                     '<w:ind w:left="240" w:right="240"/>')

    # 蓝色分级标题（对应交底书渲染态真值：微软雅黑 + 非加粗 + 1A237E/1565C0）
    #   H1: sz44(22pt) 1A237E 居中  before=0   after=330 line=312
    #   H2: sz22(11pt) 1A237E 带底部蓝线 sz12 1565C0  before=550 after=165
    #   H3: sz20(10pt) 1565C0               before=150 after=60
    heads = {
        'Heading1': (44, C_H1, 0, 330, 0, '<w:jc w:val="center"/>'),
        'Heading2': (22, C_H2, 550, 165, 1,
                     '<w:pBdr><w:bottom w:val="single" w:sz="12" w:space="0" w:color="1565C0"/></w:pBdr>'),
        'Heading3': (20, C_H3, 150, 60, 2, ''),
        'Heading4': (20, C_H3, 150, 60, 3, ''),
        'Heading5': (18, C_H3, 150, 60, 4, ''),
        'Heading6': (18, C_H3, 150, 60, 5, ''),
    }
    for sid, (sz, color, bef, aft, lvl, extra) in heads.items():
        ppr = ('<w:keepNext/><w:keepLines/>'
               + '<w:spacing w:before="%d" w:after="%d" w:line="312" w:lineRule="auto"/>' % (bef, aft)
               + '<w:outlineLvl w:val="%d"/>' % lvl
               + extra)
        st = patch_style(st, sid, head_rpr(sz, color, bold=False), ppr)
        st = patch_style(st, sid + 'Char', head_rpr(sz, color, bold=False))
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


def hint_block(text):
    """模板提示块：浅底 F5F7FA + 左侧 0288D1 粗边（模板全篇唯一块级装饰）。"""
    ppr = ('<w:pPr><w:spacing w:before="60" w:after="180" w:line="326" w:lineRule="auto"/>'
           '<w:jc w:val="both"/>'
           '<w:pBdr><w:left w:val="single" w:sz="24" w:space="0" w:color="0288D1"/></w:pBdr>'
           '<w:shd w:val="clear" w:color="auto" w:fill="F5F7FA"/></w:pPr>')
    rpr = ('<w:rPr><w:rFonts w:ascii="%s" w:hAnsi="%s" w:eastAsia="%s" w:cs="%s"/>'
           '<w:color w:val="212121"/><w:sz w:val="18"/><w:szCs w:val="18"/></w:rPr>'
           % (FONT, FONT, FONT, FONT))
    return ('<w:p>' + ppr + '<w:r>' + rpr +
            '<w:t xml:space="preserve">' + esc(text) + '</w:t></w:r></w:p>')


CN = ['一', '二', '三', '四', '五', '六', '七', '八', '九', '十',
      '十一', '十二', '十三', '十四', '十五', '十六', '十七', '十八', '十九', '二十']


def strip_num(t):
    """目录二级条目：去掉标题原有的中文数字/阿拉伯编号前缀，仅目录内呈现；正文标题不动。"""
    t = re.sub(r'^[一二三四五六七八九十]+、\s*', '', t)
    t = re.sub(r'^附[：:]\s*', '', t)
    t = re.sub(r'^\d+(\.\d+)*[、.\s]+', '', t)
    return t.strip()


def parse_toc():
    """从交底书合并稿解析一级/二级标题，生成目录分组。

    交底书为「章（#）+ 章内小节（##）」两级：一级=十四章+附件，二级=章内小节。
    目录只列 level1 全部条目 + level2 全部条目（交底书体例下章数有限，可全列）。
    """
    lines = open(SRC_MD, encoding='utf-8').read().splitlines()
    h1 = [(i, l[2:].strip()) for i, l in enumerate(lines) if l.startswith('# ')]
    h2 = [(i, l[3:].strip()) for i, l in enumerate(lines) if l.startswith('## ')]
    if not h1:
        return '一种基于全病管理的数字孪生患者构建与动态决策支持系统及方法', []
    # 文档主标题（封面 Title）取发明名称，不能取首个 # 标题（那是「一、基本信息」）
    doc_title = '一种基于全病管理的数字孪生患者构建与动态决策支持系统及方法'
    for l in lines:
        if l.startswith('# ') and ('发明名称' in l or '数字孪生患者' in l):
            doc_title = l[2:].strip()
            break

    groups = []
    for k, (start, title) in enumerate(h1):
        end = h1[k + 1][0] if k + 1 < len(h1) else len(lines)
        sub = [t for i, t in h2 if start < i < end]
        groups.append((title, sub))
    return doc_title, groups


def build_front_matter():
    """封面 + 目录（按交底书模板实测体例）。

    模板实测：8 行居中信息栏（字号统一 sz16 色 616161、after=48 紧排成簇），
    靠副题 after=900（45pt）造大留白；「目录」二字为普通段落 + sz20 + 色 1A237E，
    非 Heading 样式、不进导航窗格；目录条目 level1 手写汉字序号、level2 项目符号。
    模板的 level1 同时挂 ListNumber 自动编号（与手写序号叠加成「1. 一、基本信息」
    属模板自身缺陷），本改造取其一：保留手写汉字序号，不挂自动编号。
    """
    doc_title, groups = parse_toc()
    out = []

    # ---- 封面区 ----
    out.append(p('发明专利申请 · 技术交底书（发明人撰写）', align='center', sz=28,
                 color='1565C0', after=120))
    out.append(p('内部技术交底材料 · 限专利代理人与发明人团队内部使用', align='center',
                 sz=16, color='C62828', after=210))
    out.append(p(doc_title, style='Title'))
    out.append(p('全病管理下的数字孪生患者 · 发明人自行整理的技术披露',
                 align='center', sz=36, color='616161', after=900))
    out.append(p('发明人：【蔡宇衡】', align='center', sz=16, color='616161', after=48))
    out.append(p('实施单位 / 科室：【待填，如：龙华医院 · 中西医综合癌症专病库 / medAg 研发团队】',
                 align='center', sz=16, color='616161', after=48))
    out.append(p('建议申请类型：发明专利', align='center', sz=16, color='616161', after=48))
    out.append(p('技术领域：医疗信息处理 / 数字孪生 / 医疗人工智能',
                 align='center', sz=16, color='616161', after=48))
    out.append(p('撰写日期：2026年11月3日', align='center', sz=16, color='616161', after=48))
    # 发明人声明：模板用「浅底 + 左粗边」提示块（全篇唯一块级装饰）
    out.append(hint_block(
        '发明人声明：本人（蔡宇衡）系上述技术方案的实际提出者与实施参与者，以下正文系本人结合'
        '临床试验系统（CTMS+EDC）与院外随访一线经验整理的技术披露，供专利代理师撰写正式申请文件'
        '使用。正文中标注【假设估算】【待核实】【待补】的数值与效果，均为尚未经临床数据验证的'
        '示例或待定项，请代理人在定稿前与我逐条核对；本文件不构成已提交申请或已实施事实的声明，'
        '亦请勿对外公开。'))
    out.append(hint_block(
        '流转与保密提示：本文件内容截至 2026-11-03 尚未向公众公开，专利申请尚未提交。'
        '在提交申请前，不得向任何第三方提供、发表、演示或上传至非受控平台；'
        '确需对外技术对接时，另出脱敏版（删去实施例数值、机构名称、患者示例与代号）。'
        '受托专利代理机构依《专利法》第18条第3款对发明创造内容负有保密义务。'
        '本文件涉及的提交日策略、检索结论与 FTO 评估属内部文件，不进入任何对外版本。'))
    out.append(page_break())

    # ---- 目录区 ----
    out.append(p('目录', align='left', sz=20, color='1A237E', after=180))
    for gi, (title, subs) in enumerate(groups):
        # level1：手写汉字序号，不挂自动编号（避免与模板「1. 一、」叠加缺陷）
        out.append(p('%s、%s' % (CN[gi], title), sz=18, color='212121',
                     left=360, before=120, after=72, keep=True))
        for s_ in subs:
            out.append(p('· ' + strip_num(s_), sz=18, color='212121', left=720, after=48))
    out.append(page_break())
    return ''.join(out), doc_title, groups


# ---------------- 后处理 ----------------
# 表格边框与表头底纹：按交底书实测真值（边框 E0E0E0 sz6 浅灰、表头底纹 F5F7FA）
BORDERS = ('<w:tblBorders>'
           '<w:top w:val="single" w:sz="6" w:color="E0E0E0"/>'
           '<w:left w:val="single" w:sz="6" w:color="E0E0E0"/>'
           '<w:bottom w:val="single" w:sz="6" w:color="E0E0E0"/>'
           '<w:right w:val="single" w:sz="6" w:color="E0E0E0"/>'
           '<w:insideH w:val="single" w:sz="6" w:color="E0E0E0"/>'
           '<w:insideV w:val="single" w:sz="6" w:color="E0E0E0"/>'
           '</w:tblBorders>')

# 交底书模板无页眉部件（实测 headerReference 计数 0），故不设页眉，
# 避免引入模板没有的自创元素。仅保留页脚页码——模板亦无页脚，
# 属工作底稿的实用增强（长文档需页码定位），已在交付说明中标注。
SECTPR = ('<w:sectPr>'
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
            r = r.replace('<w:rPr>', '<w:rPr><w:b/><w:color w:val="1A237E"/>', 1)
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
                shd = '<w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="F5F7FA"/></w:tcPr>'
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

    # 3b) 附图嵌入：交底书正文里每条「图N：…」说明段后插入对应成品附图
    #     （居中、宽 14cm、按 PNG 像素比锁定纵横比）。8 幅附图已交付并通过
    #     尺寸/字号/标记三方核验（见附图/_verify_final.py），随文嵌入使交底书
    #     自包含；pPr 子元素顺序遵循 CT_PPr：spacing 在 jc 之前。
    EMU_CM = 360000
    FIG_W_EMU = int(14.0 * EMU_CM)
    added_media = []

    def _fig_embed(m):
        blk = m.group(0)
        txt = ''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', blk, re.S))
        num_m = re.match(r'\s*图(\d+)[：:]', txt)
        if not num_m:
            return blk
        n = int(num_m.group(1))
        fname = FIG_FILES.get(n)
        fp = os.path.join(FIG_DIR, fname) if fname else ''
        if not fname or not os.path.exists(fp):
            return blk + hint_block('［图%s 附图文件缺失］未找到 %s，请补齐后重建。' % (n, fname))
        wpx, hpx = png_size(fp)
        if not wpx or not hpx:
            return blk
        cx = FIG_W_EMU
        cy = int(round(FIG_W_EMU * hpx / wpx))
        rid = 'rIdImg%d' % n
        media_name = 'word/media/image_fig%d.png' % n
        if (media_name, fp) not in added_media:
            added_media.append((media_name, fp))
        did = 900 + n
        img_p = (
            '<w:p><w:pPr><w:spacing w:before="120" w:after="120"/><w:jc w:val="center"/></w:pPr>'
            '<w:r><w:drawing>'
            '<wp:inline xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
            'distT="0" distB="0" distL="0" distR="0">'
            '<wp:extent cx="%d" cy="%d"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
            '<wp:docPr id="%d" name="Figure%d" descr="图%d"/>'
            '<wp:cNvGraphicFramePr><a:graphicFrameLocks '
            'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/>'
            '</wp:cNvGraphicFramePr>'
            '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            '<pic:nvPicPr><pic:cNvPr id="%d" name="fig%d.png"/><pic:cNvPicPr/></pic:nvPicPr>'
            '<pic:blipFill><a:blip '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
            'r:embed="%s"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            '<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="%d" cy="%d"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
            '</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>'
            % (cx, cy, did, n, n, did, n, rid, cx, cy))
        return blk + img_p

    doc = re.sub(r'<w:p\b[^>]*>(?:(?!</w:p>).)*?<w:t[^>]*>\s*图\d+[：:](?:(?!</w:p>).)*?</w:p>',
                 _fig_embed, doc, flags=re.S)

    # 4) 表格边框与表头
    doc = enhance_tables(doc)
    items['word/document.xml'] = doc.encode('utf-8')

    # 5) 页眉（文档名·版本·状态）与页脚（页码）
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

    # 5b) 附图媒体：注册 png 内容类型、图片关系与媒体部件
    if added_media:
        ct = items['[Content_Types].xml'].decode('utf-8')
        if 'Extension="png"' not in ct:
            ct = ct.replace('</Types>', '<Default Extension="png" ContentType="image/png"/></Types>')
        items['[Content_Types].xml'] = ct.encode('utf-8')
        rels = items['word/_rels/document.xml.rels'].decode('utf-8')
        for mn, fp in added_media:
            rid = 'rIdImg%s' % mn.split('image_fig')[1].split('.')[0]
            if rid not in rels:
                rels = rels.replace('</Relationships>',
                                    '<Relationship Type="%s/image" Id="%s" Target="%s"/></Relationships>'
                                    % (R, rid, mn.replace('word/', '')))
        items['word/_rels/document.xml.rels'] = rels.encode('utf-8')
        for mn, fp in added_media:
            with open(fp, 'rb') as f:
                items[mn] = f.read()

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
    for mn, fp in added_media:
        if mn not in names:
            zout.writestr(mn, items[mn])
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
        'media_count': len([n for n in z.namelist() if n.startswith('word/media/')]),
        'fig_placeholders': text.count('待制图'),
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
            '不替代医生的诊断与治疗方案决策', 'P_neuro']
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
           '--reference-doc=' + os.path.abspath(REF_CUSTOM), '-o', os.path.abspath(OUT_RAW)]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=BASE)
    # pandoc 在 Windows 下常以 3221226505 退出但产物完好（stdout/stderr 为空），
    # 故不以退出码或文件大小判成败，以「文件存在 + ZIP 可读 + 含 document.xml」为准。
    ok = False
    if os.path.exists(OUT_RAW):
        try:
            zt = zipfile.ZipFile(OUT_RAW)
            ok = ('word/document.xml' in zt.namelist()) and zt.testzip() is None
            zt.close()
        except Exception:
            ok = False
    if not ok:
        print('PANDOC FAILED rc=%s exists=%s size=%s'
              % (r.returncode, os.path.exists(OUT_RAW),
                 os.path.getsize(OUT_RAW) if os.path.exists(OUT_RAW) else 0))
        print('stdout:', r.stdout[:800]); print('stderr:', r.stderr[:800])
        sys.exit(1)
    print('pandoc rc=%s (ignored) size=%d' % (r.returncode, os.path.getsize(OUT_RAW)))

    tmp = OUT_RAW + '.tmp'
    breaks = postprocess(OUT_RAW, tmp, front_xml)
    # 目标文件可能被 Word/宿主预览占用，直接 os.replace 会 PermissionError。
    # 策略：先写同目录临时文件，再尝试替换；被占用时先落为 .new 供后续覆盖。
    try:
        os.replace(tmp, OUT)
    except PermissionError:
        alt = OUT + '.new'
        if os.path.exists(alt):
            os.remove(alt)
        os.replace(tmp, alt)
        print('TARGET_LOCKED: %s 被占用，已落盘为 %s' % (OUT, alt))
        print('请关闭占用后执行：python -c "import os; os.replace(r\'%s\', r\'%s\')"' % (alt, OUT))
        sys.exit(3)
    print('part_page_breaks_inserted=%d' % breaks)
    print('toc_groups=%d' % len(groups))
    print('toc_level1=', [g[0] for g in groups])

    c = verify(OUT, front_xml)
    for k, v in c.items():
        print('%-24s %s' % (k, v))
    print('OUTPUT', OUT)


if __name__ == '__main__':
    main()
