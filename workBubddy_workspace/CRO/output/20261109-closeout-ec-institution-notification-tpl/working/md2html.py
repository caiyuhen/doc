# -*- coding: utf-8 -*-
"""把关闭中心伦理／机构试验结束通知回执模板的 Markdown 稿件排成符合 html-to-doc 契约的单文件 HTML。"""
import html
import json
import re
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-closeout-ec-institution-notification-tpl")
MD = BASE / "stage1" / "final_draft.md"
OUT = BASE / "stage2" / "formatted-关闭中心伦理机构试验结束通知回执模板.html"
TOKENS = BASE / "stage2" / "design_tokens.json"

FF_BODY = '"SimSun", 宋体, serif'
FF_HEAD = '"SimHei", 黑体, sans-serif'
PRIMARY = "#1F3A5F"
ACCENT = "#2C5282"
MUTED = "#5A6675"
BORDER = "#B9C6D6"
HEAD_BG = "#E8EEF5"
NOTE_BG = "#F3F6FA"
PLACEHOLDER = "#98A3B2"


def esc(text):
    return html.escape(text, quote=False)


def inline(text):
    """行内标记：转义 → 加粗 → 填写占位符浅灰。"""
    s = esc(text)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = s.replace("〔填写〕", f'<span style="color:{PLACEHOLDER}">〔填写〕</span>')
    return s


def parse(md):
    lines = md.splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue
        if line.startswith("| "):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                raw = lines[i].strip()
                cells = [c.strip() for c in raw.strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c or "-") for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                blocks.append(("table", rows))
            continue
        if line.startswith("### "):
            blocks.append(("h2", line[4:].strip()))
            i += 1
            continue
        if line.startswith("## "):
            blocks.append(("h1", line[3:].strip()))
            i += 1
            continue
        if line.startswith("# "):
            blocks.append(("title", line[2:].strip()))
            i += 1
            continue
        if line.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            blocks.append(("quote", " ".join(buf)))
            continue
        if re.match(r"^\d+\. ", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i].strip()):
                items.append(re.sub(r"^\d+\. ", "", lines[i].strip()))
                i += 1
            blocks.append(("ol", items))
            continue
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:])
                i += 1
            blocks.append(("ul", items))
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(
            r"^(#|\||>|-\s|\d+\.\s)", lines[i].strip()
        ):
            buf.append(lines[i].strip())
            i += 1
        blocks.append(("p", " ".join(buf)))
    return blocks


def build_toc(blocks):
    """一级 li 对应 h1，嵌套 ol 对应 h2；锚点与标题 id 严格一一对应。"""
    chapters = []
    for kind, val in blocks:
        if kind == "h1":
            chapters.append((val, []))
        elif kind == "h2" and chapters:
            chapters[-1][1].append(val)
    out = ['<ol class="toc-list">']
    for ci, (title, subs) in enumerate(chapters, 1):
        out.append(f'<li><a href="#section-{ci}">{esc(title)}</a>')
        if subs:
            out.append("<ol>")
            for si, sub in enumerate(subs, 1):
                out.append(f'<li><a href="#section-{ci}-{si}">{esc(sub)}</a></li>')
            out.append("</ol>")
        out.append("</li>")
    out.append("</ol>")
    return "\n".join(out), chapters


