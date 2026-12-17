# -*- coding: utf-8 -*-
"""临床试验 CRO 服务交付物全例表（基线清单 + 执行跟踪 + 模块汇总 + 使用说明）
数据依据：《服务采购合同_A公司与CRO公司.docx》第二条"服务内容与范围"对照表；
模板编号对应《临床试验交付物模板包.docx》模板1-18。
本机无公式重算引擎，故全部使用静态基线值，不写入任何单元格公式。
"""
import sys
try:
    import openpyxl
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "openpyxl>=3.1.0"])
    import openpyxl

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.properties import PageSetupProperties
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter

OUT = r"D:/d/workBubddy_workspace/法务/CRO服务交付物全例表.xlsx"
TITLE = "CRO服务交付物全例表"


def xl_color(css_hex: str) -> str:
    value = css_hex.removeprefix("#").upper()
    if len(value) != 6:
        raise ValueError(f"Expected #RRGGBB, got: {css_hex}")
    return "FF" + value


XL_PRIMARY = xl_color("#4472C4")
XL_DARK = xl_color("#2F5597")
XL_WHITE = xl_color("#FFFFFF")
XL_INPUT = xl_color("#D9E2F3")
XL_BORDER = xl_color("#BFBFBF")
XL_ALT = xl_color("#F7FAFE")
XL_TEXT = xl_color("#1A1A1A")
XL_MUTED = xl_color("#5A6B85")
XL_GREEN_BG = xl_color("#C6EFCE")
XL_GREEN_FG = xl_color("#006100")
XL_YELLOW_BG = xl_color("#FFEB9C")
XL_YELLOW_FG = xl_color("#9C6500")
XL_BLUE_BG = xl_color("#DDEBF7")
XL_BLUE_FG = xl_color("#1F4E79")
XL_RED_BG = xl_color("#FFC7CE")
XL_RED_FG = xl_color("#9C0006")
XL_GREY_BG = xl_color("#F2F2F2")
XL_GREY_FG = xl_color("#595959")

THIN = Side(style="thin", color=XL_BORDER)
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
FONT = "微软雅黑"

M1 = "一、中心服务（SSU 中心调研）"
M2 = "二、项目管理服务"
M3 = "三、中心访视服务"
M4 = "四、项目文档管理"

S1 = "中心调研"
S2 = "项目进度跟进；项目各方协调"
S3A = "启动访视"
S3B = "常规监查访视、特殊访视"
S3C = "关中心访视"
S4A = "明确全项目文档管理标准，统一命名与版本标识规则"
S4B = "记录所有文档的流转、修改、审批全流程，确保操作可追溯"
S4C = "覆盖项目全流程所有文件，分类编号便于快速检索调取"

