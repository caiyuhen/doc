// EDC / ePro / IWRS / CTMS 租用服务报价拆分表 —— 声明式建表规格
const STYLES = {
  title:    { bold: true, size: 15, color: "#1F3864", fill: "#D9E2F3", align: "center", valign: "center" },
  subtitle: { size: 10, color: "#44546A", fill: "#F2F5FB", align: "center", valign: "center" },
  sec:      { bold: true, size: 11, color: "#FFFFFF", fill: "#2F5597", align: "left", valign: "center" },
  th:       { bold: true, color: "#FFFFFF", fill: "#4472C4", align: "center", valign: "center", wrap: true, border: "thin" },
  td:       { size: 10, valign: "center", border: "thin" },
  lbl:      { fill: "#F2F2F2", bold: true, color: "#1F3864", align: "left", valign: "center", border: "thin", wrap: true },
  input:    { fill: "#D9E2F3", bold: true, color: "#1F3864", align: "center", valign: "center", format: "#,##0", border: "thin" },
  inputPct: { fill: "#D9E2F3", bold: true, color: "#1F3864", align: "center", valign: "center", format: "0.0%", border: "thin" },
  legend:   { size: 10, color: "#44546A", fill: "#F7F9FD", align: "left", valign: "center", wrap: true, border: "thin" },
  num:      { align: "right", format: "#,##0" },
  ctr:      { align: "center" },
  wrap:     { align: "left", wrap: true, valign: "center" },
  money:    { align: "right", format: "¥#,##0" },
  money2:   { align: "right", format: "¥#,##0.00" },
  pct:      { align: "right", format: "0.0%" },
  subLbl:   { bold: true, fill: "#D9E2F3", color: "#1F3864", align: "left", valign: "center", border: "thin" },
  subVal:   { bold: true, fill: "#D9E2F3", color: "#1F3864", align: "right", format: "¥#,##0", border: "thin" },
  totalLbl: { bold: true, fill: "#2F5597", color: "#FFFFFF", align: "left", valign: "center", border: "thin" },
  totalVal: { bold: true, fill: "#2F5597", color: "#FFFFFF", align: "right", format: "¥#,##0", border: "thin" },
  note:     { italic: true, size: 9, color: "#595959", align: "left", valign: "center", wrap: true },
  warn:     { fill: "#FFF2CC", color: "#9C6500" },
  ok:       { fill: "#E2EFDA", color: "#375623" },
};

// 基准假设引用（报价总表）
const A = {
  months: "D4", projects: "G4", sites: "J4", edcUsers: "D5", ctmsUsers: "G5",
  subjects: "J5", crf: "D6", scales: "G6", rules: "J6", domains: "D7",
  mustIf: "G7", audits: "J7", vat: "D8", hisIf: "G8", thirdIf: "J8",
};

const CAT = {
  rent: "系统平台租用",
  impl: "实施配置",
  train: "培训",
  om: "运维支持",
  iface: "接口集成",
  data: "数据管理与合规支持",
};

const P = {
  edcBase: "'报价总表'!$J$11", edcSite: "'报价总表'!$J$12", edcUser: "'报价总表'!$J$13", edcCrf: "'报价总表'!$J$14",
  eproBase: "'报价总表'!$J$15", eproSubj: "'报价总表'!$J$16", eproScale: "'报价总表'!$J$17",
  iwrsBase: "'报价总表'!$J$18", iwrsSite: "'报价总表'!$J$19", iwrsRand: "'报价总表'!$J$20",
  ctmsBase: "'报价总表'!$J$21", ctmsUser: "'报价总表'!$J$22", ctmsProj: "'报价总表'!$J$23",
  sso: "'报价总表'!$J$24",
  kickoff: "'报价总表'!$J$25", edcBuild: "'报价总表'!$J$26", edcRule: "'报价总表'!$J$27",
  eproBuild: "'报价总表'!$J$28", iwrsBuild: "'报价总表'!$J$29", ctmsBuild: "'报价总表'!$J$30",
  uat: "'报价总表'!$J$31", migrate: "'报价总表'!$J$32", i18n: "'报价总表'!$J$33",
  adminTrain: "'报价总表'!$J$34", siteTrain: "'报价总表'!$J$35", sponsorTrain: "'报价总表'!$J$36",
  docs: "'报价总表'!$J$37", onsiteTrain: "'报价总表'!$J$38",
  omBase: "'报价总表'!$J$39", om247: "'报价总表'!$J$40", csm: "'报价总表'!$J$41",
  dedicated: "'报价总表'!$J$42", onsiteDay: "'报价总表'!$J$43",
  ifEdcIwrs: "'报价总表'!$J$44", ifEproEdc: "'报价总表'!$J$45", ifCtmsEdc: "'报价总表'!$J$46",
  ifHis: "'报价总表'!$J$47", ifThird: "'报价总表'!$J$48", ifSso: "'报价总表'!$J$49", ifChange: "'报价总表'!$J$50",
  dmp: "'报价总表'!$J$51", cdisc: "'报价总表'!$J$52", csv: "'报价总表'!$J$53",
  audit: "'报价总表'!$J$54", archive: "'报价总表'!$J$55", coding: "'报价总表'!$J$56",
  privacy: "'报价总表'!$J$57", customRpt: "'报价总表'!$J$58",
};

