// EDC / ePro / IWRS / CTMS 租用服务报价表（简易选配版）
const STYLES = {
  title:    { bold: true, size: 15, color: "#1F3864", fill: "#D9E2F3", align: "center", valign: "center" },
  subtitle: { size: 10, color: "#44546A", fill: "#F2F5FB", align: "center", valign: "center" },
  sec:      { bold: true, size: 11, color: "#FFFFFF", fill: "#2F5597", align: "left", valign: "center" },
  th:       { bold: true, color: "#FFFFFF", fill: "#4472C4", align: "center", valign: "center", wrap: true, border: "thin" },
  td:       { size: 10, valign: "center", border: "thin" },
  lbl:      { fill: "#F2F2F2", bold: true, color: "#1F3864", align: "left", valign: "center", border: "thin", wrap: true },
  input:    { fill: "#D9E2F3", bold: true, color: "#1F3864", align: "center", valign: "center", format: "#,##0", border: "thin" },
  ctr:      { align: "center" },
  num:      { align: "right", format: "#,##0.##" },
  wrap:     { align: "left", wrap: true, valign: "center" },
  money:    { align: "right", format: "¥#,##0" },
  money2:   { align: "right", format: "¥#,##0.00" },
  pct:      { align: "right", format: "0.0%" },
  pick:     { fill: "#FFF2CC", bold: true, color: "#9C6500", align: "center", valign: "center" },
  totalLbl: { bold: true, fill: "#2F5597", color: "#FFFFFF", align: "left", valign: "center", border: "thin" },
  totalVal: { bold: true, fill: "#2F5597", color: "#FFFFFF", align: "right", format: "¥#,##0", border: "thin" },
  subLbl:   { bold: true, fill: "#D9E2F3", color: "#1F3864", align: "left", valign: "center", border: "thin" },
  subVal:   { bold: true, fill: "#D9E2F3", color: "#1F3864", align: "right", format: "¥#,##0", border: "thin" },
  note:     { italic: true, size: 9, color: "#595959", align: "left", valign: "center", wrap: true },
};

const C = {
  rent: "平台租用", impl: "实施配置", train: "培训", om: "运维支持",
  iface: "接口集成", data: "数据管理与合规",
};
const it = (cat, sys, name, basis, qty, price, type, pick, note) =>
  ({ cat, sys, name, basis, qty, price, type, pick, note });

