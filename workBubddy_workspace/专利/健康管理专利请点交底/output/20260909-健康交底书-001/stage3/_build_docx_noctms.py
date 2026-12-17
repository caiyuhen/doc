# -*- coding: utf-8 -*-
import zipfile, html, os

OUT = r"D:/d/workBubddy_workspace/专利/健康管理专利请点交底/output/20260909-健康交底书-001/stage3/AI-Agent对接清单_接口SkillMCP_2026-10-12_v2.docx"

def esc(s):
    return html.escape(str(s), quote=True)

def run(text, sz=21, bold=False, color=None):
    rpr = '<w:rFonts w:ascii="宋体" w:hAnsi="宋体" w:eastAsia="宋体"/>'
    rpr += f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
    if bold:
        rpr += '<w:b/><w:bCs/>'
    if color:
        rpr += f'<w:color w:val="{color}"/>'
    return f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{esc(text)}</w:t></w:r>'

def para(text, sz=21, bold=False, align=None, color=None, after=120):
    ppr = ''
    if align:
        ppr += f'<w:jc w:val="{align}"/>'
    ppr += f'<w:spacing w:after="{after}"/>'
    ppr = f'<w:pPr>{ppr}</w:pPr>'
    return f'<w:p>{ppr}{run(text, sz, bold, color)}</w:p>'

def heading(text, level=1):
    sizes = {1: 32, 2: 26, 3: 22}
    sz = sizes.get(level, 22)
    return f'<w:p><w:pPr><w:spacing w:before="240" w:after="120"/></w:pPr>{run(text, sz, bold=True)}</w:p>'

def title(text):
    return f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="80"/></w:pPr>{run(text, 36, bold=True)}</w:p>'

def subtitle(text):
    return f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="200"/></w:pPr>{run(text, 20, bold=False, color="595959")}</w:p>'

def cell(text, sz=18, bold=False, fill=None, width=None):
    tcpr = ''
    if width:
        tcpr += f'<w:tcW w:w="{width}" w:type="dxa"/>'
    if fill:
        tcpr += f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/>'
    tcpr += '<w:vAlign w:val="center"/>'
    tcpr = f'<w:tcPr>{tcpr}</w:tcPr>'
    p = f'<w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>{run(text, sz, bold)}</w:p>'
    return f'<w:tc>{tcpr}{p}</w:tc>'

def table(headers, rows, widths, header_fill="D9E2F3", body_sz=18):
    borders = ('<w:tblBorders>'
               '<w:top w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
               '<w:left w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
               '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
               '<w:right w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
               '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
               '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
               '</w:tblBorders>')
    total = sum(widths)
    tblpr = (f'<w:tblPr><w:tblW w:w="{total}" w:type="dxa"/>{borders}'
             '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr>')
    grid = '<w:tblGrid>' + ''.join(f'<w:gridCol w:w="{w}"/>' for w in widths) + '</w:tblGrid>'
    hcells = ''.join(cell(h, sz=18, bold=True, fill=header_fill, width=widths[i]) for i, h in enumerate(headers))
    hrow = f'<w:tr><w:trPr><w:tblHeader/></w:trPr>{hcells}</w:tr>'
    brows = []
    for r in rows:
        cells = ''.join(cell(c, sz=body_sz, width=widths[i]) for i, c in enumerate(r))
        brows.append(f'<w:tr>{cells}</w:tr>')
    body = ''.join(brows)
    return f'<w:tbl>{tblpr}{grid}{hrow}{body}</w:tbl>'

parts = []
parts.append(title("AI-Agent 健康管理平台对接清单"))
parts.append(subtitle("接口 / Skill / MCP 需求表 ｜ 基于《健康管理流程专利技术交底书》§5.19 ｜ 日期：2026-10-12 ｜ 前提：LLM 与 RAG 已完成"))