const items = [
  // 一、系统平台租用
  { cat: CAT.rent, sys: "EDC", name: "EDC平台基础租用费", basis: "按系统/租用周期固定计收；含权限体系、稽查轨迹、电子签名、CRF版本管理", fix: "固定", nec: "必要", unit: "套·年", qty: 1, price: 60000, inc: "是", timing: "合同生效起按年", scope: "含≤1项目、≤5中心、≤30命名账号、≤10张CRF基础额度；超出按增量项计收" },
  { cat: CAT.rent, sys: "EDC", name: "EDC中心扩容费", basis: "超出基础额度的活跃中心数 × 租用月数", fix: "可变", nec: "必要", unit: "中心·月", qty: `=MAX(0,${A.sites}-5)*${A.months}`, price: 400, inc: "是", timing: "按月计、按年结算", scope: "含中心独立权限、数据隔离、访视进度与中心级报表" },
  { cat: CAT.rent, sys: "EDC", name: "EDC用户账号增补费", basis: "超出基础额度的命名账号数 × 租用月数", fix: "可变", nec: "必要", unit: "账号·月", qty: `=MAX(0,${A.edcUsers}-30)*${A.months}`, price: 60, inc: "是", timing: "按月计、按年结算", scope: "含PI/Sub-I/CRA/CRC/DM/PM等命名账号；同账号并发登录不另收费" },
  { cat: CAT.rent, sys: "EDC", name: "EDC表单规模增补费", basis: "超出基础额度的CRF表单数 × 租用月数", fix: "可变", nec: "必要", unit: "表单·月", qty: `=MAX(0,${A.crf}-10)*${A.months}`, price: 100, inc: "是", timing: "按月计、按年结算", scope: "按每表单≤30字段计；超复杂表单配置按实施人天另计" },
  { cat: CAT.rent, sys: "ePro", name: "ePro平台基础租用费", basis: "按系统/租用周期固定计收；含患者端小程序/APP、量表引擎、提醒推送、研究者端Web", fix: "固定", nec: "必要", unit: "套·年", qty: 1, price: 36000, inc: "是", timing: "合同生效起按年", scope: "含≤3套量表、≤10中心研究者端访问；不含短信/流量等第三方通道费" },
  { cat: CAT.rent, sys: "ePro", name: "ePro受试者激活费", basis: "按累计激活（首次登录或首次填报）受试者例数一次性计收，含12个月在组使用期", fix: "可变", nec: "必要", unit: "例", qty: `=${A.subjects}`, price: 180, inc: "是", timing: "按激活月结算", scope: "超12个月在组按¥15/例·月续计；脱落/退出不退费" },
  { cat: CAT.rent, sys: "ePro", name: "ePro量表增补费", basis: "超出基础额度的量表套数 × 租用月数", fix: "可变", nec: "必要", unit: "套·月", qty: `=MAX(0,${A.scales}-3)*${A.months}`, price: 500, inc: "是", timing: "按月计、按年结算", scope: "含量表电子化、跳题逻辑、分值计算与版本留痕" },
  { cat: CAT.rent, sys: "IWRS", name: "IWRS平台基础租用费", basis: "按系统/租用周期固定计收；含随机化、盲态管理、药品库存与补货、预警", fix: "固定", nec: "必要", unit: "套·年", qty: 1, price: 48000, inc: "是", timing: "合同生效起按年", scope: "含≤1项目、≤5中心、≤2种药品/2组治疗；含紧急破盲留痕" },
  { cat: CAT.rent, sys: "IWRS", name: "IWRS中心使用费", basis: "活跃中心数 × 租用月数", fix: "可变", nec: "必要", unit: "中心·月", qty: `=${A.sites}*${A.months}`, price: 500, inc: "是", timing: "按月计、按年结算", scope: "含中心药物管理、库存盘点、补货申请、温度与效期预警" },
  { cat: CAT.rent, sys: "IWRS", name: "IWRS受试者随机化费", basis: "按完成随机分组的受试者例数一次性计收", fix: "可变", nec: "必要", unit: "例", qty: `=${A.subjects}`, price: 120, inc: "是", timing: "按实际随机月结算", scope: "含分层/区组随机、药物编号分配；不含药品包装与物流" },
  { cat: CAT.rent, sys: "CTMS", name: "CTMS平台基础租用费", basis: "按系统/租用周期固定计收；含项目管理、中心管理、监查任务、预算费用、文档与报表", fix: "固定", nec: "必要", unit: "套·年", qty: 1, price: 60000, inc: "是", timing: "合同生效起按年", scope: "含≤1项目、≤10命名账号；标准功能模块全开" },
  { cat: CAT.rent, sys: "CTMS", name: "CTMS用户账号费", basis: "命名账号数 × 租用月数", fix: "可变", nec: "必要", unit: "账号·月", qty: `=${A.ctmsUsers}*${A.months}`, price: 120, inc: "是", timing: "按月计、按年结算", scope: "含申办方/CRO/PM/CRA/财务等角色账号与审批权限" },
  { cat: CAT.rent, sys: "CTMS", name: "CTMS多项目扩容费", basis: "超出基础额度的项目数 × 租用月数", fix: "可变", nec: "必要", unit: "项目·月", qty: `=MAX(0,${A.projects}-1)*${A.months}`, price: 2000, inc: "是", timing: "按月计、按年结算", scope: "单项目独立预算、中心、人员与权限隔离" },
  { cat: CAT.rent, sys: "跨平台", name: "四系统统一门户与单点登录(SSO)", basis: "按项目固定计收，含统一入口、角色映射、统一待办", fix: "固定", nec: "可选", unit: "项", qty: 1, price: 25000, inc: "否", timing: "实施完成前", scope: "建议多角色用户启用；不含企业AD/企微/钉钉身份源对接（另计）" },

  // 二、实施配置
  { cat: CAT.impl, sys: "跨平台", name: "项目启动与需求蓝图", basis: "固定，含URS调研、方案/流程契合度评估、实施方案与上线计划", fix: "固定", nec: "必要", unit: "项", qty: 1, price: 15000, inc: "是", timing: "合同签订后", scope: "输出《需求规格说明书》《实施方案》《风险与依赖清单》" },
  { cat: CAT.impl, sys: "EDC", name: "EDC建库与CRF表单配置", basis: "按CRF表单张数计收，含访视计划、字段、格式、必填与范围核查", fix: "可变", nec: "必要", unit: "张", qty: `=${A.crf}`, price: 2200, inc: "是", timing: "建库阶段", scope: "单表单≤30字段；复杂表单/自定义脚本按¥2,500/人天另计" },
  { cat: CAT.impl, sys: "EDC", name: "EDC逻辑核查规则配置", basis: "按有效核查规则条数计收，含跨访视/跨表单核查、自定义校验", fix: "可变", nec: "必要", unit: "条", qty: `=${A.rules}`, price: 120, inc: "是", timing: "建库阶段", scope: "含规则清单、测试脚本与核查验证记录" },
  { cat: CAT.impl, sys: "ePro", name: "ePro量表配置与患者端适配", basis: "按量表套数计收，含问卷电子化、跳题/计分、多端适配、通知模板", fix: "可变", nec: "必要", unit: "套", qty: `=${A.scales}`, price: 6000, inc: "是", timing: "建库阶段", scope: "含患者端品牌化（Logo/配色）与依从性提醒规则" },
  { cat: CAT.impl, sys: "IWRS", name: "IWRS随机方案与药品配置", basis: "按项目固定计收，含随机表、药物编码、库存/补货阈值、紧急破盲流程", fix: "固定", nec: "必要", unit: "项", qty: 1, price: 25000, inc: "是", timing: "建库阶段", scope: "含≤2种药品/2组治疗；每增1种药品加收¥6,000" },
  { cat: CAT.impl, sys: "CTMS", name: "CTMS流程与工作流配置", basis: "按项目固定计收，含主数据、监查计划、审批流、预算科目与报表", fix: "固定", nec: "必要", unit: "项", qty: 1, price: 20000, inc: "是", timing: "建库阶段", scope: "含标准报表模板与角色权限矩阵" },
  { cat: CAT.impl, sys: "跨平台", name: "系统集成联调与UAT支持", basis: "固定，含联调环境、测试用例、缺陷跟踪、上线切换清单", fix: "固定", nec: "必要", unit: "项", qty: 1, price: 18000, inc: "是", timing: "上线前", scope: "含2轮UAT与Go/No-Go上线评审支持" },
  { cat: CAT.impl, sys: "跨平台", name: "历史数据迁移与导入", basis: "按迁移批次计收，含数据清洗、字段映射与一致性校验", fix: "固定", nec: "可选", unit: "项", qty: 1, price: 15000, inc: "否", timing: "按实际发生", scope: "单批次≤5万条；超出按¥2,500/人天" },
  { cat: CAT.impl, sys: "跨平台", name: "多语言/本地化配置", basis: "按新增语种计收，含界面、量表与提示语翻译配置", fix: "固定", nec: "可选", unit: "语种", qty: 1, price: 12000, inc: "否", timing: "按实际发生", scope: "默认中文简体；英文及其他语种另计，翻译稿由客户提供或另行计价" },

  // 三、培训
  { cat: CAT.train, sys: "跨平台", name: "系统管理员培训", basis: "固定，含2场线上直播（各3小时）、管理员手册与考核", fix: "固定", nec: "必要", unit: "项", qty: 1, price: 6000, inc: "是", timing: "上线前", scope: "面向申办方/CRO系统管理员" },
  { cat: CAT.train, sys: "跨平台", name: "研究中心/CRC使用培训", basis: "按中心数计收，含线上培训、中心操作卡、签到与考核记录", fix: "可变", nec: "必要", unit: "中心", qty: `=${A.sites}`, price: 1500, inc: "是", timing: "中心启动前", scope: "按中心交付培训记录，可作为GCP培训档案" },
  { cat: CAT.train, sys: "跨平台", name: "申办方/CRO项目团队培训", basis: "固定，含1场线上培训与答疑", fix: "固定", nec: "必要", unit: "场", qty: 1, price: 5000, inc: "是", timing: "上线前", scope: "面向PM/CRA/DM/统计与医学团队" },
  { cat: CAT.train, sys: "跨平台", name: "操作手册与培训资料包", basis: "固定，含四系统SOP模板、快速指南、录播视频", fix: "固定", nec: "必要", unit: "套", qty: 1, price: 8000, inc: "是", timing: "上线前", scope: "交付可编辑电子版，支持按项目SOP改写" },
  { cat: CAT.train, sys: "跨平台", name: "现场集中培训", basis: "按场次计收，1天现场授课与实操答疑", fix: "固定", nec: "可选", unit: "场", qty: 1, price: 20000, inc: "否", timing: "按实际发生", scope: "讲师差旅、场地与食宿按实报销" },

  // 四、运维支持
  { cat: CAT.om, sys: "跨平台", name: "基础运维与技术支持（5×8）", basis: "按租用周期计收；工单响应≤4工作小时，含版本升级、备份、监控、安全补丁", fix: "固定", nec: "必要", unit: "年", qty: `=${A.months}/12`, price: 36000, inc: "是", timing: "服务期内按年", scope: "工作日8小时；不含7×24值守、现场支持与定制开发" },
  { cat: CAT.om, sys: "跨平台", name: "7×24应急值守与SLA升级", basis: "按租用周期计收；P1故障≤30分钟响应、≤4小时给出恢复方案", fix: "固定", nec: "可选", unit: "年", qty: `=${A.months}/12`, price: 48000, inc: "否", timing: "服务期内按年", scope: "适合夜间随机/急诊录入等关键业务场景" },
  { cat: CAT.om, sys: "跨平台", name: "专属客户成功经理(CSM)", basis: "按租用周期计收，含季度业务回顾、使用度分析、流程优化建议", fix: "固定", nec: "可选", unit: "年", qty: `=${A.months}/12`, price: 24000, inc: "否", timing: "服务期内按年", scope: "提供月度运营简报与季度回顾会议" },
  { cat: CAT.om, sys: "跨平台", name: "专属实例/独立部署托管运维", basis: "按租用周期计收，含独立资源、专属备份策略、网络隔离与合规巡检", fix: "固定", nec: "可选", unit: "年", qty: `=${A.months}/12`, price: 60000, inc: "否", timing: "服务期内按年", scope: "SaaS标准版已含逻辑隔离；如需物理隔离/专属域名启用本项" },
  { cat: CAT.om, sys: "跨平台", name: "现场驻场支持", basis: "按人天计收，含中心启动会/入组高峰期现场保障", fix: "可变", nec: "可选", unit: "人天", qty: 5, price: 2500, inc: "否", timing: "按实际发生", scope: "差旅与食宿按实报销" },

  // 五、接口集成
  { cat: CAT.iface, sys: "跨平台", name: "EDC↔IWRS随机与药品数据接口", basis: "按接口计收，含随机信息与药物编号/库存双向同步", fix: "固定", nec: "必要", unit: "个", qty: 1, price: 18000, inc: "是", timing: "建库联调阶段", scope: "基于REST/API标准协议，含接口文档与联调记录" },
  { cat: CAT.iface, sys: "跨平台", name: "ePro↔EDC患者数据回传接口", basis: "按接口计收，含量表数据、填报时间与依从性状态写入EDC", fix: "固定", nec: "必要", unit: "个", qty: 1, price: 18000, inc: "是", timing: "建库联调阶段", scope: "含幂等与失败重传机制" },
  { cat: CAT.iface, sys: "跨平台", name: "CTMS↔EDC主数据同步接口", basis: "按接口计收，含项目/中心/人员主数据下发与监查状态回传", fix: "固定", nec: "必要", unit: "个", qty: 1, price: 15000, inc: "是", timing: "建库联调阶段", scope: "含主数据映射表与同步日志" },
  { cat: CAT.iface, sys: "跨平台", name: "医院HIS/EMR/LIS数据采集接口", basis: "按接口计收，含院内数据抽取、脱敏与映射", fix: "可变", nec: "可选", unit: "个", qty: `=${A.hisIf}`, price: 25000, inc: "否", timing: "按实际发生", scope: "需医院信息科配合；不含院内改造及接口授权费" },
  { cat: CAT.iface, sys: "跨平台", name: "第三方系统接口(PV/eTMF/中心实验室等)", basis: "按接口计收，含协议适配、映射与联调", fix: "可变", nec: "可选", unit: "个", qty: `=${A.thirdIf}`, price: 20000, inc: "否", timing: "按实际发生", scope: "按对方系统文档齐备为前提" },
  { cat: CAT.iface, sys: "跨平台", name: "企业身份与消息集成(AD/企微/钉钉)", basis: "按系统计收，含单点登录与待办消息推送", fix: "固定", nec: "可选", unit: "项", qty: 1, price: 12000, inc: "否", timing: "按实际发生", scope: "需企业提供身份源与消息应用凭证" },
  { cat: CAT.iface, sys: "跨平台", name: "接口变更与新增开发", basis: "按人天计收，含需求变更后的字段/协议调整", fix: "可变", nec: "可选", unit: "人天", qty: 10, price: 2500, inc: "否", timing: "按变更单", scope: "按双方确认的变更单执行" },

  // 六、数据管理与合规支持
  { cat: CAT.data, sys: "跨平台", name: "DMP/DVP模板与数据管理支持", basis: "固定，含DMP/DVP模板、核查配置协助、2次数据审核会(DRM)支持", fix: "固定", nec: "必要", unit: "项", qty: 1, price: 18000, inc: "是", timing: "建库至锁库", scope: "数据审核与医学判断由申办方/DM负责，平台方提供技术与模板支持" },
  { cat: CAT.data, sys: "跨平台", name: "CDISC SDTM/ADaM映射与导出配置", basis: "按导出域数计收，含变量映射、导出验证与映射文档", fix: "可变", nec: "必要", unit: "域", qty: `=${A.domains}`, price: 4000, inc: "是", timing: "建库/锁库阶段", scope: "含Define.xml基础模板与CSV/CDISC格式导出" },
  { cat: CAT.data, sys: "跨平台", name: "21 CFR Part 11 / GCP合规验证文档包", basis: "固定，含CSV评估、IQ/OQ/PQ、审计追踪与电子签名验证报告、SOP模板", fix: "固定", nec: "必要", unit: "套", qty: 1, price: 30000, inc: "是", timing: "上线前", scope: "面向NMPA/FDA核查准备；第三方独立审计另计" },
  { cat: CAT.data, sys: "跨平台", name: "稽查/核查陪审与数据答疑支持", basis: "按次计收，含稽查前准备、数据导出、现场/远程答疑与CAPA协助", fix: "可变", nec: "必要", unit: "次", qty: `=${A.audits}`, price: 12000, inc: "是", timing: "按实际发生", scope: "基准预留2次；超出按同单价结算" },
  { cat: CAT.data, sys: "跨平台", name: "数据备份、归档与锁库交付", basis: "固定，含备份策略、锁库后数据包与稽查轨迹交付", fix: "固定", nec: "必要", unit: "项", qty: 1, price: 12000, inc: "是", timing: "锁库/项目结束", scope: "交付CSV与CDISC数据包；长期冷归档另议" },
  { cat: CAT.data, sys: "跨平台", name: "医学编码(MedDRA/WHODrug)字典配置", basis: "固定，含字典版本导入、编码映射与维护培训", fix: "固定", nec: "可选", unit: "项", qty: 1, price: 15000, inc: "否", timing: "按实际发生", scope: "字典授权费由客户另行向版权方购买" },
  { cat: CAT.data, sys: "跨平台", name: "个人信息保护与隐私合规评估", basis: "固定，含数据分类分级、脱敏规则、跨境传输评估协助", fix: "固定", nec: "可选", unit: "项", qty: 1, price: 18000, inc: "否", timing: "按实际发生", scope: "涉及GDPR/《个人信息保护法》或数据出境时建议启用" },
  { cat: CAT.data, sys: "跨平台", name: "定制报表与数据抽取开发", basis: "按人天计收，含统计报表、自定义导出与仪表盘", fix: "可变", nec: "可选", unit: "人天", qty: 10, price: 2500, inc: "否", timing: "按需求单", scope: "标准报表已包含在平台租用内" },
];

