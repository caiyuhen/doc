# -*- coding: utf-8 -*-
"""生成《中医肿瘤质控基线问卷 — 数据分析维度、挖掘方向与建模思路》Word 文档"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

CN_FONT = "宋体"
EN_FONT = "Times New Roman"
PRIMARY = RGBColor(0x1F, 0x3A, 0x68)
ACCENT = RGBColor(0x8B, 0x2E, 0x2E)

doc = Document()

# 页面
for section in doc.sections:
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.2)
    section.left_margin = Cm(2.4)
    section.right_margin = Cm(2.4)

normal = doc.styles['Normal']
normal.font.name = EN_FONT
normal.font.size = Pt(11)
normal.element.rPr.rFonts.set(qn('w:eastAsia'), CN_FONT)


def set_run(run, size=11, bold=False, color=None, italic=False):
    run.font.name = EN_FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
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


def h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    set_run(p.add_run(text), size=17, bold=True, color=PRIMARY)


def h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    set_run(p.add_run(text), size=13.5, bold=True, color=PRIMARY)


def h3(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    set_run(p.add_run(text), size=12, bold=True, color=ACCENT)


def para(text, size=11, bold=False, indent=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.4
    if indent:
        p.paragraph_format.left_indent = Cm(indent)
    set_run(p.add_run(text), size=size, bold=bold)
    return p


def bullet(text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Cm(0.75 + level * 0.75)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.35
    set_run(p.add_run(text), size=11)


def num(text, level=0):
    p = doc.add_paragraph(style='List Number')
    p.paragraph_format.left_indent = Cm(0.75 + level * 0.75)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.35
    set_run(p.add_run(text), size=11)


def add_table(headers, rows, col_widths=None):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.style = 'Light Grid Accent 1'
    hdr = tbl.rows[0].cells
    for i, htxt in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        set_run(p.add_run(htxt), size=10.5, bold=True)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r_idx, row in enumerate(rows, start=1):
        cells = tbl.rows[r_idx].cells
        for c_idx, val in enumerate(row):
            cells[c_idx].text = ""
            p = cells[c_idx].paragraphs[0]
            set_run(p.add_run(str(val)), size=10.5)
    if col_widths:
        for row in tbl.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph()


# ========================= 封面标题 =========================
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
set_run(title.add_run("中医肿瘤质控基线调查问卷"), size=22, bold=True, color=PRIMARY)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
set_run(sub.add_run("统计分析维度 · 数据挖掘方向 · 聚类与相关性建模方案"), size=13, bold=True, color=ACCENT)

meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
set_run(meta.add_run("—— 基于国家级中医质控中心（中医肿瘤病专业）多省市医院上报数据 ——"), size=10.5, italic=True)

doc.add_paragraph()

# ========================= 引言 =========================
h1("一、问卷数据资产盘点")

para("本次问卷共 63 题（含矩阵题、多选题、填空题），面向多省市中医/中西医结合医疗机构填报，"
     "覆盖两个填报路径：省级质控中心挂靠单位（第 6-30 题）与非挂靠单位（第 31-63 题）。"
     "整体数据可归纳为 6 大模块：")

add_table(
    ["模块", "对应题目", "数据类型", "分析价值"],
    [
        ["A. 基础情况", "Q1-Q5", "类别+文本+联系方式", "机构画像、覆盖度、填报质量核验"],
        ["B. 质控中心情况", "Q6-Q30", "类别+连续+文本+多选", "省级质控体系成熟度评估"],
        ["C. 科室情况", "Q31-Q40", "连续+矩阵+文本表格", "科室能力与人力资本刻画"],
        ["D. 医院业务情况", "Q41-Q46", "病种编码+连续+TOP榜", "服务量、病种结构、中医特色度"],
        ["E. 放疗情况", "Q47-Q51", "类别+连续+多选", "西医技术能力与设备配置"],
        ["F. 教育与科研", "Q52-Q63", "类别+连续+TOP榜", "科研产出、质量安全、住培能力"],
    ],
    col_widths=[3.2, 2.4, 3.6, 5.6],
)

para("字段类型丰富度：约 40% 为二值/多值类别变量（是/否、多选），35% 为连续数值变量（人数、"
     "床位数、经费、人次、面积、场次等），15% 为矩阵/表格文本（人名、病种名、技术名、"
     "设备名、课题名），10% 为联系方式与自由文本。这种组合天然适合"
     "「描述统计 + 分组对比 + 聚类分型 + 关联规则 + NLP 实体挖掘」的多层次分析框架。")

# ========================= 二、统计分析维度 =========================
h1("二、可开展的统计分析维度")

h2("2.1 描述性统计（Descriptive）")

h3("(1) 单变量分布")
bullet("连续变量：门诊人次、出院人次、床位数、平均住院日、床位使用率、床位周转率、"
       "中药饮片/配方颗粒处方数、非药物疗法人次、科研经费、发明专利数、进修与研究生人数、"
       "质控培训经费、上级拨款、办公面积、日均放疗人数、加速器/CT 模拟机/核磁模拟机台数、"
       "本年度会议次数、督查频次、培训场次。→ 报告均值、中位数、SD、IQR、四分位、极值、偏度/峰度。")
bullet("类别变量：是否独立肿瘤科室、是否开展质控、挂靠单位类型（行政/学会/研究/中医/综合/肿瘤专科）、"
       "质控形式（一级/二级/无）、是否有专家委员会、是否有制度文件、是否有信息化平台、"
       "是否依托国家级/省级优势专科、科主任执业类别、是否住培基地、是否设放疗科等。→ 报告频数、占比。")
bullet("多选题：质控覆盖医院类型、质控标准内容、放疗技术项目、科室消融/介入项目、"
       "信息化平台问题类型。→ 报告各选项命中率、多选题响应率、题项共现频次。")
bullet("TOP 榜类字段：门诊/住院前 3 位病种、前 3 位非药物疗法、院内制剂 TOP5、三四级技术 TOP5、"
       "普通/肿瘤专用设备 TOP5、课题 TOP5、获奖 TOP5、专著 TOP5。→ 汇总为全国性 TOP-N 排行榜。")

h3("(2) 数据质量诊断")
bullet("缺失率、必填题漏填率、逻辑冲突率（如 Q1=否 但填了 Q31 科室数据；Q5=否 但填了 Q6-Q30）。")
bullet("离群值检测：门诊/出院人次、床位使用率>150%、平均住院日<1 或>60 天、科研经费异常高、"
       "培训经费与场次不匹配等。→ 生成清洗规则表。")
bullet("填报一致性：同一机构学科带头人与科室负责人是否同人、联系电话/邮箱格式校验。")

h2("2.2 分组对比统计（Inferential）")

para("以机构属性为分组变量，对连续/类别指标进行差异检验，识别资源配置与能力差距：")

add_table(
    ["分组维度", "对比目标指标（示例）", "推荐检验方法"],
    [
        ["东部/中部/西部/东北（按省份划分）",
         "床位数、门诊/出院人次、中医执业医师占比、科研经费、放疗开展率、质控信息化率",
         "ANOVA / Kruskal-Wallis + 事后 Tukey/Dunn"],
        ["医院级别（三甲/三乙/二甲/其他）",
         "学科带头人职称、博导/硕导数、博士比例、平均住院日、床位使用率、三四级技术种数",
         "ANOVA + 卡方（分类）"],
        ["医院类型（中医/综合/肿瘤专科）",
         "中药饮片处方占比、非药物疗法使用、院内制剂数、放疗开展、结构化病历",
         "卡方 + Mann-Whitney U"],
        ["是否省级质控中心挂靠单位",
         "质控覆盖度、标准建设、经费、信息化、会议/督查/培训场次",
         "独立样本 t 检验 / 卡方"],
        ["是否国家级中医肿瘤优势专科",
         "科研经费、课题数、专利、专著、进修与研究生数、导师数",
         "t 检验 / Mann-Whitney"],
        ["是否独立肿瘤科室",
         "医师总数、床位数、门诊量、放疗开展、专科技术数",
         "卡方 + t 检验"],
        ["是否开展放疗",
         "医师/技师/物理师配比、日均治疗人数、加速器台数、治疗项目数",
         "描述统计 + 相关性"],
        ["是否住培基地",
         "接收住培人数、研究生数、导师数、课题与获奖",
         "t 检验 / 卡方"],
    ],
    col_widths=[3.8, 6.8, 4.2],
)

h2("2.3 交叉/透视分析（Cross-tab）")
bullet("省份 × 医院类型 × 是否开展质控 → 绘制全国热力图。")
bullet("挂靠单位类型 × 质控覆盖范围（省市/地市医院类型）→ 判断不同挂靠模式下的辐射能力。")
bullet("科室设置（有无专病门诊）× 门诊人次分布 → 专病门诊的引流效应。")
bullet("放疗治疗项目 × 医院级别 → 高端放疗技术（TOMO/Unity/射波刀）的可及性梯度。")
bullet("信息化平台问题类型 × 是否已有平台 → 平台建设痛点画像。")

h2("2.4 时空维度")
bullet("按质控中心「建立时间」分段（≤2015 / 2016-2020 / 2021-2025），比较成熟度指标演进。")
bullet("按课题/获奖/专著「年度」分布，看科研产出的时间趋势。")
bullet("按设备「开始应用时间」，绘制全国氩氦刀、海扶刀、直线加速器等设备引进曲线。")

h2("2.5 指标构建（Composite Index）")

para("问卷字段可复合为若干标准化指数，便于横向排名与政策评估：")
add_table(
    ["指数名称", "构成要素（示例）", "用途"],
    [
        ["省级质控中心成熟度指数",
         "有无制度文件、专家委员会、经费、办公面积、覆盖医院类型数、督查频次、培训场次、信息化平台",
         "各省质控能力建设排名"],
        ["中医肿瘤专科能力指数",
         "中医执业医师占比、中医诊疗技术项数、非药物疗法人次、中药饮片处方占比、院内制剂数",
         "识别中医特色强弱"],
        ["西医技术能力指数",
         "放疗开展、直线加速器台数、三四级技术种数、消融/介入项目数",
         "识别中西医结合能力"],
        ["科研教学产出指数",
         "科研经费、发明专利、课题（国家级/省部级）、获奖、专著、导师数、研究生/进修生数",
         "学科影响力评估"],
        ["人才结构指数",
         "博士/硕士占比、主任+副主任医师占比、博导/硕导数、学术继承指导老师数",
         "梯队健康度评估"],
        ["质量安全指数",
         "有无质量事件、有无质控监测机制、有无不良反应上报、结构化病历、上级质控接受情况",
         "风险预警"],
    ],
    col_widths=[3.6, 8.0, 3.2],
)

# ========================= 三、数据挖掘方向 =========================
h1("三、数据本身可挖掘的内容")

h2("3.1 结构化字段的深度挖掘")

h3("(1) TOP-N 榜单聚合")
bullet("对 Q41/Q42 病种、Q46 非药物疗法、Q36 院内制剂、Q37 三四级技术、Q38/Q39 设备、"
       "Q59 课题、Q60 获奖、Q61 专著进行全国汇总，输出「中医肿瘤 TOP20 病种 / TOP20 疗法 / "
       "TOP20 制剂 / TOP20 设备 / TOP20 课题来源」，形成国家级中医肿瘤诊疗图谱。")
bullet("按省份/医院级别分层输出，识别地方特色（如某省集中出现的地方制剂、特色技术）。")

h3("(2) 中医特色度定量刻画")
bullet("中药饮片处方数 / 总处方数 → 饮片使用率。")
bullet("非药物疗法人次 / 门诊人次 → 非药物疗法渗透率。")
bullet("中医执业医师数 / 医师总数 → 中医人力占比。")
bullet("已完成西学中人数 / 医师总数 → 西学中培训覆盖率。")
bullet("综合上述四项构建「中医肿瘤特色度得分」，用于聚类与排名。")

h3("(3) 资源效率分析")
bullet("门诊人次 / 独立诊室数 → 诊室利用效率。")
bullet("出院人次 / 床位数 → 床位产出比。")
bullet("床位使用率 × 床位周转率 → 综合床位效率象限图。")
bullet("日均放疗人数 / 加速器台数 → 加速器利用强度。")
bullet("科研经费 / 医师总数 → 人均科研投入；发明专利 / 科研经费 → 经费转化效率。")

h3("(4) 人力配置合理性")
bullet("医师:护理比、主任+副主任医师:主治:住院医师比（金字塔结构健康度）。")
bullet("放疗科医师:技师:物理师比 → 对照国家标准，识别缺员机构。")
bullet("博导+硕导数 / 医师总数 → 高层次人才培养能力。")

h2("3.2 文本与半结构化字段挖掘（NLP）")

bullet("病种名称标准化：将 Q41/Q42 自由文本对齐到 ICD-10 / ICD-11 亚目、中医病名标准（GB/T 15657），"
       "便于跨机构汇总。可用规则+嵌入相似度+人工校验三步法。")
bullet("非药物疗法归一化：Q46 疗法名称对齐到《中医医疗技术手册》分类（针刺类、灸类、刮痧、拔罐、"
       "中医微创、穴位贴敷、中药灌肠、耳穴等），生成疗法-频次-病种三元组。")
bullet("院内制剂知识图谱：Q36 制剂名称 + 制备号 + 年销售量 → 建立「制剂-功效-适应症」网络，"
       "为中药新药转化筛选提供候选池。")
bullet("设备名称归一：Q38/Q39 设备名称对齐到国家医疗设备目录，识别高端设备（TOMO、Unity、射波刀、"
       "医用直线加速器、氩氦刀、海扶刀、康博刀等）的全国保有量。")
bullet("学科带头人社会任职分析：Q3 主要社会任职文本挖掘 → 学会任职网络（中华中医药学会、"
       "中国中西医结合学会、中国抗癌协会等），绘制全国中医肿瘤学术影响力网络。")
bullet("课题来源解析：Q59 课题来源 → 国自然、科技部、中医药管理局、省自然、厅局级、横向 → "
       "科研结构分析。")
bullet("自由文本备注（Q30 信息化平台问题、Q47 放疗情况、Q52 质量安全事件、Q56 上级质控病种）→ "
       "LDA/BERTopic 主题建模，识别共性痛点与风险信号。")

h2("3.3 关联规则挖掘（Association Rules）")

para("采用 Apriori / FP-Growth 在机构层面挖掘「共现模式」：")
bullet("例：{省级质控中心, 有信息化平台} → {覆盖地市级医院} 的支持度、置信度、提升度。")
bullet("例：{国家级优势专科} → {博导数≥3, 科研经费≥500万}。")
bullet("例：{开展放疗} → {直线加速器≥2, 物理师≥2}。")
bullet("例：{中药饮片处方占比高} → {非药物疗法人次高}。")
bullet("输出「中医肿瘤质控成熟度关联规则库」，为政策制定提供证据。")

h2("3.4 异常与风险识别")

bullet("基于孤立森林 / LOF 检测多维异常机构（如床位使用率异常高但门诊量异常低，"
       "或科研经费极高但专利/课题为 0）。")
bullet("规则式红线：Q52 有医疗质量安全事件但 Q53 无监测机制、Q54 信息化不支持质控指标导出、"
       "Q55 无结构化病历 → 组合成「质控风险机构名单」。")
bullet("填报异常检测：所有必填项都填「否」或极端值集中出现，视为敷衍填报，需回访核查。")

h2("3.5 机构画像与分层")

para("以机构为单位构建 360° 画像：")
bullet("基础属性（省份、级别、类型、是否挂靠）")
bullet("人力资本（学科带头人、医师/护理结构、学历、导师、继承工作）")
bullet("硬件资源（床位、诊室、设备、放疗中心）")
bullet("业务能力（门诊/出院、病种、处方、疗法、技术）")
bullet("质控成熟度（组织、制度、经费、覆盖、督查、培训、信息化）")
bullet("科研教学（经费、课题、专利、获奖、专著、住培、进修、研究生）")
bullet("质量安全（事件、监测、不良反应、结构化病历、上级质控）")

para("画像结果可直接支撑国家中医药管理局的分层管理、示范单位遴选、帮扶配对（东西协作、"
     "强-弱结对）等决策场景。")

# ========================= 四、聚类与相关性分析 =========================
h1("四、聚类与相关性分析维度")

h2("4.1 聚类分析（Clustering）")

h3("(1) 机构综合能力聚类")
para("变量集：床位数、医师总数、中医执业医师占比、博导+硕导数、博士比例、门诊人次、出院人次、"
     "平均住院日、床位使用率、科研经费、课题数、专利数、放疗开展与否、三四级技术种数、"
     "中医诊疗技术项数、非药物疗法人次。")
bullet("方法：先做 Z-score 标准化 + PCA 降维（保留 80% 方差），再采用 K-Means（用肘部法+轮廓系数选 K）"
       "与层次聚类（Ward）交叉验证；对噪声敏感时改用 GMM 或 DBSCAN。")
bullet("预期分型：① 头部科研型（三甲中医肿瘤专科）② 临床服务型（区域龙头）"
       "③ 中医特色型（饮片+非药物疗法突出）④ 中西医结合型（放疗+消融齐全）"
       "⑤ 基层薄弱型。")
bullet("应用：为不同类型机构匹配差异化质控标准、帮扶策略、示范单位遴选。")

h3("(2) 省级质控中心成熟度聚类")
para("变量集：建立时间、专职人员数、专业背景多样性、办公面积、经费来源与金额、"
     "有无制度文件、有无专家委员会、覆盖医院类型数、督查频次、培训场次与经费、"
     "有无信息化平台、平台问题数。")
bullet("方法：K-Prototypes（同时处理类别+连续）或先哑变量编码再 K-Means。")
bullet("预期分型：成熟引领型 / 稳步发展型 / 起步建设型 / 空白待建型。")
bullet("应用：国家级中心分片指导、资源精准投放。")

h3("(3) 病种/疗法聚类（题目层）")
para("构建「机构 × 病种」或「机构 × 疗法」共现矩阵，做双向聚类（Co-clustering / 谱聚类）。")
bullet("识别地方病种谱（如华南鼻咽癌、华北肺癌、华东胃癌）与地方特色疗法组合。")
bullet("为「区域中医肿瘤诊疗规范」提供数据支撑。")

h3("(4) 放疗技术项目聚类")
para("变量：Q50 七类放疗项目（IMRT/VMAT/TOMO/Unity/伽马刀/射波刀/电子线）+ Q51 六类消融/介入项目。")
bullet("方法：多维标度（MDS）或 Jaccard 距离层次聚类。")
bullet("识别「高端放疗集群」「基础放疗集群」「介入消融集群」等机构技术画像。")

h3("(5) 科研产出聚类")
para("变量：科研经费、课题（国家级/省部级/其他）、专利、获奖、专著、导师数、研究生数、进修生数、"
     "是否住培基地、是否有实验室。")
bullet("识别「高产科研型」「教学为主型」「临床为主型」「科研教学双弱型」。")

h2("4.2 相关性分析（Correlation）")

h3("(1) 数值变量间相关")
add_table(
    ["变量对（示例）", "假设方向", "推荐方法"],
    [
        ["床位数 ↔ 出院人次", "正相关", "Pearson（近正态）/ Spearman（偏态）"],
        ["中医执业医师占比 ↔ 中药饮片处方占比", "正相关", "Spearman"],
        ["非药物疗法人次 ↔ 门诊人次", "正相关", "Spearman"],
        ["平均住院日 ↔ 床位周转率", "负相关", "Pearson"],
        ["科研经费 ↔ 发明专利数", "正相关", "Spearman + 偏相关（控制医院级别）"],
        ["博导+硕导数 ↔ 培养研究生数", "正相关", "Pearson"],
        ["质控培训经费 ↔ 培训场次", "正相关", "Pearson"],
        ["加速器台数 ↔ 日均放疗人数", "正相关", "Spearman"],
        ["省级质控中心经费 ↔ 覆盖医院数量", "正相关", "Spearman"],
        ["学科带头人职称级别 ↔ 科室科研经费", "正相关", "点二列相关 / Spearman"],
    ],
    col_widths=[5.2, 2.6, 6.0],
)

h3("(2) 类别变量间相关")
bullet("卡方检验 / Fisher 精确检验：是否省级质控中心 × 是否国家级优势专科；"
       "医院类型 × 是否开展放疗；是否住培基地 × 是否有实验室。")
bullet("Cramér's V 度量效应量；Phi 系数用于 2×2 表。")
bullet("Mantel-Haenszel 分层卡方：控制医院级别后，是否省级质控中心 × 信息化平台建设。")

h3("(3) 数值 × 类别混合相关")
bullet("点二列相关（Point-Biserial）：是否开展放疗 ↔ 日均治疗人数。")
bullet("Eta 系数（ANOVA 效应量）：医院类型 ↔ 中医执业医师占比。")

h3("(4) 多变量关联建模")
bullet("多元线性回归：以科研经费为因变量，医院级别、区域、博导数、床位数、"
       "是否国家级优势专科为自变量，识别核心驱动因素。")
bullet("Logistic 回归：以「是否开展质控」「是否建立信息化平台」「是否有质量事件」为因变量，"
       "分析影响因素，输出 OR 与 95%CI。")
bullet("有序 Logistic（Ordinal）：省级质控中心成熟度等级 ← 经费+人员+覆盖+培训。")
bullet("典型相关分析（CCA）：一组人力/设备变量与一组业务/科研变量之间的整体关联结构。")
bullet("结构方程模型（SEM）：验证「投入（人力/经费/设备）→ 过程（质控/培训/信息化）→ "
       "产出（业务量/科研/质量安全）」的因果路径。")

h3("(5) 空间相关性")
bullet("Moran's I / Geary's C：中医肿瘤能力指数在省份层面是否存在空间自相关（东西部差距集聚）。")
bullet("空间滞后模型（SLM）/ 空间误差模型（SEM）：邻省质控成熟度的溢出效应。")
bullet("地理加权回归（GWR）：不同区域影响因素强度差异。")

h3("(6) 网络关联")
bullet("学科带头人社会任职网络 → 中心性分析（度、介数、PageRank），识别关键学术枢纽。")
bullet("「机构-制剂-病种」三部图 → 投影得到制剂共现网络，发现经典组合。")
bullet("「机构-课题-来源」网络 → 科研合作与资助结构分析。")

# ========================= 五、实施路线 =========================
h1("五、实施路线建议")

num("数据入库与清洗（1-2 周）：建立结构化数据库（机构表、质控表、科室表、人员表、业务表、放疗表、"
    "科研表、TOP 榜表），执行缺失/逻辑/离群三级校验，形成清洗报告。")
num("描述统计与分组对比（1 周）：产出《全国中医肿瘤质控基线报告》——总量、结构、区域差异、"
    "机构分层。")
num("指数构建与聚类（2 周）：完成六大指数、五类聚类分型、机构画像卡。")
num("文本挖掘与关联规则（2-3 周）：完成病种/疗法/制剂/设备名称标准化，输出 TOP-N 榜单与关联规则库。")
num("相关性建模与政策建议（1-2 周）：回归/SEM/GWR 建模，形成《中医肿瘤质控能力提升政策建议》。")
num("可视化与交互看板（并行）：搭建全国热力图、省份排名、机构画像雷达图、"
    "分型桑基图、TOP-N 榜单动态看板。")

# ========================= 六、注意事项 =========================
h1("六、分析注意事项")

bullet("填报偏差：不同机构理解与配合度不同，需以「数据质量指数」加权，避免劣质数据主导结论。")
bullet("跳题结构：Q5 决定填报路径，分析质控中心模块时样本量将缩小到「省级挂靠单位」子集，"
       "需明确标注 n。")
bullet("量纲差异：门诊人次、经费、床位数数量级差异大，聚类前必须标准化（推荐 RobustScaler 抗离群）。")
bullet("多重比较：大量分组对比需做 FDR/Bonferroni 校正，避免假阳性。")
bullet("隐私合规：姓名、电话、邮箱等 PII 字段应脱敏后分析，仅用于必要联系与身份核验。")
bullet("因果解释谨慎：横断面数据只能得到关联，SEM 结果仍需前瞻验证。")
bullet("中医术语标准化：病名、疗法、制剂名需与国标/行标对齐，否则汇总失真。")

doc.save(r"D:\d\solo\质控\中医肿瘤质控基线问卷_统计分析_数据挖掘_建模方案.docx")
print("DONE")
