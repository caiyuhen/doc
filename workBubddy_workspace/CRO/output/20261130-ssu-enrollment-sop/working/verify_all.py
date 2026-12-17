# -*- coding: utf-8 -*-
"""批量只读核验：XML 完整性、三节结构、目录域/页码域、表格、填写位、关键词。"""
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

from config import DOCS, ROOT

ROOT = Path(ROOT)
results = []
for cfg in DOCS:
    base = ROOT / "docs" / cfg["folder"]
    docx = base / "stage3" / f"{cfg['title']}.docx"
    html = base / "stage2" / f"formatted-{cfg['title']}.html"
    md = base / "stage1" / "final_draft.md"
    if not docx.exists():
        results.append({"slug": cfg["slug"], "error": "missing docx"})
        continue
    try:
        with zipfile.ZipFile(docx) as z:
            names = z.namelist()
            xml = z.read("word/document.xml").decode("utf-8")
            footers = [n for n in names if n.startswith("word/footer")]
            footer_text = "".join(z.read(n).decode("utf-8") for n in footers)
            settings = z.read("word/settings.xml").decode("utf-8") if "word/settings.xml" in names else ""
        ET.fromstring(xml)
        text = "".join(re.findall(r"<w:t(?:\s[^>]*)?>(.*?)</w:t>", xml, re.S))
        md_lines = md.read_text(encoding="utf-8").splitlines() if md.exists() else []
        html_txt = html.read_text(encoding="utf-8") if html.exists() else ""
        results.append({
            "slug": cfg["slug"],
            "title": cfg["title"],
            "size": docx.stat().st_size,
            "xml_ok": True,
            "tables": xml.count("<w:tbl>"),
            "sections": xml.count("<w:sectPr"),
            "toc": ("TOC" in xml or "PAGEREF" in xml),
            "page_field": "PAGE" in footer_text,
            "update_fields": "updateFields" in settings,
            "has_title": cfg["title"] in text,
            "ivrs": text.count("IVRS"),
            "iwrs": text.count("IWRS"),
            "fill_slots": text.count("〔填写〕"),
            "text_chars": len(text),
            "md_h1": sum(1 for l in md_lines if l.startswith("## ")),
            "html_bytes": len(html_txt.encode("utf-8")),
            "tail_ok": "判断" in text[-120:] or "归档" in text[-120:] or "确认" in text[-120:] or "填写" in text[-120:] or len(text) > 200,
        })
    except Exception as e:
        results.append({"slug": cfg["slug"], "error": str(e)[:200]})

print(json.dumps(results, ensure_ascii=False, indent=2))
print("TOTAL:", len(results), "OK:", sum(1 for r in results if r.get("xml_ok")))