const Q = (v) => typeof v === "string" ? { f: v } : v;
const dataRows = items.map((it, i) => {
  const r = 11 + i;
  return [
    i + 1, it.cat, it.sys, it.name, it.basis, it.fix, it.nec, it.unit,
    Q(it.qty), it.price, { f: `=I${r}*J${r}` }, it.inc, it.timing, it.scope,
  ];
});

const mainRows = [
  [{ v: "EDC / ePro / IWRS / CTMS 系统租用服务报价拆分表", style: "title" }, null, null, null, null, null, null, null, null, null, null, null, null, null],
  [{ v: "基准情景：12个月 · 1项目 · 10中心 · 300受试者 | 币种：人民币含税（增值税6%）| 部署：SaaS标准多租户 | 报价有效期：30天", style: "subtitle" }, null, null, null, null, null, null, null, null, null, null, null, null, null],
  [{ v: "一、基准规模与计费假设（浅蓝色单元格可编辑，修改后数量、小计与总价自动联动）", style: "sec" }, null, null, null, null, null, null, null, null, null, null, null, null, null],
  [null, { v: "租用周期(月)", style: "lbl" }, null, { v: 12, style: "input" }, { v: "项目数(个)", style: "lbl" }, null, { v: 1, style: "input" }, { v: "中心数(家)", style: "lbl" }, null, { v: 10, style: "input" }, null, null, null, null],
  [null, { v: "EDC命名账号(个)", style: "lbl" }, null, { v: 60, style: "input" }, { v: "CTMS命名账号(个)", style: "lbl" }, null, { v: 30, style: "input" }, { v: "累计激活受试者(例)", style: "lbl" }, null, { v: 300, style: "input" }, null, null, null, null],
  [null, { v: "CRF表单(张)", style: "lbl" }, null, { v: 20, style: "input" }, { v: "ePro量表(套)", style: "lbl" }, null, { v: 3, style: "input" }, { v: "逻辑核查规则(条)", style: "lbl" }, null, { v: 150, style: "input" }, null, null, null, null],
  [null, { v: "CDISC导出域(个)", style: "lbl" }, null, { v: 10, style: "input" }, { v: "必要接口(个)", style: "lbl" }, null, { v: 3, style: "input" }, { v: "稽查/核查支持(次)", style: "lbl" }, null, { v: 2, style: "input" }, null, null, null, null],
  [null, { v: "增值税率", style: "lbl" }, null, { v: 0.06, style: "inputPct" }, { v: "HIS/LIS接口(可选,个)", style: "lbl" }, null, { v: 3, style: "input" }, { v: "第三方接口(可选,个)", style: "lbl" }, null, { v: 2, style: "input" }, null, null, null, null],
  [{ v: "二、报价科目明细（48项；固定/可变与必要/可选见对应列）", style: "sec" }, null, null, null, null, null, null, null, null, null, null, null, null, null],
  ["序号", "一级分类", "系统模块", "报价科目", "计费口径", "费用属性", "必要性", "计费单位", "数量假设", "单价(元,含税)", "小计(元,含税)", "计入基准", "计费时点/周期", "服务范围与边界说明"].map((h) => ({ v: h, style: "th" })),
  ...dataRows,
  [{ v: "三、报价汇总（公式联动，请勿手工覆盖）", style: "sec" }, null, null, null, null, null, null, null, null, null, null, null, null, null],
  [null, { v: "基准报价合计（必要项，含税）", style: "totalLbl" }, null, null, null, null, null, null, null, null, { f: "=SUMIF($L$11:$L$58,\"是\",$K$11:$K$58)", style: "totalVal" }, null, null, null],
  [null, { v: "其中：固定费用", style: "subLbl" }, null, null, null, null, null, null, null, null, { f: "=SUMIFS($K$11:$K$58,$L$11:$L$58,\"是\",$F$11:$F$58,\"固定\")", style: "subVal" }, null, null, null],
  [null, { v: "其中：可变费用", style: "subLbl" }, null, null, null, null, null, null, null, null, { f: "=SUMIFS($K$11:$K$58,$L$11:$L$58,\"是\",$F$11:$F$58,\"可变\")", style: "subVal" }, null, null, null],
  [null, { v: "可选项合计（全部选配，含税）", style: "subLbl" }, null, null, null, null, null, null, null, null, { f: "=SUMIF($L$11:$L$58,\"否\",$K$11:$K$58)", style: "subVal" }, null, null, null],
  [null, { v: "含全部可选项总价（含税）", style: "totalLbl" }, null, null, null, null, null, null, null, null, { f: "=K60+K63", style: "totalVal" }, null, null, null],
  [null, { v: "基准报价不含税金额", style: "td" }, null, null, null, null, null, null, null, null, { f: "=K60/(1+$D$8)", style: "money2" }, null, null, "按6%增值税价税分离"],
  [null, { v: "基准报价增值税额", style: "td" }, null, null, null, null, null, null, null, null, { f: "=K60-K65", style: "money2" }, null, null, "可开具6%增值税专用发票"],
  [{ v: "按费用类别拆分（基准必要项，含税）", style: "sec" }, null, null, null, null, null, null, null, null, null, null, null, null, null],
  ["费用类别", "基准金额(含税/元)", "占基准比", "可选项金额(含税/元)", "构成说明", null, null, null, null, null, null, null, null, null].map((h) => ({ v: h, style: "th" })),
  ...[CAT.rent, CAT.impl, CAT.train, CAT.om, CAT.iface, CAT.data].map((c, i) => {
    const r = 69 + i;
    const desc = ["固定基础费 + 按中心/账号/表单/例数计费", "一次性：固定配置 + 按表单/规则/量表计费", "一次性：固定培训 + 按中心计费", "按年固定（5×8基础运维）", "一次性：按接口数计费", "一次性/按次：按域数与次数计费"][i];
    return [
      { v: c, style: "subLbl" },
      { f: `=SUMIFS($K$11:$K$58,$B$11:$B$58,$A${r},$L$11:$L$58,"是")`, style: "money" },
      { f: `=IF(OR($K$60="",$K$60=0),"",B${r}/$K$60)`, style: "pct" },
      { f: `=SUMIFS($K$11:$K$58,$B$11:$B$58,$A${r},$L$11:$L$58,"否")`, style: "money" },
      { v: desc, style: "wrap" }, null, null, null, null, null, null, null, null, null,
    ];
  }),
  [{ v: "合计", style: "totalLbl" }, { f: "=SUM(B69:B74)", style: "totalVal" }, { f: "=IF(OR($K$60=\"\",$K$60=0),\"\",B75/$K$60)", style: "pct" }, { f: "=SUM(D69:D74)", style: "totalVal" }, null, null, null, null, null, null, null, null, null, null],
  [{ v: "注：①全部单价均为含税价（增值税6%）；②「计入基准=否」的科目为可选项，不纳入基准总价；③修改浅蓝色假设单元格后，数量、小计与汇总自动重算；④未列明的规模与服务范围见「待确认关键参数」，大写金额以双方签署版为准。", style: "note" }, null, null, null, null, null, null, null, null, null, null, null, null, null],
];

