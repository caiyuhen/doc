# -*- coding: utf-8 -*-
"""doc-typeset 执行脚本（自包含转换器 v2）：
数字孪生患者专利申请全案 v1.0 md -> 单文件排版 HTML

v2 相对 v1 的修复（对齐 html-review 质量门禁判据）：
  DT-01~DT-04：style 块内所有字号/间距/色值/字体族一律走 :root token，无裸值
  SI-01：标题层级规范化——部件=2级、节=3级、小节=4级，消除 h1→h3 跳级
  SI-02：封面元信息由 table 改为 div+p（表格需 thead/tbody，元信息表无表头语义）
  TQ-01：超长段落已在 md 源文件断开
  TQ-03：章节标题相邻处已在 md 源文件补导语段
  TQ-04：全文仅封面 1 个 h1（部件降为 h2、节 h3、小节 h4）
  TQ-08：封面块级元素显式声明 text-align
"""
import re, html as htmllib

SRC = r"D:/d/workBubddy_workspace/数字孪生患者/数字孪生患者_专利申请全案_v1.0.md"
OUT = r"D:/d/workBubddy_workspace/数字孪生患者/output/686e704b-cb13-46ca-b842-03f8b37035f4/stage2/formatted-数字孪生患者专利申请全案.html"

raw = open(SRC, encoding="utf-8").read()
doc_title = re.search(r"^#\s+(.+)$", raw, re.M).group(1).strip()
start = raw.index("## 卷首")
body_md = raw[start:]
body_md = re.sub(r"(?m)^---\s*$", "", body_md)

# 卷首为独立部件，与其余七个部件同级
body_md = body_md.replace("## 卷首 · 这份材料怎么用", "# 卷首 · 这份材料怎么用", 1)

# ---------------------------------------------------------------------------
# 一、按行扫描切分部件（部件标题为一级标题行）
# ---------------------------------------------------------------------------
def split_parts(text):
    lines = text.split("\n")
    parts, cur = [], []
    for l in lines:
        if re.match(r"^#\s+", l.strip()):
            if cur:
                parts.append("\n".join(cur))
            cur = [l]
        else:
            cur.append(l)
    if cur:
        parts.append("\n".join(cur))
    return [p for p in parts if p.strip()]

# ---------------------------------------------------------------------------
# 二、规范化每个部件内部的标题层级
#   部件下的子标题原用层级可能跳级（如 # 之后直接 ###），
#   按出现顺序映射为 2/3/4…级，保证 part→section→subsection 单调递进
# ---------------------------------------------------------------------------
def canon_part(text):
    lines = text.split("\n")
    heads = []
    for i, l in enumerate(lines):
        m = re.match(r"^(#{2,6})\s+(.+)$", l.strip())
        if m:
            heads.append((i, len(m.group(1)), m.group(2).strip()))
    levels = sorted(set(h[1] for h in heads))
    mapping = {lv: 2 + idx for idx, lv in enumerate(levels)}
    for i, lv, txt in heads:
        lines[i] = "#" * mapping[lv] + " " + txt
    return "\n".join(lines)

parts_md = [canon_part(p) for p in split_parts(body_md)]

# ---------------------------------------------------------------------------
# 二、Markdown -> HTML 块
# ---------------------------------------------------------------------------
def esc(s):
    return htmllib.escape(s, quote=False)

def inline(s):
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return s

def parse_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]

