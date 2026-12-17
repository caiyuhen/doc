# -*- coding: utf-8 -*-
"""把验证过的排版/核验脚本改造为项目进度汇报模板专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-project-progress-report-tpl\working")

HTML_REPL = [
    ("把中心调研报告模板的 Markdown 稿件", "把项目进度汇报模板的 Markdown 稿件"),
    ("20261109-site-feasibility-tpl", "20261109-project-progress-report-tpl"),
    ("formatted-中心调研报告模板.html", "formatted-项目进度汇报模板.html"),
    ('"临床试验中心调研报告（模板）"', '"临床试验项目进度汇报（模板）"'),
    ('"business-modern / clinical-compliance"', '"business-modern / status-reporting"'),
    ("CLINICAL OPERATIONS · SITE FEASIBILITY", "CLINICAL OPERATIONS · PROGRESS REPORT"),
    ("中心筛选 · 可行性评估 · 立项决策用标准记录模板",
     "基线对比 · 偏差归因 · 下期预测与决策请求用标准记录模板"),
    ("本文件为受控模板，填写后即为研究源文件之一。",
     "本文件为周期性受控报告，签发后即为项目状态快照。"),
    ("所有估算须注明数据来源、统计区间与估算依据。",
     "计划、实际、预测三列须并列呈现；偏差须写明归因。"),
    ("未经复核的结论不构成中心遴选或监管申报承诺。",
     "健康度判定须有客观阈值，不得凭主观印象着色。"),
    ('  <p class="cover-meta" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:40pt;margin-bottom:2pt;">文件编号：〔填写〕',
     '  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">本报告不构成基线变更；预测须标注假设与置信度。</p>\n'
     '  <p class="cover-meta" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:40pt;margin-bottom:2pt;">文件编号：〔填写〕'),
]

VERIFY_REPL = [
    ("20261109-site-feasibility-tpl\\stage3\\中心调研报告模板.docx",
     "20261109-project-progress-report-tpl\\stage3\\项目进度汇报模板.docx"),
    ('"has_cover_title": "临床试验中心调研报告" in text,',
     '"has_cover_title": "临床试验项目进度汇报" in text,'),
    ('''        "文档控制", "项目与调研基本信息", "伦理委员会与立项", "病源与入组可行性",
        "设施、设备与检验能力", "数据管理与质量保障", "风险评估与缓解措施",
        "调研结论与中心分级", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "报告控制与执行摘要", "汇报口径与当前基线", "整体进度与里程碑状态",
        "中心启动与入组进度", "数据与质量状态", "资源、成本与供应商",
        "风险、问题与变更状态", "下期预测与滚动计划", "需决策事项与行动项",
        "签署与声明", "附录 A", "附录 B", "附录 C", "附录 D",'''),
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