const mainSheet = {
  name: "报价总表",
  rows: mainRows,
  styles: STYLES,
  merges: [
    "A1:N1", "A2:N2", "A3:N3", "A9:N9", "A59:N59", "A67:N67", "A76:N76",
    "B4:C4", "E4:F4", "H4:I4", "K4:N8",
    "B5:C5", "E5:F5", "H5:I5", "B6:C6", "E6:F6", "H6:I6",
    "B7:C7", "E7:F7", "H7:I7", "B8:C8", "E8:F8", "H8:I8",
    "B60:J60", "B61:J61", "B62:J62", "B63:J63", "B64:J64", "B65:J65", "B66:J66",
    "E68:N68", "E69:N69", "E70:N70", "E71:N71", "E72:N72", "E73:N73", "E74:N74", "E75:N75",
  ],
  styleRanges: [
    { range: "A11:A58", style: "ctr" },
    { range: "B11:E58", style: "wrap" },
    { range: "F11:H58", style: "ctr" },
    { range: "I11:I58", style: "num" },
    { range: "J11:K58", style: "money" },
    { range: "L11:L58", style: "ctr" },
    { range: "M11:N58", style: "wrap" },
    { range: "B68:D68", style: "th" },
    { range: "C69:C75", style: "pct" },
  ],
  freeze: { rows: 10, cols: 2 },
  filter: "A10:N58",
  columns: {
    A: 7, B: 15, C: 11, D: 28, E: 42, F: 10, G: 9, H: 11,
    I: 11, J: 14, K: 15, L: 10, M: 18, N: 44,
  },
  rowHeights: { "1": 30, "2": 24, "3": 22, "9": 22, "10": 30, "59": 22, "67": 22, "68": 24, "76": 34 },
  conditionalFormats: [
    { range: "G11:G58", op: "==", value: "必要", style: { fill: "#E2EFDA", color: "#375623" } },
    { range: "G11:G58", op: "==", value: "可选", style: { fill: "#FFF2CC", color: "#9C6500" } },
  ],
};