# 一、TL;DR
parts.append(heading("一、TL;DR 执行摘要", 1))
parts.append(para("本清单聚焦 AI-Agent（交底书 §5.19）与健康管理业务流程、六类外部数据源、患者/医护端，以及人工协同与合规环节的对接，列出落地所需的接口、Skill、MCP。"))
parts.append(para("• 已完成：LLM 推理内核、RAG 检索增强（对应 §5.19.5 管理计划生成 skill 的内部调用）——本清单聚焦新增部分。"))
parts.append(para("• 需新建三大块：① AI-Agent 编排中枢（含 MCP Client）；② 13 个 Skill（交底书 §5.19.5 原 10 个 + 3 个通用衔接型）；③ 12 个 MCP Server（含 RAG、LLM 两个已完成）；④ 约 14 个接口。"))

# 二、核心结论
parts.append(heading("二、核心结论卡片", 1))
parts.append(table(
    ["维度", "结论", "说明"],
    [
        ["推荐方案", "以 MCP 为统一工具调用协议", "将六类外部数据源、患者/医护端、任务/预警/评估能力封装为 MCP Server，AI-Agent 经 MCP Client 统一调度；原子能力封装为 Skill 注册到能力目录。"],
        ["优先级", "P0 协议层 + 主数据 + 核心数据源；P1 10 核心 Skill + 任务/预警/评估 Server；P2 审核/审计/授权", "先打通数据总线与编排中枢，再填充技能与能力 Server，最后闭环合规分支。"],
        ["风险", "中", "外部 HIS/LIS 多非标；人工审核与审计分支必须满足交底书 §15 合规要求。"],
    ],
    [1500, 3500, 4000]
))

# 三、接口清单
parts.append(heading("三、接口清单（约 14 个，分 3 类）", 1))

parts.append(heading("3.1 数据调取类（I-01 ~ I-07）", 2))
parts.append(table(
    ["编号", "接口名称", "对接对象", "关键数据 / 方向", "协议建议", "优先级"],
    [
        ["I-01", "HIS/EMR 数据调取", "医院 HIS、EMR 系统", "门诊/住院病历、诊断、医嘱、用药记录（读）", "HL7 FHIR / 视图只读", "P0"],
        ["I-02", "LIS/PACS 数据调取", "检验 LIS、影像 PACS", "检验报告、影像报告、危急值（读）", "HL7 v2 / DICOM SR / REST", "P0"],
        ["I-03", "区域卫生平台/医保调取", "区域平台、医保系统", "健康档案、医保结算、既往就诊（读）", "区域平台 API / 医保网关", "P1"],
        ["I-04", "IoT 设备数据接入", "可穿戴/居家设备", "心率、血压、血糖、血氧、运动、睡眠（推/拉）", "MQTT / REST / 厂商 SDK", "P0"],
        ["I-05", "患者端自报数据接口", "患者 App / 小程序", "症状自报、用药依从、问卷、资料上传（写）", "App 内 API", "P0"],
        ["I-06", "健康测评量表接口", "量表引擎", "PHQ-9、GAD-7 等量表评估（双向）", "REST", "P1"],
        ["I-07", "公卫/慢病管理接口", "公卫系统、慢病平台", "慢病随访、公卫建档（读）", "区域 API", "P2"],
    ],
    [900, 1700, 1700, 2400, 1300, 1000]
))

parts.append(heading("3.2 能力调用类（I-08 ~ I-11）", 2))
parts.append(table(
    ["编号", "接口名称", "对接对象", "关键数据 / 方向", "协议建议", "优先级"],
    [
        ["I-08", "任务调度/提醒下发", "任务调度中心", "生成待办、定时提醒、推送（写）", "REST / 消息队列", "P1"],
        ["I-09", "预警通知下发", "通知网关", "异常指标、风险预警推送（写）", "消息网关 / webhook", "P1"],
        ["I-10", "健康管理方案下发", "患者端", "个性化方案、教育材料推送（写）", "App 内 API", "P1"],
        ["I-11", "健康评估调用", "评估引擎", "七维评估、趋势分析（调）", "REST", "P1"],
    ],
    [900, 1700, 1700, 2400, 1300, 1000]
))