def render_body(blocks):
    out = []
    n = 0
    sub = 0
    for kind, val in blocks:
        if kind == "title":
            continue
        if kind == "h1":
            n += 1
            sub = 0
            out.append(
                f'<h1 id="section-{n}" style="font-family:{FF_HEAD};font-size:15pt;'
                f'font-weight:bold;color:#FFFFFF;background-color:{PRIMARY};'
                f'text-indent:0;text-align:left;padding:6pt 10pt;'
                f'margin-top:18pt;margin-bottom:10pt;">{inline(val)}</h1>'
            )
        elif kind == "h2":
            sub += 1
            out.append(
                f'<h2 id="section-{n}-{sub}" style="font-family:{FF_HEAD};font-size:12.5pt;'
                f'font-weight:bold;color:{ACCENT};text-indent:0;text-align:left;'
                f'border-left:3px solid {ACCENT};padding-left:8pt;'
                f'margin-top:12pt;margin-bottom:6pt;">{inline(val)}</h2>'
            )
        elif kind == "p":
            out.append(
                f'<p style="font-family:{FF_BODY};font-size:12pt;color:#000000;'
                f'text-indent:2em;text-align:left;line-height:1.6;'
                f'margin-bottom:6pt;">{inline(val)}</p>'
            )
        elif kind == "quote":
            out.append(
                f'<p style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};'
                f'text-indent:0;text-align:left;line-height:1.5;'
                f'border-left:3px solid {ACCENT};background-color:{NOTE_BG};'
                f'padding:6pt 8pt;margin-bottom:8pt;">&nbsp;&nbsp;{inline(val)}</p>'
            )
        elif kind in ("ul", "ol"):
            tag = "ul" if kind == "ul" else "ol"
            out.append(f'<{tag} style="margin-bottom:8pt;padding-left:2em;">')
            for it in val:
                out.append(
                    f'<li style="font-family:{FF_BODY};font-size:12pt;color:#000000;'
                    f'text-indent:0;text-align:left;line-height:1.6;'
                    f'margin-bottom:3pt;">{inline(it)}</li>'
                )
            out.append(f"</{tag}>")
        elif kind == "table":
            rows = val
            ncols = max(len(r) for r in rows)
            fs = "8.5pt" if ncols >= 8 else ("9pt" if ncols >= 6 else "10pt")
            pad = "3pt 4pt" if ncols >= 8 else "4pt 6pt"
            out.append(
                '<table style="width:100%;border-collapse:collapse;'
                'margin-top:4pt;margin-bottom:10pt;">'
            )
            for ri, row in enumerate(rows):
                out.append("<tr>")
                for cell in row:
                    if ri == 0:
                        out.append(
                            f'<th style="font-family:{FF_BODY};font-size:{fs};'
                            f'font-weight:bold;color:{PRIMARY};text-indent:0;'
                            f'text-align:left;line-height:1.4;'
                            f'background-color:{HEAD_BG};'
                            f'border:1px solid {BORDER};padding:{pad};">'
                            f'{inline(cell)}</th>'
                        )
                    else:
                        out.append(
                            f'<td style="font-family:{FF_BODY};font-size:{fs};'
                            f'color:#000000;text-indent:0;text-align:left;'
                            f'line-height:1.4;border:1px solid {BORDER};'
                            f'padding:{pad};">{inline(cell) if cell else "&nbsp;"}</td>'
                        )
                out.append("</tr>")
            out.append("</table>")
    return "\n".join(out)


CSS = f"""
@page {{
  @bottom-center {{ content: "第 " counter(page) " 页"; }}
}}
@page cover {{
  @bottom-center {{ content: none; }}
}}
section[role="cover"] {{ page: cover; }}
:root {{
  --ff-body: {FF_BODY};
  --ff-heading: {FF_HEAD};
  --fs-body: 12pt;
  --fs-small: 10pt;
  --color-primary: {PRIMARY};
  --color-accent: {ACCENT};
  --color-muted: {MUTED};
  --color-border: {BORDER};
  --color-head-bg: {HEAD_BG};
  --page-content-width: 15.6cm;
}}
body {{
  max-width: var(--page-content-width);
  margin-left: auto;
  margin-right: auto;
  font-family: var(--ff-body);
  font-size: var(--fs-body);
  line-height: 1.6;
  color: #000000;
}}
.toc-title {{
  font-family: var(--ff-heading);
  font-size: 18pt;
  font-weight: bold;
  color: var(--color-primary);
  text-align: center;
  text-indent: 0;
  margin-bottom: 14pt;
}}
.toc-list, .toc-list ol, .toc-list ul {{
  list-style: none;
  list-style-type: none;
  padding-left: 1.2em;
}}
.toc-list li {{
  font-family: var(--ff-body);
  font-size: 11pt;
  text-indent: 0;
  text-align: left;
  line-height: 1.7;
  margin-bottom: 2pt;
}}
.toc-list ol li {{ font-size: 10pt; color: var(--color-muted); }}
.toc-list a {{ color: var(--color-primary); text-decoration: none; }}
.cover-kicker {{
  font-family: var(--ff-heading);
  font-size: 11pt;
  font-weight: bold;
  color: var(--color-accent);
  text-align: center;
  text-indent: 0;
  letter-spacing: 0.1em;
  margin-top: 120pt;
  margin-bottom: 26pt;
}}
.cover-title {{
  font-family: var(--ff-heading);
  font-size: 30pt;
  font-weight: bold;
  color: var(--color-primary);
  text-align: center;
  text-indent: 0;
  line-height: 1.4;
  margin-bottom: 14pt;
}}
.cover-subtitle {{
  font-family: var(--ff-body);
  font-size: 13pt;
  color: var(--color-muted);
  text-align: center;
  text-indent: 0;
  margin-bottom: 54pt;
}}
.cover-note {{
  font-family: var(--ff-body);
  font-size: 10.5pt;
  color: var(--color-muted);
  text-align: center;
  text-indent: 0;
  line-height: 1.7;
  margin-bottom: 6pt;
}}
.cover-meta {{
  font-family: var(--ff-body);
  font-size: 10.5pt;
  color: var(--color-muted);
  text-align: center;
  text-indent: 0;
  line-height: 1.9;
  margin-top: 40pt;
}}
.src-note {{
  font-family: var(--ff-body);
  font-size: 10pt;
  color: var(--color-muted);
  text-indent: 0;
}}
"""