// Sheet 2：系统维度汇总
const sysNames = ["EDC", "ePro", "IWRS", "CTMS", "跨平台"];
const catHeaders = [CAT.rent, CAT.impl, CAT.train, CAT.om, CAT.iface, CAT.data];
const sumRows = [
  [{ v: "按系统模块 × 费用类别交叉汇总（基准必要项与可选项，含税/元）", style: "title" }, null, null, null, null, null, null, null, null, null, null],
  [{ v: "数据全部引用「报价总表」实时计算；「跨平台」为四系统共享的平台级费用与公共交付", style: "subtitle" }, null, null, null, null, null, null, null, null, null, null],
  [{ v: "一、系统 × 费用类别矩阵", style: "sec" }, null, null, null, null, null, null, null, null, null, null],
  ["系统模块", ...catHeaders, "基准合计", "可选项合计", "总计", "基准占比"].map((h) => ({ v: h, style: "th" })),
  ...sysNames.map((s, i) => {
    const r = 5 + i;
    const cols = catHeaders.map((_, j) => {
      const cl = String.fromCharCode(66 + j);
      return { f: `=SUMIFS('报价总表'!$K$11:$K$58,'报价总表'!$C$11:$C$58,$A${r},'报价总表'!$B$11:$B$58,${cl}$4,'报价总表'!$L$11:$L$58,"是")` };
    });
    return [
      { v: s, style: "subLbl" }, ...cols,
      { f: `=SUM(B${r}:G${r})` },
      { f: `=SUMIFS('报价总表'!$K$11:$K$58,'报价总表'!$C$11:$C$58,$A${r},'报价总表'!$L$11:$L$58,"否")` },
      { f: `=H${r}+I${r}` },
      { f: `=IF(OR($H$10="",$H$10=0),"",H${r}/$H$10)`, style: "pct" },
    ];
  }),
  [{ v: "合计", style: "totalLbl" },
    ...Array.from({ length: 6 }, (_, j) => ({ f: `=SUM(${String.fromCharCode(66 + j)}5:${String.fromCharCode(66 + j)}9)`, style: "totalVal" })),
    { f: "=SUM(H5:H9)", style: "totalVal" }, { f: "=SUM(I5:I9)", style: "totalVal" },
    { f: "=SUM(J5:J9)", style: "totalVal" },
    { f: "=IF(OR(H10=\"\",H10=0),\"\",SUM(K5:K9))", style: "pct" }],
  [{ v: "二、按费用属性与必要性拆分（含税/元）", style: "sec" }, null, null, null, null, null, null, null, null, null, null],
  ["费用属性", "基准必要项", "可选项", "合计", "占基准必要项比", "说明", null, null, null, null, null].map((h) => ({ v: h, style: "th" })),
  ...["固定", "可变"].map((t, i) => {
    const r = 13 + i;
    return [
      { v: t, style: "subLbl" },
      { f: `=SUMIFS('报价总表'!$K$11:$K$58,'报价总表'!$L$11:$L$58,"是",'报价总表'!$F$11:$F$58,$A${r})` },
      { f: `=SUMIFS('报价总表'!$K$11:$K$58,'报价总表'!$L$11:$L$58,"否",'报价总表'!$F$11:$F$58,$A${r})` },
      { f: `=B${r}+C${r}` },
      { f: `=IF(OR($B$15="",$B$15=0),"",B${r}/$B$15)`, style: "pct" },
      { v: t === "固定" ? "平台基础费、一次性配置/培训/联调/合规包及按年运维" : "随中心数、账号数、表单数、例数、接口数、次数浮动", style: "wrap" },
      null, null, null, null, null,
    ];
  }),
  [{ v: "合计", style: "totalLbl" }, { f: "=SUM(B13:B14)", style: "totalVal" }, { f: "=SUM(C13:C14)", style: "totalVal" },
    { f: "=SUM(D13:D14)", style: "totalVal" },
    { f: "=IF(OR(B15=\"\",B15=0),\"\",SUM(E13:E14))", style: "pct" },
    null, null, null, null, null],
];

