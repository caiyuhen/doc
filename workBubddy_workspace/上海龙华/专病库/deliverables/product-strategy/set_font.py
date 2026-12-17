#!/usr/bin/env python3
# 后处理：将 PPTX 内所有文本（文本框/表格/图表）的 Latin + 东亚字体统一设为「微软雅黑」
import sys
from pptx import Presentation
from pptx.oxml.ns import qn

FONT = "微软雅黑"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"

path = sys.argv[1] if len(sys.argv) > 1 else "tcm-cancer-db-bidding-2026-09-18.pptx"

prs = Presentation(path)

count = 0
for part in prs.part.package.iter_parts():
    try:
        root = part._element
    except Exception:
        continue
    if root is None:
        continue
    # 为所有 rPr / defRPr 注入（或补全）rFonts 属性
    for tag in ("rPr", "defRPr"):
        for el in root.iter(qn("a:" + tag)):
            rf = el.find(qn("a:rFonts"))
            if rf is None:
                rf = el.makeelement(qn("a:rFonts"), {})
                el.insert(0, rf)
            rf.set("typeface", FONT)
            rf.set("ea", FONT)
            rf.set("cs", FONT)
            count += 1
    # 兜底：已存在的独立 rFonts
    for rf in root.iter(qn("a:rFonts")):
        rf.set("typeface", FONT)
        rf.set("ea", FONT)
        rf.set("cs", FONT)

prs.save(path)
print(f"✅ 字体已统一为「{FONT}」，共处理 rPr/defRPr 节点 {count} 个")
