# -*- coding: utf-8 -*-
"""医院全病程智能管理系统 · 详细功能报价（总价 110 万元）"""
import os

try:
    import openpyxl
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", "openpyxl>=3.1.0"])
    import openpyxl

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter

OUTPUT = r"D:/d/workBubddy_workspace/医院全病程/医院全病程智能管理系统_功能报价明细_110万.xlsx"
TITLE = "医院全病程智能管理系统_功能报价明细_110万"


def xl_color(css_hex: str) -> str:
    value = css_hex.removeprefix("#").upper()
    if len(value) != 6:
        raise ValueError(f"Expected #RRGGBB, got: {css_hex}")
    return "FF" + value


XL_HEADER = xl_color("#2F5597")
XL_ACCENT = xl_color("#4472C4")
XL_LIGHT = xl_color("#D9E2F3")
XL_LIGHTER = xl_color("#EEF3FB")
XL_WHITE = xl_color("#FFFFFF")
XL_TEXT = xl_color("#1A1A1A")
XL_MUTED = xl_color("#5A6B7D")
XL_BORDER = xl_color("#BFBFBF")
XL_TOTAL = xl_color("#2F5597")
XL_BAND = xl_color("#F7FAFE")

UNIT_PRICE = 2000          # 元 / 人天（输入假设）
TOTAL_WAN = 110.00         # 万元（用户指定总价）
thin = Side(style="thin", color=XL_BORDER)
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)

