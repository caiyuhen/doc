# -*- coding: utf-8 -*-
"""doc-formatter (Stage 2): Markdown -> 单个完整 HTML（遵循 doc-formatter §2.5 硬约束）。
SimSun 为 font-family 首项；正文 12pt + text-indent:2em；h1~h3 语义标题；
表格带边框；无 @page（不要求页眉页脚/页码/封面，走 no-preflight 快通道）。"""
import re, os

SRC = r"D:/d/workBubddy_workspace/法务/output/tpl-05fed5281f19/stage1/final_draft.md"
OUT = r"D:/d/workBubddy_workspace/法务/output/tpl-05fed5281f19/stage2/formatted-交付物模板包.html"

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return s

def parse_table(lines):
    # lines: header, separator, rows; each starts/ends with |
    def cells(line):
        line = line.strip()
        if line.startswith("|"): line = line[1:]
        if line.endswith("|"): line = line[:-1]
        return [c.strip() for c in line.split("|")]
    head = cells(lines[0])
    rows = [cells(l) for l in lines[2:]]
    html = ['<table class="tpl-table">', "<thead><tr>"]
    for c in head:
        html.append("<th>%s</th>" % inline(c))
    html.append("</tr></thead><tbody>")
    for r in rows:
        html.append("<tr>")
        for c in r:
            html.append("<td>%s</td>" % inline(c))
        html.append("</tr>")
    html.append("</tbody></table>")
    return "\n".join(html)

def is_sep(line):
    return bool(re.match(r"^\s*\|?[\s:\-\|]+\|?\s*$", line)) and "-" in line

def convert(md):
    out = []
    i = 0
    lines = md.split("\n")
    n = len(lines)
    note_buf = []
    while i < n:
        line = lines[i]
        if line.strip() == "":
            if note_buf:
                out.append('<p class="note">%s</p>' % inline(" ".join(note_buf)))
                note_buf = []
            i += 1
            continue
        if line.lstrip().startswith(">"):
            note_buf.append(line.lstrip()[1:].strip())
            i += 1
            continue
        if note_buf:
            out.append('<p class="note">%s</p>' % inline(" ".join(note_buf)))
            note_buf = []
        if line.strip() == "---":
            out.append('<hr/>')
            i += 1
            continue
        if line.startswith("# "):
            out.append("<h1>%s</h1>" % inline(line[2:].strip()))
            i += 1
            continue
        if line.startswith("## "):
            out.append("<h2>%s</h2>" % inline(line[3:].strip()))
            i += 1
            continue
        if line.startswith("### "):
            out.append("<h3>%s</h3>" % inline(line[4:].strip()))
            i += 1
            continue
        if line.strip().startswith("|"):
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                tbl.append(lines[i])
                i += 1
            # drop trailing separator handling: keep header + rows after sep
            if len(tbl) >= 2 and is_sep(tbl[1]):
                tbl = [tbl[0]] + tbl[2:]
            out.append(parse_table(tbl))
            continue
        # normal paragraph
        out.append("<p>%s</p>" % inline(line.strip()))
        i += 1
    if note_buf:
        out.append('<p class="note">%s</p>' % inline(" ".join(note_buf)))
    return "\n".join(out)

CSS = """
  * { box-sizing: border-box; }
  body { font-family: "SimSun", "宋体", serif; font-size: 12pt; color: #1a1a1a; }
  h1 { font-family: "SimHei", "黑体", sans-serif; font-size: 20pt; text-align: center;
       font-weight: bold; margin: 18px 0 12px; }
  h2 { font-family: "SimHei", "黑体", sans-serif; font-size: 15pt; font-weight: bold;
       margin: 20px 0 8px; padding-bottom: 4px; border-bottom: 2px solid #1f4e79; color: #1f4e79; }
  h3 { font-family: "SimHei", "黑体", sans-serif; font-size: 13pt; font-weight: bold;
       margin: 14px 0 6px; color: #222; }
  p { text-indent: 2em; line-height: 1.7; margin: 6px 0; }
  p.note { text-indent: 0; background: #f3f6fb; border-left: 4px solid #1f4e79;
           padding: 8px 12px; margin: 8px 0; font-size: 10.5pt; color: #333; line-height: 1.6; }
  hr { border: none; border-top: 1px solid #bbb; margin: 14px 0; }
  table.tpl-table { border-collapse: collapse; width: 100%; margin: 8px 0 12px;
                    font-size: 10.5pt; text-indent: 0; }
  table.tpl-table th, table.tpl-table td { border: 1px solid #555; padding: 5px 8px;
                    vertical-align: top; text-align: left; }
  table.tpl-table th { background: #e8eef6; font-weight: bold; font-family: "SimHei","黑体",sans-serif; }
"""

def main():
    md = open(SRC, encoding="utf-8").read()
    body = convert(md)
    html = ("<!DOCTYPE html><html lang=\"zh-CN\"><head><meta charset=\"utf-8\">"
            "<style>%s</style></head><body>\n%s\n</body></html>" % (CSS, body))
    open(OUT, "w", encoding="utf-8").write(html)
    print("WROTE", OUT, "bytes=", len(html.encode("utf-8")))

if __name__ == "__main__":
    main()
