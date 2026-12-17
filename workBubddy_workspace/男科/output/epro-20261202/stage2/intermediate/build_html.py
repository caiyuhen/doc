# -*- coding: utf-8 -*-
"""doc-typeset：把 Stage1 Markdown 转为规范 HTML（封面 + 目录 + 正文，单文件）"""
import html
import re
from pathlib import Path

SRC = Path(r"D:/d/workBubddy_workspace/男科/output/epro-20261202/stage1/final_draft.md")
OUT = Path(r"D:/d/workBubddy_workspace/男科/output/epro-20261202/stage2/formatted-男科ED与心脑血管风险预测模型ePRO小程序功能说明文档.html")

TITLE = "男科ED与心脑血管风险预测模型ePRO小程序功能说明文档"


def inline(text: str) -> str:
    text = html.escape(text.strip(), quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return text


def parse_table(lines, idx):
    block = []
    while idx < len(lines) and lines[idx].strip().startswith("|"):
        block.append(lines[idx].strip())
        idx += 1
    rows = [[c.strip() for c in ln.strip("|").split("|")] for ln in block]
    header = rows[0]
    body = rows[2:] if len(rows) > 1 else []
    out = ["<table>", "<thead><tr>"]
    out += [f"<th>{inline(c)}</th>" for c in header]
    out.append("</tr></thead>")
    out.append("<tbody>")
    for row in body:
        out.append("<tr>")
        out += [f"<td>{inline(c)}</td>" for c in row]
        out.append("</tr>")
    out.append("</tbody></table>")
    return "\n".join(out), idx


def parse_list(lines, idx, ordered):
    items = []
    pat = r"^\d+\.\s+" if ordered else r"^-\s+"
    while idx < len(lines) and re.match(pat, lines[idx].strip()):
        text = re.sub(pat, "", lines[idx].strip())
        items.append(f"<li>{inline(text)}</li>")
        idx += 1
    tag = "ol" if ordered else "ul"
    return f"<{tag}>" + "".join(items) + f"</{tag}>", idx


def main():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    toc = []
    body_parts = []
    section_no = 0
    sub_no = 0
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith("# "):
            # 文档标题由封面承载，不占正文标题层级
            i += 1
            continue
        if line.startswith("## "):
            section_no += 1
            sub_no = 0
            text = line[3:].strip()
            sid = f"section-{section_no}"
            toc.append((1, text, sid))
            body_parts.append(f'<h1 id="{sid}">{inline(text)}</h1>')
            i += 1
            continue
        if line.startswith("### "):
            sub_no += 1
            text = line[4:].strip()
            hid = f"sub-{section_no}-{sub_no}"
            toc.append((2, text, hid))
            body_parts.append(f'<h2 id="{hid}">{inline(text)}</h2>')
            # 定向修正：该节后直接接子标题，补一段章节导语
            if text.startswith("6.2 数据采集功能"):
                body_parts.append(
                    "<p>数据采集采用结构化表单承载，覆盖问卷量表、基础信息、"
                    "病史用药、生活方式与随访事件五类数据，各表单字段与校验规则如下。</p>"
                )
            i += 1
            continue
        if line.startswith("#### "):
            text = line[5:].strip()
            body_parts.append(f"<h3>{inline(text)}</h3>")
            i += 1
            continue
        if line.startswith("|"):
            chunk, i = parse_table(lines, i)
            body_parts.append(chunk)
            continue
        if re.match(r"^\d+\.\s+", line):
            chunk, i = parse_list(lines, i, True)
            body_parts.append(chunk)
            continue
        if line.startswith("- "):
            chunk, i = parse_list(lines, i, False)
            body_parts.append(chunk)
            continue
        body_parts.append(f"<p>{inline(line)}</p>")
        i += 1

    # 目录：一级 li 对应 h1，嵌套 ol 对应 h2
    toc_html = ['<p class="toc-title" style="text-align: var(--align-center)">目录</p>',
                '<ol class="toc-list">']
    current = None
    for level, text, anchor in toc:
        if level == 1:
            if current is not None:
                toc_html.append("</li>")
            current = anchor
            toc_html.append(f'<li><a href="#{anchor}">{inline(text)}</a>')
            toc_html.append('<ol>')
        else:
            toc_html.append(f'<li><a href="#{anchor}">{inline(text)}</a></li>')
    if current is not None:
        toc_html.append("</ol></li>")
    toc_html.append("</ol>")

    summary = (
        "本文档定义男科ED与心脑血管风险预测模型ePRO小程序的功能边界、角色权限、"
        "业务流程与模块交互关系。系统围绕患者数据采集、风险分层反馈、医生随访管理与医患沟通四条主线建设，"
        "覆盖需求梳理至部署上线的完整交付范围，并以最小必要采集、单独同意、权限隔离与全链路审计作为合规基线。"
    )

    css = """
:root {
  --typography-fontFamily-heading: "微软雅黑", "Microsoft YaHei", sans-serif;
  --typography-fontFamily-body: "微软雅黑", "Microsoft YaHei", sans-serif;
  --typography-fontSize-h1: 20pt;
  --typography-fontSize-h2: 15pt;
  --typography-fontSize-h3: 13pt;
  --typography-fontSize-body: 12pt;
  --typography-fontSize-small: 9pt;
  --typography-fontSize-coverTitle: 22pt;
  --typography-fontSize-coverCategory: 14pt;
  --typography-lineHeight-body: 1.6;
  --typography-fontWeight-heading: 700;
  --typography-fontWeight-body: 400;
  --color-primary: #1565C0;
  --color-heading: #1A237E;
  --color-text: #212121;
  --color-textSecondary: #616161;
  --color-divider: #E0E0E0;
  --color-background: #FFFFFF;
  --color-surface: #F5F7FA;
  --color-callout-bg: #EEF4FB;
  --color-white: #FFFFFF;
  --color-table-header: #E8F0FA;
  --spacing-paragraph: 0.75em;
  --spacing-sectionGap: 2em;
  --spacing-xs: 0.3em;
  --spacing-sm: 0.6em;
  --spacing-md: 1em;
  --spacing-lg: 1.5em;
  --spacing-xl: 2em;
  --text-indent: 2em;
  --border-thin: 1px;
  --border-thick: 2px;
  --layout-marginTop: 2.5cm;
  --layout-marginBottom: 2cm;
  --layout-marginLeft: 2.5cm;
  --layout-marginRight: 2.5cm;
  --layout-maxContentWidth: 160mm;
  --align-center: center;
  --align-left: left;
  --align-justify: justify;
  --margin-auto: auto;
  --list-none: none;
  --decoration-none: none;
  --border-collapse: collapse;
  --width-full: 100%;
  --fs-h1: var(--typography-fontSize-h1);
  --fs-h2: var(--typography-fontSize-h2);
  --fs-h3: var(--typography-fontSize-h3);
  --fs-body: var(--typography-fontSize-body);
  --fs-small: var(--typography-fontSize-small);
  --fs-cover-title: var(--typography-fontSize-coverTitle);
  --fs-cover-category: var(--typography-fontSize-coverCategory);
  --ff-heading: var(--typography-fontFamily-heading);
  --ff-body: var(--typography-fontFamily-body);
  --lh-body: var(--typography-lineHeight-body);
  --fw-bold: var(--typography-fontWeight-heading);
  --fw-normal: var(--typography-fontWeight-body);
  --page-content-width: var(--layout-maxContentWidth);
}
@page {
  margin: var(--layout-marginTop) var(--layout-marginRight) var(--layout-marginBottom) var(--layout-marginLeft);
  @bottom-center { content: counter(page); }
}
@page cover { @bottom-center { content: none; } }
section[role="cover"] { page: cover; }
body {
  max-width: var(--page-content-width);
  margin-left: var(--margin-auto);
  margin-right: var(--margin-auto);
  font-family: var(--ff-body);
  font-size: var(--fs-body);
  line-height: var(--lh-body);
  color: var(--color-text);
  background: var(--color-background);
}
.cover-category {
  text-align: var(--align-center);
  font-size: var(--fs-cover-category);
  color: var(--color-primary);
  font-weight: var(--fw-bold);
  margin-top: var(--spacing-xl);
}
.cover-title {
  text-align: var(--align-center);
  font-size: var(--fs-cover-title);
  font-weight: var(--fw-bold);
  color: var(--color-heading);
  line-height: var(--lh-body);
  margin-top: var(--spacing-lg);
}
.cover-subtitle {
  text-align: var(--align-center);
  font-size: var(--fs-body);
  color: var(--color-textSecondary);
  margin-top: var(--spacing-lg);
}
.cover-meta {
  text-align: var(--align-center);
  font-size: var(--fs-small);
  color: var(--color-textSecondary);
  margin-top: var(--spacing-xl);
}
.toc-title {
  text-align: var(--align-center);
  font-size: var(--fs-h1);
  font-weight: var(--fw-bold);
  color: var(--color-heading);
}
.toc-list, .toc-list ol, .toc-list ul { list-style: var(--list-none); }
.toc-list li {
  font-size: var(--fs-body);
  margin-top: var(--spacing-xs);
  line-height: var(--lh-body);
  text-align: var(--align-left);
}
.toc-list a { color: var(--color-text); text-decoration: var(--decoration-none); }
h1 {
  font-family: var(--ff-heading);
  font-size: var(--fs-h1);
  font-weight: var(--fw-bold);
  color: var(--color-white);
  background: var(--color-primary);
  padding: var(--spacing-sm);
  margin-top: var(--spacing-sectionGap);
  margin-bottom: var(--spacing-md);
  line-height: var(--lh-body);
  text-align: var(--align-left);
}
h2 {
  font-family: var(--ff-heading);
  font-size: var(--fs-h2);
  font-weight: var(--fw-bold);
  color: var(--color-heading);
  margin-top: var(--spacing-lg);
  margin-bottom: var(--spacing-sm);
  text-align: var(--align-left);
}
h3 {
  font-family: var(--ff-heading);
  font-size: var(--fs-h3);
  font-weight: var(--fw-bold);
  color: var(--color-primary);
  margin-top: var(--spacing-md);
  margin-bottom: var(--spacing-sm);
  text-align: var(--align-left);
}
p {
  font-size: var(--fs-body);
  text-indent: var(--text-indent);
  line-height: var(--lh-body);
  margin-top: var(--spacing-xs);
  margin-bottom: var(--spacing-paragraph);
  text-align: var(--align-justify);
}
li {
  font-size: var(--fs-body);
  line-height: var(--lh-body);
  margin-top: var(--spacing-xs);
  text-align: var(--align-left);
}
table {
  width: var(--width-full);
  border-collapse: var(--border-collapse);
  margin-top: var(--spacing-md);
  margin-bottom: var(--spacing-md);
}
th {
  border: var(--border-thin) solid var(--color-divider);
  background: var(--color-table-header);
  font-size: var(--fs-small);
  font-weight: var(--fw-bold);
  text-align: var(--align-center);
  padding: var(--spacing-xs);
}
td {
  border: var(--border-thin) solid var(--color-divider);
  font-size: var(--fs-small);
  text-align: var(--align-left);
  padding: var(--spacing-xs);
  line-height: var(--lh-body);
}
.executive-summary {
  border-left: var(--border-thick) solid var(--color-primary);
  background: var(--color-callout-bg);
  padding: var(--spacing-md);
  margin-top: var(--spacing-lg);
  margin-bottom: var(--spacing-lg);
  text-indent: var(--text-indent);
}
strong { font-weight: var(--fw-bold); }
"""

    doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="docx-page-size" content="A4">
<title>{TITLE}</title>
<style>{css}</style>
</head>
<body>
<section role="cover">
  <p class="cover-category" style="text-align: var(--align-center);">产品功能说明文档</p>
  <p class="cover-title" style="text-align: var(--align-center);">男科ED与心脑血管风险预测模型<br>ePRO小程序功能说明文档</p>
  <p class="cover-subtitle" style="text-align: var(--align-center);">面向患者报告结局采集、风险分层与医患协同随访的功能规格说明</p>
  <p class="cover-meta" style="text-align: var(--align-center);">版本 V1.0　|　编制日期：2026年12月</p>
</section>
<section role="cover">
<nav class="doc-toc" aria-label="文档目录">
{chr(10).join(toc_html)}
</nav>
</section>
<section role="body" data-page-restart="1">
<p class="executive-summary">&nbsp;&nbsp;{summary}</p>
{chr(10).join(body_parts)}
</section>
</body>
</html>
"""
    OUT.write_text(doc, encoding="utf-8")
    print(f"html_saved: {OUT}")


if __name__ == "__main__":
    main()
