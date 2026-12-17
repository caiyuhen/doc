# -*- coding: utf-8 -*-
"""把验证过的排版/核验/转换脚本改造为「项目文档版本规则说明」专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-project-version-rules-tpl\working")

HTML_REPL = [
    ("把中心调研报告模板的 Markdown 稿件", "把项目文档版本规则说明模板的 Markdown 稿件"),
    ("20261109-site-feasibility-tpl", "20261109-project-version-rules-tpl"),
    ("formatted-中心调研报告模板.html", "formatted-项目文档版本规则说明模板.html"),
    ('"临床试验中心调研报告（模板）"', '"项目文档版本规则说明（模板）"'),
    ('"business-modern / clinical-compliance"', '"business-modern / clinical-version-control"'),
    ('"genre": "business-report"', '"genre": "version-rules-specification"'),
    ("CLINICAL OPERATIONS · SITE FEASIBILITY",
     "CLINICAL OPERATIONS · DOCUMENT CONTROL / VERSION RULES"),
    ("中心筛选 · 可行性评估 · 立项决策用标准记录模板",
     "编号结构与版本状态机 · 升版判定口径 · 生效时序与旧版处置规则"),
    ("本文件为受控模板，填写后即为研究源文件之一。",
     "本文件为项目文档版本编号与升版判定的唯一规则口径，自指适用。"),
    ("所有估算须注明数据来源、统计区间与估算依据。",
     "同一编号仅允许一个当前生效版本；重大变更必须升主版本，不得以小改或勘误稀释。"),
    ("未经复核的结论不构成中心遴选或监管申报承诺。",
     "本说明不登记具体文件版本、不构成批准或放行；不含真实姓名、签名、日期，不得作为已签署文件归档。"),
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
     "20261109-project-version-rules-tpl\\stage3\\项目文档版本规则说明模板.docx"),
    ('"has_cover_title": "临床试验中心调研报告" in text,',
     '"has_cover_title": "项目文档版本规则说明" in text,'),
    ('''        "文档控制", "项目与调研基本信息", "伦理委员会与立项", "病源与入组可行性",
        "设施、设备与检验能力", "数据管理与质量保障", "风险评估与缓解措施",
        "调研结论与中心分级", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "规则控制与文件定位", "依据、职责与权限", "编号结构与唯一性规则",
        "版本号与状态机", "升版判定口径", "生效时序与审批链",
        "变更影响评估与关联升版", "旧版处置、特殊版本与系统合规",
        "核查、偏差与例外", "维护、签署与适用边界", "附录 A", "附录 B", "附录 C", "附录 D",'''),
    # 修正 <w:t[^>]*> 误匹配 <w:tbl> 导致 text_chars 虚高
    ("<w:t[^>]*>", "<w:t(?:\\s[^>]*)?>"),
]

CHECK_REPL = [
    ("20261109-closeout-ip-return-receipt-tpl", "20261109-project-version-rules-tpl"),
    ('"关闭中心药品返还回执模板.docx"', '"项目文档版本规则说明模板.docx"'),
    ('"formatted-关闭中心药品返还回执模板.html"',
     '"formatted-项目文档版本规则说明模板.html"'),
    ('"has_cover_title": "关闭中心药品返还回执" in text,',
     '"has_cover_title": "项目文档版本规则说明" in text,'),
]

CONVERT_REPL = [
    ("20261109-project-controlled-document-list-tpl", "20261109-project-version-rules-tpl"),
    ("formatted-项目受控文件清单模板.html", "formatted-项目文档版本规则说明模板.html"),
    ("项目受控文件清单模板.docx", "项目文档版本规则说明模板.docx"),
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
