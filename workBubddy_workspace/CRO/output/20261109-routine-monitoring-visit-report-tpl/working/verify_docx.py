# -*- coding: utf-8 -*-
"""交付前对 .docx 做一次只读结构核验。"""
import json
import re
import zipfile
from pathlib import Path

P = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-routine-monitoring-visit-report-tpl\stage3\常规监查访视报告模板.docx")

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
    "has_cover_title": "常规监查访视报告" in text,
    "has_toc_heading": "目" in text and "录" in text,
    "key_sections": {k: (k in text) for k in [
        "报告控制与访视基本信息", "监查依据、范围与方法", "上期行动项与遗留问题闭环",
        "中心状态与入组进展", "源数据核查与数据质量", "试验用药品、样本与设施",
        "必备文件、人员与安全性", "本次发现、分级与 CAPA",
        "结论、中心风险评估与需申办方事项", "签署、分发与适用边界",
        "附录 A", "附录 B", "附录 C", "附录 D",
    ]},
    "text_chars": len(text),
}
print(json.dumps(checks, ensure_ascii=False, indent=2))