const items = [
  // 平台租用
  it(C.rent, "EDC", "EDC平台基础租用", "套·年（含≤1项目/5中心/30账号/10表单）", 1, 60000, "固定·必要", "要", "含权限、稽查轨迹、电子签名、CRF版本管理"),
  it(C.rent, "EDC", "EDC中心扩容费", "中心·月（超出5家部分）", "=MAX(0,F4-5)*B4", 400, "可变·必要", "要", "按活跃中心数计"),
  it(C.rent, "EDC", "EDC账号增补费", "账号·月（超出30个部分）", "=MAX(0,H4-30)*B4", 60, "可变·必要", "要", "命名账号，含PI/CRA/CRC/DM等"),
  it(C.rent, "EDC", "EDC表单规模费", "表单·月（超出10张部分）", "=MAX(0,D5-10)*B4", 100, "可变·必要", "要", "每表单≤30字段"),
  it(C.rent, "ePro", "ePro平台基础租用", "套·年（含≤3量表/10中心）", 1, 36000, "固定·必要", "要", "患者端小程序/APP、量表引擎、研究者端Web"),
  it(C.rent, "ePro", "受试者激活费", "例（累计激活，含12个月在组）", "=B5", 180, "可变·必要", "要", "超12个月在组按¥15/例·月续计"),
  it(C.rent, "IWRS", "IWRS平台基础租用", "套·年（含≤1项目/5中心/2药品）", 1, 48000, "固定·必要", "要", "随机化、盲态、药品库存与补货"),
  it(C.rent, "IWRS", "IWRS中心使用费", "中心·月", "=F4*B4", 500, "可变·必要", "要", "含中心药物管理与预警"),
  it(C.rent, "IWRS", "受试者随机化费", "例（完成随机分组）", "=B5", 120, "可变·必要", "要", "含分层/区组随机"),
  it(C.rent, "CTMS", "CTMS平台基础租用", "套·年（含≤1项目/10账号）", 1, 60000, "固定·必要", "要", "项目/中心/监查/预算/文档/报表"),
  it(C.rent, "CTMS", "CTMS账号使用费", "账号·月", "=J4*B4", 120, "可变·必要", "要", "申办方/CRO项目团队账号"),
  it(C.rent, "CTMS", "多项目扩容费", "项目·月（超出1个项目）", "=MAX(0,D4-1)*B4", 2000, "可变·可选", "不要", "多项目并行时启用"),
  it(C.rent, "跨平台", "四系统统一门户与SSO", "项", 1, 25000, "固定·可选", "不要", "统一入口、角色映射、统一待办"),

  // 实施配置
  it(C.impl, "跨平台", "项目启动与需求蓝图", "项", 1, 15000, "固定·必要", "要", "URS调研、方案契合度评估、实施方案"),
  it(C.impl, "EDC", "EDC建库与CRF配置", "张（含访视/字段/格式）", "=D5", 2200, "可变·必要", "要", "单表≤30字段"),
  it(C.impl, "EDC", "逻辑核查规则配置", "条", "=H5", 120, "可变·必要", "要", "含跨访视/跨表单核查"),
  it(C.impl, "ePro", "量表配置与患者端适配", "套", "=F5", 6000, "可变·必要", "要", "电子化、跳题计分、品牌化"),
  it(C.impl, "IWRS", "随机方案与药品配置", "项", 1, 25000, "固定·必要", "要", "随机表、药物编码、补货阈值、破盲流程"),
  it(C.impl, "CTMS", "流程与工作流配置", "项", 1, 20000, "固定·必要", "要", "主数据、监查计划、审批流、报表"),
  it(C.impl, "跨平台", "联调与UAT支持", "项", 1, 18000, "固定·必要", "要", "含2轮UAT与上线评审"),
  it(C.impl, "跨平台", "历史数据迁移", "项（≤5万条）", 1, 15000, "固定·可选", "不要", "含清洗、映射与校验"),

  // 培训
  it(C.train, "跨平台", "管理员与项目团队培训", "项（2场管理员+1场团队）", 1, 11000, "固定·必要", "要", "线上直播+答疑"),
  it(C.train, "跨平台", "研究中心/CRC培训", "中心", "=F4", 1500, "可变·必要", "要", "含签到与考核记录，可作GCP档案"),
  it(C.train, "跨平台", "操作手册与资料包", "套", 1, 8000, "固定·必要", "要", "四系统SOP模板、快速指南、录播"),
  it(C.train, "跨平台", "现场集中培训", "场（差旅食宿另计）", 1, 20000, "固定·可选", "不要", "1天现场授课与实操"),

  // 运维支持
  it(C.om, "跨平台", "基础运维（5×8）", "年（工单≤4工作小时响应）", "=B4/12", 36000, "固定·必要", "要", "含升级、备份、监控、补丁"),
  it(C.om, "跨平台", "7×24应急值守", "年（P1≤30分钟响应）", "=B4/12", 48000, "固定·可选", "不要", "适合夜间随机/急诊录入"),
  it(C.om, "跨平台", "专属客户成功经理", "年", "=B4/12", 24000, "固定·可选", "不要", "季度回顾、使用度分析"),
  it(C.om, "跨平台", "专属实例/独立部署托管", "年", "=B4/12", 60000, "固定·可选", "不要", "物理隔离/专属域名/独立备份"),

  // 接口集成
  it(C.iface, "跨平台", "四系统核心接口（3个）", "项（EDC↔IWRS、ePro↔EDC、CTMS↔EDC）", 1, 51000, "固定·必要", "要", "含接口文档与联调记录"),
  it(C.iface, "跨平台", "HIS/EMR/LIS采集接口", "个", 3, 25000, "可变·可选", "不要", "不含医院院内改造与授权费"),
  it(C.iface, "跨平台", "第三方系统接口(PV/eTMF等)", "个", 2, 20000, "可变·可选", "不要", "需对方接口文档与测试环境"),

  // 数据管理与合规
  it(C.data, "跨平台", "DMP/DVP与数据管理支持", "项（含2次DRM）", 1, 18000, "固定·必要", "要", "模板与配置协助，医学判断由申办方负责"),
  it(C.data, "跨平台", "CDISC SDTM/ADaM映射导出", "域", "=J5", 4000, "可变·必要", "要", "含变量映射与Define.xml基础模板"),
  it(C.data, "跨平台", "21 CFR Part 11/GCP合规验证包", "套", 1, 30000, "固定·必要", "要", "CSV评估、IQ/OQ/PQ、审计追踪验证"),
  it(C.data, "跨平台", "稽查/核查陪审支持", "次", 2, 12000, "可变·必要", "要", "含数据导出、答疑与CAPA协助"),
  it(C.data, "跨平台", "数据备份归档与锁库交付", "项", 1, 12000, "固定·必要", "要", "锁库后CSV/CDISC数据包与稽查轨迹"),
  it(C.data, "跨平台", "医学编码字典配置", "项", 1, 15000, "固定·可选", "不要", "MedDRA/WHODrug授权费另购"),
];