# A序号 B服务模块 C服务内容(合同原文) D交付物名称 E模板编号 F交付形式
# G交付时点/频次 H责任方 I验收标准要点 J填报示例 K归档要求 L状态 M实际交付日期 N备注
ROWS = [
    (1, M1, S1, "中心调研报告", "模板1", "电子版（附资质复印件）",
     "SSU 阶段、中心筛选前；每中心 1 份", "乙方 CRA 编制；甲方医学/运营负责人确认",
     "覆盖机构/伦理/PI/科室资源/设施/入组潜力六类信息；结论有数据支撑；调研人、项目主管、甲方三级签字",
     "结论：推荐；月均合格筛选 40 例；伦理审查周期 30 个工作日",
     "纳入受控文件清单（模板12）；随电子归档包（模板14）归档",
     "未启动", None, None),

    (2, M2, S2, "项目计划文档", "模板2", "电子版",
     "项目启动后 2 周内；变更时修订", "乙方项目经理编制；甲方项目负责人双签",
     "含目标/范围/里程碑/资源/沟通/质量/预算/变更八要素；里程碑含计划日期与交付物；质量计划明确 SDV 比例与 KPI",
     "KPI：入组率≥方案预期 90%；SDV 100% 关键数据；首例入组 2026-03-01",
     "受控清单（模板12）+ 索引目录（模板17）",
     "未启动", None, None),

    (3, M2, S2, "项目风险控制报告", "模板3", "电子版",
     "每月更新；发生重大变更即时修订", "乙方风险管理人编制；甲方审核",
     "每条风险含可能性×影响、风险值、等级、CAPA、责任人、时限、RAG 状态；重大风险 5 个工作日内提交 CAPA",
     "R-01 入组滞后；可能性 4×影响 5=20（高/红）；加派 CRC，5 工作日内提交 CAPA",
     "留存台账（模板16）记录每次修订",
     "未启动", None, None),

    (4, M2, S2, "项目进度汇报文档", "模板4", "电子版",
     "每月（或合同约定周期）", "乙方项目经理编制；甲方签收",
     "含计划值 vs 实际值对比；重大偏差说明原因与纠正措施；需甲方协调事项明确到人与时限",
     "计划入组 20 例 / 实际 16 例，偏差 -20%；已加派 1 名 CRC；需甲方协调伦理加速",
     "索引目录（模板17）+ 留存台账（模板16）",
     "未启动", None, None),

    (5, M3, S3A, "签署完成的人员授权表", "模板5", "纸质原件（签署件）+ 电子扫描件",
     "启动访视时；人员变更即时更新", "乙方 CRA 组织；PI 签字；甲方留存",
     "覆盖全部关键职能；每人记录资质证书号与授权起止；PI 签字；变更有撤销/再授权记录",
     "张三 / Sub-I / GCP 证 2025-001 / 授权知情同意与访视 / 2026-01-01 起",
     "纸质卷宗（模板15）+ 电子归档包（模板14）",
     "未启动", None, None),

    (6, M3, S3A, "设施核查记录", "模板6", "纸质签署件 + 电子扫描件",
     "启动访视时；每中心 1 次", "乙方 CRA 核查；PI 确认",
     "全部核查项有符合/不符合判定；不符合项有整改与复查；温控/校准设备附有效证书编号",
     "药品储存 2–8℃ 符合；验证证书 CAL-2026-018；急救设施符合",
     "纸质卷宗（模板15）+ 电子归档包（模板14）",
     "未启动", None, None),

    (7, M3, S3A, "启动培训签到表", "模板7", "纸质原件（本人手签）",
     "启动会当日；每中心 1 次", "乙方 CRA 主持；参训人员本人签字",
     "全部授权人员签到；姓名/单位角色/资质/签到时间/签字齐全；缺席人员有补培训记录",
     "12 人签到，与人员授权表（模板5）人数一致",
     "纸质卷宗（模板15）+ 电子扫描件",
     "未启动", None, "合同第二条合并表述为「启动培训签到表与培训记录」，本表拆为模板7、模板8 两份"),

    (8, M3, S3A, "启动培训记录", "模板8", "电子版 + 纸质签署页",
     "启动会当日；每中心 1 次", "乙方 CRA 主持；PI 确认",
     "覆盖方案/流程/GCP/安全性/EDC/试验用药六类；记录考核方式与结果；遗留问题跟进闭环；与签到表人数一致",
     "现场问答，全员通过；遗留：EDC 账号待开通（3 日内闭环）",
     "受控清单（模板12）+ 纸质卷宗（模板15）",
     "未启动", None, "与模板7 配套提交"),

    (9, M3, S3B, "访视结束后向申办方提交的书面监查报告", "模板9", "电子版（提交申办方）",
     "每次访视结束后 5 个工作日内", "乙方 CRA 编制；中心接收签字；甲方审阅",
     "明确 SDV 比例与抽样例数；发现按重大/主要/一般分级；源数据、ICF、用药计数、SAE 一致性逐项核查；整改含责任人与时限",
     "SDV 100%，抽 12 例；2 项一般问题；7 个工作日内提交 CAPA",
     "受控清单（模板12）+ 索引目录（模板17）+ 留存台账（模板16）",
     "未启动", None, None),

    (10, M3, S3C, "药品返还回执", "模板10", "纸质原件（双方签署）+ 电子扫描件",
     "关中心访视时", "中心交还；乙方物流/接收人确认",
     "药品名称/规格/批号/数量/包装状态逐一核对；附温控运输记录；销毁时附销毁证明",
     "剩余 48 盒 / 已用 152 盒；批号 B20260101；温控单 TR-0098",
     "纸质卷宗（模板15）+ 电子归档包（模板14）",
     "未启动", None, None),

    (11, M3, S3C, "伦理/机构试验结束通知回执", "模板11", "纸质盖章回执 + 电子扫描件",
     "关中心后，按机构要求时限", "乙方 CRA 报送；伦理/机构接收确认",
     "伦理与机构双线报送均有记录；取得书面盖章回执或系统接收单号；回执原件归档",
     "伦理回执 EC-2026-112；机构接收单号 IO-0456",
     "纸质卷宗（模板15）+ 索引目录（模板17）",
     "未启动", None, None),

    (12, M4, S4A, "受控文件清单", "模板12", "电子版（可编辑）",
     "项目启动时建立；文件变更即时更新", "乙方文档管理员编制；甲方确认",
     "每项含编号/名称/类型/版本/生效日期/修订历史/保管人/存放位置/密级；版本变更可追溯；与版本规则一致",
     "F-01 项目计划 v1.0 / 2026-11-06 / 保管人李四 / 密级：机密",
     "本表为全项目主控清单，纳入索引目录（模板17）",
     "未启动", None, None),

    (13, M4, S4A, "版本规则说明", "模板13", "电子版",
     "项目启动 1 次；规则变更时修订", "乙方文档管理员编制；甲方双签",
     "命名格式/版本号/生效作废/审批发布/变更记录/密级标识六项规则齐备且可执行，并给出示例",
     "PROJ001_计划_v1.0_20261106；v1.1 轻微修订，v2.0 重大变更；旧版标记作废并保留",
     "受控清单（模板12）+ 索引目录（模板17）",
     "未启动", None, None),

    (14, M4, S4B, "完整电子文档归档包", "模板14", "电子介质（含归档清单与校验码）",
     "关中心/结题时", "乙方归档人；甲方审核",
     "每项含格式/大小/MD5/归档日期/介质/备份位置；校验码可复算一致；双份备份",
     "归档 128 个文件；MD5 校验通过；加密移动硬盘 + 云端双备份",
     "与纸质卷宗（模板15）对应；归档动作记入留存台账（模板16）",
     "未启动", None, None),

    (15, M4, S4B, "纸质归档卷宗", "模板15", "纸质卷宗（含卷内目录）",
     "关中心/结题时", "乙方立卷人；档案保管人",
     "卷内目录含题名/件号/页数/日期/密级/保管期限；与卷内实物一致；双签",
     "共 6 卷；保管期限 5 年（或按协议/法规更长）",
     "与电子归档包（模板14）对应；调取走模板18",
     "未启动", None, None),

    (16, M4, S4B, "文档留存台账", "模板16", "电子版（全流程持续记录）",
     "全流程持续记录，按期核对", "乙方文档管理员；审批人",
     "每次操作含日期/编号/版本/操作类型/操作人/说明/审批人/时间戳；与受控清单、版本变更记录一致",
     "2026-11-06 F-01 v1.0→v1.1 修订；操作人李四；审批王五",
     "台账本身纳入受控清单（模板12）",
     "未启动", None, None),

    (17, M4, S4C, "文档索引目录", "模板17", "电子版（可检索）",
     "随归档同步更新", "乙方文档管理员",
     "每项含分类/编号/名称/关键词/存放位置/密级/保管期限/关联系统；与实际文件一致",
     "分类：监查；F-09；关键词 SDV/监查报告；关联系统 EDC",
     "与受控清单（模板12）、纸质卷宗（模板15）联动",
     "未启动", None, None),

    (18, M4, S4C, "调取响应记录", "模板18", "电子版（审批留痕）",
     "每次调取发生时", "乙方文档管理员；审批人双签",
     "每次含申请日期/申请人/文件/用途/密级/审批人/提供方式/响应时限/归还日期；密级文件须审批；逾期有催办",
     "2026-11-20 借阅 F-09，用途稽查准备；3 工作日响应；11-25 归还",
     "同步登记留存台账（模板16）；逾期催办留痕",
     "未启动", None, None),
]

