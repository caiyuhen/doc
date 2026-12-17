# -*- coding: utf-8 -*-
"""生成《小程序开发报价表文档》xlsx —— 15 项明细，公式联动，合计 52,800 元"""
try:
    import openpyxl
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "openpyxl>=3.1.0"])
    import openpyxl

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation


def xl_color(css_hex: str) -> str:
    value = css_hex.removeprefix("#").upper()
    if len(value) != 6:
        raise ValueError(f"Expected #RRGGBB, got: {css_hex}")
    return "FF" + value


XL_PRIMARY = xl_color("#4472C4")
XL_WHITE = xl_color("#FFFFFF")
XL_LIGHT = xl_color("#D9E2F3")
XL_CALC = xl_color("#F2F2F2")
XL_ACCENT = xl_color("#2F5597")
XL_BORDER = xl_color("#BFBFBF")
XL_TEXT = xl_color("#1A1A1A")

FONT_NAME = "微软雅黑"
thin = Side(style="thin", color=XL_BORDER)
medium = Side(style="medium", color=XL_PRIMARY)
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)

wb = Workbook()
ws = wb.active
ws.title = "开发报价明细"
wb.properties.title = "小程序开发报价表文档"
wb.properties.subject = "男科ED与心脑血管风险预测模型ePRO小程序开发报价"

# ---- 锚点 ----
TITLE_ROW = 1
INFO_ROW = 2
HEADER_ROW = 3
DATA_START = 4
DATA_END = 18          # 15 项明细
TOTAL_ROW = 19
AMOUNT_ROW = 20
NOTE_START = 22

# ---- 明细数据：(序号, 模块, 功能项, 开发内容, 人天, 单价, 备注) ----
rows = [
    (1,  "需求梳理",   "业务流程调研",
         "调研ED患者随访与心脑血管风险筛查流程，明确患者、医生、管理员角色与业务场景，输出需求规格说明书",
         2, 1000, "含1轮需求确认"),
    (2,  "需求梳理",   "量表与指标选型",
         "确定IIEF-5等标准量表与风险因素字段，定义风险预测输入变量及分级输出规则",
         1, 1000, "依据临床指南"),
    (3,  "UI/UX设计", "患者端界面设计",
         "首页、问卷填写、风险报告、消息提醒、医患沟通等页面的视觉与交互设计",
         3, 1200, "含2轮修改"),
    (4,  "UI/UX设计", "医生端界面设计",
         "患者列表、报告详情、随访管理、沟通面板等页面设计",
         2, 1200, "含2轮修改"),
    (5,  "前端开发",   "患者端基础框架",
         "微信登录授权、首页、个人中心、路由与状态管理等基础框架搭建",
         2, 1500, "微信小程序端"),
    (6,  "前端开发",   "患者端数据采集",
         "问卷/量表（IIEF-5等）、基础信息、病史、生活方式录入，含逻辑跳转与表单校验",
         5, 1500, "核心模块"),
    (7,  "前端开发",   "风险结果展示",
         "风险等级可视化、历史趋势图与个性化健康建议展示",
         2, 1500, "含图表组件"),
    (8,  "前端开发",   "医生端工作台",
         "患者管理、报告查看、随访计划、医患沟通界面开发",
         4, 1500, "含随访任务列表"),
    (9,  "后端开发",   "数据模型与API",
         "用户、问卷、报告、随访、消息等数据表设计与RESTful接口开发",
         6, 1500, "含数据库设计"),
    (10, "后端开发",   "风险预测引擎",
         "风险评分计算、预测模型集成、结果生成与解释文本输出",
         3, 1500, "含规则配置"),
    (11, "接口与联调", "消息与第三方接口",
         "微信订阅消息、内容安全接口及院内系统对接预留",
         2, 1200, "按微信规范"),
    (12, "测试",       "功能与集成测试",
         "测试用例编写、功能回归、前后端数据流一致性验证",
         2, 1200, "输出测试报告"),
    (13, "测试",       "安全与性能测试",
         "权限验证、隐私合规检查、并发压测与缺陷修复",
         1, 1200, "含整改复测"),
    (14, "部署上线",   "环境部署与提审",
         "生产环境配置、小程序提审、上线验证与运行监控",
         2, 1200, "含上线支持"),
    (15, "交付培训",   "文档与培训",
         "操作手册、部署文档编写及使用培训",
         2, 1200, "远程培训1次"),
]

# ---- 标题区 ----
ws.merge_cells(start_row=TITLE_ROW, start_column=1, end_row=TITLE_ROW, end_column=8)
c = ws.cell(TITLE_ROW, 1, "小程序开发报价表")
c.font = Font(name=FONT_NAME, size=18, bold=True, color=XL_ACCENT)
c.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[TITLE_ROW].height = 32

ws.merge_cells(start_row=INFO_ROW, start_column=1, end_row=INFO_ROW, end_column=8)
c = ws.cell(INFO_ROW, 1,
            "项目名称：男科ED与心脑血管风险预测模型ePRO小程序　|　报价日期：2026-12-02　|　报价有效期：30天")
c.font = Font(name=FONT_NAME, size=10, color=XL_TEXT)
c.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[INFO_ROW].height = 22

# ---- 表头 ----
headers = ["序号", "模块", "功能项", "开发内容", "人天", "单价（元/人天）", "小计（元）", "备注"]
for col, name in enumerate(headers, 1):
    cell = ws.cell(HEADER_ROW, col, name)
    cell.font = Font(name=FONT_NAME, size=10, bold=True, color=XL_WHITE)
    cell.fill = PatternFill("solid", fgColor=XL_PRIMARY)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = BORDER
ws.row_dimensions[HEADER_ROW].height = 28