const Q = (v) => typeof v === "string" ? { f: v } : v;
const itemRows = items.map((x, i) => {
  const r = 8 + i;
  return [
    i + 1, x.cat, x.sys, x.name, x.basis,
    Q(x.qty), x.price,
    { f: `=IF(I${r}="要",F${r}*G${r},0)` },
    { v: x.pick, style: "pick" },
    x.type, x.note,
  ];
});

const END = 7 + items.length; // 44
const S = END + 1;           // 45 汇总标题
const TOT = S + 1;           // 46 已选合计
const CAT_HEAD = S + 9;      // 54 类别表头
const CAT_START = CAT_HEAD + 1; // 55
const PARA_HEAD = CAT_START + 8; // 63

const cats = [C.rent, C.impl, C.train, C.om, C.iface, C.data];
const catNotes = [
  "基础平台按年固定；中心/账号/表单/例数按实际规模浮动",
  "一次性配置；按表单、规则、量表数量计",
  "线上培训固定，中心培训按家数",
  "5×8基础运维按年；升级包可选",
  "3个核心接口打包，医院及第三方接口按个选配",
  "合规文档包固定，CDISC按域、稽查按次",
];

const params = [
  ["租用周期与起止日", "12个月", "调整周期将影响平台基础费、运维费与中心/账号·月数量"],
  ["项目数", "1个项目", "每增1项目：CTMS ¥2,000/项目·月 + 实施配置约¥60,000"],
  ["中心数与地域", "10家，中国境内", "影响EDC中心扩容、IWRS中心使用、中心培训"],
  ["EDC/CTMS账号上限", "60 / 30个", "超出基础额度按¥60与¥120/账号·月"],
  ["CRF表单与核查规则", "20张 / 150条", "影响EDC表单规模费与建库、核查配置费"],
  ["入组例数与在组时长", "300例，≤12个月", "影响ePro激活费与IWRS随机化费；超期加收"],
  ["ePro量表与随机方案", "3套量表 / 2种药品2组", "每增1种药品配置加¥6,000；量表版权另计"],
  ["部署与数据隔离", "SaaS标准多租户", "如需物理隔离/专属域名，勾选「专属实例」"],
  ["接口清单与院内配合", "3个核心接口", "HIS/LIS院内改造及第三方授权费不含"],
  ["SLA、稽查与付款", "5×8 / 2次稽查 / 6%专票", "7×24、专属CSM可勾选；签约30%/上线40%/锁库20%/质保10%"],
];

