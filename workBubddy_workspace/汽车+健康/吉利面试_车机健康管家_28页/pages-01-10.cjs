"use strict";

module.exports = function pages01to10(pptx, K) {
  const { C, W, H, M, CW, txt, rect, line, card, pill, circleNum, bullets, label, base, table } = K;

  // P01 封面
  {
    const s = pptx.addSlide();
    s.background = { color: C.navy };
    rect(s, 8.55, -1.1, 6.2, 6.2, C.navy2, { shape: "ellipse", radius: 0 });
    rect(s, 10.1, 4.55, 4.2, 4.2, C.blue, { shape: "ellipse", radius: 0, transparency: 72 });
    line(s, 0.85, 1.42, 0.62, C.teal, 3);
    txt(s, "吉利汽车 · 产品设计面试", 1.62, 1.28, 5.2, 0.3, { fontSize: 10, color: C.teal3, bold: true, charSpacing: 1 });
    txt(s, "车机即健康入口", 0.85, 1.86, 7.4, 0.8, { fontSize: 38, color: C.white, bold: true });
    txt(s, "医疗 × 中医 × 大健康 × AI × 吉利汽车", 0.88, 2.86, 7.3, 0.4, { fontSize: 14, color: C.teal3, bold: true });
    txt(s, "行驶中是安全守护者，驻车时是健康管理顾问", 0.88, 3.48, 7.1, 0.4, { fontSize: 12, color: "C9D6E6" });
    txt(s, "让每一次出行，都成为可感知、可闭环、可信赖的健康服务。", 0.88, 3.95, 7.0, 0.36, { fontSize: 10.5, color: "8FA5BF" });
    pill(s, "车机原生", 0.88, 4.68, 1.18, { fill: C.navy2, color: C.teal3, line: C.blue2, fontSize: 8.8 });
    pill(s, "无需先买外设", 2.18, 4.68, 1.45, { fill: C.navy2, color: C.teal3, line: C.blue2, fontSize: 8.8 });
    pill(s, "服务可闭环", 3.75, 4.68, 1.35, { fill: C.navy2, color: C.teal3, line: C.blue2, fontSize: 8.8 });
    txt(s, "汇报人：________    应聘岗位：________    2026.12", 0.88, 6.42, 6.6, 0.3, { fontSize: 9, color: "8FA5BF" });

    // 右侧车机界面示意
    card(s, 8.62, 1.88, 3.92, 3.55, { fill: "0B2450", line: "244773", radius: 0.12 });
    txt(s, "吉利 AI 健康助手", 8.92, 2.12, 2.6, 0.28, { fontSize: 10, color: C.white, bold: true });
    circleNum(s, "AI", 11.65, 2.1, 0.42, { fill: C.teal, fontSize: 9 });
    rect(s, 8.94, 2.66, 3.28, 0.94, "102E5F", { radius: 0.06 });
    txt(s, "今日状态", 9.12, 2.8, 1.2, 0.22, { fontSize: 8, color: "9FB4CD" });
    txt(s, "轻度疲劳 · 建议休息", 9.12, 3.06, 2.2, 0.28, { fontSize: 11.5, color: C.white, bold: true });
    // 波形
    [0, 1, 2, 3, 4, 5, 6, 7].forEach((i) => {
      const hs = [0.18, 0.34, 0.52, 0.26, 0.42, 0.62, 0.3, 0.16];
      rect(s, 11.28 + i * 0.105, 3.22 - hs[i] / 2 + 0.18, 0.045, hs[i], C.teal3, { shape: "rect", radius: 0.02 });
    });
    const btns = [["15 分钟恢复", C.teal], ["用药提醒", C.blue2], ["在线问诊", C.brown]];
    btns.forEach((b, i) => {
      rect(s, 8.94 + i * 1.1, 3.86, 1.02, 0.55, "123566", { radius: 0.06 });
      rect(s, 9.04 + i * 1.1, 3.98, 0.05, 0.3, b[1], { shape: "rect", radius: 0 });
      txt(s, b[0], 9.14 + i * 1.1, 3.91, 0.78, 0.44, { fontSize: 7.4, color: "D8E4F0", valign: "middle" });
    });
    txt(s, "M1 预警  ·  语音优先  ·  不干扰驾驶", 8.96, 4.72, 3.1, 0.24, { fontSize: 7.8, color: "8FA5BF" });
    txt(s, "01 / 28", W - M - 1.1, 7.08, 1.1, 0.2, { fontSize: 7.6, color: "5F7897", align: "right" });
  }

  // P02 目录
  {
    const s = base(pptx, 2, "CONTENTS", "六段式汇报：从定位到落地", "先讲清为什么是车机，再讲给谁、做什么、如何安全地做、如何落地与赚钱。");
    const items = [
      ["01", "定位与价值", "P03–P06", "定位 / 形态 / 功能"],
      ["02", "用户与车型", "P07–P10", "画像 / 人群 / G0–G3"],
      ["03", "场景与消息分级", "P11–P16", "三大场景 / M0–M3 / 兜底"],
      ["04", "技术路径与演进", "P17–P22", "架构 / RAG / Agent / 具身 / 世界模型"],
      ["05", "商业、生态与合规", "P23–P26", "模式 / 伙伴 / 风险 / 差异化"],
      ["06", "面试表达与行动", "P27–P28", "故事线 / 追问 / 90 天"],
    ];
    items.forEach((it, i) => {
      const y = 1.64 + i * 0.84;
      card(s, M, y, 7.72, 0.72, { fill: C.white });
      txt(s, it[0], M + 0.22, y + 0.16, 0.55, 0.36, { fontSize: 16, color: C.teal, bold: true });
      txt(s, it[1], M + 0.92, y + 0.12, 2.6, 0.28, { fontSize: 11.5, color: C.navy, bold: true });
      txt(s, it[3], M + 0.92, y + 0.41, 4.4, 0.22, { fontSize: 8.2, color: C.muted });
      txt(s, it[2], 6.55, y + 0.23, 0.95, 0.24, { fontSize: 8.2, color: C.faint, align: "right" });
    });
    card(s, 8.62, 1.64, 4.09, 4.92, { fill: C.navy, line: C.navy });
    txt(s, "15 分钟主讲路径", 8.94, 1.94, 3.4, 0.34, { fontSize: 14, color: C.white, bold: true });
    txt(s, "其余页面留作追问与备查", 8.94, 2.34, 3.2, 0.24, { fontSize: 8.6, color: "9FB4CD" });
    const path = [
      ["01", "P01–P06", "定位与产品形态"],
      ["02", "P09–P11", "车型分层与场景"],
      ["03", "P15–P16", "消息分级与兜底"],
      ["04", "P19、P22", "技术演进与落地"],
      ["05", "P25–P28", "合规、差异与表达"],
    ];
    path.forEach((p, i) => {
      const y = 2.86 + i * 0.66;
      circleNum(s, p[0], 8.94, y, 0.3, { fill: C.teal, fontSize: 7.5 });
      txt(s, p[1], 9.4, y - 0.02, 1.1, 0.24, { fontSize: 8.6, color: C.teal3, bold: true });
      txt(s, p[2], 10.45, y - 0.02, 1.95, 0.26, { fontSize: 9.2, color: "D8E4F0" });
    });
  }

  // P03 一页看懂
  {
    const s = base(pptx, 3, "01 定位与价值", "不做“车里的健康 App”，做车机原生的主动健康 Agent", "以车机为唯一主入口，覆盖驾中安全、驻车恢复与长期健康管理；先闭环，再智能化。");
    card(s, M, 1.64, 3.72, 5.0, { fill: C.navy, line: C.navy });
    txt(s, "PRODUCT IN ONE PAGE", 0.92, 1.94, 3.0, 0.24, { fontSize: 7.6, color: C.teal3, bold: true, charSpacing: 1 });
    txt(s, "1 个车机入口", 0.92, 2.34, 3.05, 0.42, { fontSize: 21, color: C.white, bold: true });
    txt(s, "贯穿健康服务全流程", 0.92, 2.82, 3.0, 0.28, { fontSize: 10, color: "AFC2D8" });
    line(s, 0.92, 3.28, 2.95, "2B4B76", 0.8);
    txt(s, "行驶中", 0.92, 3.5, 1.0, 0.26, { fontSize: 9, color: C.teal3, bold: true });
    txt(s, "安全守护 · 极简语音", 0.92, 3.78, 2.95, 0.28, { fontSize: 10.5, color: C.white });
    txt(s, "驻车 / 充电", 0.92, 4.24, 1.4, 0.26, { fontSize: 9, color: C.teal3, bold: true });
    txt(s, "恢复放松 · 问诊预约", 0.92, 4.52, 2.95, 0.28, { fontSize: 10.5, color: C.white });
    txt(s, "家充 / 长期", 0.92, 4.98, 1.4, 0.26, { fontSize: 9, color: C.teal3, bold: true });
    txt(s, "趋势档案 · 家庭协同", 0.92, 5.26, 2.95, 0.28, { fontSize: 10.5, color: C.white });
    rect(s, 0.92, 5.86, 3.08, 0.5, "123566", { radius: 0.05 });
    txt(s, "车机是健康入口，不是诊断室", 1.04, 5.86, 2.86, 0.5, { fontSize: 9.2, color: C.teal3, bold: true, valign: "middle" });

    const vals = [
      ["用户价值", "少打扰、能看懂、可执行、可转诊", "不先买手表 / 血压计也能用；所有主流程在车机发起并回到车机。", C.teal],
      ["商业价值", "整车权益 + 会员 + 车队 SaaS + 服务分成", "G0 安全基线全系覆盖，G1–G3 按硬件与服务深度分层；不卖健康数据。", C.blue2],
      ["差异化", "多品牌矩阵 + 车机装机基础 + 座舱执行器", "Flyme Auto 近 350 万辆、40+ 款车型；全域 AI、出行/能源生态与中医合作基础。", C.brown],
    ];
    vals.forEach((v, i) => {
      const y = 1.64 + i * 1.68;
      card(s, 4.6, y, 8.11, 1.52, { accent: v[3] });
      txt(s, v[0], 4.86, y + 0.18, 1.0, 0.24, { fontSize: 8.6, color: v[3], bold: true });
      txt(s, v[1], 5.86, y + 0.14, 6.55, 0.34, { fontSize: 12.4, color: C.navy, bold: true });
      txt(s, v[2], 4.86, y + 0.66, 7.55, 0.6, { fontSize: 9.3, color: C.muted, lineSpacingMultiple: 1.16 });
    });
    txt(s, "北极星：月活跃健康服务用户 × 有效闭环率（复测 / 干预完成 / 问诊 / 转诊）", 4.72, 6.66, 7.9, 0.22, { fontSize: 8, color: C.teal, bold: true });
  }

  // P04 Why now
  {
    const s = base(pptx, 4, "01 定位与价值", "为什么是现在：入口、算力、需求、合规窗口同时打开", "车载健康正从单点疲劳提醒进入“多模态感知 + AI 服务闭环”的窗口期。");
    const cards = [
      ["01 入口成熟", "近 350 万辆 / 40+ 款", "截至 2026 年 8 月，Flyme Auto 搭载车型总销量近 350 万辆，接入吉利、银河、领克等 40+ 款车型；Eva 情感智能体已上车。", C.teal],
      ["02 技术成熟", "万卡级算力 + 全域 AI", "星睿智算中心 2.0、全域 AI 2.0 与 WAM 世界行为模型，为端云协同、多模态交互和持续 OTA 提供底座。", C.blue2],
      ["03 需求成熟", "DMS → 多模态健康", "疲劳、分心、压力、心血管风险与慢病管理高频存在；行业已探索座椅/摄像头心率、血压与失能辅助。", C.brown],
      ["04 合规收紧", "高敏感数据 + 医疗边界", "健康、生物识别、精确位置均需从严保护；中医养生不得越界诊疗；AI 输出必须可追溯、可拒答。", C.danger],
    ];
    cards.forEach((c, i) => {
      const col = i % 2, row = Math.floor(i / 2);
      const x = M + col * 6.18, y = 1.64 + row * 2.28;
      card(s, x, y, 5.91, 2.1, { topBar: c[3] });
      txt(s, c[0], x + 0.28, y + 0.22, 2.2, 0.25, { fontSize: 8.8, color: c[3], bold: true });
      txt(s, c[1], x + 0.28, y + 0.55, 5.3, 0.38, { fontSize: 17.5, color: C.navy, bold: true });
      txt(s, c[2], x + 0.28, y + 1.04, 5.34, 0.86, { fontSize: 9.1, color: C.muted, lineSpacingMultiple: 1.16 });
    });
    rect(s, M, 6.28, CW, 0.46, C.navy, { radius: 0.05 });
    txt(s, "判断：未来 12–24 个月是“安全 + 轻养生 + 服务闭环”的占位窗口；不建议一开始做车内诊断。", M + 0.24, 6.28, CW - 0.48, 0.46, { fontSize: 9.4, color: C.white, bold: true, valign: "middle" });
    K.source(s, "来源：吉利汽车集团官网 Flyme Auto、吉利银河技术页、人民网（2026-05）；销量与算力为公开口径，面试前请复核。", 6.8);
  }

  // P05 定位与价值主张
  {
    const s = base(pptx, 5, "01 定位与价值", "行驶中是安全守护者，驻车时是健康管理顾问", "医疗、中医、大健康、AI、吉利不是五个并列标签，而是“标准—方法—运营—连接—载体”的分工。");
    const layers = [
      ["医疗", "定标准", "急症识别、分诊导诊、诊断治疗、转诊与医学审核，由医疗机构和医生负责。", C.danger],
      ["中医", "做养生", "节气作息、情志、饮食、导引、五音、香氛；不开方、不针灸、不承诺疗效。", C.brown],
      ["大健康", "管日常", "睡眠、压力、运动、久坐、用药、体检与家庭健康档案。", C.green],
      ["AI", "做连接", "语音交互、个体化解释、风险分级、知识检索、任务编排与服务预约。", C.blue2],
      ["吉利", "给载体", "车机、座舱传感器与执行器、车辆信号、账号、OTA、渠道及出行/能源生态。", C.navy],
    ];
    layers.forEach((l, i) => {
      const y = 1.62 + i * 1.0;
      card(s, M, y, 7.55, 0.88, { accent: l[3] });
      txt(s, l[0], M + 0.24, y + 0.15, 0.85, 0.28, { fontSize: 11.5, color: l[3], bold: true });
      pill(s, l[1], M + 1.12, y + 0.15, 0.92, { fill: C.grayBg, color: C.muted, fontSize: 7.8, h: 0.25 });
      txt(s, l[2], M + 2.22, y + 0.13, 5.05, 0.62, { fontSize: 9.1, color: C.muted, valign: "middle", lineSpacingMultiple: 1.12 });
    });
    card(s, 8.47, 1.62, 4.24, 2.02, { fill: C.teal, line: C.teal });
    txt(s, "价值主张", 8.76, 1.86, 2.0, 0.24, { fontSize: 8.4, color: "D4EFEC", bold: true });
    txt(s, "安心出行，\n驻车会恢复，\n长期有人管。", 8.76, 2.18, 3.45, 1.24, { fontSize: 17, color: C.white, bold: true, lineSpacingMultiple: 1.12 });
    card(s, 8.47, 3.84, 4.24, 2.78, {});
    txt(s, "三条体验原则", 8.76, 4.08, 3.2, 0.3, { fontSize: 12, color: C.navy, bold: true });
    const ps = [["01", "不增加驾驶负担"], ["02", "不强制额外硬件"], ["03", "不替代医生诊断"]];
    ps.forEach((p, i) => {
      const y = 4.58 + i * 0.6;
      circleNum(s, p[0], 8.78, y, 0.32, { fill: C.pale, color: C.blue, fontSize: 8 });
      txt(s, p[1], 9.28, y + 0.03, 2.95, 0.28, { fontSize: 10.2, color: C.text, bold: true });
    });
  }

  // P06 产品形态
  {
    const s = base(pptx, 6, "01 定位与价值", "1 个车机助手 + 4 种原生能力 + N 项健康服务", "不依赖手机和外设，车机自身即可完成感知、交互、干预、服务与归档；外设只做精度增强。");
    const top = [
      ["1 个入口", "健康助手", "统一形象、授权中心与健康档案；语音唤醒 + 桌面卡片。", C.navy],
      ["感知", "看 / 听 / 触 / 环境", "DMS、麦克风、座椅/方向盘、环境与车辆信号。", C.teal],
      ["交互", "语音 + 卡片 + 声光", "四音区、可见即可说、报告卡片、氛围灯与震动。", C.blue2],
      ["干预", "座舱执行器", "空调、座椅、香氛、音响、氛围灯、呼吸引导。", C.brown],
      ["交易", "预约 / 导航 / 支付", "账号、问诊预约、就医导航、eCall、权益核销。", C.green],
    ];
    top.forEach((t, i) => {
      const x = M + i * 2.43;
      card(s, x, 1.64, 2.31, 1.66, { topBar: t[3] });
      txt(s, t[0], x + 0.18, 1.86, 1.95, 0.22, { fontSize: 8, color: t[3], bold: true });
      txt(s, t[1], x + 0.18, 2.14, 1.98, 0.3, { fontSize: 11, color: C.navy, bold: true });
      txt(s, t[2], x + 0.18, 2.52, 1.96, 0.64, { fontSize: 8.3, color: C.muted, lineSpacingMultiple: 1.12 });
    });
    card(s, M, 3.52, CW, 1.18, {});
    txt(s, "N 项服务", M + 0.24, 3.7, 1.0, 0.24, { fontSize: 9, color: C.teal, bold: true });
    const tags = ["疲劳/安全", "体征趋势", "睡眠压力", "中医养生", "慢病用药", "在线问诊", "报告解读", "急救转诊", "家庭共享", "车队管理"];
    tags.forEach((t, i) => {
      const col = i % 5, row = Math.floor(i / 5);
      pill(s, t, M + 1.28 + col * 2.05, 3.68 + row * 0.43, 1.86, { fill: C.pale, color: C.blue, fontSize: 8.2, h: 0.3 });
    });
    txt(s, "六步闭环", M + 0.02, 4.98, 1.0, 0.24, { fontSize: 9, color: C.navy, bold: true });
    const steps = [["测", "多模态感知"], ["评", "风险与趋势"], ["调", "养生与放松"], ["管", "用药与计划"], ["连", "问诊/急救"], ["记", "档案与复盘"]];
    steps.forEach((st, i) => {
      const x = M + 1.05 + i * 1.83;
      if (i < steps.length - 1) txt(s, "→", x + 1.55, 5.18, 0.25, 0.24, { fontSize: 11, color: C.faint });
      circleNum(s, st[0], x, 5.02, 0.42, { fill: i === 4 ? C.danger : C.blue, fontSize: 10 });
      txt(s, st[1], x - 0.12, 5.52, 0.82, 0.24, { fontSize: 7.8, color: C.muted, align: "center" });
    });
    rect(s, M, 5.98, CW, 0.66, C.teal2, { radius: 0.06 });
    txt(s, "无设备基线：DMS + 语音 + 手动输入 + 车辆/环境数据 + RAG 知识服务", M + 0.24, 6.08, 7.55, 0.24, { fontSize: 9.2, color: C.teal, bold: true });
    txt(s, "可选：手表 / 血压计 / 血糖仪 / 体脂秤；手机仅用于离车续看与家属协同。", M + 0.24, 6.35, 10.9, 0.22, { fontSize: 8.4, color: C.muted });
  }

  // P07 用户分层
  {
    const s = base(pptx, 7, "02 用户与车型", "按“健康状态 × 用车角色 × 场景”分层，而不是只按年龄", "三轴 + 生命阶段交叉，既能转成用户标签，也能直接决定服务深度和消息级别。");
    const cols = [
      { x: M, w: 4.72, title: "A 健康状态", color: C.danger, items: [["A0 健康/亚健康", "科普、睡眠、压力、久坐、运动"], ["A1 风险状态", "持续疲劳、压力、睡眠不足、趋势异常"], ["A2 慢病稳定期", "用药、复测、复诊、生活方式与家属协同"], ["A3 高风险/确诊", "只做医嘱、急救与就医连接，不做 AI 诊断"]] },
      { x: 5.55, w: 3.5, title: "C 用车角色", color: C.blue2, items: [["私家通勤", "疲劳 / 压力 / 睡眠"], ["家庭出行", "家庭档案 / 老人儿童"], ["商务豪华", "静谧问诊 / 绿通"], ["职业司机 / 货运", "疲劳 / 久坐 / 排班"]] },
      { x: 9.28, w: 3.43, title: "S 场景 / 补能", color: C.teal, items: [["行驶中", "仅安全与极简交互"], ["驻车休息", "快速恢复与自测"], ["公共快充", "15–40 分钟完整闭环"], ["家充夜间 / 长途", "睡眠趋势 / 休息与复诊"]] },
    ];
    cols.forEach((col) => {
      card(s, col.x, 1.64, col.w, 3.94, {});
      txt(s, col.title, col.x + 0.24, 1.86, col.w - 0.48, 0.3, { fontSize: 11.5, color: col.color, bold: true });
      line(s, col.x + 0.24, 2.24, col.w - 0.48, C.line, 0.6);
      col.items.forEach((it, i) => {
        const y = 2.4 + i * 0.76;
        txt(s, it[0], col.x + 0.24, y, col.w - 0.48, 0.24, { fontSize: 9.6, color: C.navy, bold: true });
        txt(s, it[1], col.x + 0.24, y + 0.28, col.w - 0.48, 0.36, { fontSize: 8.3, color: C.muted, lineSpacingMultiple: 1.08 });
      });
    });
    card(s, M, 5.78, 4.72, 0.86, { fill: C.brown2, line: "EAD8C5" });
    txt(s, "D 生命阶段", M + 0.22, 5.92, 1.4, 0.24, { fontSize: 8.8, color: C.brown, bold: true });
    txt(s, "青年 / 中年 / 银发 / 孕产 / 儿童乘坐；特殊人群采用更保守策略。", M + 0.22, 6.2, 4.25, 0.34, { fontSize: 8.2, color: C.muted });
    card(s, 5.55, 5.78, 7.16, 0.86, { fill: C.dangerBg, line: "F0D3CF" });
    txt(s, "三条冻结规则", 5.78, 5.92, 1.5, 0.24, { fontSize: 8.8, color: C.danger, bold: true });
    txt(s, "A3 不进入 AI 自测营销；职业司机具体诊断不向雇主开放；家庭成员各自独立授权。", 5.78, 6.2, 6.65, 0.34, { fontSize: 8.4, color: C.text });
  }

  // P08 优先人群
  {
    const s = base(pptx, 8, "02 用户与车型", "先打四类高频人群，两类高价值人群做标杆", "首选高频疲劳/压力、可量化安全价值与 B 端付费的职业司机和通勤人群。");
    const people = [
      ["01", "高压通勤者", "25–45 岁 · 疲劳 / 压力 / 睡眠不足", "高频、易激活；G1/G2 轻养生与恢复。", C.blue2],
      ["02", "家庭健康主理人", "30–50 岁 · 老人 / 孩子 / 家庭档案", "用药复诊、家庭共享；适合家庭订阅。", C.teal],
      ["03", "慢病 / 银发车主", "高血压、糖尿病等稳定期人群", "用药、复测、复诊与就医导航；严守医嘱边界。", C.brown],
      ["04", "网约车 / 长途司机", "久坐、作息不规律、疲劳风险高", "安全价值明确；车队 SaaS 与平台福利。", C.danger],
    ];
    people.forEach((p, i) => {
      const x = M + (i % 2) * 4.13, y = 1.64 + Math.floor(i / 2) * 1.72;
      card(s, x, y, 3.94, 1.56, { accent: p[4] });
      circleNum(s, p[0], x + 0.22, y + 0.2, 0.36, { fill: p[4], fontSize: 8 });
      txt(s, p[1], x + 0.72, y + 0.19, 3.0, 0.3, { fontSize: 11.5, color: C.navy, bold: true });
      txt(s, p[2], x + 0.24, y + 0.66, 3.45, 0.26, { fontSize: 8.4, color: p[4], bold: true });
      txt(s, p[3], x + 0.24, y + 0.98, 3.46, 0.42, { fontSize: 8.6, color: C.muted });
    });
    card(s, 8.88, 1.64, 3.83, 3.28, { fill: C.navy, line: C.navy });
    txt(s, "两类高价值标杆", 9.16, 1.92, 3.2, 0.3, { fontSize: 12, color: C.white, bold: true });
    txt(s, "豪华商务车主", 9.16, 2.46, 3.1, 0.28, { fontSize: 10.5, color: C.teal3, bold: true });
    txt(s, "静谧视频问诊、绿通、商旅慢病管理；G3 服务包。", 9.16, 2.78, 3.1, 0.56, { fontSize: 8.8, color: "B9C9DC" });
    txt(s, "货运 / 物流车队", 9.16, 3.5, 3.1, 0.28, { fontSize: 10.5, color: C.teal3, bold: true });
    txt(s, "疲劳与休息管理、安全报告、调度协同；B 端 SaaS。", 9.16, 3.82, 3.1, 0.56, { fontSize: 8.8, color: "B9C9DC" });
    card(s, 8.88, 5.12, 3.83, 1.52, { fill: C.teal2, line: C.teal3 });
    txt(s, "冷启动顺序", 9.12, 5.32, 3.2, 0.26, { fontSize: 10, color: C.teal, bold: true });
    txt(s, "先 B 端安全与福利\n后 C 端健康会员\n先高频轻功能，后医疗重服务", 9.12, 5.64, 3.25, 0.88, { fontSize: 8.7, color: C.text, lineSpacingMultiple: 1.18 });
    rect(s, M, 5.22, 7.98, 1.42, C.pale, { radius: 0.07 });
    txt(s, "冷启动组合（示意）", M + 0.26, 5.42, 3.0, 0.26, { fontSize: 9, color: C.blue, bold: true });
    txt(s, "1 个城市  +  1 款主力车型  +  1 个出行平台/车队  +  1 家互联网医院", M + 0.26, 5.76, 7.45, 0.3, { fontSize: 10.2, color: C.navy, bold: true });
    txt(s, "100–200 名司机或内部员工灰度；数字为面试假设，需按真实资源替换。", M + 0.26, 6.16, 7.3, 0.26, { fontSize: 8.4, color: C.muted });
  }

  // P09 车型分层
  {
    const s = base(pptx, 9, "02 用户与车型", "G0 安全基线全系一致，G1–G3 按硬件与价格带增强", "不按车型堆功能，而按安全基线、轻养生、主动健康、尊享医疗与 B 端车队分层。");
    const rows = [
      ["G0", "安全基线", "全系：中国星、入门银河、远程等", "疲劳/分心提醒、休息建议、急救指引与 eCall、用药/复诊提醒、健康科普。", C.danger],
      ["G1", "轻养生", "银河主流：星愿、E5、星舰 7、A7 等", "语音健康助手、节气香氛/五音/呼吸、久坐提醒、手动血压/体重记录、充电休息计划。", C.teal],
      ["G2", "主动健康", "银河中高配、领克", "DMS + 语音情绪 + HRV/接触式体征（按配置）、趋势报告、驻车中医问答、在线问诊/报告解读、家庭档案、就医导航。", C.blue2],
      ["G3", "尊享健康", "极氪等豪华车型", "多模态无感监测、静谧视频问诊、个性化康养方案、转诊绿通、后排/座椅/环境联动。", C.brown],
      ["B", "车队版", "远程、曹操及外部车队", "司机状态与风险分级、休息调度、车队 SaaS、司机福利；仅向调度输出“正常/建议休息/紧急”，不输出诊断。", C.green],
    ];
    rows.forEach((r, i) => {
      const y = 1.62 + i * 1.02;
      card(s, M, y, CW, 0.9, { fill: i === 0 ? "FDF4F2" : C.white, line: i === 0 ? "EED4CF" : C.line });
      rect(s, M, y + 0.14, 0.82, 0.62, r[4], { radius: 0.05 });
      txt(s, r[0], M, y + 0.14, 0.82, 0.62, { fontSize: 15, color: C.white, bold: true, align: "center", valign: "middle" });
      txt(s, r[1], M + 1.04, y + 0.14, 1.4, 0.26, { fontSize: 10.5, color: C.navy, bold: true });
      txt(s, r[2], M + 1.04, y + 0.45, 2.7, 0.3, { fontSize: 7.9, color: r[4], bold: true });
      txt(s, r[3], M + 3.92, y + 0.12, 7.88, 0.68, { fontSize: 8.9, color: C.muted, valign: "middle", lineSpacingMultiple: 1.12 });
    });
    txt(s, "部署原则：软件基线 OTA 覆盖，硬件按配置选装；极星/沃尔沃/海外单独做当地医疗资质与数据合规。", M + 0.04, 6.74, 11.9, 0.22, { fontSize: 7.8, color: C.faint });
  }

  // P10 匹配矩阵
  {
    const s = base(pptx, 10, "02 用户与车型", "每款车只主打 2–3 类人群，避免全功能平铺", "车型、人群、场景、服务包与付费方式一一对应，才能形成可执行的产品路线图。");
    const rows = [
      ["车型示例（可替换）", "主打人群", "首要场景", "首发包", "商业方式"],
      ["星愿 / 银河 E5", "通勤族、首购家庭", "通勤疲劳、充电等待", "G1 轻养生", "会员、车型权益"],
      ["星舰 7 / 银河 M9", "家庭用户、长途出行", "家庭档案、长途休息、后排关怀", "G1 / G2", "家庭订阅、选装权益"],
      ["领克 07/08/900 等", "职场人、年轻家庭", "压力情绪、驾驶疲劳", "G2 主动健康", "会员、品牌联名权益"],
      ["极氪 001/7X/9X 等", "商务/科技高净值", "静谧问诊、慢病与商旅", "G3 尊享健康", "高端服务包、绿通"],
      ["中国星（含 HEV）", "大众家庭、长途用户", "安全提醒、休息与养生", "G0 / G1", "OTA 激活、权益"],
      ["远程 / 曹操", "职业司机、车队", "疲劳、久坐、排班与休息", "G0 + 车队 SaaS", "SaaS、福利、风险减量"],
    ];
    table(s, rows, M, 1.66, CW, {
      colW: [2.45, 2.05, 3.05, 1.82, 2.72],
      rowH: [0.42, 0.66, 0.66, 0.66, 0.66, 0.66, 0.66],
      fontSize: 9,
      headerSize: 9,
    });
    rect(s, M, 6.34, CW, 0.42, C.teal2, { radius: 0.04 });
    txt(s, "原则：安全能力不按价格歧视；具体车型、配置与服务包名称均以吉利最新量产规划为准。", M + 0.2, 6.34, CW - 0.4, 0.42, { fontSize: 8.6, color: C.teal, bold: true, valign: "middle" });
  }
};