# ---------------------------------------------------------------------------
# 明细数据：(报价包, 治理分项, 原文依据, 功能点, 交付物/验收口径, 建设阶段, 人天, 备注)
# 金额(万元) = 人天 * 2000 / 10000；为定稿报价，金额与占比固化为数值，口径见「报价说明」
# ---------------------------------------------------------------------------
ROWS = [
    # A 私有化底座与合规建设 60 人天 / 12.00 万
    ("A 私有化底座与合规建设", "—", "3.1 / 7.14", "院内私有化部署架构设计与安装", "部署方案、安装手册、院内环境可用的系统实例", "一期", 15, "含信创 CPU/OS/DB 适配验证"),
    ("A 私有化底座与合规建设", "—", "3.1", "等保 2.0 三级与密评合规适配支持", "合规差距清单、整改配置说明、测评配合材料", "一期", 10, "第三方测评费不含，见报价说明"),
    ("A 私有化底座与合规建设", "—", "3.1 / 第九章", "传输与存储加密、去标识化与最小必要采集", "加密与脱敏策略配置、字段最小化清单", "一期", 8, ""),
    ("A 私有化底座与合规建设", "—", "7.14", "基于角色的访问控制（RBAC）与分级授权", "角色权限矩阵、最小授权配置", "一期", 8, ""),
    ("A 私有化底座与合规建设", "—", "7.14 / 第九章", "操作、调用、预警全链路日志审计", "审计日志模型、查询与导出功能", "一期", 9, "全程留痕可审计"),
    ("A 私有化底座与合规建设", "—", "3.1 / 7.14", "接口与 MCP 受控通道注册、鉴权与版本管理", "通道注册表、鉴权配置、版本记录", "一期", 10, "对外仅经医院授权接口"),

    # B 数据提取、清洗与治理 165 人天 / 33.00 万
    ("B 数据提取·清洗·治理", "B1 提取与汇聚", "4.1 / 7.2", "HIS/EMR/LIS/PACS 授权接口对接与字段映射", "接口联调报告、字段映射表、抽取任务", "一期", 13, "仅取院外管理相关字段"),
    ("B 数据提取·清洗·治理", "B1 提取与汇聚", "4.1", "区域健康 / 医保平台受控提取与最小必要裁剪", "受控提取通道、裁剪字段清单", "一期", 7, ""),
    ("B 数据提取·清洗·治理", "B1 提取与汇聚", "4.2 / 7.2", "患者/家属上传通道（图片/PDF/扫描件）与授权留痕", "上传通道、显式授权记录、来源标注", "一期", 8, ""),
    ("B 数据提取·清洗·治理", "B1 提取与汇聚", "4.3 / 7.2", "智能穿戴与家用医疗器械 IoT 体征接入", "设备接入适配、心率/血压/血氧/睡眠/运动采集", "一期", 10, "设备本体不含，见报价说明"),
    ("B 数据提取·清洗·治理", "B1 提取与汇聚", "4.1–4.3 / 7.2", "三类数据按患者主索引统一归集、时点与来源可追溯", "统一汇聚数据流、来源与时点溯源记录", "一期", 7, ""),

    ("B 数据提取·清洗·治理", "B2 清洗与结构化", "5.1 / 7.3", "OCR 版面分析、文本与表格识别、关键字段抽取", "OCR 引擎、图像化病历转机器可读文本", "一期", 13, ""),
    ("B 数据提取·清洗·治理", "B2 清洗与结构化", "5.1 / 6.3", "OCR 置信度阈值、完整性校验与关键字段人工复核", "置信度阈值配置、复核抽检记录", "一期", 6, ""),
    ("B 数据提取·清洗·治理", "B2 清洗与结构化", "5.2 / 7.3", "NLP 实体/关系/时间轴解析，输出标准化结构化病历", "诊断/症状/用药/检验实体与关系、时间轴字段", "一期", 16, "本报价核心能力项"),
    ("B 数据提取·清洗·治理", "B2 清洗与结构化", "6.2 / 6.3", "ICD/LOINC 编码映射、单位与参考区间临床规则校验", "编码映射表、临床规则库与告警", "一期", 7, ""),
    ("B 数据提取·清洗·治理", "B2 清洗与结构化", "6.2 / 6.3", "矛盾检测、异常值过滤与跨源去重归一", "一致性校验规则、异常值过滤与告警", "一期", 8, ""),

    ("B 数据提取·清洗·治理", "B3 标注语料与领域模型", "5.3 / 7.3", "标注平台（标注/审核/仲裁、双人独立标注、版本管理）", "标注平台、指南版本化与一致性控制功能", "一期", 13, ""),
    ("B 数据提取·清洗·治理", "B3 标注语料与领域模型", "5.3 / 6.1", "临床专家标注语料建设与训练/验证/测试集切分脱敏", "标注数据集、切分说明、脱敏留存记录", "一期", 11, "临床专家人力由院方提供"),
    ("B 数据提取·清洗·治理", "B3 标注语料与领域模型", "5.3", "院内领域 NLP 模型训练 / 微调与迭代评测", "初版领域模型、评测报告与迭代记录", "一期", 13, "模型权重留院"),
    ("B 数据提取·清洗·治理", "B3 标注语料与领域模型", "5.3", "冷启动策略（规则引擎 + RAG + 通用大模型）与切换路径", "冷启动方案、切换判据与实施记录", "一期", 5, ""),
    ("B 数据提取·清洗·治理", "B3 标注语料与领域模型", "5.4", "标注数据脱敏、模型权重院内留存与训练留痕", "脱敏与留存策略、训练全过程留痕", "一期", 3, "数据不出院"),

    ("B 数据提取·清洗·治理", "B4 质量门禁与三类规范", "6.1", "《数据标注质量 SOP》编制与交付", "标注对象、角色分工、一致性控制、抽检与留存规范", "一期", 4, "医院前期可产出规范之一"),
    ("B 数据提取·清洗·治理", "B4 质量门禁与三类规范", "6.2", "《NLP 生成结构化电子病历质量检查标准》交付", "8 项检查维度与阶段性验收门槛", "一期", 4, "医院前期可产出规范之二"),
    ("B 数据提取·清洗·治理", "B4 质量门禁与三类规范", "6.3", "《数据质量标准》（EMR / 患者上传 / 硬件三域）交付", "三域质量维度与统一治理要求", "一期", 3, "医院前期可产出规范之三"),
    ("B 数据提取·清洗·治理", "B4 质量门禁与三类规范", "6.2 / 7.3", "质量门禁：未达验收阈值回流重处理、可追溯至原文与模型版本", "门禁规则、回流工单、溯源查询", "一期", 8, "未达门槛不进入下游计划生成"),
    ("B 数据提取·清洗·治理", "B4 质量门禁与三类规范", "6.3", "主索引唯一性、去标识化合规与数据质量月报", "质量月报模板、问题闭环台账", "一期", 6, ""),

    # C 患者主索引与整体信息视图 40 人天 / 8.00 万
    ("C 患者主索引与整体信息视图", "—", "7.1", "EMPI 跨源身份匹配与去重", "多要素身份匹配规则、唯一患者主索引", "一期", 11, ""),
    ("C 患者主索引与整体信息视图", "—", "7.1 / 第四章", "受控入组：医生/机构转入推荐、患者—管理师—机构三方关联", "入组流程、三方关联绑定", "一期", 9, "不提供开放式自助注册"),
    ("C 患者主索引与整体信息视图", "—", "7.1", "入组数据授权范围绑定与全流程留痕", "授权范围配置、留痕记录", "一期", 5, ""),
    ("C 患者主索引与整体信息视图", "—", "7.4", "360° 统一患者视图：就诊/监测/任务/预警时间轴", "患者整体信息视图（记忆层）", "一期", 8, ""),
    ("C 患者主索引与整体信息视图", "—", "7.4", "多维聚合展示与任一数据项溯源", "指标/症状/用药/生活方式聚合、来源与模型版本溯源", "一期", 7, ""),

    # D 智能引擎 100 人天 / 20.00 万
    ("D 智能引擎", "—", "7.6", "RAG 知识库：临床指南/路径入库、检索与版本管理", "院内知识库、检索与版本记录", "二期", 15, "知识内容版权不含，见报价说明"),
    ("D 智能引擎", "—", "7.6 / 8.1", "LLM 个性化管理计划生成（病种/分期/风险分层/偏好）", "计划生成服务、计划构成模板（目标/监测/用药/营养运动/复诊/阈值）", "二期", 20, ""),
    ("D 智能引擎", "—", "7.6", "规则引擎合规性与可行性校验", "规则库、校验结果与拦截记录", "二期", 10, ""),
    ("D 智能引擎", "—", "7.6", "计划依据与建议来源可解释输出", "依据引用与来源展示", "二期", 7, ""),
    ("D 智能引擎", "—", "8.1", "管理计划版本管理与历史版本追溯", "版本链、疗效对比与质控支撑", "二期", 8, ""),
    ("D 智能引擎", "—", "7.7", "AI-Agent 规划/记忆/反思与复杂任务拆解编排", "Agent 编排引擎、执行步骤定义", "二期", 15, ""),
    ("D 智能引擎", "—", "7.7 / 3.1", "MCP tools/list、tools/call 能力发现与结构化回传", "MCP 工具注册、受控调用与结果回传", "二期", 11, ""),
    ("D 智能引擎", "—", "7.7 / 第九章", "关键写操作人工审核兜底", "修改方案/外发通知的人工确认流程", "二期", 6, ""),
    ("D 智能引擎", "—", "7.7", "执行反馈驱动的反思迭代", "反馈采集与编排质量迭代机制", "二期", 8, ""),

    # E 闭环管理应用 85 人天 / 17.00 万
    ("E 闭环管理应用", "—", "7.5", "管理有效期、到期提醒、续期/退出闭环", "有效期管理、到期提醒与状态流转", "二期", 6, ""),
    ("E 闭环管理应用", "—", "7.5 / 8.1", "服务包匹配绑定与超期边界约束", "基础/团体/个案服务包规则与自动匹配", "二期", 6, ""),
    ("E 闭环管理应用", "—", "7.8 / 8.2", "任务序列按病种路径与风险分层差异推送", "监测/用药/康复/宣教/复诊任务序列", "二期", 9, ""),
    ("E 闭环管理应用", "—", "7.8 / 8.2", "双通道执行（设备自动 / 人工）与结果回传", "双判据分流引擎、执行结果回传", "二期", 10, ""),
    ("E 闭环管理应用", "—", "7.8 / 8.2", "任务完成率/逾期/缺失追踪与逾期升级", "执行追踪看板、逾期提醒与升级", "二期", 6, ""),
    ("E 闭环管理应用", "—", "8.3", "主动随访：AI 话术与结构化问卷、管理师复核发送", "随访话术模板、问卷库与复核流程", "二期", 9, ""),
    ("E 闭环管理应用", "—", "8.3", "被动随访：患者/家属上报症状、体征、不良事件", "上报入口、结构化随访记录", "二期", 6, ""),
    ("E 闭环管理应用", "—", "8.3", "随访记录沉淀与异常信号提取", "随访结果入患者整体信息、异常信号提取", "二期", 5, ""),
    ("E 闭环管理应用", "—", "7.9", "动态监测与阈值比对、一般预警处置闭环", "阈值配置、一般预警工单与处置留痕", "三期", 8, ""),
    ("E 闭环管理应用", "—", "7.9", "危重预警向患者/家属/管理师三方并发通知与闭环留痕", "三方通知通道、预警—处置—复核—关闭记录", "三期", 6, ""),
    ("E 闭环管理应用", "—", "7.10 / 8.4", "七维综合评估（周期性 + 事件触发）", "指标/症状/认知/运动/营养/生活方式/预警因素评估报告", "三期", 7, ""),
    ("E 闭环管理应用", "—", "7.10 / 8.4", "归因分析、不佳方案 LLM 重生成与闭环迭代", "归因分析、新版计划下发与再评估循环", "三期", 7, ""),

    # F 多端应用与工作台 40 人天 / 8.00 万
    ("F 多端应用与工作台", "—", "7.11", "管理师工作台：按风险/病种/阶段的患者队列", "患者队列与建档管理", "二期", 8, ""),
    ("F 多端应用与工作台", "—", "7.11", "任务处置：查看、分派、跟踪与逾期管理", "任务处置台", "二期", 7, ""),
    ("F 多端应用与工作台", "—", "7.11", "AI 生成计划与预警处置建议的审核确认", "人工审核确认流程", "二期", 6, ""),
    ("F 多端应用与工作台", "—", "7.11", "与医疗团队、上级的留痕协同", "协同记录与留痕", "二期", 4, ""),
    ("F 多端应用与工作台", "—", "7.12", "患者端：任务执行、自评录入、健康指导查看", "患者端任务与指导页面", "二期", 6, ""),
    ("F 多端应用与工作台", "—", "7.12", "患者端：体征趋势、管理计划与预警提示一览", "体征趋势与计划视图", "二期", 4, ""),
    ("F 多端应用与工作台", "—", "7.12", "家属端：授权查看与危重通知接收", "家属授权与通知", "二期", 3, ""),
    ("F 多端应用与工作台", "—", "7.12", "互动宣教内容按需推送", "宣教推送配置", "二期", 2, ""),

    # G 运营看板与报表 25 人天 / 5.00 万
    ("G 运营看板与报表", "—", "7.13", "依从性指标（任务完成率、随访覆盖率、活跃度）", "依从性指标看板", "三期", 6, ""),
    ("G 运营看板与报表", "—", "7.13", "预后指标（再入院率、关键指标改善幅度）", "预后指标看板", "三期", 6, ""),
    ("G 运营看板与报表", "—", "7.13", "质量看板（数据质量、NLP 质检、标注合格率）", "质量指标看板", "三期", 6, ""),
    ("G 运营看板与报表", "—", "7.13", "面向医务科/院领导的运营汇总视图", "院领导汇总视图", "三期", 4, ""),
    ("G 运营看板与报表", "—", "7.13", "运营报表导出与阶段性复盘支持", "可导出运营报表", "三期", 3, ""),

    # H 实施交付与知识转移 35 人天 / 7.00 万
    ("H 实施交付与知识转移", "—", "第十章", "项目管理、需求确认与蓝图设计", "项目计划、需求确认书、蓝图设计", "全程", 5, ""),
    ("H 实施交付与知识转移", "—", "3.1 / 第十章", "院内私有化环境部署与接口联调", "部署记录、接口联调报告", "全程", 6, ""),
    ("H 实施交付与知识转移", "—", "第六章", "三类规范院方评审与落地辅导", "评审纪要、发布与落地辅导记录", "全程", 3, "文档编制已在 B4 计费"),
    ("H 实施交付与知识转移", "—", "第十章", "三期上线切换与试点科室试运行", "上线切换记录、试点试运行报告", "全程", 6, ""),
    ("H 实施交付与知识转移", "—", "第十章", "分层培训（信息科 / 管理师 / 临床专家）", "培训材料、培训记录", "全程", 4, ""),
    ("H 实施交付与知识转移", "—", "6.2 / 第十章", "验收测试、交付物清单与验收文档", "测试报告、交付物清单、分期验收报告", "全程", 3, ""),
    ("H 实施交付与知识转移", "—", "第十章", "终验起 12 个月质保、版本补丁与运维交接", "质保服务、补丁记录、运维交接文档", "全程", 8, "不含年度运维续费"),
]