const sumSheet = {
  name: "系统维度汇总",
  rows: sumRows,
  styles: STYLES,
  merges: ["A1:K1", "A2:K2", "A3:K3", "A11:K11", "F13:K13", "F14:K14", "F15:K15"],
  styleRanges: [
    { range: "B5:J10", style: "money" },
    { range: "K5:K10", style: "pct" },
    { range: "B13:D15", style: "money" },
    { range: "F4:K4", style: "th" },
  ],
  freeze: { rows: 4, cols: 1 },
  columns: { A: 16, B: 16, C: 14, D: 14, E: 14, F: 14, G: 18, H: 15, I: 15, J: 15, K: 12 },
  rowHeights: { "1": 30, "2": 22, "3": 22, "4": 30, "12": 22, "13": 24 },
  charts: [
    { type: "stackedColumn", data: "A4:G9", at: "A20", title: "各系统基准费用构成（含税/元）", width: 760, height: 340 },
  ],
};

// Sheet 3：分档报价
const tierNames = ["基础版（单中心/小样本）", "标准版（基准情景）", "增强版（多中心/长周期）"];
const tierParams = [
  ["租用周期(月)", 12, 12, 24],
  ["项目数(个)", 1, 1, 2],
  ["中心数(家)", 5, 10, 20],
  ["EDC命名账号(个)", 30, 60, 120],
  ["CTMS命名账号(个)", 15, 30, 60],
  ["累计激活受试者(例)", 100, 300, 600],
  ["CRF表单(张)", 10, 20, 35],
  ["ePro量表(套)", 3, 3, 6],
  ["逻辑核查规则(条)", 80, 150, 300],
  ["CDISC导出域(个)", 6, 10, 15],
  ["必要接口(个)", 3, 3, 5],
];
const tierFormulas = (X) => [
  `=(${P.edcBase}+${P.eproBase}+${P.iwrsBase}+${P.ctmsBase})*(${X}5/12)+MAX(0,${X}7-5)*${X}5*${P.edcSite}+MAX(0,${X}8-30)*${X}5*${P.edcUser}+MAX(0,${X}11-10)*${X}5*${P.edcCrf}+${X}10*${P.eproSubj}+MAX(0,${X}12-3)*${X}5*${P.eproScale}+${X}7*${X}5*${P.iwrsSite}+${X}10*${P.iwrsRand}+${X}9*${X}5*${P.ctmsUser}+MAX(0,${X}6-1)*${X}5*${P.ctmsProj}`,
  `=${P.kickoff}+${X}11*${P.edcBuild}+${X}13*${P.edcRule}+${X}12*${P.eproBuild}+${P.iwrsBuild}+${P.ctmsBuild}+${P.uat}+MAX(0,${X}6-1)*60000`,
  `=${P.adminTrain}+${X}7*${P.siteTrain}+${P.sponsorTrain}+${P.docs}`,
  `=${P.omBase}*(${X}5/12)`,
  `=${P.ifEdcIwrs}+${P.ifEproEdc}+${P.ifCtmsEdc}+MAX(0,${X}15-3)*${P.ifEdcIwrs}`,
  `=${P.dmp}+${X}14*${P.cdisc}+${P.csv}+(${X}5/12*2)*${P.audit}+${P.archive}`,
];
const tierNotes = [
  "基础平台费按年折算；中心/账号/表单按超额或全量×月计；受试者按例计",
  "一次性配置；每增加1个项目加收¥60,000实施配置",
  "管理员/申办方培训固定，中心培训按家数",
  "5×8基础运维按年",
  "含3个必要接口，超出按EDC↔IWRS接口单价增计",
  "CDISC映射按域数；稽查支持按2次/年折算",
];
const tierRows = [
  [{ v: "三档规模与周期报价测算（含税/元；单价联动「报价总表」）", style: "title" }, null, null, null, null],
  [{ v: "仅含必要项，不含可选项；修改下列假设或「报价总表」单价后自动重算", style: "subtitle" }, null, null, null, null],
  [{ v: "一、分档规模与周期假设（浅蓝色可编辑）", style: "sec" }, null, null, null, null],
  ["参数", ...tierNames].map((h) => ({ v: h, style: "th" })),
  ...tierParams.map((p) => [p[0], { v: p[1], style: "input" }, { v: p[2], style: "input" }, { v: p[3], style: "input" }]),
  [{ v: "二、按费用类别测算（含税/元）", style: "sec" }, null, null, null, null],
  ["费用类别", ...tierNames, "测算口径说明"].map((h) => ({ v: h, style: "th" })),
  ...catHeaders.map((c, i) => [
    { v: c, style: "subLbl" },
    ...["B", "C", "D"].map((X) => ({ f: tierFormulas(X)[i] })),
    { v: tierNotes[i], style: "wrap" },
  ]),
  [{ v: "基准合计（必要项，含税）", style: "totalLbl" },
    ...["B", "C", "D"].map((X) => ({ f: `=SUM(${X}18:${X}23)`, style: "totalVal" })),
    { v: "标准版与「报价总表」基准报价一致", style: "wrap" }],
  [{ v: "不含税金额", style: "subLbl" },
    ...["B", "C", "D"].map((X) => ({ f: `=${X}24/(1+'报价总表'!$D$8)`, style: "money2" })), null],
  [{ v: "增值税额（6%）", style: "subLbl" },
    ...["B", "C", "D"].map((X) => ({ f: `=${X}24-${X}25`, style: "money2" })), null],
  [{ v: "单例受试者成本（元/例）", style: "subLbl" },
    ...["B", "C", "D"].map((X) => ({ f: `=IF(OR(${X}10="",${X}10=0),"",${X}24/${X}10)`, style: "money" })),
    { v: "总价 ÷ 累计激活受试者例数", style: "wrap" }],
  [{ v: "单中心年均成本（元/中心·年）", style: "subLbl" },
    ...["B", "C", "D"].map((X) => ({ f: `=IF(OR(${X}7="",${X}7=0,${X}5="",${X}5=0),"",${X}24/${X}7/(${X}5/12))`, style: "money" })),
    { v: "总价 ÷ 中心数 ÷ 年数", style: "wrap" }],
  [{ v: "注：分档报价用于快速商务沟通；最终报价以「报价总表」按实际确认参数核算为准。增强版含2项目、24个月，实施配置已按每增1项目加收¥60,000，稽查支持按2次/年计。", style: "note" }, null, null, null, null],
];

