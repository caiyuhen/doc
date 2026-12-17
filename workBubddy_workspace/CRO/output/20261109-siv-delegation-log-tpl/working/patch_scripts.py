# -*- coding: utf-8 -*-
"""把验证过的排版/核验脚本改造为「启动访视人员授权表」专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-siv-delegation-log-tpl\working")

HTML_REPL = [
    ("把中心调研报告模板的 Markdown 稿件", "把启动访视人员授权表模板的 Markdown 稿件"),
    ("20261109-site-feasibility-tpl", "20261109-siv-delegation-log-tpl"),
    ("formatted-中心调研报告模板.html", "formatted-启动访视人员授权表模板.html"),
    ('"临床试验中心调研报告（模板）"', '"启动访视 · 人员授权表（模板）"'),
    ('"business-modern / clinical-compliance"', '"business-modern / site-source-record"'),
    ('"genre": "business-report"', '"genre": "controlled-source-record"'),
    ("CLINICAL OPERATIONS · SITE FEASIBILITY",
     "CLINICAL OPERATIONS · SITE INITIATION / DELEGATION LOG"),
    ("中心筛选 · 可行性评估 · 立项决策用标准记录模板",
     "授权分工 · 签名缩写登记 · 签署完成判定用标准记录模板"),
    ("本文件为受控模板，填写后即为研究源文件之一。",
     "本文件为空白受控模板，签署后即为研究源文件，须留存手签正本。"),
    ("所有估算须注明数据来源、统计区间与估算依据。",
     "所有被授权人须在首次执行试验相关活动之前完成签署。"),
    ("未经复核的结论不构成中心遴选或监管申报承诺。",
     '本模板不含任何真实姓名、签名或日期，不得作为已签署文件归档。\n'
     '  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};'
     'text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">'
     '「签署完成」以第 1.4 条十项判定全部满足为唯一口径。</p>'),
    # 宽表自适应：职责矩阵、培训矩阵等 8+ 列表格自动缩小字号与内边距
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
     "20261109-siv-delegation-log-tpl\\stage3\\启动访视人员授权表模板.docx"),
    ('"has_cover_title": "临床试验中心调研报告" in text,',
     '"has_cover_title": "启动访视 · 人员授权表" in text,'),
    ('''        "文档控制", "项目与调研基本信息", "伦理委员会与立项", "病源与入组可行性",
        "设施、设备与检验能力", "数据管理与质量保障", "风险评估与缓解措施",
        "调研结论与中心分级", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "文件控制与签署完成状态", "授权前资格确认", "职责定义与授权边界",
        "人员授权分工表（签署主表）", "签名、姓名缩写登记与签署页",
        "授权变更、终止与重新签署", "签署完成核查、归档与分发", "补签、更正与偏差处理",
        "附录 A", "附录 B", "附录 C", "附录 D",'''),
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