PKG_ORDER = [
    "A 私有化底座与合规建设",
    "B 数据提取·清洗·治理",
    "C 患者主索引与整体信息视图",
    "D 智能引擎",
    "E 闭环管理应用",
    "F 多端应用与工作台",
    "G 运营看板与报表",
    "H 实施交付与知识转移",
]
PKG_BRIEF = {
    "A 私有化底座与合规建设": "私有化部署、信创/等保适配、RBAC 与全链路审计",
    "B 数据提取·清洗·治理": "三类数据源、OCR+NLP、标注与领域模型、三类质量规范",
    "C 患者主索引与整体信息视图": "EMPI、受控入组、360° 患者整体信息与溯源",
    "D 智能引擎": "RAG、LLM 计划生成、AI-Agent/MCP、规则校验与版本管理",
    "E 闭环管理应用": "服务包、任务双通道、随访、两级预警、七维评估与迭代",
    "F 多端应用与工作台": "个案管理师工作台、患者端、家属端",
    "G 运营看板与报表": "依从性、预后、质量指标与运营报表",
    "H 实施交付与知识转移": "项目管理、部署联调、培训、验收与 12 个月质保",
}
SUB_ORDER = ["B1 提取与汇聚", "B2 清洗与结构化", "B3 标注语料与领域模型", "B4 质量门禁与三类规范"]
SUB_BRIEF = {
    "B1 提取与汇聚": "EMR 提取、患者上传、可穿戴接入、统一归集",
    "B2 清洗与结构化": "OCR 识别、NLP 结构化、编码映射与矛盾检测",
    "B3 标注语料与领域模型": "标注平台、语料建设、院内领域模型训练与冷启动",
    "B4 质量门禁与三类规范": "三类规范交付、质检门禁、质量月报与问题闭环",
}
STAGE_ORDER = ["一期 · 数据治理", "二期 · 智能引擎", "三期 · 推广优化", "全程 · 实施与质保"]
STAGE_BRIEF = {
    "一期 · 数据治理": "私有化底座、三类数据源接入、OCR/NLP、标注平台、三类规范与初版领域模型",
    "二期 · 智能引擎": "LLM 计划生成、AI-Agent/MCP、任务推送与双通道执行、试点科室闭环跑通",
    "三期 · 推广优化": "全量科室推广、两级预警与七维评估深化、家属协同、运营看板",
    "全程 · 实施与质保": "项目管理、部署联调、培训、分期验收与 12 个月质保",
}
PAYMENTS = [
    ("合同签订", 0.30, "合同生效、项目启动"),
    ("一期验收", 0.25, "三类规范、标注语料与初版领域模型交付验收"),
    ("二期验收", 0.25, "试点科室闭环管理跑通、计划自动生成可用"),
    ("三期终验", 0.15, "全量科室推广、两级预警与七维评估深化验收"),
    ("质保期满", 0.05, "12 个月质保期届满且无重大遗留问题"),
]


