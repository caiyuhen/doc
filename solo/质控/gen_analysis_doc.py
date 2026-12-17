# -*- coding: utf-8 -*-
"""生成《中医肿瘤质控基线调查问卷 — 数据分析维度与挖掘方案》Word 文档"""
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

CN_FONT = "宋体"
EN_FONT = "Times New Roman"

doc = Document()

# ---- 默认字体（中英文）----
def set_run_font(run, size=11, bold=False, color=None):
    run.font.name = EN_FONT
    run.font.size = Pt(size)
    run.bold = bold
    if color is not None:
        run.font.color.rgb = color
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = rpr.makeelement(qn('w:rFonts'), {})
        rpr.append(rfonts)
    rfonts.set(qn('w:eastAsia'), CN_FONT)
    rfonts.set(qn('w:ascii'), EN_FONT)
    rfonts.set(qn('w:hAnsi'), EN_FONT)

# 文档默认 Normal 样式
normal = doc.styles['Normal']
normal.font.name = EN_FONT
normal.font.size = Pt(11)
normal.element.rPr.rFonts.set(qn('w:eastAsia'), CN_FONT)

def add_heading(text, level=1):
    h = doc.add_heading(level=level)
    run = h.add_run(text)
    set_run_font(run, size=16 if level==1 else (13 if level==2 else 11.5), bold=True)
    # 标题中文字体
    rpr = run._element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = rpr.makeelement(qn('w:rFonts'), {})
        rpr.append(rf)
    rf.set(qn('w:eastAsia'), CN_FONT)
    return h

def add_para(text, size=11, bold=False, color=None, align=None, indent=False):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    if indent:
        p.paragraph_format.first_line_indent = Pt(22)
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold, color=color)
    return p

def add_bullet(text, level=0, size=11):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Pt(18 + level*18)
    run = p.add_run(text)
    set_run_font(run, size=size)
    return p

def add_num(text, size=11):
    p = doc.add_paragraph(style='List Number')
    run = p.add_run(text)
    set_run_font(run, size=size)
    return p

def style_table(table):
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # 表头加粗 + 浅底
    hdr = table.rows[0]
    for cell in hdr.cells:
        for p in cell.paragraphs:
            for r in p.runs:
                r.bold = True
        # 浅灰底
        tcPr = cell._tc.get_or_add_tcPr()
        shd = tcPr.makeelement(qn('w:shd'), {qn('w:val'):'clear', qn('w:color'):'auto', qn('w:fill'):'D9E2F3'})
        tcPr.append(shd)
    # 字号
    for row in table.rows[1:]:
        for cell in row.cells:
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9.5)
                    r.font.name = EN_FONT
                    rr = r._element.get_or_add_rPr()
                    rf = rr.find(qn('w:rFonts'))
                    if rf is None:
                        rf = rr.makeelement(qn('w:rFonts'), {})
                        rr.append(rf)
                    rf.set(qn('w:eastAsia'), CN_FONT)

def add_table(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        run = c.paragraphs[0].add_run(h)
        set_run_font(run, size=9.5, bold=True)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(val))
            set_run_font(run, size=9.5)
    style_table(t)
    if widths:
        for i, w in enumerate(widths):
            for row in t.rows:
                row.cells[i].width = Cm(w)
    return t

# ============ 封面 ============
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run("中医肿瘤质控基线调查问卷\n数据分析维度与挖掘方案")
set_run_font(r, size=22, bold=True)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run("——基于国家级中医质控中心（中医肿瘤病专业）基线调查问卷的分析框架")
set_run_font(r, size=12, color=RGBColor(0x55,0x55,0x55))

meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = meta.add_run("填报对象：各省市医疗机构（多省/市/医院）  |  分析层级：全国 · 省 · 市 · 医院")
set_run_font(r, size=10, color=RGBColor(0x77,0x77,0x77))
doc.add_paragraph()

# ============ 0. 数据结构与填报层级 ============
add_heading("0. 问卷数据结构与填报层级", 1)
add_para("本问卷为国家级中医质控中心（中医肿瘤病专业）基线调查问卷（修正版），面向各省市医疗机构征集中医肿瘤质控基线情况。题量约 63 题，按“是否省级中医肿瘤病专业质控中心挂靠单位”分为两条填报路径，并天然形成 全国→省→市→医院 四级数据层级。", indent=True)