const tierSheet = {
  name: "分档报价",
  rows: tierRows,
  styles: STYLES,
  merges: ["A1:E1", "A2:E2", "A3:E3", "A16:E16", "A29:E29"],
  styleRanges: [
    { range: "B18:D24", style: "money" },
    { range: "B27:D28", style: "money" },
  ],
  freeze: { rows: 4, cols: 1 },
  columns: { A: 28, B: 24, C: 24, D: 24, E: 52 },
  rowHeights: { "1": 30, "2": 22, "3": 22, "4": 30, "16": 22, "17": 30, "29": 34 },
  charts: [
    { type: "clusteredColumn", data: "A17:D23", at: "A31", title: "三档报价结构对比（含税/元）", width: 720, height: 340 },
  ],
};

// Sheet 4：待确认关键参数
const paramData = [
  ["租用起止日期与周期", "12个自然月，含1个月上线准备期", "全部平台租用费、运维支持费", "高", "申办方/采购", "周期变化将按年/按月等比例调整平台基础费与运维费；不足1年按短租系数另议"],
  ["临床试验分期与方案复杂度", "III期多中心RCT，标准访视与表单", "EDC建库、逻辑核查、IWRS随机配置", "高", "申办方/医学", "复杂方案（自适应设计、多阶段、大量派生变量）按人天重新评估实施配置"],
  ["项目数", "1个试验项目", "平台基础费、CTMS多项目扩容、实施配置", "高", "申办方", "每增1个项目：CTMS扩容¥2,000/项目·月 + 实施配置¥60,000起"],
  ["中心数与地域分布", "10家，中国境内", "EDC中心扩容、IWRS中心使用、中心培训", "高", "申办方/CRO", "按实际启动中心数月度结算；境外/中国港澳台中心需评估数据合规与多语言"],
  ["EDC命名账号数与角色", "60个（PI/CRA/CRC/DM/PM等）", "EDC用户账号增补费", "中", "CRO/DM", "超出30个基础额度后按¥60/账号·月计；建议锁定账号上限或采用浮动结算"],
  ["CRF表单数与字段规模", "20张，单表≤30字段", "EDC表单增补、EDC建库配置", "高", "申办方/DM", "表单或字段超限按¥2,500/人天补差；需提供CRF草案或eCRF设计稿"],
  ["逻辑核查规则条数", "150条", "EDC逻辑核查规则配置", "中", "DM", "按有效规则条数据实结算；复杂跨访视/外部数据核查另行评估"],
  ["计划入组例数与在组时长", "300例，平均在组≤12个月", "ePro受试者激活费、IWRS随机化费", "高", "申办方/统计", "按累计激活/随机例数计收；超12个月在组ePro按¥15/例·月续计"],
  ["ePro量表套数与填报频次", "3套量表，日/周/访视填报", "ePro量表增补、量表配置", "中", "申办方/医学", "量表授权（如PRO量表版权）不在本报价内，由客户自行解决"],
  ["IWRS随机方案与药品规格", "分层区组随机，2种药品/2组治疗", "IWRS基础与配置", "高", "申办方/药物供应", "每增1种药品配置加¥6,000；多包装规格/双盲应急机制需确认"],
  ["CTMS启用模块与用户数", "30账号，标准模块全开", "CTMS基础租用、账号费、流程配置", "中", "申办方/CRO", "如需临床供应/合同管理/CTMS财务深度定制，按需求另行评估"],
  ["部署与数据隔离方式", "SaaS标准多租户（逻辑隔离）", "专属实例/独立部署托管运维（可选）", "高", "申办方/IT", "如需物理隔离、专属域名、私有云或本地化部署，另选¥60,000/年或重新报价"],
  ["监管归属与合规要求", "NMPA GCP + 21 CFR Part 11", "合规验证文档包、稽查支持、隐私评估", "高", "申办方/QA", "若涉及FDA申报、EMA/GDPR或数据出境，需增加合规评估与文档项"],
  ["CDISC导出范围", "10个域（SDTM/ADaM基础）", "CDISC映射与导出配置", "中", "统计/DM", "完整域（含AE/CM/MH/EX等）及Define.xml深度验证按实际域数增计"],
  ["接口清单与数据流向", "3个必要接口（EDC↔IWRS、ePro↔EDC、CTMS↔EDC）", "接口集成费", "高", "申办方/IT", "新增接口按¥15,000~25,000/个；需对方接口文档、测试环境与联调窗口"],
  ["医院信息科配合与院内费用", "不含院内HIS/EMR/LIS改造与授权", "HIS/LIS采集接口（可选）", "中", "研究中心/申办方", "院内系统改造费、接口授权费及协调周期由客户承担"],
  ["培训形式与场次", "线上为主，10中心 + 2场管理员/团队培训", "全部培训科目", "中", "CRO/培训中心", "现场集中培训¥20,000/场，差旅食宿实报实销"],
  ["运维SLA与服务时段", "5×8，工单≤4工作小时响应", "基础运维、7×24应急值守（可选）", "高", "申办方/IT", "夜间随机/急诊录入等关键场景建议启用7×24升级包¥48,000/年"],
  ["稽查/核查陪审次数", "2次/年（含远程与现场答疑）", "稽查/核查陪审支持", "中", "申办方/QA", "超出2次按¥12,000/次结算；现场陪审差旅另计"],
  ["多语言与多时区需求", "仅中文简体、中国时区", "多语言配置、运维时段", "低", "申办方", "英文/双语界面按¥12,000/语种；跨境多时区需重设SLA"],
  ["第三方通道费用归属", "短信/邮件/流量/云存储超额由客户承担", "ePro提醒推送、运维支持", "中", "申办方/采购", "可按实际用量代收代付或由客户直采，需明确上限与结算方式"],
  ["付款节点与开票要求", "签约30% / 上线40% / 锁库20% / 质保10%，6%专票", "商务条款", "高", "采购/财务", "付款比例与验收标准需在合同中固化；跨年项目按年度分期开票"],
  ["采购方式与预算上限", "直接商务洽谈，预算未披露", "整体报价与可选包裁剪", "中", "采购", "如需招投标/框架协议或价格上限，可在必要项与可选项之间做范围裁剪"],
];
const paramRows = [
  [{ v: "未提供的规模、周期与服务范围 —— 需确认关键参数清单", style: "title" }, null, null, null, null, null, null],
  [{ v: "以下为「报价总表」基准假设的来源与风险说明；确认后可直接修改「报价总表」浅蓝假设区重算", style: "subtitle" }, null, null, null, null, null, null],
  ["序号", "需确认参数", "当前基准假设", "影响报价科目", "优先级", "确认方", "未确认时的调价/风险说明"].map((h) => ({ v: h, style: "th" })),
  ...paramData.map((p, i) => [i + 1, p[0], p[1], p[2], p[3], p[4], p[5]]),
];
const paramSheet = {
  name: "待确认关键参数",
  rows: paramRows,
  styles: STYLES,
  merges: ["A1:G1", "A2:G2"],
  styleRanges: [
    { range: "A4:A26", style: "ctr" },
    { range: "B4:G26", style: "wrap" },
    { range: "E4:E26", style: "ctr" },
  ],
  freeze: { rows: 3, cols: 1 },
  filter: "A3:G26",
  columns: { A: 7, B: 26, C: 34, D: 30, E: 10, F: 16, G: 52 },
  rowHeights: { "1": 30, "2": 22, "3": 28 },
  conditionalFormats: [
    { range: "E4:E26", op: "==", value: "高", style: { fill: "#FFC7CE", color: "#9C0006" } },
    { range: "E4:E26", op: "==", value: "中", style: { fill: "#FFF2CC", color: "#9C6500" } },
  ],
};