def wan(days):
    return round(days * UNIT_PRICE / 10000.0, 2)


def style_title(ws, cell_range, text, size=16):
    ws.merge_cells(cell_range)
    c = ws[cell_range.split(":")[0]]
    c.value = text
    c.font = Font(name="微软雅黑", size=size, bold=True, color=XL_WHITE)
    c.fill = PatternFill("solid", fgColor=XL_HEADER)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for row in ws[cell_range]:
        for cc in row:
            cc.fill = PatternFill("solid", fgColor=XL_HEADER)


def style_header(ws, row, headers, start_col=1):
    for i, h in enumerate(headers):
        c = ws.cell(row=row, column=start_col + i, value=h)
        c.font = Font(name="微软雅黑", size=10, bold=True, color=XL_WHITE)
        c.fill = PatternFill("solid", fgColor=XL_ACCENT)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER
    ws.row_dimensions[row].height = 30


def style_section(ws, row, end_col, text):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=end_col)
    for col in range(1, end_col + 1):
        cc = ws.cell(row=row, column=col)
        cc.fill = PatternFill("solid", fgColor=XL_LIGHT)
        cc.border = BORDER
    c = ws.cell(row=row, column=1)
    c.value = text
    c.font = Font(name="微软雅黑", size=11, bold=True, color=XL_HEADER)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[row].height = 26