# ---- 明细区（人天/单价为输入，小计为公式） ----
for i, (seq, module, item, content, days, price, note) in enumerate(rows):
    r = DATA_START + i
    ws.cell(r, 1, seq)
    ws.cell(r, 2, module)
    ws.cell(r, 3, item)
    ws.cell(r, 4, content)
    ws.cell(r, 5, days)
    ws.cell(r, 6, price)
    ws.cell(r, 7, f"=E{r}*F{r}")   # 小计 = 人天 × 单价
    ws.cell(r, 8, note)
    for col in range(1, 9):
        cell = ws.cell(r, col)
        cell.font = Font(name=FONT_NAME, size=10, color=XL_TEXT)
        cell.border = BORDER
        if col in (1, 2, 3, 5, 6, 7):
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        else:
            cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        if col in (5, 6):
            cell.fill = PatternFill("solid", fgColor=XL_LIGHT)   # 输入区
        if col == 7:
            cell.fill = PatternFill("solid", fgColor=XL_CALC)    # 计算区
            cell.number_format = '¥#,##0.00'
        if col in (5, 6):
            cell.number_format = '#,##0'

# ---- 合计行 ----
ws.merge_cells(start_row=TOTAL_ROW, start_column=1, end_row=TOTAL_ROW, end_column=2)
c = ws.cell(TOTAL_ROW, 1, "合计")
c.font = Font(name=FONT_NAME, size=11, bold=True, color=XL_WHITE)
c.fill = PatternFill("solid", fgColor=XL_ACCENT)
c.alignment = Alignment(horizontal="center", vertical="center")
for col in (3, 4):
    cell = ws.cell(TOTAL_ROW, col)
    cell.fill = PatternFill("solid", fgColor=XL_ACCENT)
    cell.border = BORDER
cell = ws.cell(TOTAL_ROW, 5, f"=SUM(E{DATA_START}:E{DATA_END})")
cell.font = Font(name=FONT_NAME, size=11, bold=True, color=XL_WHITE)
cell.fill = PatternFill("solid", fgColor=XL_ACCENT)
cell.alignment = Alignment(horizontal="center", vertical="center")
cell.number_format = '#,##0'
cell.border = BORDER
cell = ws.cell(TOTAL_ROW, 6)
cell.fill = PatternFill("solid", fgColor=XL_ACCENT)
cell.border = BORDER
cell = ws.cell(TOTAL_ROW, 7, f"=SUM(G{DATA_START}:G{DATA_END})")
cell.font = Font(name=FONT_NAME, size=12, bold=True, color=XL_WHITE)
cell.fill = PatternFill("solid", fgColor=XL_ACCENT)
cell.alignment = Alignment(horizontal="center", vertical="center")
cell.number_format = '¥#,##0.00'
cell.border = BORDER
cell = ws.cell(TOTAL_ROW, 8, "含税")
cell.font = Font(name=FONT_NAME, size=10, bold=True, color=XL_WHITE)
cell.fill = PatternFill("solid", fgColor=XL_ACCENT)
cell.alignment = Alignment(horizontal="center", vertical="center")
cell.border = BORDER
ws.row_dimensions[TOTAL_ROW].height = 26

# ---- 税后总价 ----
ws.merge_cells(start_row=AMOUNT_ROW, start_column=1, end_row=AMOUNT_ROW, end_column=8)
c = ws.cell(AMOUNT_ROW, 1, "税后总价：人民币伍万贰仟捌佰元整（¥52,800.00）")
c.font = Font(name=FONT_NAME, size=13, bold=True, color=XL_ACCENT)
c.fill = PatternFill("solid", fgColor=XL_LIGHT)
c.alignment = Alignment(horizontal="center", vertical="center")
c.border = Border(top=medium, bottom=medium, left=thin, right=thin)
ws.row_dimensions[AMOUNT_ROW].height = 30

# ---- 报价说明 ----
notes = [
    "说明：",
    "1. 本报价为税后价（含税），已包含全部税费，合计金额与上方税后总价一致。",
    "2. 报价依据《男科ED与心脑血管风险预测模型ePRO小程序功能说明文档》的功能范围。",
    "3. 总工作量 39 人天，具体排期以双方确认的项目计划为准。",
    "4. 需求范围变更或新增功能另行报价；本报价自报价日起 30 天内有效。",
]
for i, text in enumerate(notes):
    r = NOTE_START + i
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=8)
    c = ws.cell(r, 1, text)
    c.font = Font(name=FONT_NAME, size=10, bold=(i == 0), color=XL_TEXT)
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    if i == 0:
        ws.row_dimensions[r].height = 18

# ---- 列宽 ----
for col, width in {"A": 7, "B": 14, "C": 20, "D": 56, "E": 8,
                   "F": 16, "G": 15, "H": 24}.items():
    ws.column_dimensions[col].width = width

# ---- 可用性 ----
ws.freeze_panes = "A4"
ws.auto_filter.ref = f"A{HEADER_ROW}:H{DATA_END}"

dv = DataValidation(
    type="list",
    formula1='"需求梳理,UI/UX设计,前端开发,后端开发,接口与联调,测试,部署上线,交付培训"',
    allow_blank=False,
)
ws.add_data_validation(dv)
dv.add(f"B{DATA_START}:B{DATA_END}")

# ---- 打印设置 ----
ws.page_setup.orientation = "landscape"
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 0
ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.print_area = f"A1:H{NOTE_START + len(notes) - 1}"
ws.print_title_rows = f"{HEADER_ROW}:{HEADER_ROW}"

wb.save("D:/d/workBubddy_workspace/男科/小程序开发报价表文档.xlsx")
print("saved")