// Sheet 5：计费口径与商务条款
const terms = [
  ["SEC", "一、计费口径与单位定义"],
  ["租用周期", "按自然月/年计收，自合同约定的服务开通日起算；12个月为1个计费年，支持按年签约、按月结算。"],
  ["套·年", "单系统完整平台功能的年度基础订阅权；含基础额度（详见「报价总表」各基础租用项范围说明）。"],
  ["中心·月", "1家已开通并产生业务数据的研究中心使用1个自然月；中心数按当月活跃中心计，启用当月即计费。"],
  ["账号·月", "1个命名用户账号使用1个自然月；命名账号不可共享，离职/角色变更可免费替换，不重复计费。"],
  ["表单·月 / 套·月", "超出平台基础额度的CRF表单或ePro量表，每张/每套每自然月的规模增量费用。"],
  ["例（受试者）", "ePro按累计激活例数（首次登录或首次有效填报）一次性计收；IWRS按完成随机分组例数一次性计收；不含筛选失败未随机病例。"],
  ["人天 / 次 / 域 / 个", "人天=1名实施/开发工程师8小时工作量；次=1次稽查/核查陪审；域=1个CDISC SDTM/ADaM导出域；个=1个独立接口或医学字典/语言项。"],
  ["含税口径", "所有单价与小计均为含税价，增值税税率6%（现代服务业），可开具增值税专用发票；不含税金额与税额见「报价总表」汇总区。"],
  ["SEC", "二、费用属性与必要性定义"],
  ["固定费用", "不随中心数、账号数、例数等规模指标变化，按系统/项目/周期固定计收的费用（如平台基础租用、一次性配置、按年运维）。"],
  ["可变费用", "随实际规模或发生次数线性变化的费用，按「报价总表」数量假设测算，最终按实际用量月度对账、年度清算。"],
  ["必要项", "交付四系统联动、完成上线并通过GCP/Part 11合规准备所必需的科目，构成「基准报价合计」。"],
  ["可选项", "按项目实际需要选配的增值科目（如7×24、专属实例、HIS/LIS接口、现场培训等），不计入基准总价，可单选或组合。"],
  ["SEC", "三、续费、扩容、缩容与变更规则"],
  ["续费", "首年到期前60天确认续约；第2年起平台基础租用与基础运维按原价续费，可协商年度框架折扣；按年签约优于按月续租。"],
  ["扩容", "新增中心、账号、表单、受试者或项目，按「报价总表」同口径单价计收，自开通当月起计费，无需重新签约。"],
  ["缩容", "已激活受试者、已完成随机例数及一次性实施费用不予退减；中心/账号在合同期内原则上不调减，可在续约时调整。"],
  ["需求变更", "方案修订导致CRF/核查规则/随机逻辑变更，按¥2,500/人天出具变更单，经双方书面确认后实施。"],
  ["SEC", "四、运维SLA与交付物"],
  ["基础SLA（含）", "5×8（工作日8小时）工单支持，P1≤4工作小时响应、P2≤1工作日响应；系统可用性≥99.5%（计划内维护窗口除外）；每日备份、季度版本升级。"],
  ["升级SLA（可选）", "7×24应急值守，P1≤30分钟响应、≤4小时给出恢复方案；专属实例提供独立备份与合规巡检。"],
  ["标准交付物", "《需求规格说明书》《实施方案》、四系统配置与UAT测试记录、接口说明与联调报告、管理员/用户操作手册、培训签到与考核记录、CSV/IQ-OQ-PQ合规验证包、CDISC数据包与锁库归档包。"],
  ["SEC", "五、报价包含与不包含"],
  ["包含", "SaaS平台租用、按范围约定的实施配置与联调、培训、5×8运维、3个必要接口、数据管理与合规文档包及锁库交付（以「计入基准=是」科目为准）。"],
  ["不包含", "医院HIS/EMR/LIS院内改造与授权费；量表/MedDRA/WHODrug版权授权费；短信/邮件/流量与云资源超量费；药品包装与物流；第三方独立审计；现场差旅食宿；定制开发与超范围接口。"],
  ["SEC", "六、商务条款"],
  ["建议付款节点", "签约后30%（启动与蓝图）→ 系统上线验收后40% → 数据库锁定后20% → 质保/归档交付后10%；跨年项目可按年度分期开票。"],
  ["报价有效期", "自报价出具日起30个自然日；超期需重新核对规模假设与排期资源。"],
  ["验收标准", "以双方确认的《需求规格说明书》与UAT测试用例为准；上线后10个工作日内完成验收，逾期未提出书面异议视为通过。"],
  ["责任边界", "申办方对临床试验数据真实性、医学判断与合规申报负责；平台方对系统功能、可用性、数据完整性与技术合规文档负责。"],
];
const termRows = [
  [{ v: "计费口径与商务条款说明", style: "title" }, null, null],
  [{ v: "本页与「报价总表」「待确认关键参数」配套使用，作为商务沟通与合同附件的基础口径", style: "subtitle" }, null, null],
  ["术语 / 条款", "定义与执行口径", "备注"].map((h) => ({ v: h, style: "th" })),
  ...terms.map((t) => t[0] === "SEC"
    ? [{ v: t[1], style: "sec" }, null, null]
    : [{ v: t[0], style: "subLbl" }, { v: t[1], style: "wrap" }, null]),
];
const termSheet = {
  name: "计费口径与商务条款",
  rows: termRows,
  styles: STYLES,
  merges: [
    "A1:C1", "A2:C2",
    ...termRows.map((r, i) => r[0] && r[0].style === "sec" ? `A${i + 1}:C${i + 1}` : null).filter(Boolean),
  ],
  styleRanges: [
    { range: `B4:C${termRows.length}`, style: "wrap" },
  ],
  freeze: { rows: 3, cols: 1 },
  columns: { A: 22, B: 92, C: 20 },
  rowHeights: { "1": 30, "2": 22, "3": 26 },
};

export default {
  sheets: [mainSheet, sumSheet, tierSheet, paramSheet, termSheet],
};