def style_total_row(ws, row, end_col, values, formats=None):
    for col in range(1, end_col + 1):
        c = ws.cell(row=row, column=col)
        c.fill = PatternFill("solid", fgColor=XL_TOTAL)
        c.font = Font(name="微软雅黑", size=10, bold=True, color=XL_WHITE)
        c.border = Border(top=Side(style="medium", color=XL_HEADER), bottom=thin, left=thin, right=thin)
        c.alignment = Alignment(horizontal="center", vertical="center")
        if col <= len(values) and values[col - 1] is not None:
            c.value = values[col - 1]
        if formats and col in formats:
            c.number_format = formats[col]
    ws.row_dimensions[row].height = 26


wb = Workbook()
wb.properties.title = TITLE
wb.properties.subject = "面向医院的全病程智能管理系统（私有化部署版）详细功能报价"
wb.properties.creator = "方案报价"

# ===========================================================================
# Sheet 1 报价汇总
# ===========================================================================
ws = wb.active
ws.title = "报价汇总"
ws.sheet_properties.tabColor = XL_HEADER
for col, width in zip("ABCDEF", [26, 16, 16, 12, 62, 22]):
    ws.column_dimensions[col].width = width
for col in "GHIJKLMNOP":
    ws.column_dimensions[col].width = 13

style_title(ws, "A1:F1", "医院全病程智能管理系统 · 功能报价汇总（总价 110.00 万元）")
ws.row_dimensions[1].height = 36
ws.merge_cells("A2:F2")
c = ws["A2"]
c.value = ("报价口径：数据提取·清洗·治理 33.00 万元（占 30.00%，落在指定 30–36 万区间）｜"
           "综合单价 2,000 元/人天｜总工作量 550 人天｜功能依据：附件《医院全病程管理系统介绍_闭环版》")
c.font = Font(name="微软雅黑", size=10, color=XL_MUTED)
c.alignment = Alignment(horizontal="left", vertical="center", indent=1, wrap_text=True)
ws.row_dimensions[2].height = 32

# 区块一：按报价包汇总（表头第 5 行，数据 6–13，合计 14）
style_section(ws, 4, 6, "一、按报价包汇总")
style_header(ws, 5, ["报价包", "金额（万元）", "工作量（人天）", "占比", "主要内容", "对应建设阶段"])
pkg_days = {p: 0 for p in PKG_ORDER}
pkg_stage = {}
for r in ROWS:
    pkg_days[r[0]] += r[6]
    pkg_stage.setdefault(r[0], set()).add(r[5])
for i, p in enumerate(PKG_ORDER):
    row = 6 + i
    amount = wan(pkg_days[p])
    vals = [p, amount, pkg_days[p], amount / TOTAL_WAN, PKG_BRIEF[p], "、".join(sorted(pkg_stage[p]))]
    for col, v in enumerate(vals, start=1):
        cc = ws.cell(row=row, column=col, value=v)
        cc.font = Font(name="微软雅黑", size=10, color=XL_TEXT, bold=(p.startswith("B ")))
        cc.border = BORDER
        cc.alignment = Alignment(horizontal="left" if col in (1, 5, 6) else "center",
                                 vertical="center", wrap_text=(col in (1, 5, 6)))
        if p.startswith("B "):
            cc.fill = PatternFill("solid", fgColor=XL_LIGHT)
        elif i % 2 == 1:
            cc.fill = PatternFill("solid", fgColor=XL_BAND)
    ws.cell(row=row, column=2).number_format = "0.00"
    ws.cell(row=row, column=3).number_format = "#,##0"
    ws.cell(row=row, column=4).number_format = "0.00%"
    ws.row_dimensions[row].height = 30
style_total_row(ws, 14, 6, ["合计", TOTAL_WAN, sum(pkg_days.values()), 1.0, "8 个报价包 / 72 个功能点", "—"],
                {2: "0.00", 3: "#,##0", 4: "0.00%"})

# 区块二：按建设阶段汇总（表头 17，数据 18–21，合计 22）
style_section(ws, 16, 6, "二、按建设阶段汇总（对应附件第十章 分期建设路径）")
style_header(ws, 17, ["建设阶段", "金额（万元）", "工作量（人天）", "占比", "关键产出", "备注"])
stage_days = {s: 0 for s in STAGE_ORDER}
stage_key = {"一期": "一期 · 数据治理", "二期": "二期 · 智能引擎", "三期": "三期 · 推广优化", "全程": "全程 · 实施与质保"}
for r in ROWS:
    stage_days[stage_key[r[5]]] += r[6]