HEADERS = ["序号", "服务模块", "服务内容（合同原文）", "交付物名称", "模板编号",
           "交付形式", "交付时点 / 频次", "责任方", "验收标准要点", "填报示例",
           "归档要求", "状态", "实际交付日期", "备注"]

WIDTHS = [6, 22, 32, 26, 10, 24, 24, 24, 42, 40, 32, 12, 16, 30]


def style(c, *, bold=False, size=10, color=XL_TEXT, bg=None,
          align="left", wrap=True):
    c.font = Font(name=FONT, size=size, bold=bold, color=color)
    if bg is not None:
        c.fill = PatternFill("solid", fgColor=bg)
    c.border = BORDER
    c.alignment = Alignment(horizontal=align, vertical="center", wrap_text=wrap)


wb = Workbook()
wb.properties.title = TITLE
wb.properties.subject = "《服务采购合同》第二条全部交付物基线清单与执行跟踪"
wb.properties.creator = "A公司 / CRO公司 项目组"

# ---------------- Sheet 1 交付物全例表 ----------------
ws = wb.active
ws.title = "交付物全例表"
ws.sheet_properties.tabColor = XL_PRIMARY

LAST = len(HEADERS)                 # 14 -> N
DATA_START = 3
DATA_END = DATA_START + len(ROWS) - 1   # 20

ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=LAST)
t = ws.cell(row=1, column=1,
            value="临床试验 CRO 服务交付物全例表（依据《服务采购合同》第二条 · 共 18 项交付物）")
