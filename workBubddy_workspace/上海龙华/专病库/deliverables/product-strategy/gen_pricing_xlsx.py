# -*- coding: utf-8 -*-
"""生成中西医综合癌症专病库 · 分档能力总表（一体化：系统功能[全功能点] + 软硬件 + 运维）"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

NAVY   = "1F406E"
BLUE   = "2B5286"
ACCENT = "4FB0E0"
LIGHT  = "EAF1F8"
GREEN  = "1B7A3D"
GREENBG= "E6F4EA"
WHITE  = "FFFFFF"
GREY   = "F1F3F6"
MUTED  = "9AA3AD"

thin = Side(style="thin", color="C2CAD3")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

def style(c, *, bold=False, size=10, color="222222", fill=None,
          align="left", wrap=True, valign="center"):
    c.font = Font(name="微软雅黑", bold=bold, size=size, color=color)
    if fill:
        c.fill = PatternFill("solid", fgColor=fill)
    c.alignment = Alignment(horizontal=align, vertical=valign, wrap_text=wrap)
    c.border = border

def fp_cell(min_tier, overrides, ti):
    """功能点单元格：低于最低档显示 —，达到后显示 ✅（可带深度标注）。"""
    if ti < min_tier:
        return "—"
    if overrides and ti in overrides:
        return overrides[ti]
    return "✅"

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "分档能力总表"

tiers = ["30万\n(入门版)", "50万\n(基础版)", "100万\n(标准版)",
         "200万\n(专业版)", "500万\n(旗舰版)"]

ws.merge_cells("A1:G1")
style(ws["A1"], bold=True, size=13, color=WHITE, fill=NAVY, align="center")
ws["A1"].value = "中西医综合癌症专病库 · 分档能力总表（系统功能[全功能点] + 软硬件 + 运维服务 一体化）"
ws.row_dimensions[1].height = 30

ws.merge_cells("A2:G2")
style(ws["A2"], size=9, color="444444", fill=LIGHT, align="left")
ws["A2"].value = ("说明：各档均含『全流程闭环』骨架；『系统功能』已细化到全部功能点（共 9 模块 / 120+ 功能点），"
                  "按价格区分『功能点是否包含及深度』——✅=该档含此功能点（可带深度标注），—=该档不含。价格越高，功能点越全、自动化/AI/高级合规/跨院能力越强。")
ws.row_dimensions[2].height = 34

for j, h in enumerate(["类别", "能力项 / 功能点"] + tiers, start=1):
    style(ws.cell(row=3, column=j, value=h), bold=True, color=WHITE, fill=BLUE, align="center")
ws.row_dimensions[3].height = 26

# ---- 系统功能：模块 -> (功能点, 最低档, {档:深度标注}) ; 档索引 0~4 ----
func_modules = [
 ("元数据设定 / 数据元底座", [
   ("通用数据元预置(GB/T 38336/ISO 11179)", 0, {}),
   ("数据元建模(自定义字段扩展)", 0, {}),
   ("值域约束配置", 0, {}),
   ("必填/格式校验规则配置", 0, {}),
   ("元数据导入 / 导出", 0, {}),
   ("元数据检索与浏览", 0, {}),
   ("数据元质量检查(完整性/一致性)", 1, {}),
   ("中医特色词表(证型/方剂/治法/药材)", 0, {0:"✅基础词表",1:"✅标准词表",2:"✅结构化",3:"✅辨证映射",4:"✅图谱词表"}),
   ("中医数据元扩展域(TCM_SYNDROME/FORMULA/HERB/PREP/ACU)", 0, {0:"✅基础",4:"✅完整扩展"}),
   ("标准术语映射(SNOMED CT/CTCAE/ICD)", 1, {1:"✅基础映射",2:"✅自动映射",3:"✅多源映射",4:"✅联邦映射"}),
   ("STER 映射管理", 2, {}),
   ("术语版本管理", 2, {}),
   ("术语审批流", 2, {2:"✅版本管理",3:"✅审批流",4:"✅跨院审核"}),
   ("MDR 注册中心(术语注册/检索/复用)", 2, {2:"✅自建MDR",3:"✅MDR+审批",4:"✅MDR+图谱"}),
   ("跨源术语自动对齐", 3, {}),
   ("中医知识图谱驱动", 4, {}),
 ]),
 ("数据提取", [
   ("手工表单录入", 0, {}),
   ("Excel / CSV 批量导入", 0, {}),
   ("HIS 接口抽取", 1, {1:"✅单接口定时",2:"✅多接口",3:"✅实时",4:"✅联邦"}),
   ("LIS 接口抽取", 1, {}),
   ("PACS / 影像文本抽取", 2, {2:"✅文本",3:"✅结构化",4:"✅多模态"}),
   ("EMR 结构化抽取", 2, {}),
   ("随访APP 采集", 2, {2:"✅随访APP",3:"✅+穿戴",4:"✅物联网"}),
   ("穿戴设备 / 物联网采集", 3, {}),
   ("定时批量抽取", 1, {}),
   ("增量抽取", 2, {}),
   ("实时流抽取", 3, {}),
   ("跨院联邦抽取(数据不出院)", 4, {}),
   ("抽取字段映射配置", 1, {}),
   ("源系统适配管理", 1, {}),
   ("抽取任务监控与告警", 1, {}),
   ("数据接入质量检查", 2, {}),
 ]),
 ("数据分类", [
   ("人工分类标注", 0, {}),
   ("分类结果人工复核", 0, {}),
   ("规则引擎自动归类", 1, {}),
   ("西医诊断分类(ICD 映射)", 1, {}),
   ("分类标签体系管理", 1, {}),
   ("NLP 初诊自动分类", 2, {}),
   ("TNM 分期自动判定", 2, {}),
   ("中医证型识别", 3, {}),
   ("方剂识别", 3, {}),
   ("治法 / 证候要素提取", 3, {}),
   ("多模态分类(文本+影像+组学)", 4, {}),
   ("分类模型训练 / 调优", 3, {}),
 ]),
 ("数据清洗", [
   ("格式校验 + 去重", 0, {}),
   ("脏数据隔离与人工处理", 0, {}),
   ("缺失值规则填充", 1, {}),
   ("单位标准化", 1, {}),
   ("编码统一(同义词归并)", 1, {}),
   ("逻辑校验(年龄/日期冲突)", 1, {}),
   ("清洗规则配置", 1, {}),
   ("清洗质量报告", 1, {}),
   ("异常值 AI 识别", 2, {}),
   ("时间轴对齐", 2, {}),
   ("跨源一致性校验", 3, {}),
   ("联邦清洗(数据不出院)", 4, {}),
 ]),
 ("数据治理", [
   ("去标识化(匿名化)", 0, {0:"✅k≥3",1:"✅k≥5",2:"✅k≥5",3:"✅k≥5",4:"✅k≥5"}),
   ("RBAC 角色权限", 0, {}),
   ("操作审计日志", 0, {0:"✅基础",2:"✅完整审计"}),
   ("质量评分 / 质控", 0, {0:"✅基础",1:"✅评分"}),
   ("等保三级", 1, {}),
   ("数据分级分类", 2, {}),
   ("密评(商用密码)", 2, {}),
   ("ABAC 属性权限", 2, {}),
   ("数据质量规则引擎", 2, {}),
   ("知情同意(consent)管理", 2, {}),
   ("伦理前置审查", 2, {}),
   ("假名化 / 重标识控制", 2, {}),
   ("血缘追溯(字段级)", 3, {}),
   ("人遗备案", 3, {}),
   ("数交所合规", 4, {}),
 ]),
 ("数据展示", [
   ("基础报表 + 导出", 0, {}),
   ("可视化看板", 1, {}),
   ("导出(CSV/JSON/SDTM/OMOP)", 1, {1:"✅CSV/JSON",2:"✅+SDTM",3:"✅+OMOP",4:"✅全格式"}),
   ("队列分析", 2, {}),
   ("科研检索(灵活查询)", 2, {}),
   ("统计图表(生存曲线/KM)", 2, {}),
   ("自定义报表设计器", 2, {}),
   ("仪表盘钻取", 2, {}),
   ("诊疗线时间轴", 3, {}),
   ("实时大屏", 3, {}),
   ("多维分析(OLAP)", 3, {}),
   ("数据中台", 4, {}),
   ("发布门户(外部)", 4, {}),
 ]),
 ("数据交易（闭环含交易环节）", [
   ("内部数据资产登记(院内)", 0, {}),
   ("数据产品打包(时序病历)", 1, {}),
   ("数据产品打包(时序影像)", 1, {1:"✅院内",4:"✅对外"}),
   ("数据产品打包(横断面)", 1, {}),
   ("合规脱敏后对外供科研", 2, {}),
   ("数据目录 / 数据超市", 2, {}),
   ("数据使用授权管理", 2, {}),
   ("使用计量与计费", 3, {}),
   ("交易合规审计", 3, {}),
   ("上海数交所挂牌", 3, {}),
   ("数交所全流程交易", 4, {}),
   ("收益分成核算", 4, {}),
 ]),
 ("诊疗点→诊疗线（慢病管理）", [
   ("基础随访记录(点)", 0, {}),
   ("随访表单配置", 1, {}),
   ("随访计划模板", 1, {}),
   ("不良事件采集(AE)", 1, {}),
   ("自动随访提醒(短信/微信)", 2, {}),
   ("疗效评价(RECIST/中医证候)", 2, {}),
   ("用药依从性管理", 2, {}),
   ("诊疗线纵向病程(VISIT_OCCURRENCE)", 3, {}),
   ("证候演变轨迹(TCM_SYNDROME_TRAJECTORY)", 3, {}),
   ("患者全程管理视图", 3, {}),
   ("跨院诊疗线拼接", 4, {}),
   ("复发 / 转移预警", 4, {}),
 ]),
 ("合规基线", [
   ("院内角色权限", 0, {}),
   ("安全事件应急响应", 1, {}),
   ("等保三级", 1, {}),
   ("加密(传输/存储)", 2, {}),
   ("脱敏(动态/静态)", 2, {}),
   ("伦理审查", 2, {}),
   ("跨中心伦理", 3, {}),
   ("人遗备案", 3, {}),
   ("隐私计算(联邦/MPC/TEE)", 4, {}),
   ("数据出境管控", 4, {}),
   ("数交所资质", 4, {}),
   ("年度合规复审", 4, {}),
 ]),
]

# ---- 软件/硬件/运维（二级单项）----
simple_blocks = [
 ("二、软件（含 AI / 中间件 / 安全）", [
   ("操作系统与数据库", ["开源 PostgreSQL+Linux(单机)","PostgreSQL 读写分离","PG 集群+对象存储","分布式PG+列存分析库","多模库(关系+图+向量)"]),
   ("应用中间件", ["基础 Web 服务","+缓存(Redis)+队列","+调度+API网关","+微服务+容器(K8s)","+服务网格+多活网关"]),
   ("AI / 算法引擎", ["无(规则为主)","规则引擎","NLP 抽取引擎","高级NLP+联邦SDK","多模态AI+图谱推理"]),
   ("安全与合规软件", ["基础防火墙+权限","+等保三级防护","+加密/脱敏+审计","+密评+堡垒机","全栈安全+合规审计"]),
   ("第三方接口 / 集成", ["手工导入","HIS/LIS 接口","+PACS/随访接口","+区域平台/物联网","+跨院联邦/数交所API"]),
 ]),
 ("三、硬件（服务器 / 存储 / 网络 / 容灾）", [
   ("服务器算力", ["云基础 4C8G(单机)","8C16G+备份机","双机HA 16C32G","集群 8 节点","双活集群 16节点+"]),
   ("存储", ["1TB","2TB","5TB(SSD)","20TB(分布式)","100TB+(冷热分层)"]),
   ("网络与安全", ["院内网+基础防火墙","+VPN","+隔离区/DMZ","+专线/零信任","+等保网络+异地链路"]),
   ("容灾备份", ["每日本地备份","+异地备份","双机热备","同城双活","异地多活"]),
   ("数据采集终端", ["PC/平板录入","+移动端","+随访APP","+穿戴/物联网","+多院终端联邦"]),
 ]),
 ("四、运维服务", [
   ("SLA 响应", ["5×8 工单(4h)","5×8(2h)","7×12(1h)","7×24(30min)","7×24(15min)+专属"]),
   ("质保与升级", ["1年+小版本","1年+迭代","2年+大版本","3年+驻场","5年+专家团"]),
   ("培训赋能", ["线上培训","现场1次","现场+认证","定期工作坊","人才培养体系"]),
   ("数据迁移实施", ["手工迁移","工具(单源)","多源迁移","全量+增量","跨院联邦迁移"]),
   ("专属支持", ["社群","专属客服","客户成功经理","技术顾问","首席专家+运维团队"]),
 ]),
]

def render_block(ws, r, cat, items, three_level):
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
    style(ws.cell(row=r, column=1, value=cat), bold=True, color=WHITE, fill=BLUE, align="left")
    ws.row_dimensions[r].height = 22
    r += 1
    for item in items:
        if three_level:
            name, min_tier, overrides = item
            ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=7)
            style(ws.cell(row=r, column=1, value=""), fill=GREY)
            style(ws.cell(row=r, column=2, value="▸ " + name), bold=True, color=NAVY, fill=ACCENT)
            ws.row_dimensions[r].height = 20
            r += 1
            for fp, mt, ov in [item]:
                style(ws.cell(row=r, column=1, value=""), fill=GREY)
                style(ws.cell(row=r, column=2, value="　· " + fp), color="222222", fill=GREY)
                for k in range(5):
                    v = fp_cell(mt, ov, k)
                    c = ws.cell(row=r, column=3 + k, value=v)
                    if v == "—":
                        style(c, color=MUTED, fill=GREY, align="center")
                    else:
                        style(c, color=GREEN, fill=GREENBG, align="center", bold=True)
                ws.row_dimensions[r].height = 20
                r += 1
        else:
            name, body = item
            style(ws.cell(row=r, column=1, value=""), fill=GREY)
            style(ws.cell(row=r, column=2, value=name), bold=True, color="222222", fill=GREY)
            for k, v in enumerate(body):
                fill = WHITE if (r % 2 == 0) else LIGHT
                style(ws.cell(row=r, column=3 + k, value=v), color="333333", fill=fill)
            ws.row_dimensions[r].height = 22
            r += 1
    return r

r = 4
ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
style(ws.cell(row=r, column=1, value="一、系统功能（全流程闭环 · 细化到全部功能点，按价格区分包含与深度）"),
      bold=True, color=WHITE, fill=BLUE, align="left")
ws.row_dimensions[r].height = 22
r += 1
fp_total = 0
for mod_name, fps in func_modules:
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=7)
    style(ws.cell(row=r, column=1, value=""), fill=GREY)
    style(ws.cell(row=r, column=2, value="▸ " + mod_name), bold=True, color=NAVY, fill=ACCENT)
    ws.row_dimensions[r].height = 20
    r += 1
    for fp, mt, ov in fps:
        fp_total += 1
        style(ws.cell(row=r, column=1, value=""), fill=GREY)
        style(ws.cell(row=r, column=2, value="　· " + fp), color="222222", fill=GREY)
        for k in range(5):
            v = fp_cell(mt, ov, k)
            c = ws.cell(row=r, column=3 + k, value=v)
            if v == "—":
                style(c, color=MUTED, fill=GREY, align="center")
            else:
                style(c, color=GREEN, fill=GREENBG, align="center", bold=True)
        ws.row_dimensions[r].height = 20
        r += 1

for cat, items in simple_blocks:
    r = render_block(ws, r, cat, items, three_level=False)

ws.column_dimensions["A"].width = 4
ws.column_dimensions["B"].width = 32
for col in ["C", "D", "E", "F", "G"]:
    ws.column_dimensions[col].width = 22
ws.freeze_panes = "C4"

# ============================================================
# Sheet2 —— 全流程闭环覆盖
# ============================================================
ws2 = wb.create_sheet("全流程闭环覆盖")
ws2.merge_cells("A1:F1")
style(ws2["A1"], bold=True, size=12, color=WHITE, fill=NAVY, align="center")
ws2["A1"].value = "全流程闭环覆盖说明（五档均含『中西专病库全流程闭环』骨架）"
ws2.row_dimensions[1].height = 28

ws2.merge_cells("A2:F2")
style(ws2["A2"], size=9, color="444444", fill=LIGHT, align="left")
ws2["A2"].value = ("下表证明：即便最低 30万 档，亦包含完整闭环全部模块；价格差异体现在 Sheet1 的『功能点深度』而非功能有无。"
                   "✅=该档含此闭环模块（骨架齐备，功能点明细见 Sheet1）。")
ws2.row_dimensions[2].height = 26

for j, h in enumerate(["#", "闭环模块", "30万", "50万", "100万", "200万", "500万"], start=1):
    style(ws2.cell(row=3, column=j, value=h), bold=True, color=WHITE, fill=BLUE, align="center")
ws2.row_dimensions[3].height = 24

modules = [
 "元数据设定 / 数据元底座", "数据提取", "数据分类", "数据清洗", "数据治理",
 "数据展示", "数据交易（闭环含交易环节）", "诊疗点→诊疗线（慢病管理）",
 "合规基线", "七环节 + 诊疗线 端到端贯通",
]
rr = 4
for i, m in enumerate(modules, start=1):
    style(ws2.cell(row=rr, column=1, value=i), bold=True, align="center", fill=GREY)
    style(ws2.cell(row=rr, column=2, value=m), bold=True, fill=GREY)
    for k in range(5):
        style(ws2.cell(row=rr, column=3 + k, value="✅ 包含"),
              bold=True, color=GREEN, fill=GREENBG, align="center")
    ws2.row_dimensions[rr].height = 22
    rr += 1

ws2.column_dimensions["A"].width = 5
ws2.column_dimensions["B"].width = 30
for col in ["C", "D", "E", "F", "G"]:
    ws2.column_dimensions[col].width = 14
ws2.freeze_panes = "C4"

# ============================================================
# Sheet3 —— 价格拆分（到功能点；实施70/软件10/硬件10/运维10）
# ============================================================
AI_KW = ["NLP", "知识图谱", "联邦", "AI", "算法", "模型", "多模态",
         "抽取引擎", "高级", "图谱", "智能对齐", "自动对齐", "隐私计算"]
def _is_ai(n):
    return any(k in n for k in AI_KW)

# 统一明细项: (name, min_tier, category)
line_items = []
for _mn, _fps in func_modules:
    for _fp, _mt, _ov in _fps:
        line_items.append((_fp, _mt, "软件" if _is_ai(_fp) else "实施"))
for _cb, _items in simple_blocks:
    _c = "软件" if "软件" in _cb else ("硬件" if "硬件" in _cb else "运维")
    for _nm, _body in _items:
        line_items.append((_nm, 0, _c))

tier_totals = [30, 50, 100, 200, 500]

def _type_factor(n):
    if any(k in n for k in ("联邦", "知识图谱", "多模态", "跨院", "实时流", "隐私计算",
                            "数交所", "血缘", "MDR", "智能对齐", "自动对齐", "模型训练",
                            "高级NLP", "中台", "发布门户")):
        return 1.8
    if any(k in n for k in ("NLP", "证型", "方剂", "治法", "分类", "异常值", "队列",
                            "OLAP", "大屏", "科研检索", "疗效", "复发预警", "证候演变",
                            "纵向病程", "用药依从", "不良事件", "人遗", "密评", "等保",
                            "伦理", "知情同意", "分级分类", "ABAC", "假名化",
                            "质量规则引擎", "去标识化")):
        return 1.3
    if any(k in n for k in ("手工", "基础", "规则", "导入", "导出", "录入", "配置",
                            "登记", "记录", "模板", "提醒", "检索与浏览", "值域", "必填",
                            "缺失值", "单位", "编码", "逻辑校验", "清洗规则", "清洗质量",
                            "抽取字段映射", "源系统适配", "抽取任务监控", "数据接入质量",
                            "随访表单", "随访计划", "安全事件", "院内角色", "加密", "脱敏",
                            "角色权限", "操作审计", "质量评分", "基础报表", "可视化看板",
                            "自定义报表", "仪表盘", "数据产品打包", "数据目录", "使用授权",
                            "使用计量", "交易合规", "内部数据资产", "数据使用授权")):
        return 0.7
    return 1.0

def _name_var(n):
    s = sum(ord(ch) for ch in n)
    return round(0.85 + (s % 30) / 100.0, 2)

def _cw(n):
    return round(_type_factor(n) * _name_var(n), 3)

# 系统功能点：固定单价（跨档一致）。按最低包含档分组，组内按复杂度权重分摊该档增量。
_incr_E = [21.0, 14.0, 35.0, 70.0, 210.0]   # 实施 各档增量（累计=0.7×档总价）
_incr_AI = [0.0, 2.0, 5.0, 10.0, 30.0]      # AI 各档增量（累计=软件档总价−软件基础设施）
fixed_sys = {}
for _k in range(5):
    _grp = [(fp, mt, ov) for (_mn, _fps) in func_modules
            for (fp, mt, ov) in _fps if (not _is_ai(fp)) and mt == _k]
    _W = sum(_cw(fp) for fp, _, _ in _grp) or 1.0
    for _fp, _, _ in _grp:
        fixed_sys[_fp] = round(_incr_E[_k] * _cw(_fp) / _W, 3)
for _k in range(5):
    _grp = [(fp, mt, ov) for (_mn, _fps) in func_modules
            for (fp, mt, ov) in _fps if _is_ai(fp) and mt == _k]
    _W = sum(_cw(fp) for fp, _, _ in _grp) or 1.0
    for _fp, _, _ in _grp:
        fixed_sys[_fp] = round(_incr_AI[_k] * _cw(_fp) / _W, 3)

# 基础设施（软件设施/硬件/运维）：随档升级递增，按复杂度权重分摊该档预算残差
price_by_name = {}
for (_nm, _mt, _cat) in line_items:
    if _nm in fixed_sys:
        price_by_name[_nm] = [round(fixed_sys[_nm], 2) if _mt <= _T else 0.0 for _T in range(5)]
for _cat_name, _ratio in (("软件", 0.10), ("硬件", 0.10), ("运维", 0.10)):
    _items = [(nm, body) for (_cb, _its) in simple_blocks
             for (nm, body) in _its if _cat_name in _cb]
    for _T in range(5):
        _budget = _ratio * tier_totals[_T]
        if _cat_name == "软件":
            _ai = sum(fixed_sys[ai] for (_mn, _fps) in func_modules
                      for (ai, mt, ov) in _fps if _is_ai(ai) and mt <= _T)
            _budget -= _ai
        _W = sum(_cw(nm) for nm, _ in _items) or 1.0
        for _nm, _ in _items:
            price_by_name.setdefault(_nm, [0.0] * 5)[_T] = round(_budget * _cw(_nm) / _W, 2)

ws3 = wb.create_sheet("价格拆分")
ws3.merge_cells("A1:F1")
style(ws3["A1"], bold=True, size=12, color=WHITE, fill=NAVY, align="center")
ws3["A1"].value = "价格拆分到功能点（实施 70% · 软件 10% · 硬件 10% · 运维 10%）"
ws3.row_dimensions[1].height = 28

ws3.merge_cells("A2:F2")
style(ws3["A2"], size=9, color="444444", fill=LIGHT, align="left")
ws3["A2"].value = ("分配模型：每个系统功能点设『固定单价』（跨档一致，仅在该档✅时显示同一金额，不含则—）；"
                   "软件设施/硬件/运维随档规格升级而递增。固定单价按复杂度分摊各档增量，使各档合计=总价、各类别≈70/10/10/10。金额单位：万元。")
ws3.row_dimensions[2].height = 32

for _j, _h in enumerate(["类别 / 功能点", "30万", "50万", "100万", "200万", "500万"], start=1):
    style(ws3.cell(row=3, column=_j, value=_h), bold=True, color=WHITE, fill=BLUE, align="center")
ws3.row_dimensions[3].height = 24

def _emit_item(r, name, bold_name=False):
    _pr = price_by_name[name]
    style(ws3.cell(r, 1, value=name), bold=bold_name, color="222222", fill=GREY)
    for _k in range(5):
        _v = _pr[_k]
        _c = ws3.cell(r, 2 + _k, value=("—" if _v == 0 else round(_v, 1)))
        if _v == 0:
            style(_c, color=MUTED, fill=GREY, align="center")
        else:
            style(_c, color=GREEN, fill=GREENBG, align="center", bold=True)
    ws3.row_dimensions[r].height = 20
    return r + 1

def _cat_sub(r, label, items):
    style(ws3.cell(r, 1, value=label), bold=True, color=WHITE, fill=BLUE)
    _s = [0.0] * 5
    for _nm in items:
        for _i in range(5):
            _s[_i] += price_by_name[_nm][_i]
    for _k in range(5):
        style(ws3.cell(r, 2 + _k, value=round(_s[_k], 1)), bold=True, color=WHITE, fill=BLUE, align="center")
    ws3.row_dimensions[r].height = 22
    return r + 1

r = 4
# 一、实施
ws3.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
style(ws3.cell(r, 1, value="一、实施（70%）— 系统功能基础建设（非AI功能点）"),
      bold=True, color=WHITE, fill=BLUE, align="left"); r += 1
_impl_items = []
for _mn, _fps in func_modules:
    _pts = [(_fp, _mt, _ov) for (_fp, _mt, _ov) in _fps if not _is_ai(_fp)]
    if not _pts:
        continue
    ws3.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
    style(ws3.cell(r, 1, value="▸ " + _mn), bold=True, color=NAVY, fill=ACCENT); r += 1
    for _fp, _mt, _ov in _pts:
        r = _emit_item(r, _fp); _impl_items.append(_fp)
r = _cat_sub(r, "实施 小计", _impl_items)

# 二、软件
ws3.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
style(ws3.cell(r, 1, value="二、软件（10%）— AI引擎功能点 + 软件基础设施"),
      bold=True, color=WHITE, fill=BLUE, align="left"); r += 1
_sw_items = []
for _mn, _fps in func_modules:
    _pts = [(_fp, _mt, _ov) for (_fp, _mt, _ov) in _fps if _is_ai(_fp)]
    if not _pts:
        continue
    ws3.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
    style(ws3.cell(r, 1, value="▸ " + _mn + "（AI/高级）"), bold=True, color=NAVY, fill=ACCENT); r += 1
    for _fp, _mt, _ov in _pts:
        r = _emit_item(r, _fp); _sw_items.append(_fp)
for _cb, _items in simple_blocks:
    if "软件" not in _cb:
        continue
    for _nm, _body in _items:
        r = _emit_item(r, _nm, bold_name=True); _sw_items.append(_nm)
r = _cat_sub(r, "软件 小计", _sw_items)

# 三、硬件
ws3.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
style(ws3.cell(r, 1, value="三、硬件（10%）— 服务器/存储/网络/容灾"),
      bold=True, color=WHITE, fill=BLUE, align="left"); r += 1
_hw_items = []
for _cb, _items in simple_blocks:
    if "硬件" not in _cb:
        continue
    for _nm, _body in _items:
        r = _emit_item(r, _nm, bold_name=True); _hw_items.append(_nm)
r = _cat_sub(r, "硬件 小计", _hw_items)

# 四、运维
ws3.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
style(ws3.cell(r, 1, value="四、运维（10%）— SLA/质保/培训/迁移/支持"),
      bold=True, color=WHITE, fill=BLUE, align="left"); r += 1
_op_items = []
for _cb, _items in simple_blocks:
    if "运维" not in _cb:
        continue
    for _nm, _body in _items:
        r = _emit_item(r, _nm, bold_name=True); _op_items.append(_nm)
r = _cat_sub(r, "运维 小计", _op_items)

# 合计
style(ws3.cell(r, 1, value="合计（=档总价）"), bold=True, color=WHITE, fill=NAVY)
for _k in range(5):
    style(ws3.cell(r, 2 + _k, value=tier_totals[_k]), bold=True, color=WHITE, fill=NAVY, align="center")
ws3.row_dimensions[r].height = 24

ws3.column_dimensions["A"].width = 36
for _col in ["B", "C", "D", "E", "F"]:
    ws3.column_dimensions[_col].width = 12
ws3.freeze_panes = "B4"

out = r"D:\d\workBubddy_workspace\上海龙华\专病库\deliverables\product-strategy\tcm-db-pricing-2026-09-20-v3.xlsx"
wb.save(out)
print("✅ 已生成:", out)
print("Sheet1 行数:", ws.max_row, "| 系统功能点总数:", fp_total,
      "| Sheet3 功能点拆分项:", len(price_by_name))