for i, s in enumerate(STAGE_ORDER):
    row = 18 + i
    amount = wan(stage_days[s])
    vals = [s, amount, stage_days[s], amount / TOTAL_WAN, STAGE_BRIEF[s], ""]
    for col, v in enumerate(vals, start=1):
        cc = ws.cell(row=row, column=col, value=v)
        cc.font = Font(name="微软雅黑", size=10, color=XL_TEXT)
        cc.border = BORDER
        cc.alignment = Alignment(horizontal="left" if col == 5 else "center", vertical="center", wrap_text=True)
        if i % 2 == 1:
            cc.fill = PatternFill("solid", fgColor=XL_BAND)
    ws.cell(row=row, column=2).number_format = "0.00"
    ws.cell(row=row, column=3).number_format = "#,##0"
    ws.cell(row=row, column=4).number_format = "0.00%"
    ws.row_dimensions[row].height = 32
style_total_row(ws, 22, 6, ["合计", TOTAL_WAN, sum(stage_days.values()), 1.0, "", ""],
                {2: "0.00", 3: "#,##0", 4: "0.00%"})

# 区块三：数据治理专项构成（表头 25，数据 26–29，合计 30）
style_section(ws, 24, 6, "三、数据提取·清洗·治理专项构成（33.00 万元 / 165 人天 / 占 30.00%）")
style_header(ws, 25, ["专项分项", "金额（万元）", "占专项比重", "占总价比重", "主要内容", "原文依据"])
sub_days = {s: 0 for s in SUB_ORDER}
for r in ROWS:
    if r[1] in sub_days:
        sub_days[r[1]] += r[6]
GOV_WAN = wan(sum(sub_days.values()))
for i, s in enumerate(SUB_ORDER):
    row = 26 + i
    amount = wan(sub_days[s])
    vals = [s, amount, amount / GOV_WAN, amount / TOTAL_WAN, SUB_BRIEF[s],
            ["4.1–4.3 / 7.2", "5.1–5.2 / 6.2", "5.3–5.4 / 6.1", "6.1–6.3 / 7.3"][i]]
    for col, v in enumerate(vals, start=1):
        cc = ws.cell(row=row, column=col, value=v)
        cc.font = Font(name="微软雅黑", size=10, color=XL_TEXT)
        cc.border = BORDER
        cc.fill = PatternFill("solid", fgColor=XL_LIGHTER)
        cc.alignment = Alignment(horizontal="left" if col == 5 else "center", vertical="center", wrap_text=True)
    ws.cell(row=row, column=2).number_format = "0.00"
    ws.cell(row=row, column=3).number_format = "0.00%"
    ws.cell(row=row, column=4).number_format = "0.00%"
    ws.row_dimensions[row].height = 30
style_total_row(ws, 30, 6, ["专项合计", GOV_WAN, 1.0, GOV_WAN / TOTAL_WAN,
                            "区间校验：30.00 ≤ 33.00 ≤ 36.00 万元 ✓", "一、二期交付"],
                {2: "0.00", 3: "0.00%", 4: "0.00%"})

# 区块四：付款节点建议（表头 33，数据 34–38，合计 39）
style_section(ws, 32, 6, "四、付款节点建议（可按合同商务条款调整）")
style_header(ws, 33, ["付款节点", "比例", "金额（万元）", "累计比例", "触发条件", "备注"])
cum = 0.0
for i, (name, ratio, cond) in enumerate(PAYMENTS):
    row = 34 + i
    cum += ratio
    vals = [name, ratio, round(TOTAL_WAN * ratio, 2), cum, cond, ""]
    for col, v in enumerate(vals, start=1):
        cc = ws.cell(row=row, column=col, value=v)
        cc.font = Font(name="微软雅黑", size=10, color=XL_TEXT)
        cc.border = BORDER
        cc.alignment = Alignment(horizontal="left" if col == 5 else "center", vertical="center", wrap_text=True)
        if i % 2 == 1:
            cc.fill = PatternFill("solid", fgColor=XL_BAND)
    ws.cell(row=row, column=2).number_format = "0%"
    ws.cell(row=row, column=3).number_format = "0.00"
    ws.cell(row=row, column=4).number_format = "0%"
    ws.row_dimensions[row].height = 28
style_total_row(ws, 39, 6, ["合计", 1.0, TOTAL_WAN, 1.0, "", ""], {2: "0%", 3: "0.00", 4: "0%"})

# 图表：8 个报价包金额对比
chart = BarChart()
chart.type = "col"
chart.style = 10
chart.title = "各报价包金额（万元）"
chart.y_axis.title = "万元"
chart.x_axis.title = "报价包"
chart.height = 9.5
chart.width = 20
data = Reference(ws, min_col=2, min_row=5, max_row=13)
cats = Reference(ws, min_col=1, min_row=6, max_row=13)
chart.add_data(data, titles_from_data=True)
chart.set_categories(cats)
chart.legend = None
chart.series[0].graphicalProperties.solidFill = "4472C4"
ws.add_chart(chart, "H4")

ws.freeze_panes = "A3"
ws.sheet_view.showGridLines = False
ws.page_setup.orientation = "landscape"
ws.page_setup.fitToWidth = 1

