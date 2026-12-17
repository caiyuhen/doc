# -*- coding: utf-8 -*-
"""把验证过的排版/核验/转换脚本改造为「DM数据质量评估报告」专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261130-dm-quality-assessment-report-tpl\working")

OLD_BASE = "20261126-dm-data-quality-metrics-tpl"
NEW_BASE = "20261130-dm-quality-assessment-report-tpl"
OLD_TPL = "DM数据质量指标与月会分层报告清单"
NEW_TPL = "DM数据质量评估报告"
OLD_TITLE = "DM数据质量指标与月会分层报告清单"
NEW_TITLE = "DM数据质量评估报告"

HTML_REPL = [
    (OLD_BASE, NEW_BASE),
    (f"formatted-{OLD_TPL}.html", f"formatted-{NEW_TPL}.html"),
    (f'"{OLD_TITLE}（模板）"', f'"{NEW_TITLE}（模板）"'),
    ('"business-modern / clinical-dm-quality-metrics"', '"business-modern / clinical-dm-quality-assessment"'),
    ('"genre": "dm-quality-metrics-checklist"', '"genre": "dm-quality-assessment-report"'),
    ("CLINICAL DATA MANAGEMENT · QUALITY METRICS / MONTHLY REPORTING",
     "CLINICAL DATA MANAGEMENT · QUALITY ASSESSMENT REPORT"),
    ("口径分母必写死 · 责任人到岗 · 三色阈值可判定 · 申办方与中心分层投影",
     "口径引用不复制 · 实际值必回链证据 · 三色判定可复算 · 发现与CAPA闭环"),
    ("本文件为数据质量指标清单与口径约定，阈值经项目 DMP / SOP 确认后方可作为考核依据。",
     "本文件为数据质量评估的执行层模板，填写后即为评估期质量结论的受控记录。"),
    ("同一指标在四套清单中口径一致；关键数据不设黄区容忍，缺失不按「无」处理。",
     "每条实际值须回链证据编号，同一导出件与口径可复算得出一致结果；禁止倒签与调平。"),
    ("所有阈值为行业建议基线而非法规红线；本文件不构成数据质量或监管申报承诺。",
     "达标不等于数据真实，本评估不构成监管申报或稽查通过的承诺。"),
]

VERIFY_REPL = [
    (f"{OLD_BASE}\\stage3\\{OLD_TPL}.docx", f"{NEW_BASE}\\stage3\\{NEW_TPL}.docx"),
    (f'"has_cover_title": "{OLD_TITLE}" in text,', f'"has_cover_title": "{NEW_TITLE}" in text,'),
    ('''        "文件定位与使用说明", "DM数据质量指标全集", "申办方月会指标包",
        "PI与中心指标包", "CRA/CRC指标包", "阈值判定、升级与口径维护",
        "责任角色定义", "依据与适用边界",''',
     '''        "报告控制与基本信息", "评估目的、范围与依据", "评估口径与数据来源",
        "启动与进行阶段指标评估", "结束阶段与R3治理项评估", "分层评估结果",
        "三色判定汇总与关键发现", "问题、偏差与纠正预防措施",
        "评估结论、限制与签署", "附录 A", "附录 B", "附录 C", "附录 D",'''),
]

CHECK_REPL = [
    (OLD_BASE, NEW_BASE),
    (f'"{OLD_TPL}.docx"', f'"{NEW_TPL}.docx"'),
    (f'"formatted-{OLD_TPL}.html"', f'"formatted-{NEW_TPL}.html"'),
    (f'"has_cover_title": "{OLD_TITLE}" in text,', f'"has_cover_title": "{NEW_TITLE}" in text,'),
]

CONVERT_REPL = [
    (OLD_BASE, NEW_BASE),
    (f"formatted-{OLD_TPL}.html", f"formatted-{NEW_TPL}.html"),
    (f"{OLD_TPL}.docx", f"{NEW_TPL}.docx"),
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