t.font = Font(name=FONT, size=15, bold=True, color=XL_WHITE)
t.fill = PatternFill("solid", fgColor=XL_DARK)
t.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[1].height = 34

for j, h in enumerate(HEADERS, start=1):
    c = ws.cell(row=2, column=j, value=h)
    style(c, bold=True, color=XL_WHITE, bg=XL_PRIMARY, align="center")
ws.row_dimensions[2].height = 36

MODULE_ORDER = {M1: 0, M2: 1, M3: 2, M4: 3}
for i, row in enumerate(ROWS):
    r = DATA_START + i
    alt = XL_ALT if MODULE_ORDER[row[1]] % 2 == 1 else None
    for j, v in enumerate(row, start=1):
        c = ws.cell(row=r, column=j, value=v)
        bg = alt
        if j in (12, 13, 14):        # L/M/N 输入区
            bg = XL_INPUT
        style(c, bg=bg, align="center" if j in (1, 5, 12, 13) else "left")
        if j == 1:
            c.number_format = "0"
        if j == 13:
            c.number_format = "yyyy-mm-dd"

for j, w in enumerate(WIDTHS, start=1):
    ws.column_dimensions[get_column_letter(j)].width = w

ws.freeze_panes = "C3"
ws.auto_filter.ref = f"A2:{get_column_letter(LAST)}{DATA_END}"

dv = DataValidation(type="list",
                    formula1='"未启动,进行中,已提交,已验收,逾期,不适用"',
                    allow_blank=True)
dv.showDropDown = False
dv.showErrorMessage = True
dv.errorTitle = "状态值无效"
dv.error = "请从下拉列表中选择：未启动 / 进行中 / 已提交 / 已验收 / 逾期 / 不适用"
dv.showInputMessage = True
dv.promptTitle = "交付状态"
dv.prompt = "选择该交付物当前状态"
ws.add_data_validation(dv)
dv.add(f"L{DATA_START}:L{DATA_END}")

