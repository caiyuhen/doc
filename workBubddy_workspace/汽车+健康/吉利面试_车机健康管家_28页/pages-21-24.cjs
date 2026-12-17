"use strict";

module.exports = function pages21to24(pptx, K) {
  const { C, M, CW, txt, rect, line, card, pill, circleNum, bullets, base, table, source } = K;

  // P21 具身座舱与世界模型
  {
    const s = base(pptx, 21, "04 技术与落地", "从提醒到座舱干预，再到预测与资源调度", "吉利的差异化不只是大屏和语音，而是把 AI 判断变成座椅、空调、香氛、音乐与氛围灯的协同动作。");

    card(s, M, 1.64, 7.5, 1.78, { topBar: C.blue2 });
    txt(s, "多模态融合：提高判断稳健性，但不把间接特征包装成诊断", M + 0.24, 1.86, 6.95, 0.28, { fontSize: 11, color: C.navy, bold: true });
    const inputs = [["视觉 / DMS", 1.28], ["语音", 0.86], ["生理 / 毫米波", 1.42], ["环境", 0.86], ["车辆状态", 1.12]];
    let px = M + 0.24;
    inputs.forEach((it) => {
      pill(s, it[0], px, 2.3, it[1], { fill: C.infoBg, color: C.blue, fontSize: 7.8, h: 0.32 });
      px += it[1] + 0.12;
    });
    txt(s, "融合的是疲劳、压力与环境风险；高风险判定仍以可解释规则、碰撞信号和用户确认为主。", M + 0.24, 2.84, 6.98, 0.4, { fontSize: 8.5, color: C.muted, lineSpacingMultiple: 1.12 });

    card(s, M, 3.62, 7.5, 3.0, {});
    txt(s, "三种典型具身干预", M + 0.24, 3.84, 3.0, 0.28, { fontSize: 11, color: C.navy, bold: true });
    const cases = [
      ["持续疲劳", "M1 语音提醒 + 座椅震动 / 低温通风 + 导航至休息点；是否执行由车辆状态与用户确认决定。", C.warn],
      ["压力 / 路怒", "降低声光刺激，呼吸灯引导、舒缓音乐与香氛；不说教、不推送商业内容。", C.teal],
      ["疑似急症", "停止娱乐与推荐，进入 M2 急救流程，保持语音连接、位置共享与人工坐席接入。", C.danger],
    ];
    cases.forEach((it, i) => {
      const y = 4.3 + i * 0.72;
      if (i > 0) line(s, M + 0.24, y - 0.1, 7.0, C.line, 0.55);
      rect(s, M + 0.24, y + 0.04, 0.055, 0.44, it[2], { shape: "rect", radius: 0 });
      txt(s, it[0], M + 0.44, y, 1.25, 0.28, { fontSize: 9.6, color: it[2], bold: true });
      txt(s, it[1], M + 1.72, y - 0.01, 5.46, 0.58, { fontSize: 8.5, color: C.muted, valign: "middle", lineSpacingMultiple: 1.12 });
    });

    card(s, 8.36, 1.64, 4.35, 3.5, { fill: C.navy, line: C.navy });
    txt(s, "世界模型 / 数字孪生", 8.62, 1.88, 3.75, 0.3, { fontSize: 12, color: C.white, bold: true });
    txt(s, "人—车—路—环境—健康的时序预测", 8.62, 2.24, 3.75, 0.24, { fontSize: 8.4, color: "9FB4CD" });
    txt(s, "预测  →  模拟  →  匹配  →  调度", 8.62, 2.68, 3.75, 0.3, { fontSize: 10.2, color: C.teal3, bold: true });
    bullets(s, [
      "预测未来 30–60 分钟疲劳与环境风险*",
      "模拟通风、休息、导航等干预策略",
      "匹配充电、休息与医疗资源",
      "先做车队脱敏统计，再研究隐私计算个性化",
    ], 8.62, 3.12, 3.72, 1.32, { fontSize: 8.3, color: "D4E0ED", gap: 5 });
    rect(s, 8.62, 4.54, 3.82, 0.4, "3A2430", { radius: 0.04 });
    txt(s, "禁止：定罪式考核、保险歧视、自动诊断、强制控车", 8.74, 4.54, 3.58, 0.4, { fontSize: 7.4, color: "F2B7B0", bold: true, valign: "middle" });

    card(s, 8.36, 5.34, 4.35, 1.28, { fill: C.brown2, line: "EAD8C5" });
    txt(s, "量产顺序", 8.62, 5.54, 1.5, 0.26, { fontSize: 10, color: C.brown, bold: true });
    txt(s, "先 DMS / 环境 / 规则 → 再 HRV / 毫米波 → 后多模态大模型；硬件按 G0–G3 梯度配置。", 8.62, 5.88, 3.8, 0.56, { fontSize: 8.4, color: C.text, lineSpacingMultiple: 1.14 });
    source(s, "*预测时长与 WAM / 全域 AI 的复用方式均为规划示意，需与吉利技术团队核实。", 6.75);
  }

  // P22 技术规划与 MVP
  {
    const s = base(pptx, 22, "04 技术与落地", "三阶段推进：先做出可演示、可灰度、可审计的闭环", "先软件后硬件，先员工/车队后大众；每阶段必须通过医学、驾驶安全与隐私合规三道门。");
    const stages = [
      ["阶段 0 · 0–3 个月", "MVP 验证", "1 款车型 + 1 个城市\n100–200 名试点用户*", [
        "车机 OTA 健康助手、账号授权与审计",
        "科普、用药/久坐提醒、呼吸放松、手动体征",
        "M0–M2 规则、SOS/eCall 链路、RAG 拒答",
      ], "交付：可演示、可灰度的最小闭环 + 合规评估", C.blue2],
      ["阶段 1 · 3–9 个月", "试点验证", "1 个车队 + 1 家医疗机构\n补齐人工兜底", [
        "接入 DMS、语音、环境与可选外设",
        "趋势报告、中医体质问答、问诊/转诊、家庭档案",
        "M3 人工兜底、车队最小状态看板与救援演练",
      ], "交付：HMI 测试、医学验证与试点复盘", C.teal],
      ["阶段 2 · 9–18 个月", "规模复制", "多品牌 / 多车型 OTA\n按 G0–G3 配置", [
        "Agent 预约、支付、导航闭环与模型评测",
        "保险风险减量、能源/休息点合作试点",
        "隐私计算、数据生命周期与区域合规复制",
      ], "交付：可复制的车型接入与服务运营体系", C.brown],
    ];
    stages.forEach((st, i) => {
      const x = M + i * 4.13;
      card(s, x, 1.64, 3.94, 3.7, { topBar: st[5] });
      txt(s, st[0], x + 0.24, 1.88, 3.4, 0.24, { fontSize: 8, color: st[5], bold: true });
      txt(s, st[1], x + 0.24, 2.16, 3.4, 0.34, { fontSize: 15, color: C.navy, bold: true });
      txt(s, st[2], x + 0.24, 2.58, 3.42, 0.52, { fontSize: 8.4, color: C.muted, lineSpacingMultiple: 1.16 });
      line(s, x + 0.24, 3.2, 3.46, C.line, 0.55);
      bullets(s, st[3], x + 0.24, 3.38, 3.42, 1.32, { fontSize: 8.3, gap: 5 });
      txt(s, st[4], x + 0.24, 4.82, 3.42, 0.36, { fontSize: 7.7, color: st[5], bold: true, lineSpacingMultiple: 1.1 });
    });

    card(s, M, 5.56, 7.5, 1.08, { fill: C.white });
    txt(s, "扩大 OTA 前的三道门", M + 0.24, 5.74, 2.2, 0.26, { fontSize: 10, color: C.navy, bold: true });
    const gates = [["医学有效性审查", C.blue2], ["驾驶安全 / HMI 测试", C.warn], ["隐私与数据合规评审", C.teal]];
    gates.forEach((g, i) => {
      const x = M + 0.24 + i * 2.34;
      rect(s, x, 6.08, 2.18, 0.36, g[1] === C.warn ? C.warnBg : (g[1] === C.teal ? C.teal2 : C.infoBg), { radius: 0.04 });
      txt(s, g[0], x, 6.08, 2.18, 0.36, { fontSize: 8, color: g[1], bold: true, align: "center", valign: "middle" });
    });

    card(s, 8.36, 5.56, 4.35, 1.08, { fill: C.navy, line: C.navy });
    txt(s, "核心指标", 8.62, 5.74, 1.2, 0.24, { fontSize: 9.4, color: C.teal3, bold: true });
    txt(s, "激活 / 周活 · 有效闭环率 · 误报漏报\n救援成功 · 投诉 · 续费 / 车队续约", 8.62, 6.04, 3.8, 0.48, { fontSize: 8.2, color: C.white, lineSpacingMultiple: 1.18 });
    source(s, "*月份、车型、人数与组织分工均为面试示意；实际以资源、定点和合规评估为准。", 6.75);
  }

  // P23 商业价值
  {
    const s = base(pptx, 23, "05 商业与生态", "五类付费方：卖体验、服务履约与效率，不卖健康数据", "健康数据本身不是商品；可持续收入来自整车差异化、会员、车队效率、服务分成与风险减量。");
    const rows = [
      ["付费方", "产品包 / 付费点", "收入逻辑", "前提"],
      ["C 端用户", "高级趋势、个性化养生计划、问诊次数、家庭档案、就医绿通", "会员订阅 / 按次", "自愿续费"],
      ["整车与选装", "G1–G3 服务包、高配权益、后续 OTA 订阅", "整车溢价 / 权益采购", "G0 不收费墙"],
      ["B 端车队", "疲劳与休息管理、安全报告、司机福利、最小状态看板", "按车 / 席位 SaaS", "不做惩罚性考核"],
      ["医疗与健康", "互联网医院、体检、中医康养、合规药品零售的预约与履约", "服务分成 / 佣金", "资质与广告合规"],
      ["能源 / 保险", "充电休息权益、站点导流；保险风险减量与安全服务", "合作费 / 服务费", "数据与核保隔离"],
    ];
    table(s, rows, M, 1.64, 7.72, {
      colW: [1.18, 3.48, 1.52, 1.54],
      rowH: [0.38, 0.74, 0.74, 0.74, 0.74, 0.74],
      fontSize: 7.9,
      headerSize: 8.2,
    });

    card(s, 8.58, 1.64, 4.13, 4.08, { fill: C.navy, line: C.navy });
    txt(s, "增长飞轮", 8.84, 1.88, 2.0, 0.3, { fontSize: 12, color: C.white, bold: true });
    txt(s, "效果与信任，而不是数据倒卖", 8.84, 2.24, 3.5, 0.24, { fontSize: 8.3, color: "9FB4CD" });
    const fly = ["更多车型与授权场景", "更完整的服务闭环", "更好的干预效果与留存", "更多医疗 / 能源伙伴", "更强整车差异化"];
    fly.forEach((t, i) => {
      const y = 2.64 + i * 0.56;
      circleNum(s, String(i + 1), 8.86, y, 0.3, { fill: i === 4 ? C.teal : C.blue2, fontSize: 8 });
      txt(s, t, 9.32, y - 0.01, 3.0, 0.32, { fontSize: 8.8, color: C.white, bold: true, valign: "middle" });
      if (i < fly.length - 1) txt(s, "↓", 8.93, y + 0.31, 0.18, 0.18, { fontSize: 9, color: "6F8CAE" });
    });
    txt(s, "↺ 续费、口碑与安全结果反哺获客", 8.86, 5.42, 3.5, 0.2, { fontSize: 7.6, color: C.teal3, bold: true });

    const rules = [
      ["不卖健康原始数据", C.danger, C.dangerBg, "合作只提供脱敏聚合结果或安全服务"],
      ["不做焦虑营销", C.brown, C.brown2, "风险提示与商业推荐严格分离"],
      ["急救与基础安全不付费墙", C.green, C.greenBg, "SOS/eCall、基础疲劳提示全系可用"],
    ];
    rules.forEach((r, i) => {
      const x = M + i * 4.13;
      card(s, x, 5.98, 3.94, 0.66, { fill: r[2], line: r[2] });
      txt(s, r[0], x + 0.2, 6.06, 3.54, 0.24, { fontSize: 9.2, color: r[1], bold: true });
      txt(s, r[3], x + 0.2, 6.34, 3.54, 0.2, { fontSize: 7.2, color: C.muted });
    });
  }

  // P24 生态资源
  {
    const s = base(pptx, 24, "05 商业与生态", "内部协同优先，外部五层补位，不自建所有能力", "吉利提供车、AI、出行与能源场景；医疗机构和专业伙伴负责医学专业性、服务履约与资质。");
    const layers = [
      ["医疗与急救", "三甲医院、互联网医院、体检、急救 / eCall 服务商", "医学审核、问诊、转诊、急救与随访", C.danger],
      ["中医资源", "中医药院校及附属医院、合规中医馆、香氛 / 导引品牌", "养生知识库、体质内容、产品与效果评测", C.brown],
      ["技术供应商", "座舱芯片、DMS、麦克风、生理 / 毫米波、环境传感、大模型", "硬件与算法接入、车规验证、隐私安全", C.blue2],
      ["出行与能源", "曹操等出行平台、车队 / 物流、充电运营、高速服务区", "司机试点、休息权益、补能与线下触点", C.teal],
      ["保险与康养", "财险 / 寿险、健康管理、康复与养老机构", "风险减量、术后 / 慢病随访、康养权益", C.green],
    ];
    layers.forEach((it, i) => {
      const y = 1.64 + i * 0.98;
      card(s, M, y, 8.0, 0.86, { accent: it[3] });
      txt(s, it[0], M + 0.24, y + 0.16, 1.25, 0.28, { fontSize: 9.6, color: C.navy, bold: true });
      txt(s, it[1], M + 1.5, y + 0.12, 3.22, 0.6, { fontSize: 8.1, color: C.text, valign: "middle", lineSpacingMultiple: 1.12 });
      txt(s, it[2], M + 4.88, y + 0.12, 2.86, 0.6, { fontSize: 8.1, color: C.muted, valign: "middle", lineSpacingMultiple: 1.12 });
    });

    card(s, 8.86, 1.64, 3.85, 3.55, { fill: C.navy, line: C.navy });
    txt(s, "吉利内部协同清单", 9.12, 1.88, 3.3, 0.3, { fontSize: 11.5, color: C.white, bold: true });
    bullets(s, [
      "研究院 / 健康汽车项目与整车安全团队",
      "Flyme Auto、Eva 与星睿智算 / 全域 AI",
      "千里浩瀚、DMS 与车辆只读信号",
      "银河、领克、极氪等多品牌车型",
      "远程 / 曹操出行与车队场景",
      "吉利能源、充电与休息权益",
    ], 9.12, 2.34, 3.3, 2.3, { fontSize: 8.3, color: "D4E0ED", gap: 7 });
    txt(s, "具体复用范围以内部组织与车型定点为准", 9.12, 4.82, 3.28, 0.24, { fontSize: 7.1, color: "8FA8C4" });

    card(s, 8.86, 5.39, 3.85, 1.23, { fill: C.teal2, line: "CDE4E1" });
    txt(s, "合作四步路径", 9.12, 5.58, 2.0, 0.26, { fontSize: 9.8, color: C.teal, bold: true });
    txt(s, "联合研究 / 标准 → 车型定点与接入\n→ 服务上线与分成 → 年度合规和效果审计", 9.12, 5.94, 3.32, 0.52, { fontSize: 8.3, color: C.text, bold: true, lineSpacingMultiple: 1.2 });
    source(s, "公开历史：吉利汽车研究院与浙江中医药大学曾于 2021 年共建“健康汽车研究中心”；现状及其他机构合作须面试前核实。", 6.75);
  }
};
