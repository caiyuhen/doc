# -*- coding: utf-8 -*-
"""交付前对 .docx 做一次只读结构核验。"""
import json
import re
import zipfile
from pathlib import Path

P = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-project-document-retention-register-tpl\stage3\项目文档留存台账模板.docx")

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
    "has_cover_title": "项目文档留存台账" in text,
    "has_toc_heading": "目" in text and "录" in text,
    "key_sections": {k: (k in text) for k in [
        "台账控制与文件定位", "依据、职责与期限原则", "留存对象分类与编码",
        "保存期限与起算点规则", "留存台账主表", "留存期间的可用性与维护",
        "冻结、到期复核与处置判定", "销毁授权、执行与证明",
        "合规核查、偏差与 CAPA", "台账维护、签署与适用边界",
        "附录 A", "附录 B", "附录 C", "附录 D",
    ]},
    "text_chars": len(text),
}
print(json.dumps(checks, ensure_ascii=False, indent=2))