# ===========================================================================
# Sheet 2 功能报价明细（综合单表 · 多维度）
# ===========================================================================
wd = wb.create_sheet("功能报价明细")
wd.sheet_properties.tabColor = XL_ACCENT
widths = [6, 26, 24, 18, 42, 50, 12, 14, 15, 13, 10, 36]
for i, w in enumerate(widths, start=1):
    wd.column_dimensions[get_column_letter(i)].width = w

style_title(wd, "A1:L1", "详细功能报价明细｜总价 110.00 万元｜72 个功能点｜综合单价 2,000 元/人天")
wd.row_dimensions[1].height = 36
HEADERS = ["序号", "报价包", "治理专项分项", "原文依据（章节）", "功能点", "交付物 / 验收口径",
           "建设阶段", "工作量（人天）", "综合单价（元/人天）", "金额（万元）", "占比", "备注 / 边界说明"]
style_header(wd, 2, HEADERS)
wd.row_dimensions[2].height = 34

DATA_START = 3
for i, (pkg, sub, ref, point, deliverable, stage, days, note) in enumerate(ROWS):
    row = DATA_START + i
    amount = wan(days)
    vals = [i + 1, pkg, sub, ref, point, deliverable, stage, days, UNIT_PRICE,
            amount, amount / TOTAL_WAN, note]
    is_gov = pkg.startswith("B ")
    for col, v in enumerate(vals, start=1):
        cc = wd.cell(row=row, column=col, value=v)
        cc.font = Font(name="微软雅黑", size=10, color=XL_TEXT, bold=(col == 10 and is_gov))
        cc.border = BORDER
        cc.alignment = Alignment(
            horizontal="left" if col in (2, 3, 4, 5, 6, 12) else "center",
            vertical="center", wrap_text=(col in (2, 3, 5, 6, 12)))
        if is_gov:
            cc.fill = PatternFill("solid", fgColor=XL_LIGHTER)
        elif i % 2 == 1:
            cc.fill = PatternFill("solid", fgColor=XL_BAND)
    wd.cell(row=row, column=8).number_format = "#,##0"
    wd.cell(row=row, column=9).number_format = "#,##0"
    wd.cell(row=row, column=10).number_format = "0.00"
    wd.cell(row=row, column=11).number_format = "0.00%"
    wd.row_dimensions[row].height = 34

TOTAL_ROW = DATA_START + len(ROWS)
total_days = sum(r[6] for r in ROWS)
style_total_row(wd, TOTAL_ROW, 12,
                ["", "合计（8 个报价包）", "", "", f"{len(ROWS)} 个功能点", "全部功能点可追溯至附件章节",
                 "", total_days, UNIT_PRICE, round(total_days * UNIT_PRICE / 10000.0, 2), 1.0, ""],
                {8: "#,##0", 9: "#,##0", 10: "0.00", 11: "0.00%"})

wd.auto_filter.ref = f"A2:L{TOTAL_ROW - 1}"
wd.freeze_panes = "C3"
wd.sheet_view.showGridLines = False
wd.page_setup.orientation = "landscape"
wd.page_setup.fitToWidth = 1
wd.print_title_rows = "1:2"

# ===========================================================================
# Sheet 3 报价说明
# ===========================================================================
wn = wb.create_sheet("报价说明")
wn.sheet_properties.tabColor = XL_MUTED
for col, width in zip("ABCD", [20, 30, 78, 34]):
    wn.column_dimensions[col].width = width
style_title(wn, "A1:D1", "报价说明 · 计算口径 · 边界与假设")
wn.row_dimensions[1].height = 36