add_para("0.1 六大内容板块", bold=True, size=12)
add_table(
    ["板块", "题号范围", "核心内容", "主要填报对象"],
    [
        ["基础情况", "Q1–Q5", "是否独立科室、是否开展质控、学科带头人/负责人、是否省级中心挂靠单位", "全部医疗机构"],
        ["质控中心情况（第一部分）", "Q6–Q30", "省级中心名称/时间/挂靠类型/人员/经费/制度/覆盖/标准/督查/培训/信息化", "省级中心挂靠单位"],
        ["科室情况", "Q31–Q40", "科室设置、人员与学历结构、人才师承、院内制剂、三四级技术、设备、服务能力", "全部医疗机构"],
        ["医院情况", "Q41–Q46, Q50–Q63", "病种结构(ICD)、处方结构、运营效率、非药物疗法、质量安全、信息化、教育科研", "全部医疗机构"],
        ["放疗情况", "Q47–Q51", "放疗科设置/开展、人员与设备配置、放疗治疗项目", "全部医疗机构"],
        ["教育及科研", "Q57–Q63", "科研经费/专利/进修/研究生、实验室、课题/获奖/专著、住培基地", "全部医疗机构"],
    ],
    widths=[3.2, 2.6, 8.0, 3.0]
)

add_para("0.2 两条填报路径（决定字段可比性）", bold=True, size=12)
add_bullet("路径 A（省级中心挂靠单位）：填写 Q1–Q30（含质控中心情况）+ Q31 起科室/医院/放疗/科研。")
add_bullet("路径 B（非挂靠单位）：Q5 选“否”后跳至 Q31，仅填写科室/医院/放疗/科研，无省级中心情况数据。")
add_bullet("含义：Q6–Q30 仅在“省级中心”子集上存在，全国/省级分析需明确区分“中心样本”与“全样本”，避免缺失值误算。")

# ============ 1. 统计分析维度 ============
add_heading("1. 统计分析维度（全国 / 省 / 市 / 医院）", 1)
add_para("下表将问卷关键字段映射到四个分析层级，标注各层可派生的统计维度与指标类型（计数/率/均值/构成比/分布）。", indent=True)

