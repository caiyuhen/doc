# -*- coding: utf-8 -*-
"""把验证过的排版/核验/转换脚本改造为「DM数据质量指标与月会分层报告清单」专用版。"""
from pathlib import Path

BASE = Path(r"D:\d\workBubddy_workspace\CRO\output\20261126-dm-data-quality-metrics-tpl\working")

OLD_BASE = "20261109-project-document-retrieval-response-tpl"
NEW_BASE = "20261126-dm-data-quality-metrics-tpl"
OLD_TPL = "项目文档调取响应记录模板"
NEW_TPL = "DM数据质量指标与月会分层报告清单"
OLD_TITLE = "项目文档调取响应记录"
NEW_TITLE = "DM数据质量指标与月会分层报告清单"

HTML_REPL = [
    (OLD_BASE, NEW_BASE),
    (f"formatted-{OLD_TPL}.html", f"formatted-{NEW_TPL}.html"),
    (f'"{OLD_TITLE}（模板）"', f'"{NEW_TITLE}（模板）"'),
    ('"business-modern / clinical-document-retrieval"', '"business-modern / clinical-dm-quality-metrics"'),
    ('"genre": "document-retrieval-response-record"', '"genre": "dm-quality-metrics-checklist"'),
    ("CLINICAL OPERATIONS · DOCUMENT CONTROL / RETRIEVAL RESPONSE",
     "CLINICAL DATA MANAGEMENT · QUALITY METRICS / MONTHLY REPORTING"),
    ("逐项拆解可计数 · 索引定位必引用 · 部分提供不写全部 · 正本不离库 · 时序不倒置",
     "口径分母必写死 · 责任人到岗 · 三色阈值可判定 · 申办方与中心分层投影"),
    ("本文件为单次调取请求的执行与关闭凭证，十项判定全满足并签署后方可判生效。",
     "本文件为数据质量指标清单与口径约定，阈值经项目 DMP / SOP 确认后方可作为考核依据。"),
    ("每项须经索引目录定位并引用编号加版本，七条闭合算式须为零；禁止调平、静默省略与倒签。",
     "同一指标在四套清单中口径一致；关键数据不设黄区容忍，缺失不按「无」处理。"),
    ("本模板不含真实姓名、签名、日期或编号，不得作为已签署的调取响应记录归档。",
     "所有阈值为行业建议基线而非法规红线；本文件不构成数据质量或监管申报承诺。"),
]

VERIFY_REPL = [
    (f"{OLD_BASE}\\stage3\\{OLD_TPL}.docx", f"{NEW_BASE}\\stage3\\{NEW_TPL}.docx"),
    (f'"has_cover_title": "{OLD_TITLE}" in text,', f'"has_cover_title": "{NEW_TITLE}" in text,'),
    ('''        "记录控制与文件定位", "依据、职责与响应时限", "请求受理与要素登记",
        "检索定位与索引引用", "逐件调取清单与闭合校验", "审批、密级隔离与脱敏",
        "提供、送达与当场查阅", "未提供、差异与偏差处置", "归还回收、关闭与回填",
        "合规核查、签署与适用边界", "附录 A", "附录 B", "附录 C", "附录 D",''',
     '''        "文件定位与使用说明", "DM数据质量指标全集", "申办方月会指标包",
        "PI与中心指标包", "CRA/CRC指标包", "阈值判定、升级与口径维护",
        "责任角色定义", "依据与适用边界",'''),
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
    ("5.9.3-wb.42398134.gd4692421.h480e8d1fee0f", "5.11.3-wb.43806934.gecace0f7.ha395516167d4"),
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
