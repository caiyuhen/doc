# -*- coding: utf-8 -*-
"""把上一轮验证过的排版/核验脚本改造为项目计划模板专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-project-plan-tpl\working")

HTML_REPL = [
    ("把中心调研报告模板的 Markdown 稿件", "把项目计划模板的 Markdown 稿件"),
    ("20261109-site-feasibility-tpl", "20261109-project-plan-tpl"),
    ("formatted-中心调研报告模板.html", "formatted-项目计划文档模板.html"),
    ('"临床试验中心调研报告（模板）"', '"临床试验项目计划（模板）"'),
    ('"business-modern / clinical-compliance"', '"business-modern / project-governance"'),
    ("CLINICAL OPERATIONS · SITE FEASIBILITY", "CLINICAL OPERATIONS · PROJECT MANAGEMENT PLAN"),
    ("中心筛选 · 可行性评估 · 立项决策用标准记录模板",
     "立项基线 · 里程碑 · 质量合规 · 变更控制用标准记录模板"),
    ("本文件为受控模板，填写后即为研究源文件之一。",
     "本文件为项目受控计划，批准并分发后即为执行基线。"),
    ("所有估算须注明数据来源、统计区间与估算依据。",
     "所有日期、例数、金额与缓冲须注明来源、统计时点与基线版本。"),
    ("未经复核的结论不构成中心遴选或监管申报承诺。",
     "里程碑须附可验证完成证据；基线变更须经影响评估与书面批准。"),
    ('  <p class="cover-meta" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:40pt;margin-bottom:2pt;">文件编号：〔填写〕',
     '  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">本计划不构成监管申报承诺；超期未复核不得继续作为执行基线。</p>\n'
     '  <p class="cover-meta" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:40pt;margin-bottom:2pt;">文件编号：〔填写〕'),
]

VERIFY_REPL = [
    ("20261109-site-feasibility-tpl\\stage3\\中心调研报告模板.docx",
     "20261109-project-plan-tpl\\stage3\\项目计划文档模板.docx"),
    ('"has_cover_title": "临床试验中心调研报告" in text,',
     '"has_cover_title": "临床试验项目计划" in text,'),
    ('''        "文档控制", "项目与调研基本信息", "伦理委员会与立项", "病源与入组可行性",
        "设施、设备与检验能力", "数据管理与质量保障", "风险评估与缓解措施",
        "调研结论与中心分级", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "文档控制", "项目概述与立项依据", "项目治理与组织", "里程碑与进度计划",
        "中心与入组计划", "资源、供应商与预算", "质量与合规计划", "风险管理",
        "变更、问题与绩效监控", "项目批准与签署", "附录 A", "附录 B", "附录 C", "附录 D",'''),
]


def patch(filename, pairs):
    p = BASE / filename
    s = p.read_text(encoding="utf-8")
    missing = []
    for old, new in pairs:
        if old not in s:
            missing.append(old[:60])
            continue
        s = s.replace(old, new, 1)
    p.write_text(s, encoding="utf-8")
    print(f"{filename}: applied={len(pairs) - len(missing)}, missing={missing}")


patch("md2html.py", HTML_REPL)
patch("verify_docx.py", VERIFY_REPL)
