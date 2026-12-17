# -*- coding: utf-8 -*-
"""交付前对 .docx 做一次只读结构核验。"""
import json
import re
import zipfile
from pathlib import Path

P = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-closeout-ip-return-receipt-tpl\stage3\关闭中心药品返还回执模板.docx")

with zipfile.ZipFile(P) as z:
    names = z.namelist()
    doc = z.read("word/document.xml").decode("utf-8")
    footers = [n for n in names if n.startswith("word/footer")]
    headers = [n for n in names if n.startswith("word/header")]
    footer_text = "".join(z.read(n).decode("utf-8") for n in footers)
    settings = z.read("word/settings.xml").decode("utf-8") if "word/settings.xml" in names else ""

text = "".join(re.findall(r"<w:t(?:\s[^>]*)?>(.*?)</w:t>", doc, re.S))
checks = {
    "size_bytes": P.stat().st_size,
    "tables": doc.count("<w:tbl>"),
    "paragraphs": doc.count("<w:p "),
    "sections": doc.count("<w:sectPr"),
    "footer_files": footers,
    "header_files": headers,
    "page_field": "PAGE" in footer_text,
    "update_fields": "updateFields" in settings,
    "has_toc_field": "TOC" in doc or "PAGEREF" in doc,
    "has_cover_title": "关闭中心药品返还回执" in text,
    "has_toc_heading": "目" in text and "录" in text,
    "key_sections": {k: (k in text) for k in [
        "回执控制与基本信息", "依据、职责与盲态", "返还前药品计数闭合",
        "返还实物、包装与随箱文件", "存储条件、温控与运输交接",
        "接收方验收与入库", "差异、偏差与未返还处置",
        "关中心放行关联与禁止事项", "双方签署与分发", "附件、归档与适用边界",
        "附录 A", "附录 B", "附录 C", "附录 D",
    ]},
    "text_chars": len(text),
}
print(json.dumps(checks, ensure_ascii=False, indent=2))