STATUS_RULES = [
    ("已验收", XL_GREEN_BG, XL_GREEN_FG),
    ("进行中", XL_YELLOW_BG, XL_YELLOW_FG),
    ("已提交", XL_BLUE_BG, XL_BLUE_FG),
    ("逾期", XL_RED_BG, XL_RED_FG),
    ("未启动", XL_GREY_BG, XL_GREY_FG),
]
for label, bg, fg in STATUS_RULES:
    ws.conditional_formatting.add(
        f"L{DATA_START}:L{DATA_END}",
        CellIsRule(operator="equal", formula=[f'"{label}"'],
                   fill=PatternFill("solid", fgColor=bg),
                   font=Font(name=FONT, size=10, bold=True, color=fg)),
    )

ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
ws.page_setup.orientation = "landscape"
ws.page_setup.paperSize = ws.PAPERSIZE_A3
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 0
ws.print_title_rows = "1:2"
ws.print_area = f"A1:{get_column_letter(LAST)}{DATA_END}"
ws.sheet_view.showGridLines = False

# ---------------- Sheet 2 模块汇总 ----------------
ws2 = wb.create_sheet("模块汇总")
ws2.sheet_properties.tabColor = XL_DARK
H2 = ["服务模块", "服务内容数", "交付物数", "模板编号", "主要交付形式",
      "关键验收口径", "责任方", "归档联动"]
W2 = [26, 14, 12, 14, 28, 46, 26, 34]
SROWS = [
    (M1, 1, 1, "模板1", "电子版 + 资质复印件",
     "六类信息完整、结论有数据支撑、三级签字", "CRA / 甲方医学运营负责人", "模板12、模板14"),
    (M2, 1, 3, "模板2–4", "电子版（周期报送）",
     "计划/风险/进度三表联动；风险矩阵；计划实际值对比", "乙方项目经理 / 甲方项目负责人", "模板12、16、17"),
    (M3, 3, 7, "模板5–11", "纸质签署原件 + 电子扫描件",
     "签署完整、SDV 与用药计数闭环、结束回执盖章", "CRA / PI / 物流 / 甲方", "模板14、15、17"),
    (M4, 3, 7, "模板12–18", "电子版 + 纸质卷宗",
     "版本受控、MD5 校验、审计可追溯、调取须审批", "乙方文档管理员 / 甲方", "模板12、14、15、16、17、18"),
]
ws2.merge_cells("A1:H1")
t2 = ws2.cell(row=1, column=1, value="四大服务模块交付物汇总（基线统计）")
t2.font = Font(name=FONT, size=14, bold=True, color=XL_WHITE)
t2.fill = PatternFill("solid", fgColor=XL_DARK)
t2.alignment = Alignment(horizontal="center", vertical="center")
ws2.row_dimensions[1].height = 32

for j, h in enumerate(H2, start=1):
    style(ws2.cell(row=2, column=j, value=h),
          bold=True, color=XL_WHITE, bg=XL_PRIMARY, align="center")
ws2.row_dimensions[2].height = 32

for i, row in enumerate(SROWS):
    r = 3 + i
    for j, v in enumerate(row, start=1):
        style(ws2.cell(row=r, column=j, value=v),
              bg=XL_ALT if i % 2 == 1 else None,
              align="center" if j in (2, 3, 4) else "left")

TOTAL_R = 3 + len(SROWS)
total = ["合计", sum(x[1] for x in SROWS), sum(x[2] for x in SROWS),
         "模板1–18", "电子 + 纸质", "对应合同第二条全部交付物，逐项可验收、可追溯",
         "甲方 A公司 / 乙方 CRO公司", "全项目受控归档"]
