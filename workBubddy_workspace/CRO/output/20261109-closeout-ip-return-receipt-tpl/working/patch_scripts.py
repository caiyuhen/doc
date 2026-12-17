# -*- coding: utf-8 -*-
"""把验证过的排版/核验脚本改造为「关闭中心药品返还回执」专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-closeout-ip-return-receipt-tpl\working")

HTML_REPL = [
    ("把中心调研报告模板的 Markdown 稿件", "把关闭中心药品返还回执模板的 Markdown 稿件"),
    ("20261109-site-feasibility-tpl", "20261109-closeout-ip-return-receipt-tpl"),
    ("formatted-中心调研报告模板.html", "formatted-关闭中心药品返还回执模板.html"),
    ('"临床试验中心调研报告（模板）"', '"关闭中心药品返还回执（模板）"'),
    ('"business-modern / clinical-compliance"', '"business-modern / clinical-closeout"'),
    ('"genre": "business-report"', '"genre": "controlled-return-receipt"'),
    ("CLINICAL OPERATIONS · SITE FEASIBILITY",
     "CLINICAL OPERATIONS · CLOSE-OUT / IP RETURN RECEIPT"),
    ("中心筛选 · 可行性评估 · 立项决策用标准记录模板",
     "剩余试验用药品实物返还 · 双方验收签署 · 关中心门槛标准回执模板"),
    ("本文件为受控模板，填写后即为研究源文件之一。",
     "本文件为交出方与接收方共同签署的试验用药品返还交接凭证。"),
    ("所有估算须注明数据来源、统计区间与估算依据。",
     "数量闭合算式、温控链路与封签状态均须可核查、可回溯。"),
    ("未经复核的结论不构成中心遴选或监管申报承诺。",
     '本回执不构成关中心放行、可用性判定或销毁批准，须双方签署后方为生效。\n'
     '  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};'
     'text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">'
     '本模板不含任何真实姓名、签名、批号或日期，不得作为已签署回执归档。</p>'),
    # 宽表自适应：装箱明细、交接链等 8+ 列表格自动缩小字号与内边距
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
     "20261109-closeout-ip-return-receipt-tpl\\stage3\\关闭中心药品返还回执模板.docx"),
    ('"has_cover_title": "临床试验中心调研报告" in text,',
     '"has_cover_title": "关闭中心药品返还回执" in text,'),
    ('''        "文档控制", "项目与调研基本信息", "伦理委员会与立项", "病源与入组可行性",
        "设施、设备与检验能力", "数据管理与质量保障", "风险评估与缓解措施",
        "调研结论与中心分级", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "回执控制与基本信息", "依据、职责与盲态", "返还前药品计数闭合",
        "返还实物、包装与随箱文件", "存储条件、温控与运输交接",
        "接收方验收与入库", "差异、偏差与未返还处置",
        "关中心放行关联与禁止事项", "双方签署与分发", "附件、归档与适用边界",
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