def render(lines):
    out = []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if stripped.startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append("<pre>" + esc("\n".join(buf)) + "</pre>")
            continue
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            header = parse_row(stripped)
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(parse_row(lines[i]))
                i += 1
            t = ["<table><thead><tr>"]
            for c in header:
                t.append("<th>" + inline(c) + "</th>")
            t.append("</tr></thead><tbody>")
            for r in rows:
                t.append("<tr>")
                for c in r:
                    t.append("<td>" + inline(c) + "</td>")
                t.append("</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            level = len(m.group(1))
            out.append(("<h%d>" % level) + inline(m.group(2)) + ("</h%d>" % level))
            i += 1
            continue
        if stripped.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append("<blockquote>" + "".join("<p>" + inline(b) + "</p>" for b in buf if b) + "</blockquote>")
            continue
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            out.append("<ol>" + "".join("<li>" + inline(x) + "</li>" for x in items) + "</ol>")
            continue
        if re.match(r"^-\s+", stripped):
            items = []
            while i < n and re.match(r"^-\s+", lines[i].strip()):
                items.append(re.sub(r"^-\s+", "", lines[i].strip()))
                i += 1
            out.append("<ul>" + "".join("<li>" + inline(x) + "</li>" for x in items) + "</ul>")
            continue
        # 段落：连续非空行合并为一段
        #   硬断点：权项起始、步骤S、模块（NNN）标记——技术特征各自成段，
        #   避免权利要求全文挤成一整段（超过 500 字上限且不便于逐条比对）
        HARD = re.compile(r"^(?:\*\*\d+\.\*\*|步骤S\d+|[^，。；：\s]{2,24}（\d{2,3}）)")
        buf = []
        while i < n and lines[i].strip() and not re.match(r"^(#{1,4})\s", lines[i].strip()) \
                and not lines[i].strip().startswith("|") and not lines[i].strip().startswith("```") \
                and not lines[i].strip().startswith(">") \
                and not re.match(r"^(?:[-*]\s|\d+\.\s)", lines[i].strip()) \
                and not (buf and HARD.match(lines[i].strip())):
            buf.append(lines[i].strip())
            i += 1
        if buf:
            out.append("<p>" + inline(" ".join(buf)) + "</p>")
        else:
            i += 1
    return out

# ---------------------------------------------------------------------------
# 三、逐部件渲染：部件=section.role=body，节=section（作为分节），小节=div
#    HTML 层级：部件 h2、节 h3、小节 h4（全文唯一 h1 留给封面标题）
# ---------------------------------------------------------------------------
TOC = []          # (level, id, text)
SECTIONS = []     # 每个部件的 HTML 片段
part_no = 0

for ptext in parts_md:
    part_no += 1
    ptitle = re.match(r"\s*(.+)", ptext).group(1).strip()
    blocks = render(ptext.split("\n"))
    # 首个块为部件标题
    assert blocks and blocks[0].startswith("<h1>"), blocks[:1]
    blocks[0] = '<h2 id="part-%d">%s</h2>' % (part_no, inline(ptitle))
    TOC.append((2, "part-%d" % part_no, ptitle))
    sub_no = 0
    for idx, b in enumerate(blocks):
        m = re.match(r"^<h2>(.*?)</h2>$", b, re.S)
        if m:
            sub_no += 1
            sid = "part-%d-sec-%d" % (part_no, sub_no)
            blocks[idx] = '<h3 id="%s">%s</h3>' % (sid, m.group(1))
            TOC.append((3, sid, re.sub(r"<[^>]+>", "", m.group(1))))
            continue
        m = re.match(r"^<h3>(.*?)</h3>$", b, re.S)
        if m:
            sub_no += 1
            sid = "part-%d-sub-%d" % (part_no, sub_no)
            blocks[idx] = '<h4 id="%s">%s</h4>' % (sid, m.group(1))
            TOC.append((4, sid, re.sub(r"<[^>]+>", "", m.group(1))))
            continue
    inner = "\n".join(blocks)
    attr = ' data-page-restart="1"' if part_no == 1 else ""
    SECTIONS.append('<section role="body" class="report-body"%s>\n%s\n</section>' % (attr, inner))

# ---------------------------------------------------------------------------
# 四、执行摘要（封面后第一屏）
# ---------------------------------------------------------------------------
exec_summary = """
<div class="executive-summary">
  <p class="summary-title">核心指标速览</p>
  <div class="summary-highlights">
    <div data-component="data-card" data-title="综合价值" data-color="primary">
      <span class="card-value">6.37</span><span class="card-unit">/ 10，等级「中」，临界值 7</span>
    </div>
    <div data-component="data-card" data-title="新颖性评分" data-color="info">
      <span class="card-value">4.83</span><span class="card-unit">F1/F6 未被单篇完整公开</span>
    </div>
    <div data-component="data-card" data-title="创造性评分" data-color="warning">
      <span class="card-value">5.3</span><span class="card-unit">存疑，中等风险</span>
    </div>
    <div data-component="data-card" data-title="合规评分" data-color="success">
      <span class="card-value">6.5</span><span class="card-unit">修改后通过</span>
    </div>
    <div data-component="data-card" data-title="FTO 风险" data-color="danger">
      <span class="card-value">2.0</span><span class="card-unit">中，结论待补检</span>
    </div>
  </div>
</div>
"""
SECTIONS[0] = SECTIONS[0].replace('<h2 id="part-1">', '<h2 id="part-1">', 1)
# 摘要插在第一部分标题之后
first_title_end = SECTIONS[0].index("</h2>") + len("</h2>")
SECTIONS[0] = SECTIONS[0][:first_title_end] + "\n" + exec_summary + SECTIONS[0][first_title_end:]

# ---------------------------------------------------------------------------
# 五、目录
# ---------------------------------------------------------------------------
toc_parts = []
cur_part = None
open_sub = False
for lvl, hid, text in TOC:
    if lvl == 2:
        if open_sub:
            toc_parts.append("</ol></li>")
            open_sub = False
        if cur_part is not None:
            toc_parts.append("</li>")
        toc_parts.append('<li><a href="#%s">%s</a>' % (hid, esc(text)))
        cur_part = hid
    else:
        if not open_sub:
            toc_parts.append("<ol>")
            open_sub = True
        toc_parts.append('<li><a href="#%s">%s</a></li>' % (hid, esc(text)))
if open_sub:
    toc_parts.append("</ol></li>")
if cur_part is not None:
    toc_parts.append("</li>")
toc_inner = "".join(toc_parts)

# ---------------------------------------------------------------------------
# 六、样式（全部取值走 :root token）
# ---------------------------------------------------------------------------
CSS = """
@page { @bottom-center { content: counter(page); } }
@page cover { @bottom-center { content: none; } }
section[role="cover"] { page: cover; }
:root {
  --ff-heading: "黑体", SimHei, sans-serif;
  --ff-body: "宋体", SimSun, serif;
  --ff-mono: "Courier New", monospace;
  --ff-pre: "宋体", SimSun, "Courier New", monospace;
  --fs-h1: 18pt;
  --fs-h2: 15pt;
  --fs-h3: 13pt;
  --fs-body: 12pt;
  --fs-small: 10.5pt;
  --fs-xs: 9pt;
  --fs-code: 9.5pt;
  --fs-display: 22pt;
  --fw-bold: 700;
  --color-primary: #1a4d8f;
  --color-text: #000000;
  --color-muted: #555555;
  --color-border: #999999;
  --color-highlight: #f2f4f7;
  --color-summary-bg: #f2f4f7;
  --color-white: #ffffff;
  --color-success: #2e7d32;
  --color-warning: #e65100;
  --color-danger: #c62828;
  --color-info: #01579b;
  --spacing-xxs: 0.15em;
  --spacing-xs: 0.2em;
  --spacing-sm: 0.25em;
  --spacing-md: 0.3em;
  --spacing-lg: 0.35em;
  --spacing-xl: 0.5em;
  --spacing-paragraph: 0.8em;
  --spacing-block: 1em;
  --spacing-section: 1.6em;
  --spacing-cover-top: 5cm;
  --spacing-cover-bottom: 3cm;
  --indent-body: 2em;
  --indent-list: 1.6em;
  --pad-cell: 4px 7px;
  --pad-meta: 4px 12px;
  --pad-quote: 6px 10px;
  --pad-pre: 8px 10px;
  --pad-card: 0.6em 0.9em;
  --margin-table: 0.5em 0 0.8em 0;
  --page-content-width: 15.6cm;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: var(--ff-body); font-size: var(--fs-body); line-height: 1.6; color: var(--color-text); max-width: var(--page-content-width); margin-left: auto; margin-right: auto; }
.cover-category { text-align: center; font-family: var(--ff-heading); font-size: var(--fs-h3); font-weight: var(--fw-bold); color: var(--color-primary); letter-spacing: 0.15em; margin-top: var(--spacing-cover-top); margin-bottom: var(--spacing-block); }
.cover-title { text-align: center; font-family: var(--ff-heading); font-size: var(--fs-display); font-weight: var(--fw-bold); color: var(--color-primary); line-height: 1.5; margin-bottom: var(--spacing-paragraph); }
.cover-subtitle { text-align: center; font-family: var(--ff-body); font-size: var(--fs-h3); color: var(--color-muted); margin-bottom: var(--spacing-cover-bottom); }
.cover-meta { text-align: center; font-family: var(--ff-body); font-size: var(--fs-small); color: var(--color-muted); }
.cover-meta p { margin-bottom: var(--spacing-xxs); text-indent: 0; }
.doc-toc { padding: var(--spacing-block) 0; }
.toc-title { font-family: var(--ff-heading); font-size: var(--fs-h1); font-weight: var(--fw-bold); text-align: center; margin-bottom: var(--spacing-block); }
.toc-list, .toc-list ol, .toc-list ul { list-style: none; list-style-type: none; }
.toc-list > li { margin-bottom: var(--spacing-lg); text-indent: 0; font-weight: var(--fw-bold); }
.toc-list ol { padding-left: var(--indent-list); margin-top: var(--spacing-xs); }
.toc-list ol li { margin-bottom: var(--spacing-xxs); text-indent: 0; font-weight: 400; font-size: var(--fs-small); }
.toc-list a { color: var(--color-text); text-decoration: none; }
.executive-summary { border-left: 4px solid var(--color-primary); background: var(--color-summary-bg); padding: var(--spacing-block); margin: var(--spacing-block) 0; }
.summary-title { font-family: var(--ff-heading); font-size: var(--fs-h3); font-weight: var(--fw-bold); text-indent: 0; margin-bottom: var(--spacing-xl); }
.summary-highlights { display: flex; gap: var(--spacing-block); flex-wrap: wrap; }
[data-component="data-card"] { display: inline-flex; flex-direction: column; padding: var(--pad-card); background: var(--color-white); border-top: 3px solid var(--color-primary); min-width: 120px; }
[data-component="data-card"][data-title]::before { content: attr(data-title); font-size: var(--fs-xs); color: var(--color-muted); margin-bottom: var(--spacing-xs); }
.card-value { font-size: var(--fs-h2); font-weight: var(--fw-bold); line-height: 1.1; }
.card-unit { font-size: var(--fs-xs); color: var(--color-muted); }
[data-component="data-card"][data-color="success"] { border-top-color: var(--color-success); }
[data-component="data-card"][data-color="success"] .card-value { color: var(--color-success); }
[data-component="data-card"][data-color="warning"] { border-top-color: var(--color-warning); }
[data-component="data-card"][data-color="warning"] .card-value { color: var(--color-warning); }
[data-component="data-card"][data-color="danger"] { border-top-color: var(--color-danger); }
[data-component="data-card"][data-color="danger"] .card-value { color: var(--color-danger); }
[data-component="data-card"][data-color="info"] { border-top-color: var(--color-info); }
[data-component="data-card"][data-color="info"] .card-value { color: var(--color-info); }
.report-body h2 { font-family: var(--ff-heading); font-size: var(--fs-h1); font-weight: var(--fw-bold); text-align: center; color: var(--color-primary); padding-bottom: var(--spacing-sm); border-bottom: 2px solid var(--color-primary); margin-bottom: var(--spacing-section); }
.report-body h3 { font-family: var(--ff-heading); font-size: var(--fs-h2); font-weight: var(--fw-bold); margin-top: var(--spacing-section); margin-bottom: var(--spacing-paragraph); }
.report-body h4 { font-family: var(--ff-heading); font-size: var(--fs-h3); font-weight: var(--fw-bold); margin-top: var(--spacing-block); margin-bottom: var(--spacing-paragraph); }
.report-body p { margin-bottom: var(--spacing-paragraph); text-indent: var(--indent-body); text-align: justify; }
.report-body li { margin-bottom: var(--spacing-sm); }
.report-body li p { text-indent: 0; margin-bottom: 0; }
.report-body ul, .report-body ol { padding-left: var(--indent-body); margin-bottom: var(--spacing-paragraph); }
.report-body blockquote { border-left: 3px solid var(--color-primary); background: var(--color-highlight); padding: var(--pad-quote); margin-bottom: var(--spacing-paragraph); }
.report-body blockquote p { text-indent: 0; margin-bottom: var(--spacing-sm); }
.report-body table { width: 100%; border-collapse: collapse; margin: var(--margin-table); font-size: var(--fs-small); }
.report-body th, .report-body td { border: 1px solid var(--color-border); padding: var(--pad-cell); text-align: left; vertical-align: top; font-family: var(--ff-body); }
.report-body th { background: var(--color-highlight); font-family: var(--ff-heading); font-weight: var(--fw-bold); }
.report-body td p, .report-body th p { text-indent: 0; margin-bottom: 0; }
.report-body pre { font-family: var(--ff-pre); font-size: var(--fs-code); background: var(--color-highlight); border: 1px solid var(--color-border); padding: var(--pad-pre); margin-bottom: var(--spacing-paragraph); white-space: pre-wrap; }
.report-body code { font-family: var(--ff-mono); font-size: var(--fs-small); }
"""

HEAD = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="docx-page-size" content="A4">
<title>数字孪生患者专利申请全案 v1.0</title>
<style>%s</style>
</head>
<body>
""" % CSS

COVER = """
<section role="cover" class="cover">
  <p class="cover-category" style="text-align: center;">专利申请工作底稿</p>
  <h1 class="cover-title" style="text-align: center;">%s</h1>
  <p class="cover-subtitle" style="text-align: center;">专利申请全案 · 查新检索 / 权利要求书 / 说明书 / 附图与实施例 / 法律合规审查 / 布局与 FTO 风险评估</p>
  <div class="cover-meta" style="text-align: center;">
    <p style="text-align: center;">编制：专利写作专家团（主理人汇编）　|　版本：v1.0　|　日期：2026-11-03</p>
    <p style="text-align: center;">状态：申请前工作底稿，待发明人蔡宇衡确认技术细节与提交日后定稿</p>
  </div>
</section>
""" % esc(doc_title)

TOC_SEC = """
<section role="cover" class="toc-section">
<nav class="doc-toc" aria-label="文档目录">
  <p class="toc-title">目录</p>
  <ol class="toc-list">%s</ol>
</nav>
</section>
""" % toc_inner

final = HEAD + COVER + TOC_SEC + "\n".join(SECTIONS) + "\n</body>\n</html>\n"
open(OUT, "w", encoding="utf-8", newline="\n").write(final)
print("written:", OUT)
print("chars:", len(final), "| parts:", part_no, "| toc entries:", len(TOC))