parts.append(heading("3.3 协同与合规类（I-12 ~ I-14）", 2))
parts.append(table(
    ["编号", "接口名称", "对接对象", "关键数据 / 方向", "协议建议", "优先级"],
    [
        ["I-12", "人工审核确认", "医护工作台", "方案变更/预警升级需医护确认（回）", "审核回调 API", "P2"],
        ["I-13", "审计留痕", "审计日志服务", "全量 Agent 动作留痕（写）", "日志 API", "P2"],
        ["I-14", "授权与撤回", "授权中心", "患者授权范围管理、撤回（双向）", "授权 API", "P2"],
    ],
    [900, 1700, 1700, 2400, 1300, 1000]
))

# 四、Skill 清单
parts.append(heading("四、Skill 清单（S-01 ~ S-13）", 1))
parts.append(para("其中 S-01~S-10 直接取自交底书 §5.19.5 的十个技能单元；S-11~S-13 为通用衔接型（人工审核、审计留痕、RAG 检索）。"))
parts.append(table(
    ["编号", "技能名称", "对应职责（§5.19.5）", "调用依赖", "输入 / 输出", "优先级"],
    [
        ["S-01", "患者数据采集", "汇聚六类数据源", "I-01~I-07, M-02~M-06", "患者ID、授权范围 → 标准化健康档案", "P0"],
        ["S-02", "有效期校验", "健康管理周期/有效期校验", "M-01", "服务包、时间戳 → 有效/过期判定", "P0"],
        ["S-03", "服务包匹配", "按画像匹配服务包", "M-01, M-10", "患者画像 → 推荐服务包", "P1"],
        ["S-04", "管理计划生成", "生成个性化管理计划", "M-10, M-11", "健康档案、服务包 → 管理计划草案", "P1"],
        ["S-05", "任务编排/下发", "拆解计划为任务并下发", "I-08, M-07", "管理计划 → 任务列表", "P1"],
        ["S-06", "结果回流", "采集任务执行结果", "I-05/I-06, M-06", "任务回执 → 执行结果记录", "P1"],
        ["S-07", "监测预警", "监测指标异常并预警", "I-04, I-09, M-08", "实时数据流 → 预警事件", "P1"],
        ["S-08", "七维健康评估", "七维健康评估", "I-11, M-09", "多源数据 → 评估报告", "P1"],
        ["S-09", "方案迭代", "依据评估迭代方案", "S-04, S-08", "评估报告 → 修订方案", "P1"],
        ["S-10", "服务应答", "患者咨询应答", "M-10, M-11", "患者提问 → 应答文本", "P1"],
        ["S-11", "人工审核协同", "关键动作提交人工确认", "I-12", "待审动作 → 审核结果", "P2"],
        ["S-12", "审计留痕", "全量动作审计记录", "I-13", "Agent 动作 → 审计记录", "P2"],
        ["S-13", "RAG 检索（内部）", "知识库检索增强", "M-10", "查询 → 检索片段", "P1"],
    ],
    [700, 1500, 2300, 2000, 1800, 700]
))

# 五、MCP 清单
parts.append(heading("五、MCP 清单（M-01 ~ M-12）", 1))
parts.append(para("采用 MCP Client/Server 架构（§5.19.6）：每个 Server 暴露 tools / resources 原语，Agent 经统一 Client 调度。M-10、M-11 标注已完成（复用既有 RAG、LLM 能力）。"))
parts.append(table(
    ["编号", "MCP Server 名称", "封装资源 / 工具", "对应接口", "优先级"],
    [
        ["M-01", "主数据 MCP Server", "患者主索引、术语字典、服务包目录（resources）", "—", "P0"],
        ["M-02", "HIS/EMR MCP Server", "EMR 查询工具、病历 resource", "I-01", "P0"],
        ["M-03", "LIS/PACS MCP Server", "检验/影像查询工具", "I-02", "P0"],
        ["M-04", "区域平台/医保 MCP Server", "健康档案、医保查询工具", "I-03", "P1"],
        ["M-05", "IoT 设备 MCP Server", "设备数据订阅/查询工具", "I-04", "P0"],
        ["M-06", "患者端/测评 MCP Server", "自报写入、量表查询工具", "I-05, I-06", "P0"],
        ["M-07", "任务调度 MCP Server", "任务创建/提醒工具", "I-08", "P1"],
        ["M-08", "预警通知 MCP Server", "预警推送工具", "I-09", "P1"],
        ["M-09", "评估引擎 MCP Server", "七维评估工具", "I-11", "P1"],
        ["M-10", "RAG MCP Server", "知识库检索工具（已完成）", "—", "P1"],
        ["M-11", "LLM MCP Server", "大模型推理工具（已完成）", "—", "P1"],
        ["M-12", "企业微信/消息 MCP Server", "消息推送、会话工具", "I-09 等", "P2"],
    ],
    [800, 2200, 3700, 1300, 1000]
))