add_table(
    ["问卷字段（题号）", "全国汇总", "省级分析", "市级分析", "医院级分析", "数据类型"],
    [
        ["独立中医/中西医肿瘤科室(Q1)", "占比", "率", "—", "标识/率", "二分类"],
        ["开展中医肿瘤质控工作(Q2)", "占比", "率", "—", "标识/率", "二分类"],
        ["学科带头人/科室负责人(Q3,4)", "人才库", "—", "—", "画像", "文本/数值"],
        ["省级中心挂靠单位(Q5)", "中心网络覆盖", "标识", "—", "标识", "二分类"],
        ["中心名称/建立时间(Q6)", "—", "建设时序", "—", "—", "文本/日期"],
        ["挂靠单位类型(Q7)", "类型分布", "构成比", "—", "—", "多选分类"],
        ["中心主任专业/年龄/在职(Q8)", "—", "领导力画像", "—", "—", "数值/文本"],
        ["依托国家/省级优势专科(Q9,10)", "资源依托率", "率", "—", "标识", "分类"],
        ["中心人员总/专职/背景(Q11)", "—", "人力结构", "—", "—", "数值/构成"],
        ["办公场所及面积(Q12)", "—", "保障水平", "—", "—", "二分类/数值"],
        ["经费来源与金额(Q13)", "经费总量", "金额/来源构成", "—", "—", "数值/分类"],
        ["专家委员会/会议次数(Q14,15)", "—", "运行活跃度", "—", "—", "二分类/数值"],
        ["制度文件建立(Q16)", "—", "率", "—", "—", "二分类"],
        ["覆盖范围-省市/地市(Q17,18)", "—", "覆盖广度", "覆盖构成", "—", "多选分类"],
        ["标准建立执行(Q19)", "标准执行率", "率", "—", "—", "二分类"],
        ["标准行政发文(Q20)", "发文率", "率", "—", "—", "二分类"],
        ["标准主要内容(Q21)", "内容分布", "内容构成", "—", "—", "多选分类"],
        ["涵盖西医质控要求(Q22)", "—", "率", "—", "—", "二分类"],
        ["指标定期上传(Q23)", "—", "率", "—", "—", "二分类"],
        ["差异化标准(Q24)", "—", "率", "—", "—", "二分类"],
        ["督查频次/形式(Q25,26)", "模式分布", "频次/模式", "二级质控建立", "—", "数值/分类"],
        ["培训场次与经费(Q27,28)", "培训总量", "场次/经费", "—", "—", "数值"],
        ["信息化平台及问题(Q29,30)", "平台普及率", "普及率/问题分布", "—", "—", "二分类/多选"],
        ["科室设置/床位(Q31)", "资源汇总", "均值/中位数", "—", "数值", "数值"],
        ["人员配置与职称(Q32)", "人力结构", "结构构成", "—", "数值/构成", "数值/构成"],
        ["学历结构(Q33)", "学历分布", "构成比", "—", "构成比", "构成"],
        ["博导/硕导/师承(Q34,35)", "人才量", "—", "—", "数值", "数值"],
        ["院内制剂/三四级技术(Q36,37)", "能力汇总", "—", "—", "计数", "计数/文本"],
        ["普通/肿瘤专用设备(Q38,39)", "设备总量", "—", "—", "计数", "计数/文本"],
        ["服务能力:技术项/门诊/出院(Q40)", "服务总量", "均值", "—", "数值", "数值"],
        ["门诊/住院前三位病种(Q41,42)", "病种谱", "区域病种", "—", "病种结构", "文本/数值(ICD)"],
        ["处方:饮片/颗粒/非药物(Q43,44)", "中医特色率", "—", "—", "处方结构", "数值"],
        ["平均住院日/床位使用率/周转率(Q45)", "—", "效率均值", "—", "效率指标", "数值"],
        ["非药物疗法前三位(Q46)", "特色分布", "—", "—", "疗法结构", "文本/数值"],
        ["医疗安全事件(Q52)", "—", "事件率", "—", "标识", "二分类"],
        ["定期监测分析整改(Q53)", "—", "机制率", "—", "标识", "二分类"],
        ["ADR监控上报(Q50)", "—", "率", "—", "标识", "二分类"],
        ["结构化病历(Q55)", "—", "率", "—", "标识", "二分类"],
        ["接受上级质控(Q56)", "—", "率", "—", "标识", "二分类"],
        ["信息化支持指标导出(Q54)", "—", "率", "—", "标识", "二分类"],
        ["科研经费/专利/进修/研究生(Q57)", "教研总量", "—", "—", "数值", "数值"],
        ["实验室(Q58)/课题/获奖/专著(59-61)", "教研产出", "—", "—", "计数", "计数/文本"],
        ["住培基地及人数(Q62,63)", "—", "—", "—", "标识/数值", "二分类/数值"],
        ["放疗科设置/开展(Q47,48)", "放疗覆盖", "—", "—", "标识", "二分类"],
        ["放疗人员/设备/项目(Q49-51)", "放疗资源", "—", "—", "数值/多选", "数值/多选"],
    ],
    widths=[4.2, 2.2, 2.4, 2.2, 2.6, 2.2]
)

add_para("1.1 各层级重点维度说明", bold=True, size=12)
add_para("全国层面", bold=True, size=11)
add_bullet("质控网络完整性：已成立省级中心的省份比例、挂靠单位类型分布、是否依托国家/省级优势专科的全国格局。")
add_bullet("标准与制度态势：标准已建立并执行率、有行政发文率、涵盖西医质控要求率——反映全国统一规范的推进程度。")
add_bullet("信息化普及：已建平台比例及其主要瓶颈（接口不统一/术语未标准化/基层无系统/无运维经费）的全国分布。")
add_bullet("资源与服务全景：科室、人员、设备、服务量的全国汇总、中位数与极值，刻画行业基线。")
add_para("省级层面", bold=True, size=11)
add_bullet("中心运行画像：建立时间、挂靠类型、主任专业/年龄、人员（总/专职/背景）、经费来源与金额、会议与制度文件。")
add_bullet("覆盖与标准：省市级/地市级覆盖医院类型、标准执行与发文、是否按医院级别/性质差异化。")
add_bullet("督查与培训：2025 督查频次与模式（一级/二级/无）、培训场次与经费支出。")
add_para("市级 / 地市级层面", bold=True, size=11)
add_bullet("二级质控建立情况（从督查形式 Q26 推断地市级质控是否建立）。")
add_bullet("覆盖广度：是否下沉至社区卫生服务中心/乡镇卫生院（Q18），城乡覆盖差异。")
add_bullet("区域内医院类型构成与资源配置均衡性（当数据细化到市时）。")
add_para("医院层面", bold=True, size=11)
add_bullet("科室与人力：独立科室、床位、医师总数、中医执业占比、西学中人数、职称与学历结构。")
add_bullet("能力与特色：院内制剂、三四级技术、设备、中医诊疗技术项数、非药物疗法、饮片/颗粒处方结构。")
add_bullet("质量安全与信息化：安全事件、定期监测机制、ADR 上报、结构化病历、指标导出支持。")
add_bullet("教研产出：科研经费、专利、课题/获奖/专著、住培。")

