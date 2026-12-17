# -*- coding: utf-8 -*-
"""ePRO 系统报价明细表 —— 含税总价 31.8 万元（AI 占比 55%，税率 6%）"""
try:
    import openpyxl
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "openpyxl>=3.1.0"])
    import openpyxl

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

def xl_color(css_hex: str) -> str:
    value = css_hex.removeprefix("#").upper()
    if len(value) != 6:
        raise ValueError(f"Expected #RRGGBB, got: {css_hex}")
    return "FF" + value

XL_PRIMARY   = xl_color("#4472C4")
XL_DEEP      = xl_color("#2F5597")
XL_LIGHT     = xl_color("#D9E2F3")
XL_CALC      = xl_color("#F2F2F2")
XL_SOFT      = xl_color("#FAFBFD")
XL_BORDER    = xl_color("#BFBFBF")
XL_WHITE     = xl_color("#FFFFFF")
XL_INK       = xl_color("#1A1A1A")
XL_AI        = xl_color("#E8F0FE")

thin = Side(style="thin", color=XL_BORDER)
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
FONT = "Microsoft YaHei"

wb = Workbook()
wb.properties.title = "ePRO系统报价明细表"

# ============ Sheet 1: 报价明细 ============
ws = wb.active
ws.title = "报价明细"
ws.sheet_view.showGridLines = False

# 锚点：标题1、口径2、表头3、数据4~21(18项)、含税合计22、不含税23、税额24、大写25
TITLE_ROW, SUB_ROW, HEAD_ROW = 1, 2, 3
DATA_START, DATA_END = 4, 21
TOTAL_ROW = 22
TAX_BASE_ROW = 23
TAX_AMT_ROW = 24
CAPITAL_ROW = 25
TAX_RATE = 0.06

headers = ["序号", "费用类别", "报价项目", "主要工作内容 / 交付物", "数量", "单位", "含税单价（元）", "含税金额（元）", "备注"]

# (序号, 类别, 项目, 工作内容, 数量, 单位, 含税单价, 备注) —— 单项均非整数，含税合计 318,000.00
# AI 类 8 项合计 174,900.00（占 55%），非 AI 类合计 143,100.00（占 45%）
data = [
    (1,  "软件开发", "需求调研与方案设计", "需求调研、用户需求说明(URS)、总体架构与详细设计、原型与界面确认", 1, "项", 11225.60, "交付 URS 及设计文档"),
    (2,  "软件开发", "患者端 H5 开发", "验证码登录/扫码注册、任务列表与倒计时、表单渲染与校验、断网续传、提交防重、预警上报、脱敏个人信息", 1, "项", 25663.40, "响应 ▲9.1—9.6"),
    (3,  "软件开发", "微信小程序端开发", "微信授权与手机号登录、扫码注册、订阅消息、与 H5 同源的业务内核与数据模型", 1, "项", 22378.80, "双端同源、体验一致"),
    (4,  "软件开发", "研究者工作台开发", "研究概览、预警事项处理、平台内私信、eClinRO 数据核查与需跟进标记", 1, "项", 19148.50, "含消息中心全程留痕"),
    (5,  "软件开发", "系统管理后台开发", "项目与量表配置、消息触达策略、预警规则、用户权限、多中心数据看板", 1, "项", 15604.70, "角色隔离与权限管控"),
    (6,  "软件开发", "消息互动与预警引擎", "5 种分级互动方式、阈值/关键词预警规则引擎、审计日志留痕", 1, "项", 20861.30, "5 种互动 + 预警闭环"),
    (7,  "AI 智能模块", "AI 智能预警与风险分层", "评分趋势建模、脱落风险预测、风险高/中/低分级、特征贡献度可解释输出、规则与模型双引擎", 1, "项", 28120.60, "需研究者确认，不替代判断"),
    (8,  "AI 智能模块", "NLP 不良事件抽取", "补充说明非结构化文本的实体识别、MedDRA 首选术语编码建议、原文片段与置信度留痕", 1, "项", 24650.40, "抽取结果人工确认后写入"),
    (9,  "AI 智能模块", "AI 辅助数据质量核查", "逻辑矛盾、离群填写、直线/随机作答模式、跨访视异常波动检测，生成疑点清单", 1, "项", 19480.70, "仅标记疑点，不自动改数"),
    (10, "AI 智能模块", "智能随访助手", "基于知识库 RAG 的常见问题应答、填写引导、意图识别与人工转接", 1, "项", 16650.30, "医疗问题一律转人工"),
    (11, "AI 智能模块", "自适应量表（CAT）", "基于项目反应理论(IRT)动态选题、条目库与选题策略、选题路径与版本留痕", 1, "项", 13240.80, "保证评估质量、减轻负担"),
    (12, "AI 智能模块", "大模型接入与推理费用", "大模型 API 调用与模型授权、推理算力与并发配额、用量监控与成本留痕、模型版本与降级策略", 1, "项", 27760.50, "新增：模型调用与推理资源"),
    (13, "AI 智能模块", "强化学习优化模块", "依从性反馈奖励建模、个性化触达时机与内容策略优化、离线仿真评估、策略变更审批与留痕", 1, "项", 18830.90, "新增：策略优化需人工审核"),
    (14, "AI 智能模块", "RAG 向量化与知识库构建", "文档分词与切片、Embedding 向量化、向量库建设与检索增强、知识库更新与召回质量评估", 1, "项", 26165.80, "新增：含分词与向量库导入"),
    (15, "集成与数据", "CTMS/EDC 对接与数据迁移", "现有 CTMS/EDC 接口适配与对接、业务数据安全迁移、一致性校验与报告", 1, "项", 12474.60, "响应 ▲10.1 / ▲10.3"),
    (16, "合规验证", "GAMP5 CSV 验证", "URS/FDS/TDS、IQ/OQ/PQ、AI 模型验证（模型版本/数据快照/指标/变更控制）、VR、RTM", 1, "项", 10674.40, "响应 ▲10.2，出具承诺书"),
    (17, "实施服务", "部署实施与培训验收", "环境部署、分层培训、试运行支持、验收测试与成果文档移交", 1, "项", 5068.70, "16 周交付"),
    (18, "运维服务", "2 年免费运维服务", "7×24 稳定运行、5×8 远程支持、2 小时响应、漏洞加固与等保配合", 1, "项", 0, "验收起 2 年免费（原值 ￥24,000）"),
]