NOTE_ROWS = [
    ("SEC", "一、输入假设"),
    ("输入", "报价总价", "110.00 万元（人民币）", "用户指定"),
    ("输入", "数据提取·清洗·治理", "33.00 万元，占 30.00%，落在指定 30–36 万元区间内", "用户指定区间"),
    ("输入", "综合单价", "2,000 元 / 人天（含设计、开发、测试、文档与项目管理摊销）", "统一单价，全表一致"),
    ("输入", "总工作量", f"{total_days} 人天；110.00 万元 = {total_days} 人天 × 2,000 元 ÷ 10,000", "与明细合计一致"),
    ("输入", "功能点数量", f"{len(ROWS)} 个功能点，归入 8 个报价包", "逐项可追溯"),

    ("SEC", "二、计算口径"),
    ("口径", "金额（万元）", "金额 = 工作量（人天）× 综合单价（元/人天）÷ 10,000", "明细 J 列"),
    ("口径", "占比", "占比 = 该项金额 ÷ 110.00 万元", "明细 K 列"),
    ("口径", "数值固化", "本表为定稿报价，金额与占比已按上述口径计算并固化为数值，以保证在各类预览器中直接显示；调整人天或单价时请按口径同步更新", "非公式联动版"),
    ("口径", "建设阶段", "严格对应附件第七章功能全景表与第十章三期建设路径；实施交付类标为「全程」", "汇总 sheet 第二区块"),

    ("SEC", "三、报价性质与有效期"),
    ("性质", "价格性质", "一次性建设费用，含税总价口径；具体税率与发票类型以正式合同为准", "待商务确认"),
    ("性质", "部署形态", "院内私有化部署，数据存储、模型推理与接口调用均在院内完成，数据不出院", "附件 3.1 / 第九章"),
    ("性质", "报价有效期", "自 2026-11-09 起 30 日", "可按需延长"),
    ("性质", "质保", "终验起 12 个月免费质保，已含在 H 报价包内；不含年度运维续费", "附件第十章"),

    ("SEC", "四、不含项（边界，避免总价被理解为全包）"),
    ("不含", "基础设施", "服务器、存储、网络设备及信创基础软硬件采购", "院方既有或另行采购"),
    ("不含", "终端设备", "可穿戴设备、家用医疗器械、流量卡等终端本体", "仅含接入适配"),
    ("不含", "第三方授权", "商用大模型、外部知识库、ICD/LOINC 等术语字典、临床指南与路径的版权或授权费", "院内可用资源优先"),
    ("不含", "测评与认证", "等保 2.0 三级测评、密评等第三方测评与认证费用", "我方提供适配支持与配合材料"),
    ("不含", "接口改造", "院方 HIS/EMR/LIS/PACS 及区域平台的接口开放、改造与厂商配合费用", "需院方协调厂商"),
    ("不含", "标注人力", "临床专家标注与审核的人力投入", "院方提供专家，我方负责平台、组织、质检与数据集切分"),
    ("不含", "运行通道费", "短信、外呼、院外云资源等按量计费的通道费用", "按实际另行结算"),
    ("不含", "内容与运营", "健康教育内容制作、患者招募与日常随访运营人力", "系统能力不含运营服务"),

    ("SEC", "五、交付与验收依据"),
    ("验收", "一期关键产出", "《数据标注质量 SOP》《NLP 生成结构化电子病历质量检查标准》《数据质量标准》三类规范、标注语料与初版领域模型", "附件第十章"),
    ("验收", "二期关键产出", "试点科室闭环管理跑通，LLM 管理计划自动生成可用", "附件第十章"),
    ("验收", "三期关键产出", "依从性与预后指标改善，标准持续迭代；两级预警、七维评估与家属协同深化", "附件第十章"),
    ("验收", "质量门禁", "按附件 6.2 的字段完整率、实体准确率、关系与归属、矛盾检测、临床合理性、可追溯、验收门槛执行；未达门槛不进入下游计划生成", "附件 6.2 / 7.3"),
    ("验收", "交付物", "每期出具交付物清单、测试报告与分期验收报告，按功能点逐项核对", "明细 F 列可作清单底稿"),

    ("SEC", "六、内容与声明"),
    ("声明", "内容依据", "全部功能点、术语与建设阶段均来源于附件《医院全病程管理系统介绍_闭环版(1)(1).docx》，未引入外部资料", "忠于原文"),
    ("声明", "功能边界", "具体功能边界以正式部署方案与合同为准（附件末尾说明）", "附件原文声明"),
    ("声明", "适用场景", "典型落地场景为乳腺癌院外管理，系统能力可推广至其他病种全病程管理", "附件附录说明"),
    ("声明", "数值复核", "明细 72 行金额合计 110.00 万元；数据治理专项 33.00 万元（9.00 + 10.00 + 9.00 + 5.00）；付款节点合计 100%", "三处口径一致"),
]

row = 3
for item in NOTE_ROWS:
    if item[0] == "SEC":
        style_section(wn, row, 4, item[1])
        row += 1
        continue
    cat, name, content, note = item
    for col, v in enumerate([cat, name, content, note], start=1):
        cc = wn.cell(row=row, column=col, value=v)
        cc.font = Font(name="微软雅黑", size=10, color=XL_MUTED if col == 1 else XL_TEXT,
                       bold=(col == 2))
        cc.border = BORDER
        cc.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1 if col == 3 else 0)
        if cat in ("输入", "口径"):
            cc.fill = PatternFill("solid", fgColor=XL_LIGHTER)
        elif cat == "不含":
            cc.fill = PatternFill("solid", fgColor=XL_BAND)
    wn.row_dimensions[row].height = 34
    row += 1

wn.freeze_panes = "A3"
wn.sheet_view.showGridLines = False
wn.page_setup.orientation = "landscape"
wn.page_setup.fitToWidth = 1

# ---------------------------------------------------------------------------
# 自洽性断言
# ---------------------------------------------------------------------------
assert total_days == 550, total_days
assert abs(round(total_days * UNIT_PRICE / 10000.0, 2) - TOTAL_WAN) < 1e-9
assert wan(sum(sub_days.values())) == 33.00
assert abs(sum(round(TOTAL_WAN * r, 2) for _, r, _ in PAYMENTS) - TOTAL_WAN) < 1e-9
for p in PKG_ORDER:
    assert pkg_days[p] > 0

wb.save(OUTPUT)
print("OK", OUTPUT)
print("sheets:", wb.sheetnames)
print("detail rows:", len(ROWS), "total days:", total_days, "total wan:", TOTAL_WAN)
print("gov wan:", GOV_WAN, "by sub:", {k: wan(v) for k, v in sub_days.items()})
print("by pkg:", {k: wan(v) for k, v in pkg_days.items()})
print("by stage:", {k: wan(v) for k, v in stage_days.items()})