const rows = [
  [{ v: "EDC / ePro / IWRS / CTMS 系统租用服务报价表（可逐项选配）", style: "title" }, null, null, null, null, null, null, null, null, null, null],
  [{ v: "用法：I列下拉选择「要 / 不要」，小计与总价自动重算 | 默认：必要项=要、可选项=不要 | 含税价（6%增值税）| 有效期30天", style: "subtitle" }, null, null, null, null, null, null, null, null, null, null],
  [{ v: "一、规模假设（浅蓝色数值可修改，全表自动联动）", style: "sec" }, null, null, null, null, null, null, null, null, null, null],
  [null, null, null, null, null, null, null, null, null, null, null],
  [null, null, null, null, null, null, null, null, null, null, null],
  [{ v: "二、报价明细（I列选择「要 / 不要」）", style: "sec" }, null, null, null, null, null, null, null, null, null, null],
  ["序号", "类别", "系统", "收费项目", "计费口径·单位", "数量假设", "单价(元)", "小计(元)", "要/不要", "属性", "备注"].map((h) => ({ v: h, style: "th" })),
  ...itemRows,
  [{ v: "三、报价汇总（随 I 列选择自动重算）", style: "sec" }, null, null, null, null, null, null, null, null, null, null],
  [null, { v: "已选项目合计（含税）", style: "totalLbl" }, null, null, null, null, null, { f: `=SUM(H8:H${END})`, style: "totalVal" }, null, null, "所选全部项目总价"],
  [null, { v: "其中：固定费用", style: "subLbl" }, null, null, null, null, null, { f: `=SUMIFS($H$8:$H$${END},$J$8:$J$${END},"固定*")`, style: "subVal" }, null, null, null],
  [null, { v: "其中：可变费用", style: "subLbl" }, null, null, null, null, null, { f: `=SUMIFS($H$8:$H$${END},$J$8:$J$${END},"可变*")`, style: "subVal" }, null, null, null],
  [null, { v: "其中：默认必要项（已选）", style: "subLbl" }, null, null, null, null, null, { f: `=SUMIFS($H$8:$H$${END},$J$8:$J$${END},"*必要",$I$8:$I$${END},"要")`, style: "subVal" }, null, null, "对应原基准报价"],
  [null, { v: "其中：选配可选项（已选）", style: "subLbl" }, null, null, null, null, null, { f: `=SUMIFS($H$8:$H$${END},$J$8:$J$${END},"*可选",$I$8:$I$${END},"要")`, style: "subVal" }, null, null, "勾选可选项的增额"],
  [null, { v: "不含税金额", style: "subLbl" }, null, null, null, null, null, { f: `=H${TOT}/1.06`, style: "money2" }, null, null, "按6%增值税价税分离"],
  [null, { v: "增值税额（6%）", style: "subLbl" }, null, null, null, null, null, { f: `=H${TOT}-H${TOT + 5}`, style: "money2" }, null, null, "可开具增值税专用发票"],
  [{ v: "按类别汇总（仅统计已选「要」）", style: "sec" }, null, null, null, null, null, null, null, null, null, null],
  ["费用类别", "已选金额(元)", "占已选总价", "已选项数", "说明", null, null, null, null, null, null].map((h) => ({ v: h, style: "th" })),
  ...cats.map((c, i) => {
    const r = CAT_START + i;
    return [
      { v: c, style: "subLbl" },
      { f: `=SUMIFS($H$8:$H$${END},$B$8:$B$${END},$A${r})`, style: "money" },
      { f: `=IF(OR($H$${TOT}="",$H$${TOT}=0),"",B${r}/$H$${TOT})`, style: "pct" },
      { f: `=COUNTIFS($B$8:$B$${END},$A${r},$I$8:$I$${END},"要")` },
      { v: catNotes[i], style: "wrap" }, null, null, null, null, null, null,
    ];
  }),
  [{ v: "合计", style: "totalLbl" },
    { f: `=SUM(B${CAT_START}:B${CAT_START + 5})`, style: "totalVal" },
    { f: `=IF(OR($H$${TOT}="",$H$${TOT}=0),"",B${CAT_START + 6}/$H$${TOT})`, style: "pct" },
    { f: `=SUM(D${CAT_START}:D${CAT_START + 5})`, style: "totalVal" },
    null, null, null, null, null, null, null],
  [{ v: "四、需确认关键参数（确认后可直接修改上方假设、单价或勾选）", style: "sec" }, null, null, null, null, null, null, null, null, null, null],
  ["序号", "需确认参数", null, "当前假设", null, "影响与调价说明", null, null, null, null, null].map((h) => ({ v: h, style: "th" })),
  ...params.map((p, i) => [i + 1, { v: p[0], style: "wrap" }, null, { v: p[1], style: "wrap" }, null, { v: p[2], style: "wrap" }, null, null, null, null, null]),
  [{ v: "不含：医院院内系统改造与授权费、量表/医学字典版权费、短信与流量通道费、药品包装物流、第三方独立审计、现场差旅食宿；如需可按实际发生另行结算。", style: "note" }, null, null, null, null, null, null, null, null, null, null],
];

