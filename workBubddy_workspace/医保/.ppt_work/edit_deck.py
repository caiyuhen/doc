# -*- coding: utf-8 -*-
"""Drive editor_sdk slide tools to refine the MedShield deck."""
import json
import subprocess
import sys

SKILL = r"C:\Users\Administrator\.workbuddy\plugins\cache\workbuddy-builtin\workbuddy-pptx\5.12.3-wb.45538627.gecf7b820.hab444e380f8a\skills\workbuddy-pptx"
EDSDK = SKILL + r"\scripts\edsdk.py"
FID = "D:/d/workBubddy_workspace/医保/医盾医保合规自查方案_交付内容完善版.pptx"


def call(tool, **kwargs):
    payload = {"file_id": FID}
    payload.update(kwargs)
    cmd = [sys.executable, EDSDK, "call", tool, "--json", json.dumps(payload, ensure_ascii=False)]
    r = subprocess.run(cmd, cwd=SKILL, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        print("FAIL", tool, json.dumps(kwargs, ensure_ascii=False)[:300])
        print(r.stdout[-1500:])
        print(r.stderr[-1500:])
        raise SystemExit(1)
    print("OK  ", tool, kwargs.get("page_index", ""), str(kwargs.get("shape_id", ""))[:12])
    return r.stdout.strip()


def txt(page, x, y, w, h, text, size, color="16292C", bold=False):
    return {
        "x": x, "y": y, "w": w, "h": h, "text": text,
        "font_name": "微软雅黑", "font_size": size, "font_color": color,
        "_bold": bold,
    }


def add_texts(page, specs):
    """Add texts and apply bold where requested."""
    clean = []
    for s in specs:
        d = dict(s)
        d.pop("_bold", None)
        clean.append(d)
    out = call("slide_add_texts", page_index=page, texts=clean)
    try:
        ids = json.loads(out).get("shape_ids", [])
    except Exception:
        ids = []
    for spec, sid in zip(specs, ids):
        if spec.get("_bold"):
            call("slide_set_text_property", page_index=page, shape_id=sid,
                 index=0, count=len(spec["text"]), bold=True)
    return ids


def rect(page, x, y, w, h, fill, border=None, border_width=1, alpha=None):
    d = {"x": x, "y": y, "w": w, "h": h, "fill_color": fill}
    if border:
        d["border_color"] = border
        d["border_width"] = border_width
    if alpha is not None:
        d["fill_alpha"] = alpha
    return d


# ---------------------------------------------------------------- stage 1
def rebuild_coordination_slide():
    page = 18
    call("slide_remove_shapes", page_index=page, shape_ids=[
        "0001a9", "0001ab", "0001ac", "0001ad", "0001ae", "0001af",
        "0001b0", "0001b1", "0001b2", "0001b3", "0001b4", "0001b5",
    ])
    call("slide_add_shapes", page_index=page, shapes=[
        rect(page, 45, 120, 400, 320, "0E5C63"),
        rect(page, 470, 120, 445, 320, "FFFFFF", border="D7E2E0"),
    ])
    add_texts(page, [
        txt(page, 45, 45, 870, 29, "科室配合与服务起点", 24, "16292C", True),
        txt(page, 45, 98, 870, 18, "按角色明确配合事项；签署季度服务确认单后启动。", 12, "5C7375"),
        txt(page, 62, 138, 366, 24, "需要哪些科室参与", 18, "FFFFFF", True),
        txt(page, 62, 180, 366, 240,
            "医保办：牵头，规则确认与问题复核\r"
            "信息科：只读接口、服务器与账号权限\r"
            "医务科 / 质控：临床问题复核与协调\r"
            "财务处：收费与结算数据口径确认\r"
            "病案室：病案首页质量与编码核对\r"
            "临床科室：逐条反馈与整改落实", 12.75, "E6F1EF"),
        txt(page, 488, 138, 409, 24, "服务起点与成果确认", 16.5, "0E5C63", True),
        txt(page, 488, 178, 409, 244,
            "服务起点\r"
            "签署季度服务确认单后启动；范围、期限、验收方式逐项写明。\r"
            "\r"
            "成果确认\r"
            "AI 输出为初稿；结论以人工复核签署为准。\r"
            "\r"
            "季度节奏\r"
            "第 1–2 周 启动与基线；第 3–6 周 规则与数据；\r"
            "第 7–10 周 自查与复核；第 11–12 周 整改与交付。", 12.75, "16292C"),
        txt(page, 45, 514, 167, 13, "医盾 MedShield · 医保合规自查自纠", 10.5, "5C7375"),
        txt(page, 903, 514, 12, 13, "22", 10.5, "5C7375"),
    ])


# ---------------------------------------------------------------- stage 2
def blank_slide(index):
    call("slide_add_slide", index=index, layout_index=1)
    info = call("slide_get_page_info", page_index=index)
    ids = [s["id"] for s in json.loads(info).get("shapes", [])]
    if ids:
        call("slide_remove_shapes", page_index=index, shape_ids=ids)
    call("slide_add_shape", page_index=index, **rect(index, 0, 0, 960, 540, "F7F9F8"))


def page_chrome(page, title, subtitle, page_no):
    call("slide_add_shape", page_index=page, **rect(page, 45, 88, 870, 1, "D7E2E0"))
    add_texts(page, [
        txt(page, 45, 45, 870, 29, title, 24, "16292C", True),
        txt(page, 45, 98, 870, 17, subtitle, 11.25, "5C7375"),
        txt(page, 45, 514, 167, 13, "医盾 MedShield · 医保合规自查自纠", 10.5, "5C7375"),
        txt(page, 903, 514, 12, 13, str(page_no), 10.5, "5C7375"),
    ])


OVERVIEW = [
    ("01", "季度自查报告", "汇报季度结果，支撑迎检与决策",
     "范围与期间、规则版本、问题汇总、风险结论与闭环率",
     "季度验收、院办公会、上级检查准备", "Word/PDF 报告 + 图表摘要"),
    ("02", "问题清单与风险分级表", "逐条定位问题与依据，供复核分派",
     "问题明细、规则编号与条款出处、分级、责任科室建议",
     "医保办复核、科室反馈、专项治理", "Excel 明细 + 看板视图"),
    ("03", "整改台账与复验记录", "跟踪责任、时限与销号，形成闭环证据",
     "责任科室、整改建议、时限、复验结论、销号状态",
     "进度督办、闭环率统计、迎检举证", "Excel 台账 + 状态看板"),
    ("04", "地区规则包版本与差异说明", "说明适用规则来源、版本变化与属地差异",
     "国家/地方/协议包版本、增删项、院内制度启用状态",
     "规则更新确认、口径对齐、审计追溯", "版本清单 + 差异对照表"),
    ("05", "运行与日志摘要（脱敏）", "证明本地运行与数据处理合规",
     "取水记录、规则执行与调用摘要、权限与操作日志、脱敏说明",
     "信息科巡检、隐私审查、验收归档", "脱敏 PDF/Excel 摘要"),
    ("06", "下季度风险提示与培训建议", "把本季问题转为下季预防动作",
     "高频问题与科室分布、规则更新提示、培训主题与对象",
     "下季度启动会、科室培训计划", "一页式提示清单 + 建议表"),
]


def overview_slide(page):
    blank_slide(page)
    page_chrome(page, "季度交付物总览：六项成果一览",
                "每项交付物按名称、用途、核心内容、适用场景与呈现格式统一说明；结论以人工复核签署为准。", 19)
    call("slide_add_table", page_index=page, x=45, y=112, w=870, h=329, rows=7, cols=6)
    info = call("slide_get_page_info", page_index=page)
    tid = None
    for s in json.loads(info).get("shapes", []):
        if s.get("type") == "table":
            tid = s["id"]
    if not tid:
        raise SystemExit("table not found")
    rows = [("编号", "交付物名称", "用途", "核心内容", "适用场景", "呈现格式")] + OVERVIEW
    for r, row in enumerate(rows):
        for c, value in enumerate(row):
            call("slide_set_cell_text", page_index=page, shape_id=tid, row=r, col=c, text=value)
    # header
    call("slide_set_cell_style", page_index=page, shape_id=tid,
         start_row=0, start_col=0, row_span=1, col_span=6,
         fill_color="0E5C63", font_color="FFFFFF", font_name="微软雅黑",
         font_size=12, bold=True, vertical_align="ctr",
         margin_left=6, margin_right=4, margin_top=3, margin_bottom=3)
    # zebra rows
    for r in (1, 3, 5):
        call("slide_set_cell_style", page_index=page, shape_id=tid,
             start_row=r, start_col=0, row_span=1, col_span=6, fill_color="F7F9F8")
    # base typography for data rows
    call("slide_set_cell_style", page_index=page, shape_id=tid,
         start_row=1, start_col=0, row_span=6, col_span=6,
         font_name="微软雅黑", font_size=10.5, font_color="16292C", vertical_align="ctr",
         margin_left=6, margin_right=4, margin_top=3, margin_bottom=3)
    call("slide_set_cell_style", page_index=page, shape_id=tid,
         start_row=1, start_col=0, row_span=6, col_span=1,
         font_color="0E5C63", bold=True)
    call("slide_set_cell_style", page_index=page, shape_id=tid,
         start_row=1, start_col=1, row_span=6, col_span=1,
         font_color="16292C", bold=True)
    # note bar
    call("slide_add_shape", page_index=page, **rect(page, 45, 450, 870, 38, "E6F1EF"))
    add_texts(page, [
        txt(page, 56, 460, 60, 18, "说明", 13.5, "0E5C63", True),
        txt(page, 118, 460, 780, 18,
            "AI 输出为初稿；结论以人工复核签署为准。规则条款、支付标准与阈值以官方最新文本及属地医保服务协议为准。",
            12, "16292C"),
    ])


DETAILS = {
    19: [
        ("01", "季度自查报告（含范围、规则版本与结论）",
         "向院领导与医保办汇报季度自查结果，支撑迎检与管理决策",
         "检查范围与期间、适用规则版本、问题汇总、风险结论与整改闭环率",
         "季度验收会、院办公会、上级检查准备",
         "正式报告（Word/PDF），附图表摘要与结论签署页"),
        ("02", "问题清单与风险分级表",
         "逐条定位问题与依据，供复核、分派与跟踪",
         "问题明细、规则编号与政策条款出处、金额/频次/严重度分级、责任科室建议",
         "医保办复核会、科室问题反馈、专项治理筛选",
         "Excel 明细表 + 风险看板视图，支持筛选导出"),
        ("03", "整改台账与复验记录",
         "跟踪责任科室、时限与销号，形成可追溯的闭环证据",
         "问题描述、责任科室、整改建议、完成时限、复验结论与销号状态",
         "整改进度督办、季度闭环率统计、迎检举证",
         "Excel 台账 + 状态看板，附复验记录"),
    ],
    20: [
        ("04", "地区规则包版本与差异说明",
         "说明本季度适用规则的来源、版本变化与属地差异",
         "国家基线、省市地方包与年度协议包版本；增删变更项；院内制度启用状态",
         "规则更新确认、跨地区口径对齐、合规审计追溯",
         "版本清单 + 差异对照表（Excel/文档），随离线包导入"),
        ("05", "运行与日志摘要（脱敏）",
         "证明系统本地运行与数据处理合规，支撑安全与隐私审查",
         "抽取范围与取水记录、规则执行与模型调用摘要、账号权限与操作日志、去标识化说明",
         "信息科运维巡检、数据安全审查、验收材料归档",
         "脱敏摘要（PDF/Excel），按季度归档留存"),
        ("06", "下季度风险提示与培训建议",
         "把本季度问题转化为下季度预防动作与培训安排",
         "高频问题类型与科室分布、规则更新提示、培训主题与对象建议",
         "下季度启动会、科室培训计划、规则更新确认",
         "一页式风险提示清单 + 培训建议表（PPT/文档）"),
    ],
}


def detail_slide(page, title, subtitle, page_no, items):
    blank_slide(page)
    page_chrome(page, title, subtitle, page_no)
    shapes = []
    texts = []
    for i, (num, name, purpose, core, scene, fmt) in enumerate(items):
        y0 = 112 + i * 130
        shapes.append(rect(page, 45, y0, 54, 116, "0E5C63"))
        shapes.append(rect(page, 99, y0, 816, 116, "FFFFFF", border="D7E2E0"))
        texts.extend([
            txt(page, 58, y0 + 38, 28, 32, num, 22, "FFFFFF", True),
            txt(page, 115, y0 + 10, 780, 24, name, 16.5, "0E5C63", True),
            txt(page, 115, y0 + 40, 44, 18, "用途", 10.5, "0E5C63", True),
            txt(page, 160, y0 + 40, 285, 18, purpose, 11.25, "16292C"),
            txt(page, 455, y0 + 40, 60, 18, "适用场景", 10.5, "0E5C63", True),
            txt(page, 515, y0 + 40, 385, 18, scene, 11.25, "16292C"),
            txt(page, 115, y0 + 64, 60, 20, "核心内容", 10.5, "0E5C63", True),
            txt(page, 175, y0 + 64, 725, 20, core, 11.25, "16292C"),
            txt(page, 115, y0 + 90, 60, 18, "呈现格式", 10.5, "0E5C63", True),
            txt(page, 175, y0 + 90, 725, 18, fmt, 11.25, "16292C"),
        ])
    call("slide_add_shapes", page_index=page, shapes=shapes)
    add_texts(page, texts)


SHOTS = [
    ("01", "季度自查报告", "Word/PDF · 图表摘要", "shot01.png"),
    ("02", "问题清单与风险分级表", "Excel 明细 · 看板视图", "shot02.png"),
    ("03", "整改台账与复验记录", "Excel 台账 · 状态看板", "shot03.png"),
    ("04", "地区规则包版本与差异说明", "版本清单 · 差异对照表", "shot04.png"),
    ("05", "运行与日志摘要（脱敏）", "脱敏 PDF/Excel · 按季归档", "shot05.png"),
    ("06", "下季度风险提示与培训建议", "一页式提示 · 培训建议表", "shot06.png"),
]
SHOT_DIR = "C:/Users/Administrator/AppData/Local/Temp/medshield_shots/"


def screenshot_slide(page, title, page_no, items):
    blank_slide(page)
    page_chrome(page, title,
                "以下为界面示意，非真实系统截图；数值为演示占位符，不含真实患者信息。", page_no)
    for i, (num, name, fmt, filename) in enumerate(items):
        x = 45 + i * 295
        call("slide_add_image", page_index=page, x=x, y=130, w=280, h=158,
             image=SHOT_DIR + filename, corner_radius=1200)
        call("slide_add_shape", page_index=page, **rect(page, x, 294, 280, 40, "E6F1EF"))
        add_texts(page, [
            txt(page, x + 10, 298, 260, 18, num + " " + name, 12, "0E5C63", True),
            txt(page, x + 10, 316, 260, 14, fmt, 10.5, "5C7375"),
        ])
    call("slide_add_shape", page_index=page, **rect(page, 45, 440, 870, 38, "E6F1EF"))
    add_texts(page, [
        txt(page, 56, 450, 848, 18,
            "说明｜截图为界面示意，用于展示交付物形态；实际内容以季度服务确认单和人工复核签署结论为准。",
            12, "16292C"),
    ])


def bump_coordination_page_number():
    page = 23
    call("slide_set_text", page_index=page, shape_id="fsnoey", text="24")
    call("slide_set_text_property", page_index=page, shape_id="fsnoey",
         index=0, count=2, font_name="微软雅黑", font_size=10.5, color="5C7375")


if __name__ == "__main__":
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    if stage in ("all", "s1"):
        rebuild_coordination_slide()
    if stage in ("all", "s2"):
        overview_slide(18)
        detail_slide(19, "交付物说明（一）：报告、问题清单与整改台账",
                     "统一按“用途—核心内容—适用场景—呈现格式”查阅；AI 输出为初稿，结论以人工复核签署为准。",
                     20, DETAILS[19])
        detail_slide(20, "交付物说明（二）：规则、日志与下季度建议",
                     "统一按“用途—核心内容—适用场景—呈现格式”查阅；规则条款与阈值以官方最新文本及属地协议为准。",
                     21, DETAILS[20])
    if stage in ("all", "s3"):
        screenshot_slide(21, "交付物截图示意（一）：报告、清单与台账", 22, SHOTS[:3])
        screenshot_slide(22, "交付物截图示意（二）：规则、日志与建议", 23, SHOTS[3:])
        bump_coordination_page_number()
    print("DONE", stage)