# --- 标题区 ---
ws.merge_cells(start_row=TITLE_ROW, start_column=1, end_row=TITLE_ROW, end_column=9)
c = ws.cell(TITLE_ROW, 1, "ePRO 系统（患者信息采集管理系统）报价明细表")
c.font = Font(name=FONT, size=16, bold=True, color=XL_WHITE)
c.fill = PatternFill("solid", fgColor=XL_DEEP)
c.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[TITLE_ROW].height = 34

ws.merge_cells(start_row=SUB_ROW, start_column=1, end_row=SUB_ROW, end_column=9)
c = ws.cell(SUB_ROW, 1, "报价口径：含税总价 ￥318,000.00（增值税税率 6%，含 2 年免费运维）　|　AI 智能模块占比 55%　|　交付周期：合同签订起 16 周　|　报价日期：2026-11-24　|　报价有效期：90 天")
c.font = Font(name=FONT, size=10, color=XL_INK)
c.fill = PatternFill("solid", fgColor=XL_LIGHT)
c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
ws.row_dimensions[SUB_ROW].height = 26

# --- 表头 ---
for j, h in enumerate(headers, start=1):
    c = ws.cell(HEAD_ROW, j, h)
    c.font = Font(name=FONT, size=10, bold=True, color=XL_WHITE)
    c.fill = PatternFill("solid", fgColor=XL_PRIMARY)
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c.border = BORDER
ws.row_dimensions[HEAD_ROW].height = 30

# --- 数据区 ---
for i, (no, cat, item, desc, qty, unit, price, note) in enumerate(data):
    r = DATA_START + i
    is_ai = (cat == "AI 智能模块")
    base = XL_AI if is_ai else (XL_SOFT if i % 2 == 1 else XL_WHITE)
    vals = [no, cat, item, desc, qty, unit, price]
    for j, v in enumerate(vals, start=1):
        c = ws.cell(r, j, v)
        c.fill = PatternFill("solid", fgColor=base)
        c.border = BORDER
        c.font = Font(name=FONT, size=10, bold=(j == 3 and is_ai), color=XL_INK)
        if j in (1, 2, 5, 6):
            c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        elif j == 7:
            c.alignment = Alignment(horizontal="right", vertical="center")
            c.number_format = '¥#,##0.00'
        else:
            c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    c = ws.cell(r, 8, f"=E{r}*G{r}")
    c.fill = PatternFill("solid", fgColor=XL_CALC)
    c.border = BORDER
    c.font = Font(name=FONT, size=10, bold=True, color=XL_INK)
    c.alignment = Alignment(horizontal="right", vertical="center")
    c.number_format = '¥#,##0.00'
    c = ws.cell(r, 9, note)
    c.fill = PatternFill("solid", fgColor=base)
    c.border = BORDER
    c.font = Font(name=FONT, size=9, color=XL_INK)
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    ws.row_dimensions[r].height = 38

