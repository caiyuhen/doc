# -*- coding: utf-8 -*-
"""把验证过的排版/核验脚本改造为「常规监查访视报告」专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-routine-monitoring-visit-report-tpl\working")

HTML_REPL = [
    ("把中心调研报告模板的 Markdown 稿件", "把常规监查访视报告模板的 Markdown 稿件"),
    ("20261109-site-feasibility-tpl", "20261109-routine-monitoring-visit-report-tpl"),
    ("formatted-中心调研报告模板.html", "formatted-常规监查访视报告模板.html"),
    ('"临床试验中心调研报告（模板）"', '"常规监查访视报告（模板）"'),
    ('"business-modern / clinical-compliance"', '"business-modern / clinical-monitoring"'),
    ('"genre": "business-report"', '"genre": "controlled-monitoring-report"'),
    ("CLINICAL OPERATIONS · SITE FEASIBILITY",
     "CLINICAL OPERATIONS · ROUTINE MONITORING / VISIT REPORT"),
    ("中心筛选 · 可行性评估 · 立项决策用标准记录模板",
     "向申办方提交 · 发现与证据留痕 · 上期行动项闭环与结论用标准报告模板"),
    ("本文件为受控模板，填写后即为研究源文件之一。",
     "本文件为向申办方提交的受控书面监查报告，不发送研究中心。"),
    ("所有估算须注明数据来源、统计区间与估算依据。",
     "每项发现须含事实描述、客观证据编号与影响评估。"),
    ("未经复核的结论不构成中心遴选或监管申报承诺。",
     '结论仅对本次访视范围与抽样有效，须经独立审阅批准后签发。\n'
     '  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};'
     'text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">'
     '本模板不含任何真实姓名、签名或日期，不得作为已提交报告归档。</p>'),
    # 宽表自适应：SDV 记录、发现台账等 8+ 列表格自动缩小字号与内边距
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
     "20261109-routine-monitoring-visit-report-tpl\\stage3\\常规监查访视报告模板.docx"),
    ('"has_cover_title": "临床试验中心调研报告" in text,',
     '"has_cover_title": "常规监查访视报告" in text,'),
    ('''        "文档控制", "项目与调研基本信息", "伦理委员会与立项", "病源与入组可行性",
        "设施、设备与检验能力", "数据管理与质量保障", "风险评估与缓解措施",
        "调研结论与中心分级", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "报告控制与访视基本信息", "监查依据、范围与方法", "上期行动项与遗留问题闭环",
        "中心状态与入组进展", "源数据核查与数据质量", "试验用药品、样本与设施",
        "必备文件、人员与安全性", "本次发现、分级与 CAPA",
        "结论、中心风险评估与需申办方事项", "签署、分发与适用边界",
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
