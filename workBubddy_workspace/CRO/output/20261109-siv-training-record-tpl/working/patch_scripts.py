# -*- coding: utf-8 -*-
"""把验证过的排版/核验脚本改造为「启动访视培训记录」专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-siv-training-record-tpl\working")

HTML_REPL = [
    ("把中心调研报告模板的 Markdown 稿件", "把启动访视培训记录模板的 Markdown 稿件"),
    ("20261109-site-feasibility-tpl", "20261109-siv-training-record-tpl"),
    ("formatted-中心调研报告模板.html", "formatted-启动访视培训记录模板.html"),
    ('"临床试验中心调研报告（模板）"', '"启动访视 · 启动培训记录（模板）"'),
    ('"business-modern / clinical-compliance"', '"business-modern / site-source-record"'),
    ('"genre": "business-report"', '"genre": "controlled-source-record"'),
    ("CLINICAL OPERATIONS · SITE FEASIBILITY",
     "CLINICAL OPERATIONS · SITE INITIATION / TRAINING RECORD"),
    ("中心筛选 · 可行性评估 · 立项决策用标准记录模板",
     "逐模块实施留痕 · 方案条款确认 · 有效性判定与放行关联用标准记录模板"),
    ("本文件为受控模板，填写后即为研究源文件之一。",
     "本文件为 SIV 培训实施与有效性记录，签署后即为研究源文件之一。"),
    ("所有估算须注明数据来源、统计区间与估算依据。",
     "逐模块讲解须写明实际要点、依据条款与客观证据编号。"),
    ("未经复核的结论不构成中心遴选或监管申报承诺。",
     '有效性阈值须培训前写定，不得事后放宽；培训完成以第 7.1 条十项判定为唯一口径。\n'
     '  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};'
     'text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">'
     '本模板不含任何真实姓名、签名或日期，不得作为已签署文件归档。</p>'),
    # 宽表自适应：模块要点、有效性汇总等 8+ 列表格自动缩小字号与内边距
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
     "20261109-siv-training-record-tpl\\stage3\\启动访视培训记录模板.docx"),
    ('"has_cover_title": "临床试验中心调研报告" in text,',
     '"has_cover_title": "启动访视 · 启动培训记录" in text,'),
    ('''        "文档控制", "项目与调研基本信息", "伦理委员会与立项", "病源与入组可行性",
        "设施、设备与检验能力", "数据管理与质量保障", "风险评估与缓解措施",
        "调研结论与中心分级", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "记录控制与场次信息", "培训依据、受控材料与讲师", "培训设计与议程",
        "逐模块实施记录", "考核与有效性确认", "缺席、补训与再培训",
        "培训完成判定与放行关联", "签署、归档与适用边界",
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
