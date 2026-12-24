// EDC / ePro / IWRS / CTMS 租用服务报价表（按系统模块分 Sheet 版）
const STYLES = {
  title:    { bold: true, size: 15, color: "#1F3864", fill: "#D9E2F3", align: "center", valign: "center" },
  subtitle: { size: 10, color: "#44546A", fill: "#F2F5FB", align: "center", valign: "center" },
  sec:      { bold: true, size: 11, color: "#FFFFFF", fill: "#2F5597", align: "left", valign: "center" },
  th:       { bold: true, color: "#FFFFFF", fill: "#4472C4", align: "center", valign: "center", wrap: true, border: "thin" },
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

const A = {
  m: "'报价汇总'!$B$4", p: "'报价汇总'!$D$4", s: "'报价汇总'!$F$4",
  eu: "'报价汇总'!$H$4", cu: "'报价汇总'!$J$4",
  subj: "'报价汇总'!$B$5", crf: "'报价汇总'!$D$5", scale: "'报价汇总'!$F$5",
  rule: "'报价汇总'!$H$5", dom: "'报价汇总'!$J$5",
};
const C = {
  rent: "平台租用", impl: "实施配置", train: "培训", om: "运维支持",
  iface: "接口集成", data: "数据管理与合规",
};
const it = (cat, name, basis, qty, price, type, pick, note) =>
  ({ cat, name, basis, qty, price, type, pick, note });

// 各系统分表数据（与简版单价、默认选择完全一致）
const sysData = {
  EDC: {
    note: "EDC：含≤1项目/5中心/30账号/10张CRF基础额度；超出按中心·月、账号·月、表单·月计收。",
    items: [
      it(C.rent, "EDC平台基础租用", "套·年（含≤1项目/5中心/30账号/10表单）", 1, 60000, "固定·必要", "要", "含权限、稽查轨迹、电子签名、CRF版本管理"),
      it(C.rent, "EDC中心扩容费", "中心·月（超出5家部分）", `=MAX(0,${A.s}-5)*${A.m}`, 400, "可变·必要", "要", "按活跃中心数计"),
      it(C.rent, "EDC账号增补费", "账号·月（超出30个部分）", `=MAX(0,${A.eu}-30)*${A.m}`, 60, "可变·必要", "要", "命名账号，含PI/CRA/CRC/DM等"),
      it(C.rent, "EDC表单规模费", "表单·月（超出10张部分）", `=MAX(0,${A.crf}-10)*${A.m}`, 100, "可变·必要", "要", "每表单≤30字段"),
      it(C.impl, "EDC建库与CRF配置", "张（含访视/字段/格式）", `=${A.crf}`, 2200, "可变·必要", "要", "单表≤30字段"),
      it(C.impl, "逻辑核查规则配置", "条", `=${A.rule}`, 120, "可变·必要", "要", "含跨访视/跨表单核查"),
    ],
  },
  ePro: {
    note: "ePro：受试者按累计激活例数一次性计收，含12个月在组期；超期按¥15/例·月续计；不含短信/流量通道费。",
    items: [
      it(C.rent, "ePro平台基础租用", "套·年（含≤3量表/10中心）", 1, 36000, "固定·必要", "要", "患者端小程序/APP、量表引擎、研究者端Web"),
      it(C.rent, "受试者激活费", "例（累计激活，含12个月在组）", `=${A.subj}`, 180, "可变·必要", "要", "超12个月在组按¥15/例·月续计"),
      it(C.impl, "量表配置与患者端适配", "套", `=${A.scale}`, 6000, "可变·必要", "要", "电子化、跳题计分、品牌化"),
    ],
  },
  IWRS: {
    note: "IWRS：含≤1项目/5中心/2种药品2组治疗；每增1种药品配置加¥6,000；不含药品包装与物流。",
    items: [
      it(C.rent, "IWRS平台基础租用", "套·年（含≤1项目/5中心/2药品）", 1, 48000, "固定·必要", "要", "随机化、盲态、药品库存与补货"),
      it(C.rent, "IWRS中心使用费", "中心·月", `=${A.s}*${A.m}`, 500, "可变·必要", "要", "含中心药物管理与预警"),
      it(C.rent, "受试者随机化费", "例（完成随机分组）", `=${A.subj}`, 120, "可变·必要", "要", "含分层/区组随机"),
      it(C.impl, "随机方案与药品配置", "项", 1, 25000, "固定·必要", "要", "随机表、药物编码、补货阈值、破盲流程"),
    ],
  },
  CTMS: {
    note: "CTMS：含≤1项目/10账号标准全模块；多项目并行时勾选「多项目扩容费」。",
    items: [
      it(C.rent, "CTMS平台基础租用", "套·年（含≤1项目/10账号）", 1, 60000, "固定·必要", "要", "项目/中心/监查/预算/文档/报表"),
      it(C.rent, "CTMS账号使用费", "账号·月", `=${A.cu}*${A.m}`, 120, "可变·必要", "要", "申办方/CRO项目团队账号"),
      it(C.rent, "多项目扩容费", "项目·月（超出1个项目）", `=MAX(0,${A.p}-1)*${A.m}`, 2000, "可变·可选", "不要", "多项目并行时启用"),
      it(C.impl, "流程与工作流配置", "项", 1, 20000, "固定·必要", "要", "主数据、监查计划、审批流、报表"),
    ],
  },
  "公共与共享": {
    note: "公共与共享：四系统共用的实施、培训、运维、接口集成与数据管理合规服务，避免在各系统分表中重复计费。",
    items: [
      it(C.rent, "四系统统一门户与SSO", "项", 1, 25000, "固定·可选", "不要", "统一入口、角色映射、统一待办"),
      it(C.impl, "项目启动与需求蓝图", "项", 1, 15000, "固定·必要", "要", "URS调研、方案契合度评估、实施方案"),
      it(C.impl, "联调与UAT支持", "项", 1, 18000, "固定·必要", "要", "含2轮UAT与上线评审"),
      it(C.impl, "历史数据迁移", "项（≤5万条）", 1, 15000, "固定·可选", "不要", "含清洗、映射与校验"),
      it(C.train, "管理员与项目团队培训", "项（2场管理员+1场团队）", 1, 11000, "固定·必要", "要", "线上直播+答疑"),
      it(C.train, "研究中心/CRC培训", "中心", `=${A.s}`, 1500, "可变·必要", "要", "含签到与考核记录，可作GCP档案"),
      it(C.train, "操作手册与资料包", "套", 1, 8000, "固定·必要", "要", "四系统SOP模板、快速指南、录播"),
      it(C.train, "现场集中培训", "场（差旅食宿另计）", 1, 20000, "固定·可选", "不要", "1天现场授课与实操"),
      it(C.om, "基础运维（5×8）", "年（工单≤4工作小时响应）", `=${A.m}/12`, 36000, "固定·必要", "要", "含升级、备份、监控、补丁"),
      it(C.om, "7×24应急值守", "年（P1≤30分钟响应）", `=${A.m}/12`, 48000, "固定·可选", "不要", "适合夜间随机/急诊录入"),
      it(C.om, "专属客户成功经理", "年", `=${A.m}/12`, 24000, "固定·可选", "不要", "季度回顾、使用度分析"),
      it(C.om, "专属实例/独立部署托管", "年", `=${A.m}/12`, 60000, "固定·可选", "不要", "物理隔离/专属域名/独立备份"),
      it(C.iface, "四系统核心接口（3个）", "项（EDC↔IWRS、ePro↔EDC、CTMS↔EDC）", 1, 51000, "固定·必要", "要", "含接口文档与联调记录"),
      it(C.iface, "HIS/EMR/LIS采集接口", "个", 3, 25000, "可变·可选", "不要", "不含医院院内改造与授权费"),
      it(C.iface, "第三方系统接口(PV/eTMF等)", "个", 2, 20000, "可变·可选", "不要", "需对方接口文档与测试环境"),
      it(C.data, "DMP/DVP与数据管理支持", "项（含2次DRM）", 1, 18000, "固定·必要", "要", "模板与配置协助，医学判断由申办方负责"),
      it(C.data, "CDISC SDTM/ADaM映射导出", "域", `=${A.dom}`, 4000, "可变·必要", "要", "含变量映射与Define.xml基础模板"),
      it(C.data, "21 CFR Part 11/GCP合规验证包", "套", 1, 30000, "固定·必要", "要", "CSV评估、IQ/OQ/PQ、审计追踪验证"),
      it(C.data, "稽查/核查陪审支持", "次", 2, 12000, "可变·必要", "要", "含数据导出、答疑与CAPA协助"),
      it(C.data, "数据备份归档与锁库交付", "项", 1, 12000, "固定·必要", "要", "锁库后CSV/CDISC数据包与稽查轨迹"),
      it(C.data, "医学编码字典配置", "项", 1, 15000, "固定·可选", "不要", "MedDRA/WHODrug授权费另购"),
    ],
  },
};

const Q = (v) => typeof v === "string" ? { f: v } : v;
const sysSheets = [];
const refs = {}; // 系统名 -> { totalCell, countFormula, fixedFormula, varFormula, itemRange }

for (const [name, cfg] of Object.entries(sysData)) {
  const list = cfg.items;
  const HEAD = 4;
  const START = 5;
  const END = START + list.length - 1;
  const SEC = END + 1;
  const TOT = SEC + 1;
  const FIX = SEC + 2;
  const VAR = SEC + 3;
  const CNT = SEC + 4;
  const NOTE = SEC + 5;
  const rng = `G${START}:G${END}`;
  const hrng = `H${START}:H${END}`;
  const irng = `I${START}:I${END}`;
  const q = `'${name}'!`;
  refs[name] = {
    total: `${q}$G$${TOT}`,
    fixed: `${q}$G$${FIX}`,
    variable: `${q}$G$${VAR}`,
    count: `COUNTIF(${q}$H$${START}:$H$${END},"要")`,
    range: `${q}$G$${START}:$G$${END}`,
    hrng: `${q}$H$${START}:$H$${END}`,
    irng: `${q}$I$${START}:$I$${END}`,
  };
  const rows = [
    [{ v: `${name} 系统租用服务报价（可逐项选配）`, style: "title" }, null, null, null, null, null, null, null, null, null],
    [{ v: "H列下拉选择「要 / 不要」，小计与本页合计自动重算 | 规模假设统一在「报价汇总」修改 | 含税价（6%增值税）", style: "subtitle" }, null, null, null, null, null, null, null, null, null],
    [{ v: `${name} 报价明细`, style: "sec" }, null, null, null, null, null, null, null, null, null],
    ["序号", "类别", "收费项目", "计费口径·单位", "数量假设", "单价(元)", "小计(元)", "要/不要", "属性", "备注"].map((h) => ({ v: h, style: "th" })),
    ...list.map((x, i) => {
      const r = START + i;
      return [
        i + 1, x.cat, x.name, x.basis, Q(x.qty), x.price,
        { f: `=IF(H${r}="要",E${r}*F${r},0)` },
        { v: x.pick, style: "pick" }, x.type, x.note,
      ];
    }),
    [{ v: `${name} 小计（自动计算）`, style: "sec" }, null, null, null, null, null, null, null, null, null],
    [null, { v: "已选小计（含税）", style: "totalLbl" }, null, null, null, null, { f: `=SUM(${rng})`, style: "totalVal" }, null, null, null],
    [null, { v: "其中：固定费用", style: "subLbl" }, null, null, null, null, { f: `=SUMIFS(${rng},${irng},"固定*")`, style: "subVal" }, null, null, null],
    [null, { v: "其中：可变费用", style: "subLbl" }, null, null, null, null, { f: `=SUMIFS(${rng},${irng},"可变*")`, style: "subVal" }, null, null, null],
    [null, { v: "已选项数", style: "subLbl" }, null, null, null, null, { f: `=COUNTIF(${hrng},"要")`, style: "subVal" }, null, null, null],
    [{ v: cfg.note + " 具体范围与不含项见「报价汇总」说明。", style: "note" }, null, null, null, null, null, null, null, null, null],
  ];
  sysSheets.push({
    name,
    rows,
    styles: STYLES,
    merges: [`A1:J1`, `A2:J2`, `A3:J3`, `A${SEC}:J${SEC}`, `B${TOT}:F${TOT}`, `B${FIX}:F${FIX}`, `B${VAR}:F${VAR}`, `B${CNT}:F${CNT}`, `A${NOTE}:J${NOTE}`],
    styleRanges: [
      { range: `A${START}:A${END}`, style: "ctr" },
      { range: `B${START}:B${END}`, style: "ctr" },
      { range: `C${START}:D${END}`, style: "wrap" },
      { range: `E${START}:E${END}`, style: "num" },
      { range: `F${START}:G${END}`, style: "money" },
      { range: `I${START}:I${END}`, style: "ctr" },
      { range: `J${START}:J${END}`, style: "wrap" },
    ],
    freeze: { rows: 4, cols: 2 },
    filter: `A4:J${END}`,
    columns: { A: 7, B: 13, C: 30, D: 32, E: 12, F: 13, G: 14, H: 11, I: 13, J: 32 },
    rowHeights: { "1": 30, "2": 24, "3": 22, "4": 28, [`${SEC}`]: 22, [`${NOTE}`]: 34 },
    validations: [{ range: `H${START}:H${END}`, list: ["要", "不要"] }],
    conditionalFormats: [
      { range: `H${START}:H${END}`, op: "==", value: "要", style: { fill: "#E2EFDA", color: "#375623" } },
      { range: `H${START}:H${END}`, op: "==", value: "不要", style: { fill: "#F2F2F2", color: "#808080" } },
    ],
  });
}

const params = [
  ["租用周期与起止日", "12个月", "调整周期影响平台基础费、运维费与中心·月数量"],
  ["项目数", "1个项目", "每增1项目：CTMS ¥2,000/项目·月 + 实施配置约¥60,000"],
  ["中心数与地域", "10家，中国境内", "影响EDC中心扩容、IWRS中心使用、中心培训"],
  ["EDC/CTMS账号上限", "60 / 30个", "超出基础额度按¥60与¥120/账号·月"],
  ["CRF表单与核查规则", "20张 / 150条", "影响EDC表单规模费与建库、核查配置费"],
  ["入组例数与在组时长", "300例，≤12个月", "影响ePro激活费与IWRS随机化费；超期加收"],
  ["ePro量表与随机方案", "3套量表 / 2种药品2组", "每增1种药品配置加¥6,000；量表版权另计"],
  ["部署与数据隔离", "SaaS标准多租户", "如需物理隔离/专属域名，在「公共与共享」勾选「专属实例」"],
  ["接口清单与院内配合", "3个核心接口", "HIS/LIS院内改造及第三方授权费不含"],
  ["SLA、稽查与付款", "5×8 / 2次稽查 / 6%专票", "7×24、专属CSM可勾选；签约30%/上线40%/锁库20%/质保10%"],
];

const sumRows = [
  [{ v: "EDC / ePro / IWRS / CTMS 系统租用服务报价汇总（按系统分 Sheet 版）", style: "title" }, null, null, null, null, null, null, null, null, null],
  [{ v: "各系统分表 H列可逐项选择「要 / 不要」，本页自动汇总 | 含税价（6%增值税）| 有效期30天", style: "subtitle" }, null, null, null, null, null, null, null, null, null],
  [{ v: "一、规模假设（浅蓝色数值可修改，全部分表自动联动）", style: "sec" }, null, null, null, null, null, null, null, null, null],
  [{ v: "周期(月)", style: "lbl" }, { v: 12, style: "input" }, { v: "项目数", style: "lbl" }, { v: 1, style: "input" }, { v: "中心数", style: "lbl" }, { v: 10, style: "input" }, { v: "EDC账号", style: "lbl" }, { v: 60, style: "input" }, { v: "CTMS账号", style: "lbl" }, { v: 30, style: "input" }],
  [{ v: "受试者(例)", style: "lbl" }, { v: 300, style: "input" }, { v: "CRF(张)", style: "lbl" }, { v: 20, style: "input" }, { v: "量表(套)", style: "lbl" }, { v: 3, style: "input" }, { v: "核查规则(条)", style: "lbl" }, { v: 150, style: "input" }, { v: "CDISC域(个)", style: "lbl" }, { v: 10, style: "input" }],
  [{ v: "二、按系统模块汇总（各分表已选「要」的金额，含税/元）", style: "sec" }, null, null, null, null, null, null, null, null, null],
  ["系统模块", "已选金额(元)", "占已选总价", "已选项数", "固定费用", "可变费用", "说明", null, null, null].map((h) => ({ v: h, style: "th" })),
  ...Object.keys(sysData).map((name, i) => {
    const r = 8 + i;
    const rf = refs[name];
    const desc = [
      "平台基础+中心/账号/表单扩容+建库与核查配置",
      "平台基础+受试者激活+量表配置",
      "平台基础+中心使用+随机化+随机方案配置",
      "平台基础+账号使用+流程配置；多项目扩容可选",
      "四系统共用的实施/培训/运维/接口/数据合规服务",
    ][i];
    return [
      { v: name, style: "subLbl" },
      { f: `=${rf.total}`, style: "money" },
      { f: `=IF(OR($B$13="",$B$13=0),"",B${r}/$B$13)`, style: "pct" },
      { f: `=${rf.count}` },
      { f: `=${rf.fixed}`, style: "money" },
      { f: `=${rf.variable}`, style: "money" },
      { v: desc, style: "wrap" }, null, null, null,
    ];
  }),
  [{ v: "合计", style: "totalLbl" }, { f: "=SUM(B8:B12)", style: "totalVal" },
    { f: "=IF(OR(B13=\"\",B13=0),\"\",C8+C9+C10+C11+C12)", style: "pct" },
    { f: "=SUM(D8:D12)", style: "totalVal" }, { f: "=SUM(E8:E12)", style: "totalVal" },
    { f: "=SUM(F8:F12)", style: "totalVal" }, null, null, null, null],
  [{ v: "三、报价总计（自动计算）", style: "sec" }, null, null, null, null, null, null, null, null, null],
  [null, { v: "已选项目总价（含税）", style: "totalLbl" }, null, null, null, null, { f: "=B13", style: "totalVal" }, null, null, "各系统分表已选金额之和"],
  [null, { v: "其中：固定费用", style: "subLbl" }, null, null, null, null, { f: "=E13", style: "subVal" }, null, null, "不随规模浮动"],
  [null, { v: "其中：可变费用", style: "subLbl" }, null, null, null, null, { f: "=F13", style: "subVal" }, null, null, "随中心/账号/表单/例数浮动"],
  [null, { v: "不含税金额", style: "subLbl" }, null, null, null, null, { f: "=G15/1.06", style: "money2" }, null, null, "按6%增值税价税分离"],
  [null, { v: "增值税额（6%）", style: "subLbl" }, null, null, null, null, { f: "=G15-G18", style: "money2" }, null, null, "可开具6%增值税专用发票"],
  [{ v: "四、需确认关键参数（确认后可直接修改上方假设或各分表单价与勾选）", style: "sec" }, null, null, null, null, null, null, null, null, null],
  ["序号", "需确认参数", null, "当前假设", null, "影响与调价说明", null, null, null, null].map((h) => ({ v: h, style: "th" })),
  ...params.map((p, i) => [i + 1, { v: p[0], style: "wrap" }, null, { v: p[1], style: "wrap" }, null, { v: p[2], style: "wrap" }, null, null, null, null]),
  [{ v: "不含：医院院内系统改造与授权费、量表/医学字典版权费、短信与流量通道费、药品包装物流、第三方独立审计、现场差旅食宿；如需可在对应系统分表勾选选配项或按实结算。", style: "note" }, null, null, null, null, null, null, null, null, null],
];

const sumRowHeights = { "1": 30, "2": 24, "3": 22, "4": 26, "5": 26, "6": 22, "7": 28, "14": 22, "20": 22, "21": 24, "32": 40 };
for (let r = 8; r <= 13; r++) sumRowHeights[r] = 24;
for (let r = 22; r <= 31; r++) sumRowHeights[r] = 26;

const sumSheet = {
  name: "报价汇总",
  rows: sumRows,
  styles: STYLES,
  merges: [
    "A1:J1", "A2:J2", "A3:J3", "A6:J6", "A14:J14", "A20:J20",
    "G7:J7", ...Array.from({ length: 6 }, (_, i) => `G${8 + i}:J${8 + i}`),
    "B15:F15", "B16:F16", "B17:F17", "B18:F18", "B19:F19",
    "B21:C21", "D21:E21", "F21:J21",
    ...params.flatMap((_, i) => {
      const r = 22 + i;
      return [`B${r}:C${r}`, `D${r}:E${r}`, `F${r}:J${r}`];
    }),
    "A32:J32",
  ],
  styleRanges: [
    { range: "B8:B13", style: "money" },
    { range: "C8:C13", style: "pct" },
    { range: "D8:D13", style: "ctr" },
    { range: "E8:F13", style: "money" },
    { range: "A23:A31", style: "ctr" },
  ],
  freeze: { rows: 7, cols: 1 },
  columns: { A: 15, B: 15, C: 13, D: 26, E: 15, F: 15, G: 16, H: 14, I: 16, J: 26 },
  rowHeights: sumRowHeights,
};

export default {
  sheets: [sumSheet, ...sysSheets],
};