for j, v in enumerate(total, start=1):
    c = ws2.cell(row=TOTAL_R, column=j, value=v)
    style(c, bold=True, color=XL_WHITE, bg=XL_DARK,
          align="center" if j in (2, 3, 4) else "left")

for j, w in enumerate(W2, start=1):
    ws2.column_dimensions[get_column_letter(j)].width = w
ws2.freeze_panes = "A3"
ws2.auto_filter.ref = f"A2:H{TOTAL_R - 1}"
ws2.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
ws2.page_setup.orientation = "landscape"
ws2.page_setup.fitToWidth = 1
ws2.page_setup.fitToHeight = 0
ws2.sheet_view.showGridLines = False

# ---------------- Sheet 3 使用说明 ----------------
ws3 = wb.create_sheet("使用说明")
ws3.sheet_properties.tabColor = XL_MUTED
ws3.merge_cells("A1:B1")
t3 = ws3.cell(row=1, column=1, value="使用说明与填写规范")
t3.font = Font(name=FONT, size=14, bold=True, color=XL_WHITE)
t3.fill = PatternFill("solid", fgColor=XL_DARK)
t3.alignment = Alignment(horizontal="center", vertical="center")
ws3.row_dimensions[1].height = 32

NOTES = [
    ("表名", TITLE),
    ("编制依据", "《服务采购合同》（甲方 A公司 / 乙方 CRO公司）第二条「服务内容与范围」服务—交付物对照表；交付物名称与序号逐条对应，可直接作为合同附件核对。"),
    ("配套文件", "《临床试验交付物模板包.docx》（模板1–18，每份含【合规依据】【判定与验收标准】及填写示例），本表 E 列「模板编号」与之对应。"),
    ("用途", "① 合同交付物基线清单；② 项目执行期逐项跟踪提交、验收与归档；③ 结题时作为交付完整性核查依据。"),
    ("合规口径", "验收标准要点参照 ICH GCP E6(R2)、《药物临床试验质量管理规范》（2020）及 ALCOA+ 数据完整性原则提炼。"),
    ("服务内容列", "C 列照录合同第二条原文，未作改写；同一服务内容下有多份交付物时分行列示。"),
    ("状态枚举", "未启动 / 进行中 / 已提交 / 已验收 / 逾期 / 不适用（L 列下拉选择，并自动着色）。"),
    ("填写要求", "L 列状态、M 列实际交付日期、N 列备注为浅蓝色输入区，由项目执行中维护；其余列为基线信息，如需变更须走合同变更控制流程并同步修订本表版本。"),
    ("归档要求", "K 列列明每份交付物对应的归档联动模板；全部交付物须纳入受控文件清单（模板12）统一管理。"),
    ("密级", "内部 / 机密（按项目实际标注，含受试者相关信息的文件按受限管理）。"),
    ("版本", "v1.0（基线版）；编制日期 2026-11-09。"),
    ("说明", "本表为静态基线清单，不含动态计算公式，状态与实际交付日期由人工维护；汇总页数字为编制时基线统计值，增减交付物时须同步更新汇总页。"),
]
for j, h in enumerate(["项目", "说明"], start=1):
    style(ws3.cell(row=2, column=j, value=h),
          bold=True, color=XL_WHITE, bg=XL_PRIMARY, align="center")
ws3.row_dimensions[2].height = 30

for i, (k, v) in enumerate(NOTES):
    r = 3 + i
    style(ws3.cell(row=r, column=1, value=k), bold=True,
          bg=XL_ALT, align="center")
    style(ws3.cell(row=r, column=2, value=v), bg=XL_ALT if i % 2 == 1 else None)

ws3.column_dimensions["A"].width = 18
ws3.column_dimensions["B"].width = 96
ws3.freeze_panes = "A3"
ws3.sheet_view.showGridLines = False

wb.save(OUT)
print("SAVED", OUT)
print("SHEETS", wb.sheetnames)
print("MAIN_ROWS", len(ROWS), "DATA_END", DATA_END)
