# -*- coding: utf-8 -*-
"""交付前对 .docx 做一次只读结构核验。"""
import json
import re
import zipfile
from pathlib import Path

P = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-siv-delegation-log-tpl\stage3\启动访视人员授权表模板.docx")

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
    "has_cover_title": "启动访视 · 人员授权表" in text,
    "has_toc_heading": "目" in text and "录" in text,
    "key_sections": {k: (k in text) for k in [
        "文件控制与签署完成状态", "授权前资格确认", "职责定义与授权边界",
        "人员授权分工表（签署主表）", "签名、姓名缩写登记与签署页",
        "授权变更、终止与重新签署", "签署完成核查、归档与分发", "补签、更正与偏差处理",
        "附录 A", "附录 B", "附录 C", "附录 D",
    ]},
    "text_chars": len(text),
}
print(json.dumps(checks, ensure_ascii=False, indent=2))
