# -*- coding: utf-8 -*-
"""把图形化流程图以 base64 内嵌到两份 SOP 的第四章标题之后（表格泳道图之前）。
生成新的 formatted-*.html（覆盖 stage2 原文件），随后重新转 docx。"""
import base64, re
from pathlib import Path

ROOT = Path(r"D:\d\workBubddy_workspace\CRO\output\20261130-ssu-enrollment-sop")
W = ROOT / "working"

DOCS = [
    dict(slug="01-SSU-SOP", title="SSU中心启动标准操作规程", png="flow_ssu_crop.png",
         cap="图 4-1　SSU 中心启动流程泳道图（角色 × 步骤，含启动放行决策）"),
    dict(slug="03-Enrollment-SOP", title="受试者入组标准操作规程", png="flow_enroll_crop.png",
         cap="图 4-1　受试者入组流程泳道图（角色 × 步骤，含入排判定分支）"),
]

def b64(png):
    return base64.b64encode(Path(png).read_bytes()).decode()

for d in DOCS:
    htmlp = ROOT / "docs" / d["slug"] / "stage2" / f"formatted-{d['title']}.html"
    s = htmlp.read_text(encoding="utf-8")
    # 防重复注入
    if "flowchart-embedded" in s:
        print(d["slug"], "already injected, skip")
        continue
    img = (f'<div id="flowchart-embedded" style="margin:10pt 0 6pt 0;text-align:center;">'
           f'<img src="data:image/png;base64,{b64(W/d["png"])}" '
           f'style="width:15cm;max-width:100%;border:1px solid #B9C6D6;"/>'
           f'</div>'
           f'<p style="font-size:9pt;color:#6b7280;text-align:center;margin:0 0 10pt 0;">{d["cap"]}</p>')
    # 在 id="section-4" 的 h1 结束标签之后插入
    pat = re.compile(r'(<h1[^>]*id="section-4"[^>]*>.*?</h1>)', re.S)
    m = pat.search(s)
    if not m:
        print(d["slug"], "SECTION4 NOT FOUND"); continue
    s = s[:m.end()] + "\n" + img + "\n" + s[m.end():]
    htmlp.write_text(s, encoding="utf-8")
    print(d["slug"], f"injected flowchart, html size={len(s)//1024}KB")