# ============ 2. 全国覆盖后深挖 ============
add_heading("2. 全国数据覆盖后的深度挖掘内容", 1)
add_para("当样本覆盖全国且样本量充足时，除基础统计外，可进一步挖掘以下高价值内容：", indent=True)
add_num("区域均衡性与健康公平：按东/中/西部、城乡分层，分析中医肿瘤资源密度（床位、医师、设备/千人口或/机构）、服务能力与质控覆盖的差距，识别资源薄弱地区。")
add_num("投入—质量关联：将经费、专职人员、设备投入与质控运行质量（标准执行率、督查频次、定期监测机制建立率）做关联，量化“投入换质量”的弹性。")
add_num("标杆识别与最佳实践：对医院/省份按综合质控成熟度评分排名，提炼高分单元的共性特征（如是否依托优势专科、信息化水平、培训强度），形成可复制模板。")
add_num("网络效应评估：是否为省级中心挂靠单位 ↔ 本院质控成熟度，验证“建中心是否带动本院质控提升”的溢出效应。")
add_num("中医药特色指标挖掘：非药物疗法占比、饮片 vs 配方颗粒的区域偏好、院内制剂分布，刻画中西医结合的“中医特色浓度”。")
add_num("资源配置效率：床位使用率/周转率 vs 床位数、设备数量 vs 年工作量，识别设备闲置或超负荷，辅助资源再配置。")
add_num("培训投入产出：培训经费/场次 ↔ 标准执行率、指标定期上传率，评估培训的实际转化效果。")
add_num("信息化成熟度与健康结局：平台/结构化病历/指标导出支持 ↔ 定期监测与整改机制建立率，验证信息化对质控闭环的支撑作用。")
add_num("病种集中度与专病能力地图：前三位病种（ICD）的全国分布，绘制肿瘤亚专科能力热力图，指导专科建设布局。")
add_num("人才梯队与科研产出：博导/硕导/师承人数 ↔ 科研经费、课题、获奖、专著，量化“人才—创新”链条。")
add_num("时间趋势（多期叠加）：若基线问卷按年度重复填报，可做年度对比，监测全国质控改进速度与政策效应。")

# ============ 3. 聚类与相关性 ============
add_heading("3. 聚类与相关性分析维度", 1)

add_heading("3.1 聚类分析（分型 / 分层）", 2)
add_para("目标：把同质机构归类，支撑差异化质控策略与资源精准投放。", indent=True)
add_table(
    ["聚类对象", "输入特征（建议）", "方法", "可得到的分型"],
    [
        ["医院资源画像", "床位、医师数、中医执业占比、设备数、科研经费、年服务量", "K-means / 层次聚类", "超大型 / 区域骨干 / 基础型 / 薄弱型"],
        ["省级中心成熟度", "人员、经费、标准执行、督查频次、培训场次", "K-means", "成熟型 / 建设中 / 起步型"],
        ["服务与病种模式", "门诊/住院病种结构、处方结构、非药物疗法占比", "层次聚类", "中医特色型 / 综合型 / 放化疗主导型"],
        ["区域类型", "资源密度、覆盖率、质量指标（省/市聚合）", "K-means", "引领区 / 跟进区 / 滞后区"],
        ["放疗能力", "放疗人员、加速器/模拟机数、治疗项目数", "K-means", "完整放疗中心 / 部分能力 / 无放疗"],
    ],
    widths=[3.0, 6.0, 3.0, 4.0]
)

