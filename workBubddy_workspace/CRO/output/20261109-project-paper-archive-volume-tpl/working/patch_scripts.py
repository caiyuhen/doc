# -*- coding: utf-8 -*-
"""把验证过的排版/核验/转换脚本改造为「项目纸质归档卷宗」专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-project-paper-archive-volume-tpl\working")

HTML_REPL = [
    ("把中心调研报告模板的 Markdown 稿件", "把项目纸质归档卷宗模板的 Markdown 稿件"),
    ("20261109-site-feasibility-tpl", "20261109-project-paper-archive-volume-tpl"),
    ("formatted-中心调研报告模板.html", "formatted-项目纸质归档卷宗模板.html"),
    ('"临床试验中心调研报告（模板）"', '"项目纸质归档卷宗（模板）"'),
    ('"business-modern / clinical-compliance"', '"business-modern / clinical-paper-archive"'),
    ('"genre": "business-report"', '"genre": "paper-archive-volume-specification"'),
    ("CLINICAL OPERATIONS · SITE FEASIBILITY",
     "CLINICAL OPERATIONS · DOCUMENT CONTROL / PAPER ARCHIVE"),
    ("中心筛选 · 可行性评估 · 立项决策用标准记录模板",
     "卷内目录与实物闭合 · 页码连续与纸质正本判定 · 装订封卷与移交入库"),
    ("本文件为受控模板，填写后即为研究源文件之一。",
     "本文件为纸质卷宗立卷、核验与移交凭证，封卷并双方签署后方可判生效。"),
    ("所有估算须注明数据来源、统计区间与估算依据。",
     "卷内目录与实物须闭合，页码须连续；禁止手工调平与封卷后抽换。"),
    ("未经复核的结论不构成中心遴选或监管申报承诺。",
     "本模板不含真实姓名、签名、日期或页号，不得作为已签署归档凭证归档。"),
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
     "20261109-project-paper-archive-volume-tpl\\stage3\\项目纸质归档卷宗模板.docx"),
    ('"has_cover_title": "临床试验中心调研报告" in text,',
     '"has_cover_title": "项目纸质归档卷宗" in text,'),
    ('''        "文档控制", "项目与调研基本信息", "伦理委员会与立项", "病源与入组可行性",
        "设施、设备与检验能力", "数据管理与质量保障", "风险评估与缓解措施",
        "调研结论与中心分级", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "卷宗控制与文件定位", "依据、职责与权限", "立卷结构与卷皮规范",
        "卷内目录与逐件闭合", "装订、封卷与完整性验证", "库房保管与环境",
        "借阅、调卷与复制", "拆卷、补件与重新立卷", "移交、接收与入库",
        "合规核查、维护、签署与适用边界", "附录 A", "附录 B", "附录 C", "附录 D",'''),
    # 修正 <w:t[^>]*> 误匹配 <w:tbl> 导致 text_chars 虚高
    ("<w:t[^>]*>", "<w:t(?:\\s[^>]*)?>"),
]

CHECK_REPL = [
    ("20261109-closeout-ip-return-receipt-tpl", "20261109-project-paper-archive-volume-tpl"),
    ('"关闭中心药品返还回执模板.docx"', '"项目纸质归档卷宗模板.docx"'),
    ('"formatted-关闭中心药品返还回执模板.html"',
     '"formatted-项目纸质归档卷宗模板.html"'),
    ('"has_cover_title": "关闭中心药品返还回执" in text,',
     '"has_cover_title": "项目纸质归档卷宗" in text,'),
]

CONVERT_REPL = [
    ("20261109-project-archive-package-tpl", "20261109-project-paper-archive-volume-tpl"),
    ("formatted-项目完整电子文档归档包模板.html", "formatted-项目纸质归档卷宗模板.html"),
    ("项目完整电子文档归档包模板.docx", "项目纸质归档卷宗模板.docx"),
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