// 填入规模假设行（第4、5行）
rows[3] = [
  { v: "周期(月)", style: "lbl" }, { v: 12, style: "input" },
  { v: "项目数", style: "lbl" }, { v: 1, style: "input" },
  { v: "中心数", style: "lbl" }, { v: 10, style: "input" },
  { v: "EDC账号", style: "lbl" }, { v: 60, style: "input" },
  { v: "CTMS账号", style: "lbl" }, { v: 30, style: "input" },
  null,
];
rows[4] = [
  { v: "受试者(例)", style: "lbl" }, { v: 300, style: "input" },
  { v: "CRF(张)", style: "lbl" }, { v: 20, style: "input" },
  { v: "量表(套)", style: "lbl" }, { v: 3, style: "input" },
  { v: "核查规则(条)", style: "lbl" }, { v: 150, style: "input" },
  { v: "CDISC域(个)", style: "lbl" }, { v: 10, style: "input" },
  { v: "单位：元（人民币含税）", style: "note" },
];

const rowHeights = {
  "1": 30, "2": 24, "3": 22, "6": 22, "7": 28,
  [`${S}`]: 22, [`${S + 8}`]: 22, [`${CAT_HEAD}`]: 24,
  [`${CAT_START + 6}`]: 24, [`${PARA_HEAD - 1}`]: 22, [`${PARA_HEAD}`]: 24,
  [`${PARA_HEAD + params.length + 1}`]: 40,
};
cats.forEach((_, i) => { rowHeights[`${CAT_START + i}`] = 24; });
params.forEach((_, i) => { rowHeights[`${PARA_HEAD + 1 + i}`] = 26; });

export default {
  sheets: [{
    name: "报价表",
    rows,
    styles: STYLES,
    merges: [
      "A1:K1", "A2:K2", "A3:K3", "A6:K6", `A${S}:K${S}`,
      `A${S + 8}:K${S + 8}`, `E${CAT_HEAD}:K${CAT_HEAD}`,
      ...cats.map((_, i) => `E${CAT_START + i}:K${CAT_START + i}`),
      `E${CAT_START + 6}:K${CAT_START + 6}`,
      `A${PARA_HEAD - 1}:K${PARA_HEAD - 1}`,
      `B${PARA_HEAD}:C${PARA_HEAD}`, `D${PARA_HEAD}:E${PARA_HEAD}`, `F${PARA_HEAD}:K${PARA_HEAD}`,
      ...params.flatMap((_, i) => {
        const r = PARA_HEAD + 1 + i;
        return [`B${r}:C${r}`, `D${r}:E${r}`, `F${r}:K${r}`];
      }),
      `A${PARA_HEAD + params.length + 1}:K${PARA_HEAD + params.length + 1}`,
    ],
    styleRanges: [
      { range: `A8:A${END}`, style: "ctr" },
      { range: `B8:C${END}`, style: "ctr" },
      { range: `D8:E${END}`, style: "wrap" },
      { range: `F8:F${END}`, style: "num" },
      { range: `G8:H${END}`, style: "money" },
      { range: `J8:J${END}`, style: "ctr" },
      { range: `K8:K${END}`, style: "wrap" },
      { range: `B${CAT_START}:B${CAT_START + 6}`, style: "money" },
      { range: `C${CAT_START}:C${CAT_START + 6}`, style: "pct" },
      { range: `A${PARA_HEAD + 1}:A${PARA_HEAD + params.length}`, style: "ctr" },
    ],
    freeze: { rows: 7, cols: 3 },
    filter: `A7:K${END}`,
    columns: {
      A: 14, B: 13, C: 11, D: 26, E: 28, F: 11,
      G: 13, H: 14, I: 11, J: 14, K: 28,
    },
    rowHeights,
    validations: [{ range: `I8:I${END}`, list: ["要", "不要"] }],
    conditionalFormats: [
      { range: `I8:I${END}`, op: "==", value: "要", style: { fill: "#E2EFDA", color: "#375623" } },
      { range: `I8:I${END}`, op: "==", value: "不要", style: { fill: "#F2F2F2", color: "#808080" } },
    ],
  }],
};