# --- 含税合计行 ---
ws.merge_cells(start_row=TOTAL_ROW, start_column=1, end_row=TOTAL_ROW, end_column=7)
c = ws.cell(TOTAL_ROW, 1, "合计（含税总价）")
c.font = Font(name=FONT, size=11, bold=True, color=XL_WHITE)
c.fill = PatternFill("solid", fgColor=XL_DEEP)
c.alignment = Alignment(horizontal="right", vertical="center")
c.border = BORDER
c = ws.cell(TOTAL_ROW, 8, f"=SUM(H{DATA_START}:H{DATA_END})")
c.font = Font(name=FONT, size=12, bold=True, color=XL_WHITE)
c.fill = PatternFill("solid", fgColor=XL_DEEP)
c.alignment = Alignment(horizontal="right", vertical="center")
c.number_format = '¥#,##0.00'
c.border = BORDER
c = ws.cell(TOTAL_ROW, 9, "含税6%")
c.font = Font(name=FONT, size=10, bold=True, color=XL_WHITE)
c.fill = PatternFill("solid", fgColor=XL_DEEP)
c.alignment = Alignment(horizontal="center", vertical="center")
c.border = BORDER
ws.row_dimensions[TOTAL_ROW].height = 30

# --- 税拆分 ---
ws.merge_cells(start_row=TAX_BASE_ROW, start_column=1, end_row=TAX_BASE_ROW, end_column=7)
c = ws.cell(TAX_BASE_ROW, 1, "其中：不含税金额")
c.font = Font(name=FONT, size=10, color=XL_INK)
c.fill = PatternFill("solid", fgColor=XL_LIGHT)
c.alignment = Alignment(horizontal="right", vertical="center")
c.border = BORDER
c = ws.cell(TAX_BASE_ROW, 8, f'=ROUND(H{TOTAL_ROW}/(1+{TAX_RATE}),2)')
c.font = Font(name=FONT, size=10, color=XL_INK)
c.fill = PatternFill("solid", fgColor=XL_CALC)
c.alignment = Alignment(horizontal="right", vertical="center")
c.number_format = '¥#,##0.00'
c.border = BORDER
c = ws.cell(TAX_BASE_ROW, 9, "含税价 ÷(1+6%)")
c.font = Font(name=FONT, size=9, color=XL_INK)
c.fill = PatternFill("solid", fgColor=XL_LIGHT)
c.alignment = Alignment(horizontal="center", vertical="center")
c.border = BORDER

ws.merge_cells(start_row=TAX_AMT_ROW, start_column=1, end_row=TAX_AMT_ROW, end_column=7)
c = ws.cell(TAX_AMT_ROW, 1, "　　　增值税额（税率 6%）")
c.font = Font(name=FONT, size=10, color=XL_INK)
c.fill = PatternFill("solid", fgColor=XL_LIGHT)
c.alignment = Alignment(horizontal="right", vertical="center")
c.border = BORDER
c = ws.cell(TAX_AMT_ROW, 8, f'=H{TOTAL_ROW}-H{TAX_BASE_ROW}')
c.font = Font(name=FONT, size=10, color=XL_INK)
c.fill = PatternFill("solid", fgColor=XL_CALC)
c.alignment = Alignment(horizontal="right", vertical="center")
c.number_format = '¥#,##0.00'
c.border = BORDER
c = ws.cell(TAX_AMT_ROW, 9, "含税价 - 不含税价")
c.font = Font(name=FONT, size=9, color=XL_INK)
c.fill = PatternFill("solid", fgColor=XL_LIGHT)
c.alignment = Alignment(horizontal="center", vertical="center")
c.border = BORDER