def main():
    md = MD.read_text(encoding="utf-8")
    blocks = parse(md)
    title = next((v for k, v in blocks if k == "title"), "关闭中心伦理／机构试验结束通知回执（模板）")
    toc_html, _ = build_toc(blocks)
    body_html = render_body(blocks)

    TOKENS.write_text(
        json.dumps(
            {
                "theme_name": "business-modern / clinical-closeout-notification",
                "genre": "controlled-end-of-trial-receipt",
                "typography": {
                    "fontFamily": {"body": "SimSun", "heading": "SimHei"},
                    "fontSize": {"h1": "15pt", "h2": "12.5pt", "body": "12pt", "small": "10pt"},
                    "lineHeight": {"body": 1.6},
                },
                "color": {
                    "primary": PRIMARY,
                    "accent": ACCENT,
                    "muted": MUTED,
                    "border": BORDER,
                    "headBg": HEAD_BG,
                    "noteBg": NOTE_BG,
                },
                "layout": {"pageSize": "A4", "contentWidth": "15.6cm"},
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    doc = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="docx-page-size" content="A4">
<title>{esc(title)}</title>
<style>{CSS}</style>
</head>
<body>
<section role="cover">
  <p class="cover-kicker" style="font-family:{FF_HEAD};font-size:11pt;font-weight:bold;color:{ACCENT};text-align:center;text-indent:0;letter-spacing:0.1em;margin-top:120pt;margin-bottom:26pt;">CLINICAL OPERATIONS · CLOSE-OUT / EC & INSTITUTION RECEIPT</p>
  <p class="cover-title" style="font-family:{FF_HEAD};font-size:30pt;font-weight:bold;color:{PRIMARY};text-align:center;text-indent:0;line-height:1.4;margin-bottom:14pt;">{esc(title)}</p>
  <p class="cover-subtitle" style="font-family:{FF_BODY};font-size:13pt;color:{MUTED};text-align:center;text-indent:0;margin-bottom:54pt;">试验结束通知递交 · 伦理与机构双通道独立回执 · 关中心门槛标准模板</p>
  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">本文件为伦理委员会与机构各自出具、共同归档的试验结束通知接收回执。</p>
  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">回执仅证明收到通知及材料，不含任何审查批准或验收结论。</p>
  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">两通道须独立签署，任一方代签或出现越权表述，本回执均不生效。
  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">本模板不含任何真实姓名、签名、盖章或日期，不得作为已签署回执归档。</p></p>
  <p class="cover-meta" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:40pt;margin-bottom:2pt;">文件编号：〔填写〕　　版本：V1.0</p>
  <p class="cover-meta" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:0;margin-bottom:2pt;">生效日期：〔填写〕　　保密级别：内部 / 保密</p>
  <p class="cover-meta" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:0;">编制部门：〔填写〕　　适用项目：〔填写，或写"通用"〕</p>
</section>
<section role="cover">
  <nav class="doc-toc" aria-label="文档目录">
    <p class="toc-title" style="font-family:{FF_HEAD};font-size:18pt;font-weight:bold;color:{PRIMARY};text-align:center;text-indent:0;margin-bottom:14pt;">目　录</p>
{toc_html}
  </nav>
</section>
<section role="body" data-page-restart="1">
{body_html}
</section>
</body>
</html>
"""
    OUT.write_text(doc, encoding="utf-8")
    print(json.dumps({"html": str(OUT), "blocks": len(blocks), "bytes": len(doc.encode("utf-8"))}, ensure_ascii=False))


if __name__ == "__main__":
    main()
