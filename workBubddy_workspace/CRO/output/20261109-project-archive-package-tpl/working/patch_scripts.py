# -*- coding: utf-8 -*-
"""把验证过的排版/核验/转换脚本改造为「项目完整电子文档归档包」专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-project-archive-package-tpl\working")

HTML_REPL = [
    ("把中心调研报告模板的 Markdown 稿件", "把项目完整电子文档归档包模板的 Markdown 稿件"),
    ("20261109-site-feasibility-tpl", "20261109-project-archive-package-tpl"),
    ("formatted-中心调研报告模板.html", "formatted-项目完整电子文档归档包模板.html"),
    ('"临床试验中心调研报告（模板）"', '"项目完整电子文档归档包（模板）"'),
    ('"business-modern / clinical-compliance"', '"business-modern / clinical-archive-package"'),
    ('"genre": "business-report"', '"genre": "archive-package-specification"'),
    ("CLINICAL OPERATIONS · SITE FEASIBILITY",
     "CLINICAL OPERATIONS · DOCUMENT CONTROL / ARCHIVE PACKAGE"),
    ("中心筛选 · 可行性评估 · 立项决策用标准记录模板",
     "目录结构与清单闭合 · 逐文件完整性与可读性验证 · 封存冻结与移交签署"),
    ("本文件为受控模板，填写后即为研究源文件之一。",
     "本文件为归档包总控与移交凭证，逐文件校验并封存后方可判生效。"),
    ("所有估算须注明数据来源、统计区间与估算依据。",
     "清单与实体须闭合，哈希须可复算；禁止手工调平与封存后改动。"),
    ("未经复核的结论不构成中心遴选或监管申报承诺。",
     "本模板不含真实姓名、签名、日期或哈希值，不得作为已签署归档凭证归档。"),
    # 宽表自适应：8+ 列表格自动缩小字号与内边距
    ("            rows = val\n            out.append(\n                '<table style=\"width:100%;border-collapse:collapse;'",
     "            rows = val\n            ncols = max(len(r) for r in rows)\n"
     "            fs = \"8.5pt\" if ncols >= 8 else (\"9pt\" if ncols >= 6 else \"10pt\")\n"
     "            pad = \"3pt 4pt\" if ncols >= 8 else \"4pt 6pt\"\n"
     "            out.append(\n                '<table style=\"width:100%;border-collapse:collapse;'"),
    ('f\'<th style="font-family:{FF_BODY};font-size:10pt;\'',
     'f\'<th style="font-family:{FF_BODY};font-size:{fs};\''),
    ('f\'<td style="font-family:{FF_BODY};font-size:10pt;\'',
     'f\'<td style="font-family:{FF_BODY};font-size:{fs};\''),
    ('padding:4pt 6pt;">', 'padding:{pad};">'),
    ('padding:4pt 6pt;">', 'padding:{pad};">'),
]

VERIFY_REPL = [
    ("20261109-site-feasibility-tpl\\stage3\\中心调研报告模板.docx",
     "20261109-project-archive-package-tpl\\stage3\\项目完整电子文档归档包模板.docx"),
    ('"has_cover_title": "临床试验中心调研报告" in text,',
     '"has_cover_title": "项目完整电子文档归档包" in text,'),
    ('''        "文档控制", "项目与调研基本信息", "伦理委员会与立项", "病源与入组可行性",
        "设施、设备与检验能力", "数据管理与质量保障", "风险评估与缓解措施",
        "调研结论与中心分级", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "归档包控制与文件定位", "依据、职责与权限", "归档包结构与目录规范",
        "完整性与清单闭合核验", "可读性、脱敏与长期保存验证", "介质、备份与载体管理",
        "封存冻结与再开启", "移交、接收与归档入库", "合规核查、偏差与例外",
        "维护、签署与适用边界", "附录 A", "附录 B", "附录 C", "附录 D",'''),
    # 修正 <w:t[^>]*> 误匹配 <w:tbl> 导致 text_chars 虚高
    ("<w:t[^>]*>", "<w:t(?:\\s[^>]*)?>"),
]

CHECK_REPL = [
    ("20261109-closeout-ip-return-receipt-tpl", "20261109-project-archive-package-tpl"),
    ('"关闭中心药品返还回执模板.docx"', '"项目完整电子文档归档包模板.docx"'),
    ('"formatted-关闭中心药品返还回执模板.html"',
     '"formatted-项目完整电子文档归档包模板.html"'),
    ('"has_cover_title": "关闭中心药品返还回执" in text,',
     '"has_cover_title": "项目完整电子文档归档包" in text,'),
]

CONVERT_REPL = [
    ("20261109-project-controlled-document-list-tpl", "20261109-project-archive-package-tpl"),
    ("formatted-项目受控文件清单模板.html", "formatted-项目完整电子文档归档包模板.html"),
    ("项目受控文件清单模板.docx", "项目完整电子文档归档包模板.docx"),
]


def patch(filename, pairs):
    p = BASE / filename
    s = p.read_text(encoding="utf-8")
    missing = []
    for old, new in pairs:
        if old not in s:
            missing.append(old[:70])
            continue
        s = s.replace(old, new, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{filename}: applied={len(pairs) - len(missing)}, missing={missing}")


patch("md2html.py", HTML_REPL)
patch("verify_docx.py", VERIFY_REPL)
patch("final_check.py", CHECK_REPL)
patch("convert_long.py", CONVERT_REPL)
