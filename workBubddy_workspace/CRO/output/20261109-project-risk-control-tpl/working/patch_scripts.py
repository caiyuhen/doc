# -*- coding: utf-8 -*-
"""把验证过的排版/核验脚本改造为项目风险控制报告模板专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261109-project-risk-control-tpl\working")

HTML_REPL = [
    ("把中心调研报告模板的 Markdown 稿件", "把项目风险控制报告模板的 Markdown 稿件"),
    ("20261109-site-feasibility-tpl", "20261109-project-risk-control-tpl"),
    ("formatted-中心调研报告模板.html", "formatted-项目风险控制报告模板.html"),
    ('"临床试验中心调研报告（模板）"', '"临床试验项目风险控制报告（模板）"'),
    ('"business-modern / clinical-compliance"', '"business-modern / risk-governance"'),
    ("CLINICAL OPERATIONS · SITE FEASIBILITY", "CLINICAL OPERATIONS · RISK CONTROL REPORT"),
    ("中心筛选 · 可行性评估 · 立项决策用标准记录模板",
     "风险回顾 · 控制措施有效性 · 剩余风险与升级决策用标准记录模板"),
    ("本文件为受控模板，填写后即为研究源文件之一。",
     "本文件为周期性受控报告，签发后即为项目风险快照。"),
    ("所有估算须注明数据来源、统计区间与估算依据。",
     "风险不得删除；关闭须写明判定依据、批准人与统计时点。"),
    ("未经复核的结论不构成中心遴选或监管申报承诺。",
     "措施已执行不等于措施有效，须给出有效性判定依据。"),
    ('  <p class="cover-meta" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:40pt;margin-bottom:2pt;">文件编号：〔填写〕',
     '  <p class="cover-note" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.7;margin-bottom:6pt;">本报告不构成监管申报承诺；超容忍阈值风险不得由项目经理自行接受。</p>\n'
     '  <p class="cover-meta" style="font-family:{FF_BODY};font-size:10.5pt;color:{MUTED};text-align:center;text-indent:0;line-height:1.9;margin-top:40pt;margin-bottom:2pt;">文件编号：〔填写〕'),
]

VERIFY_REPL = [
    ("20261109-site-feasibility-tpl\\stage3\\中心调研报告模板.docx",
     "20261109-project-risk-control-tpl\\stage3\\项目风险控制报告模板.docx"),
    ('"has_cover_title": "临床试验中心调研报告" in text,',
     '"has_cover_title": "临床试验项目风险控制报告" in text,'),
    ('''        "文档控制", "项目与调研基本信息", "伦理委员会与立项", "病源与入组可行性",
        "设施、设备与检验能力", "数据管理与质量保障", "风险评估与缓解措施",
        "调研结论与中心分级", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "报告控制与本期概览", "评估口径与方法", "本期风险全貌", "高等级与关键风险专项",
        "控制措施与有效性评价", "剩余风险与接受决策", "本期新识别风险与预警",
        "升级、沟通与决策请求", "下期行动计划", "签署与声明",
        "附录 A", "附录 B", "附录 C", "附录 D",'''),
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