# 六、行动清单
parts.append(heading("六、行动清单（P0 / P1 / P2）", 1))
parts.append(table(
    ["阶段", "事项", "交付物", "时间窗（参考）"],
    [
        ["P0", "搭建 MCP 协议层 + Agent 编排中枢", "协议规范、Client 框架", "第 1–2 周"],
        ["P0", "主数据 + HIS/EMR/LIS/IoT/患者端 Server", "5 个 MCP Server", "第 2–4 周"],
        ["P1", "10 核心 Skill 实现（S-01~S-10）", "Skill 代码 + 注册", "第 3–6 周"],
        ["P1", "任务/预警/评估/区域 Server", "4 个 MCP Server", "第 4–6 周"],
        ["P2", "人工审核协同、审计留痕、授权撤回", "3 接口 + 2 Skill + 企微 Server", "第 6–8 周"],
    ],
    [800, 3600, 3200, 1400]
))

# 七、待确认 / 假设 / Non-goals
parts.append(heading("七、待确认 / 假设 / Non-goals", 1))
parts.append(para("• 假设：六类外部数据源具备标准或可调用的接口；患者授权模型遵循交底书 §15 合规。"))
parts.append(para("• Non-goals：本清单不含底层 LLM / RAG 实现（已完成）；不含具体数据库选型与机房部署。"))
parts.append(para("• 待确认：IoT 设备厂商协议清单；区域卫生平台 API 可用性；企业微信消息推送的合规边界。"))

# 八、数据来源
parts.append(heading("八、数据来源", 1))
parts.append(para("《健康管理流程专利技术交底书》§5.18（RAG / LLM 基座）、§5.19（AI-Agent 管理流程、Skill 体系 §5.19.5、MCP 协议 §5.19.6、六类外部数据源 §5.19.3）、§15（合规要求）。"))

document_body = "".join(parts)

sectpr = ('<w:sectPr>'
          '<w:pgSz w:w="11906" w:h="16838"/>'
          '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="720" w:footer="720" w:gutter="0"/>'
          '</w:sectPr>')

document_xml = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                f'<w:body>{document_body}{sectpr}</w:body></w:document>')

content_types = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                 '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                 '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                 '<Default Extension="xml" ContentType="application/xml"/>'
                 '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                 '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
                 '</Types>')

root_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
             '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
             '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
             '</Relationships>')

doc_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
            '</Relationships>')

styles_xml = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
              '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
              '<w:docDefaults><w:rPrDefault><w:rPr>'
              '<w:rFonts w:ascii="宋体" w:hAnsi="宋体" w:eastAsia="宋体"/>'
              '<w:sz w:val="21"/><w:szCs w:val="21"/></w:rPr></w:rPrDefault></w:docDefaults>'
              '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>'
              '</w:styles>')

with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', content_types)
    z.writestr('_rels/.rels', root_rels)
    z.writestr('word/document.xml', document_xml)
    z.writestr('word/_rels/document.xml.rels', doc_rels)
    z.writestr('word/styles.xml', styles_xml)

print("written:", OUT, os.path.getsize(OUT), "bytes")
