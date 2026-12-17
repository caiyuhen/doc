# -*- coding: utf-8 -*-
"""内容保真核验工具：md 源 vs 交底书模板版 docx"""
import zipfile, re, os, json, unicodedata
from xml.sax.saxutils import unescape as _xesc

def xesc(s):
    """Decode XML entities: amp / lt / gt / quot / apos + numeric"""
    s = s.replace("&" + "lt;", "<").replace("&" + "gt;", ">")
    s = s.replace("&" + "quot;", chr(34)).replace("&" + "apos;", chr(39))
    s = s.replace("&" + "nbsp;", " ")
    s = re.sub(r"&#(\d+);", lambda m: chr(int(m.group(1))), s)
    s = re.sub(r"&#x([0-9A-Fa-f]+);", lambda m: chr(int(m.group(1), 16)), s)
    s = s.replace("&" + "amp;", "&")
    return s

BASE = r'D:/d/workBubddy_workspace/数字孪生患者'
MD = os.path.join(BASE, '数字孪生患者_专利申请全案_v1.0.md')
DOCX = os.path.join(BASE, '数字孪生患者_专利申请全案_交底书模板版.docx')

# ---------- docx 解析 ----------
def load_docx(path):
    z = zipfile.ZipFile(path)
    xml = z.read('word/document.xml').decode('utf-8')
    styles = z.read('word/styles.xml').decode('utf-8')
    body = xml.split('<w:body>', 1)[1]
    body = re.sub(r'<w:sectPr\b.*?</w:sectPr>', '', body, flags=re.S)
    blocks = []
    pos = 0
    pat = re.compile(r'<w:tbl>.*?</w:tbl>|<w:p[ >].*?</w:p>|<w:p/>', re.S)
    for m in pat.finditer(body):
        if m.start() > pos:
            gap = body[pos:m.start()]
            if gap.strip():
                blocks.append(('GAP', gap))
        blk = m.group(0)
        if blk.startswith('<w:tbl>'):
            kind = 'tbl'
            # rows
            rows = re.findall(r'<w:tr\b.*?</w:tr>', blk, re.S)
            grid = []
            for r in rows:
                cells = re.findall(r'<w:tc>(.*?)</w:tc>', r, re.S)
                grid.append([xesc(''.join(re.findall(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>', c, re.S))) for c in cells])
            blocks.append(('tbl', grid))
        else:
            kind = 'p'
            txt = xesc(''.join(re.findall(r'<w:t(?:\s[^>]*)?>(.*?)</w:t>', blk, re.S)))
            st = re.search(r'<w:pStyle w:val="([^"]+)"', blk)
            blocks.append(('p', txt, st.group(1) if st else ''))
        pos = m.end()
    return xml, styles, blocks

XML, STYLES, BLOCKS = load_docx(DOCX)

def plain_all():
    """全文纯文本（含表格）"""
    out = []
    for b in BLOCKS:
        if b[0] == 'p':
            out.append(b[1])
        elif b[0] == 'tbl':
            for row in b[1]:
                out.append('\t'.join(row))
    return '\n'.join(out)

PLAIN = plain_all()
# 表格单元格拼接文本（用于表格内检索）
ALLTEXT = PLAIN

def paras_text():
    return [(i, b[1], b[2]) for i, b in enumerate(BLOCKS) if b[0] == 'p']

PT = paras_text()

# ---------- md 解析 ----------
MD_TEXT = open(MD, encoding='utf-8').read()
MD_LINES = MD_TEXT.split('\n')

def md_plain_blocks():
    """把 md 拆成与 docx 同构的块列表：('p', text) / ('tbl', rows) / ('code', lines)"""
    blocks = []
    i = 0
    n = len(MD_LINES)
    in_code = False
    code_buf = []
    while i < n:
        line = MD_LINES[i]
        if line.startswith('```'):
            if in_code:
                blocks.append(('code', code_buf)); code_buf = []; in_code = False
            else:
                in_code = True
            i += 1; continue
        if in_code:
            code_buf.append(line); i += 1; continue
        if line.startswith('|'):
            # 表格
            rows = []
            while i < n and MD_LINES[i].startswith('|'):
                raw = MD_LINES[i].strip()
                cells = [c.strip() for c in raw.strip('|').split('|')]
                # 判分隔行
                if not all(re.fullmatch(r':?-{2,}:?', c) for c in cells if c):
                    rows.append(cells)
                i += 1
            if rows:
                blocks.append(('tbl', rows))
            continue
        if line.strip() == '':
            i += 1; continue
        blocks.append(('p', line.rstrip()))
        i += 1
    if in_code:
        blocks.append(('code', code_buf))
    return blocks

MD_BLOCKS = md_plain_blocks()

# ---------- 工具 ----------
def norm(s):
    """归一化：全角空格、去零宽、压缩空白"""
    s = unicodedata.normalize('NFKC', s.replace('\u3000', ' '))
    s = re.sub(r'[\u200b\u200c\u200d\ufeff]', '', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

def in_docx(frag, pool=None):
    p = norm(pool if pool is not None else ALLTEXT)
    return norm(frag) in p

def find_paras(frag, limit=3):
    nf = norm(frag)
    out = []
    for i, t, st in PT:
        if nf in norm(t):
            out.append((i, st, t[:60]))
            if len(out) >= limit:
                break
    return out

def report(title, items):
    print('\n' + '=' * 78)
    print(title)
    print('=' * 78)
    hit = miss = 0
    for tag, frag, extra in items:
        ok = in_docx(frag)
        if ok:
            hit += 1
        else:
            miss += 1
        loc = find_paras(frag, 1) if ok else []
        print(('  [命中] ' if ok else '  [缺失] ') + tag + ((' | ' + extra) if extra else ''))
        if not ok:
            print('        片段: ' + repr(frag[:160]))
        else:
            print('        定位: ' + str(loc))
    print(f'  --> 命中 {hit} / 缺失 {miss} / 合计 {hit+miss}')
    return hit, miss