# --- 大写金额 ---
ws.merge_cells(start_row=CAPITAL_ROW, start_column=1, end_row=CAPITAL_ROW, end_column=9)
c = ws.cell(CAPITAL_ROW, 1, "金额大写：人民币叁拾壹万捌仟元整（¥318,000.00，含税 6%；其中 AI 模块 ￥174,900.00 占 55%）")
c.font = Font(name=FONT, size=11, bold=True, color=XL_DEEP)
c.alignment = Alignment(horizontal="left", vertical="center")
ws.row_dimensions[CAPITAL_ROW].height = 26
ws.row_dimensions[TAX_BASE_ROW].height = 22
ws.row_dimensions[TAX_AMT_ROW].height = 22

# --- 右侧分类汇总区（K:M） ---
cat_headers_row = 3
for col, name in zip((11, 12, 13), ["费用类别汇总", "金额（元）", "占比"]):
    c = ws.cell(cat_headers_row, col, name)
    c.font = Font(name=FONT, size=10, bold=True, color=XL_WHITE)
    c.fill = PatternFill("solid", fgColor=XL_PRIMARY)
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.border = BORDER
ws.row_dimensions[cat_headers_row].height = 30

categories = ["软件开发", "AI 智能模块", "集成与数据", "合规验证", "实施服务", "运维服务"]
for i, cat in enumerate(categories):
    r = cat_headers_row + 1 + i
    c = ws.cell(r, 11, cat)
    c.font = Font(name=FONT, size=10, color=XL_INK)
    c.fill = PatternFill("solid", fgColor=(XL_AI if cat == "AI 智能模块" else XL_LIGHT))
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.border = BORDER
    c = ws.cell(r, 12, f'=SUMIF($B${DATA_START}:$B${DATA_END},K{r},$H${DATA_START}:$H${DATA_END})')
    c.font = Font(name=FONT, size=10, color=XL_INK)
    c.alignment = Alignment(horizontal="right", vertical="center")
    c.number_format = '¥#,##0.00'
    c.border = BORDER
    c = ws.cell(r, 13, f'=IF(OR($H${TOTAL_ROW}="",$H${TOTAL_ROW}=0),"",L{r}/$H${TOTAL_ROW})')
    c.font = Font(name=FONT, size=10, color=XL_INK)
    c.alignment = Alignment(horizontal="right", vertical="center")
    c.number_format = '0.0%'
    c.border = BORDER

sr = cat_headers_row + 1 + len(categories)
c = ws.cell(sr, 11, "合计")
c.font = Font(name=FONT, size=10, bold=True, color=XL_WHITE)
c.fill = PatternFill("solid", fgColor=XL_DEEP)
c.alignment = Alignment(horizontal="center", vertical="center")
c.border = BORDER
c = ws.cell(sr, 12, f"=SUM(L{cat_headers_row+1}:L{sr-1})")
c.font = Font(name=FONT, size=10, bold=True, color=XL_WHITE)
c.fill = PatternFill("solid", fgColor=XL_DEEP)
c.alignment = Alignment(horizontal="right", vertical="center")
c.number_format = '¥#,##0.00'
c.border = BORDER
c = ws.cell(sr, 13, f'=IF(OR($H${TOTAL_ROW}="",$H${TOTAL_ROW}=0),"",L{sr}/$H${TOTAL_ROW})')
c.font = Font(name=FONT, size=10, bold=True, color=XL_WHITE)
c.fill = PatternFill("solid", fgColor=XL_DEEP)
c.alignment = Alignment(horizontal="right", vertical="center")
c.number_format = '0.0%'
c.border = BORDER

# --- 列宽 / 冻结 / 打印 ---
widths = {"A": 6, "B": 13, "C": 24, "D": 52, "E": 7, "F": 7, "G": 14, "H": 16, "I": 24,
          "J": 3, "K": 16, "L": 15, "M": 10}
for col, w in widths.items():
    ws.column_dimensions[col].width = w
ws.freeze_panes = "A4"
ws.auto_filter.ref = f"A{HEAD_ROW}:I{DATA_END}"
ws.page_setup.orientation = "landscape"
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 0
ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.print_area = f"A1:M{CAPITAL_ROW}"

