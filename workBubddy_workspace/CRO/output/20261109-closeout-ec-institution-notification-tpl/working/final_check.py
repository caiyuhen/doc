# -*- coding: utf-8 -*-
"""交付前只读复核：Word 结构、正文完整性、填写位、宽表字号、源稿规模。"""
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-closeout-ec-institution-notification-tpl")
DOCX = BASE / "stage3" / "关闭中心伦理机构试验结束通知回执模板.docx"
HTML = BASE / "stage2" / "formatted-关闭中心伦理机构试验结束通知回执模板.html"
MD = BASE / "stage1" / "final_draft.md"

with zipfile.ZipFile(DOCX) as z:
    names = z.namelist()
    doc = z.read("word/document.xml").decode("utf-8")
    footers = [n for n in names if n.startswith("word/footer")]
    headers = [n for n in names if n.startswith("word/header")]
    footer_text = "".join(z.read(n).decode("utf-8") for n in footers)
    settings = z.read("word/settings.xml").decode("utf-8") if "word/settings.xml" in names else ""

ET.fromstring(doc)
text = "".join(re.findall(r"<w:t(?:\s[^>]*)?>(.*?)</w:t>", doc, re.S))
ph = "\u3014\u586b\u5199\u3015"

html = HTML.read_text(encoding="utf-8")
lines = MD.read_text(encoding="utf-8").splitlines()

out = {
    "size_bytes": DOCX.stat().st_size,
    "xml_wellformed": True,
    "tables": doc.count("<w:tbl>"),
    "paragraphs": doc.count("<w:p "),
    "sections": doc.count("<w:sectPr"),
    "footer_files": footers,
    "header_files": headers,
    "page_field": "PAGE" in footer_text,
    "update_fields": "updateFields" in settings,
    "has_toc_field": "TOC" in doc or "PAGEREF" in doc,
    "has_cover_title": "关闭中心药品返还回执" in text,
    "text_chars": len(text),
    "fill_slots": text.count(ph),
    "opening": text[:80],
    "closing": text[-80:],
    "source": {
        "table_rows": sum(1 for l in lines if l.startswith("| ")),
        "h1": sum(1 for l in lines if l.startswith("## ")),
        "h2": sum(1 for l in lines if l.startswith("### ")),
        "lines": len(lines),
    },
    "wide_table_font": {
        "8.5pt_cells": html.count("font-size:8.5pt"),
        "9pt_cells": html.count("font-size:9pt"),
        "10pt_cells": html.count("font-size:10pt"),
    },
}
print(json.dumps(out, ensure_ascii=False, indent=2))
