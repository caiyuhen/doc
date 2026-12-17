# -*- coding: utf-8 -*-
"""把验证过的排版/核验脚本改造为「启动访视设施核查记录」专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-siv-facility-checklist-tpl\working")

HTML_REPL = [
    ("把中心调研报告模板的 Markdown 稿件", "把启动访视设施核查记录模板的 Markdown 稿件"),
    ("20261109-site-feasibility-tpl", "20261109-siv-facility-checklist-tpl"),
    ("formatted-中心调研报告模板.html", "formatted-启动访视设施核查记录模板.html"),
    ('"临床试验中心调研报告（模板）"', '"启动访视 · 设施核查记录（模板）"'),
    ('"business-modern / clinical-compliance"', '"business-modern / site-source-record"'),
    ('"genre": "business-report"', '"genre": "controlled-source-record"'),
    ("CLINICAL OPERATIONS · SITE FEASIBILITY",
     "CLINICAL OPERATIONS · SITE INITIATION / FACILITY ASSESSMENT"),
    ("中心筛选 · 可行性评估 · 立项决策用标准记录模板",
     "设施设备 · 温控冷链 · 启动放行判定用标准核查记录模板"),
    ("本文件为受控模板，填写后即为研究源文件之一。",
     "本文件为 SIV 现场核查记录，填写签署后即为研究源文件之一。"),
    ("所有估算须注明数据来源、统计区间与估算依据。",
     "每项核查须写明核查方式、客观证据编号与结论，不得只打勾。"),
    ("未经复核的结论不构成中心遴选或监管申报承诺。",
     '关键项未全部合格前，中心不得启动筛选或入组。\n'
     '  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};'
     'text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">'
     '「可启动」以第 9.2 条十四项放行门槛全部满足为唯一口径。</p>'),
    # 宽表自适应：设备台账、核查矩阵等 8+ 列表格自动缩小字号与内边距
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
     "20261109-siv-facility-checklist-tpl\\stage3\\启动访视设施核查记录模板.docx"),
    ('"has_cover_title": "临床试验中心调研报告" in text,',
     '"has_cover_title": "启动访视 · 设施核查记录" in text,'),
    ('''        "文档控制", "项目与调研基本信息", "伦理委员会与立项", "病源与入组可行性",
        "设施、设备与检验能力", "数据管理与质量保障", "风险评估与缓解措施",
        "调研结论与中心分级", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "核查控制与结论", "受试者接待与诊疗区域", "研究药物储存与管理条件",
        "样本采集、处理与冷链", "设备台账与校准状态", "源文件、文档与数据环境",
        "安全性保障与应急条件", "试验物资、人员与启动前置核查", "缺陷整改、放行判定与签署",
        "附录 A", "附录 B", "附录 C", "附录 D",'''),
    # 修正 <w:t[^>]*> 误匹配 <w:tbl> 导致 text_chars 虚高
    ("<w:t[^>]*>", "<w:t(?:\\s[^>]*)?>"),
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