# ============ Sheet 2: 报价说明 ============
ws2 = wb.create_sheet("报价说明")
ws2.sheet_view.showGridLines = False
ws2.column_dimensions["A"].width = 20
ws2.column_dimensions["B"].width = 96
ws2.merge_cells("A1:B1")
c = ws2.cell(1, 1, "报价说明与商务条款")
c.font = Font(name=FONT, size=14, bold=True, color=XL_WHITE)
c.fill = PatternFill("solid", fgColor=XL_DEEP)
c.alignment = Alignment(horizontal="center", vertical="center")
ws2.row_dimensions[1].height = 32

notes = [
    ("报价口径", "本报价为含税总价，人民币叁拾壹万捌仟元整（¥318,000.00），增值税税率 6%（不含税金额 ¥300,000.00，增值税额 ¥18,000.00）；其中 AI 智能模块 ¥174,900.00、占比 55%。包含系统设计、开发、AI 智能模块（含大模型调用与推理资源）、集成、合规验证、实施培训及验收合格起 2 年免费运维服务的全部费用。"),
    ("报价依据", "依据《患者信息采集管理系统技术参数》及《ePRO 系统技术实现方案（V1.1，含 AI 智能辅助模块）》的建设范围编制，覆盖患者端 H5 + 微信小程序、研究者工作台、系统管理后台、5 种互动体系、8 个 AI 智能模块与 CTMS/EDC 对接。"),
    ("交付周期", "自合同签订之日起 16 周内完成需求调研、设计、开发（含 AI 模块）、集成、GAMP5 验证（含 AI 模型验证）、试运行与验收交付。"),
    ("付款方式（建议）", "合同签订后 30%（预付款）；功能开发完成并进入验证阶段 40%；验收合格后 30%。具体以合同约定为准。"),
    ("AI 模块范围", "共 8 项：AI 智能预警与风险分层、NLP 不良事件抽取（MedDRA 编码建议）、AI 辅助数据质量核查、智能随访助手、自适应量表（CAT），以及本次新增的大模型接入与推理费用、强化学习优化模块、RAG 向量化与知识库构建。AI 输出仅作研究者决策参考，不替代医疗判断；强化学习策略变更须人工审核。"),
    ("费用包含", "需求调研与 URS、双端开发、研究者/管理端开发、5 种互动方式与预警引擎、8 个 AI 智能模块（含大模型 API 调用与推理算力资源、文档分词与向量库构建）、CTMS/EDC 接口对接、现有业务数据迁移、GAMP5 CSV 验证（含 AI 模型验证）全套文档、部署实施、分层培训、验收支持、2 年免费运维。"),
    ("费用不含", "第三方软件/平台授权费、微信认证费、短信通道费、硬件与网络环境建设费用；大模型费用已按报价内用量额度计入，超额度调用按实际另行协商；如需我方代办其他事项，按实际发生另行协商。"),
    ("运维服务承诺", "7×24 小时稳定运行；5×8 小时无限次远程技术支持；接通知后 2 小时响应，重大故障 24 小时内排除、一般故障 2 个工作日内排除；远程无法解决 48 小时内到场；免费维护期 2 年。"),
    ("合规与承诺", "竣工验收前完成 GAMP5 框架下 IQ/OQ/PQ（含 AI 模型验证）并交付全套验证文档；出具现有数据安全迁移、GAMP5 验证、CTMS/EDC 对接三项书面承诺书；配合等保测评与漏洞加固。"),
    ("交付成果", "源代码、实施环境配置说明、需求调研说明书、系统设计说明（含 AI 模块设计）、数据库字典、接口说明书、用户手册、维护说明、系统验证文档（含 IQ/OQ/PQ 与 AI 模型验证）、管理员手册、培训资料及管理文档（电子化版本 + 交付清单）。"),
    ("报价有效期", "自报价日起 90 天内有效。"),
]
r = 3
for k, v in notes:
    c = ws2.cell(r, 1, k)
    c.font = Font(name=FONT, size=10, bold=True, color=XL_DEEP)
    c.fill = PatternFill("solid", fgColor=XL_LIGHT)
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    c.border = BORDER
    c = ws2.cell(r, 2, v)
    c.font = Font(name=FONT, size=10, color=XL_INK)
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    c.border = BORDER
    ws2.row_dimensions[r].height = 46
    r += 1

out = "D:/d/workBubddy_workspace/ePro/交付物/ePro系统报价明细表.xlsx"
wb.save(out)
print("SAVED:", out)
print("SHEETS:", wb.sheetnames)
print("含税合计校验:", sum(d[6] for d in data))