add_heading("3.2 相关性 / 关联分析", 2)
add_para("目标：找出驱动质控质量的关键因子，为政策制定提供证据。", indent=True)
add_table(
    ["自变量（X）", "因变量（Y）", "预期关系", "分析目的"],
    [
        ["经费金额（上级/挂靠）", "质控活动（会议、培训、督查频次）", "正向", "验证资源投入对运行的拉动"],
        ["专职人员数", "标准执行率 / 制度文件建立", "正向", "人力保障对规范落地的贡献"],
        ["中医执业占比 / 西学中人数", "非药物疗法人次 / 饮片处方占比", "正向", "中医人力与中医特色的关联"],
        ["信息化（平台/结构化病历/指标导出）", "定期监测机制 / 指标定期上传", "正向", "信息化对质控闭环的支撑"],
        ["设备配置 / 三四级技术", "门诊 / 出院服务量", "正向", "技术能力与服务产能的关系"],
        ["科研经费", "人才(博导/硕导/研究生) ↔ 课题/获奖/专著", "正向", "人才—创新链条强度"],
        ["是否省级中心挂靠", "本院质控成熟度（多指标）", "正向", "网络溢出效应（中心带动本院）"],
        ["床位使用率 / 周转率", "服务能力 / 病种结构", "相关", "运营效率画像"],
        ["培训经费 / 场次", "标准执行率 / 指标上传率", "正向", "培训的实际转化效果"],
        ["平均住院日", "病种结构 / 手术与放疗技术", "相关", "病种与技术难度的影响"],
    ],
    widths=[4.8, 5.0, 2.0, 4.2]
)
add_para("方法提示：连续变量用 Pearson/Spearman 相关与散点；分类变量用卡方检验 / 点二列相关；多因子用多元回归或逻辑回归（如以“是否建立定期监测机制”为因变量的 logistic 回归），并用方差膨胀因子（VIF）排查共线。", size=10, color=RGBColor(0x66,0x66,0x66))

# ============ 4. EDC 数据建模与数据质量建议 ============
add_heading("4. 面向 EDC 数据建模与数据质量的建议（附赠）", 1)
add_para("鉴于本问卷后续将通过 EDC 系统上报，以下建议可直接支撑上述分析的可行性与可比性：", indent=True)
add_num("建立层级维度表：为每条记录绑定 省 / 市 / 医院 三级编码（建议与国家行政区划 + 医疗机构代码联动），作为所有聚合的维度键。")
add_num("路径分支建模：Q5 决定 Q6–Q30 是否可填，数据模型需标记“填报路径”，省级分析仅对“中心样本”计算，避免缺失被当 0。")
add_num("多选题拆解：Q7/Q17/Q18/Q21/Q27/Q30/Q50/Q51 等多选题需拆为一组二值字段（0/1），便于构成比与相关性计算。")
add_num("填空题结构化：Q25/Q28/Q31/Q32 等数值填空需定义数据类型（整数/小数/日期），并在入库时做范围校验（如床位数 ≥0、百分比 ≤100）。")
add_num("统一字典与编码：医院类型、职称、学历、设备名称、病种（ICD 编码）、疗法名称需建标准字典，避免自由文本导致无法聚合。")
add_num("缺失值与异常值策略：明确“不适用/未填写/为零”的语义区分；对极端值（如经费异常高）设审核规则。")
add_num("版本与溯源：问卷题号/口径随修订变化，EDC 应保留版本号与填报时间戳，支撑多期趋势分析。")
add_num("导出合规：保留 CDISC/SDTM 兼容的导出视图，便于后续与临床试验数据（如你方 CTMS+EDC 体系）对接做真实世界研究。")

doc.add_paragraph()
foot = doc.add_paragraph()
foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = foot.add_run("— 本文档供中医肿瘤质控基线数据统计分析方案设计与 EDC 建模参考 —")
set_run_font(r, size=9, color=RGBColor(0x99,0x99,0x99))

out = r"D:\d\solo\质控\中医肿瘤质控基线调查问卷_数据分析维度与挖掘方案.docx"
doc.save(out)
print("SAVED:", out)
