"use strict";

module.exports = function pages11to20(pptx, K) {
  const { C, M, CW, txt, rect, line, card, pill, circleNum, bullets, base, table } = K;

  // P11 四状态
  {
    const s = base(pptx, 11, "03 场景与消息", "行驶中不打扰，驻车时可服务，家充时做长期管理", "用车辆状态机决定服务深度，从根本上解决“健康功能导致分心”的质疑。");
    const states = [
      ["D 挡 / 车速 > 0", "行驶中", C.danger, ["仅 M0 极简、M1 预警、M2 紧急", "语音优先，卡片短时呈现", "禁止视频问诊、舌诊、长问卷", "禁止长报告与复杂支付"]],
      ["P 挡", "驻车休息", C.blue2, ["呼吸放松与快速自测", "座椅 / 香氛 / 音乐干预", "用药提醒与在线咨询", "就医导航需用户确认"]],
      ["P 挡 + 充电", "公共快充", C.teal, ["15–40 分钟完整恢复闭环", "自测—解读—养生—问诊—归档", "全程在车机完成，无需下车", "驿站仅是可选线下履约"]],
      ["家充 / 夜间", "长期管理", C.brown, ["睡眠、环境与充电协同", "晨间趋势简报", "家庭授权与用药复诊提醒", "影像默认本地、非必要不采集"]],
    ];
    states.forEach((st, i) => {
      const x = M + i * 3.06;
      card(s, x, 1.64, 2.91, 4.42, { topBar: st[2] });
      txt(s, st[0], x + 0.22, 1.88, 2.5, 0.22, { fontSize: 7.8, color: st[2], bold: true });
      txt(s, st[1], x + 0.22, 2.16, 2.5, 0.36, { fontSize: 16, color: C.navy, bold: true });
      line(s, x + 0.22, 2.66, 2.47, C.line, 0.6);
      bullets(s, st[3], x + 0.22, 2.86, 2.48, 2.9, { fontSize: 8.8, gap: 8, lineSpacingMultiple: 1.14 });
    });
    rect(s, M, 6.24, CW, 0.48, C.navy, { radius: 0.05 });
    txt(s, "乘客与司机区分：不主动采集乘客健康信息；乘客可主动求助；隐私模式可一键关闭采集。", M + 0.24, 6.24, CW - 0.48, 0.48, { fontSize: 9, color: C.white, bold: true, valign: "middle" });
  }

  // P12 快充恢复
  {
    const s = base(pptx, 12, "03 场景与消息", "快充/驻车 18 分钟“车机恢复模式”", "不用下车找驿站，车机就是健康服务舱；等待时间变成可预期的健康服务窗口。");
    card(s, M, 1.64, 3.2, 4.98, { fill: C.teal, line: C.teal });
    txt(s, "充电等待", 0.9, 1.94, 2.4, 0.26, { fontSize: 9, color: "D5EFEC", bold: true });
    txt(s, "18", 0.88, 2.28, 1.24, 0.9, { fontSize: 46, color: C.white, bold: true });
    txt(s, "分钟", 2.22, 2.78, 0.8, 0.32, { fontSize: 12, color: C.white, bold: true });
    txt(s, "示例时长，可按充电曲线调整", 0.9, 3.24, 2.55, 0.44, { fontSize: 8.2, color: "D5EFEC" });
    line(s, 0.9, 3.82, 2.55, "6FB3B2", 0.7);
    txt(s, "无需下车", 0.9, 4.04, 2.4, 0.3, { fontSize: 12, color: C.white, bold: true });
    txt(s, "无需额外设备", 0.9, 4.42, 2.4, 0.3, { fontSize: 12, color: C.white, bold: true });
    txt(s, "可连接在线医生", 0.9, 4.8, 2.4, 0.3, { fontSize: 12, color: C.white, bold: true });
    rect(s, 0.9, 5.42, 2.62, 0.82, "0B6973", { radius: 0.06 });
    txt(s, "验证：接受率 / 完成率\n主观疲劳改善 / 7 日复访", 1.04, 5.52, 2.36, 0.62, { fontSize: 8.2, color: C.white, lineSpacingMultiple: 1.18 });

    const steps = [
      ["1", "询问与授权", "识别充电/驻车后主动询问；默认不采集敏感信息。", C.blue2],
      ["2", "快速感知", "DMS/摄像头评估疲劳，语音问答；有外设可复测，无外设不伪造测量。", C.teal],
      ["3", "状态解读", "生成疲劳/压力/睡眠不足风险与可执行建议，不给疾病诊断。", C.brown],
      ["4", "座舱干预", "呼吸 + 五音/香氛/座椅/空调；提供节气养生、饮食与导引建议。", C.green],
      ["5", "服务闭环", "一页报告入档；按需问诊、体检或复诊预约；下次上车复评。", C.danger],
    ];
    steps.forEach((st, i) => {
      const y = 1.64 + i * 1.0;
      card(s, 4.08, y, 8.63, 0.88, { accent: st[3] });
      circleNum(s, st[0], 4.3, y + 0.26, 0.34, { fill: st[3], fontSize: 9 });
      txt(s, st[1], 4.82, y + 0.14, 1.55, 0.28, { fontSize: 10.5, color: C.navy, bold: true });
      txt(s, st[2], 6.48, y + 0.12, 5.96, 0.64, { fontSize: 8.9, color: C.muted, valign: "middle", lineSpacingMultiple: 1.12 });
    });
    txt(s, "商业延伸：品牌权益、充电/休息点联名、健康会员；不把驿站作为主路径。", 4.12, 6.7, 8.4, 0.2, { fontSize: 7.8, color: C.faint });
  }

  // P13 通勤长途与车队
  {
    const s = base(pptx, 13, "03 场景与消息", "通勤、长途与网约车：疲劳、压力、久坐、用药一套处置", "C 端少打扰，B 端可管理；车队只获取安全调度所需的最小状态。");
    const cols = [
      ["日常通勤", "疲劳 / 压力 / 久坐", ["语音“3 分钟减压”与呼吸引导", "座椅、空调、氛围灯协同", "路怒时先降噪降温，不说教"], C.blue2],
      ["长途驾驶", "连续驾驶 / 用药 / 复诊", ["驾驶时长 + DMS + 可选心率趋势", "分级提醒进服务区，导航休息点", "用药与复诊提醒，不干扰导航"], C.teal],
      ["网约车 / 货运", "疲劳 / 久坐 / 作息", ["司机端专属休息任务", "M1 建议停止接单/休息", "M2 触发 eCall/120 与紧急联系人"], C.danger],
    ];
    cols.forEach((c, i) => {
      const x = M + i * 4.13;
      card(s, x, 1.64, 3.94, 2.72, { topBar: c[3] });
      txt(s, c[0], x + 0.24, 1.9, 3.35, 0.32, { fontSize: 13, color: C.navy, bold: true });
      txt(s, c[1], x + 0.24, 2.28, 3.35, 0.24, { fontSize: 8.4, color: c[3], bold: true });
      bullets(s, c[2], x + 0.24, 2.68, 3.42, 1.45, { fontSize: 8.8, gap: 6 });
    });
    card(s, M, 4.58, 7.72, 2.04, { fill: C.navy, line: C.navy });
    txt(s, "车队侧只显示最小状态", M + 0.26, 4.82, 3.2, 0.28, { fontSize: 11, color: C.white, bold: true });
    const statuses = [["正常", C.green], ["建议休息", C.warn], ["紧急", C.danger]];
    statuses.forEach((st, i) => {
      pill(s, st[0], M + 0.28 + i * 1.55, 5.28, 1.3, { fill: "123566", color: st[1] === C.green ? "7FD3AE" : (st[1] === C.warn ? "F0C27B" : "F0A49B"), line: "2B4B76", fontSize: 8.6 });
    });
    txt(s, "不向雇主展示具体诊断、原始影像、详细健康档案；\n数据仅用于安全调度与福利，不用于惩罚性考核。", M + 0.28, 5.78, 6.9, 0.62, { fontSize: 9, color: "B9C9DC", lineSpacingMultiple: 1.2 });
    card(s, 8.58, 4.58, 4.13, 2.04, { fill: C.brown2, line: "EAD8C5" });
    txt(s, "商业闭环", 8.84, 4.82, 3.2, 0.28, { fontSize: 11, color: C.brown, bold: true });
    bullets(s, ["车队 SaaS 按车/席位月费", "平台司机福利与安全采购", "保险风险减量合作（数据隔离）", "乘客可主动 SOS，不被主动识别"], 8.84, 5.22, 3.55, 1.22, { fontSize: 8.6, gap: 4 });
  }

  // P14 家充与家庭
  {
    const s = base(pptx, 14, "03 场景与消息", "白天管安全，夜间管恢复，长期管一家人的依从性", "家充是长时间、可预期的数据同步与休息窗口，但必须少采集、本地优先、成员独立授权。");
    card(s, M, 1.64, 4.1, 4.98, { fill: C.navy, line: C.navy });
    txt(s, "夜间静默 → 晨间简报", 0.9, 1.94, 3.5, 0.3, { fontSize: 11.5, color: C.white, bold: true });
    rect(s, 0.9, 2.44, 3.54, 1.5, "102E5F", { radius: 0.08 });
    txt(s, "昨晚恢复趋势", 1.1, 2.62, 2.0, 0.24, { fontSize: 8.4, color: "9FB4CD" });
    txt(s, "睡眠 6h42m  ·  HRV 平稳", 1.1, 2.94, 3.05, 0.3, { fontSize: 11, color: C.white, bold: true });
    txt(s, "建议：今晚提前 30 分钟休息", 1.1, 3.38, 3.05, 0.26, { fontSize: 8.6, color: C.teal3 });
    rect(s, 0.9, 4.16, 3.54, 1.5, C.white, { radius: 0.08 });
    txt(s, "家庭授权", 1.1, 4.34, 2.0, 0.24, { fontSize: 8.4, color: C.muted });
    txt(s, "父亲的用药提醒已完成", 1.1, 4.66, 3.05, 0.3, { fontSize: 10.5, color: C.navy, bold: true });
    txt(s, "仅共享提醒状态，不共享全部健康明细", 1.1, 5.1, 3.1, 0.38, { fontSize: 8.2, color: C.muted });
    txt(s, "家庭账号 ≠ 数据共享授权", 0.92, 5.98, 3.45, 0.28, { fontSize: 9, color: C.teal3, bold: true });

    const items = [
      ["夜间静默", "插枪后关闭非必要提示；空调、座椅、氛围灯按睡眠场景调节，不干预三电与充电策略。", C.blue2],
      ["睡眠与恢复", "有毫米波/座椅/穿戴时记录趋势；无设备只提供睡眠日记、环境建议与主观评分。", C.teal],
      ["晨间简报", "车机/手机摘要趋势；连续异常只建议复测、调整作息或咨询医生，不做疾病结论。", C.green],
      ["家庭协同", "一人一档；子女经授权查看父母用药/复诊提醒或异常求助，不默认查看全部明细。", C.brown],
      ["中医养生", "按节气与体质问卷提供作息、情志、饮食、导引建议；不开方、不推荐具体处方制剂。", C.danger],
    ];
    items.forEach((it, i) => {
      const y = 1.64 + i * 1.0;
      card(s, 4.98, y, 7.73, 0.88, { accent: it[2] });
      txt(s, it[0], 5.24, y + 0.14, 1.35, 0.28, { fontSize: 10.2, color: C.navy, bold: true });
      txt(s, it[1], 6.62, y + 0.12, 5.82, 0.64, { fontSize: 8.8, color: C.muted, valign: "middle", lineSpacingMultiple: 1.12 });
    });
  }

  // P15 消息分级
  {
    const s = base(pptx, 15, "03 场景与消息", "消息分级：提示、预警、紧急、未覆盖必须分开设计", "消息级别决定交互强度和处置权限；安全优先级高于商业推荐，所有级别可确认、可追溯、可复盘。");
    const rows = [
      ["级别", "典型触发", "车机呈现与动作", "确认 / 留痕"],
      [{ text: "M0 主动提示", color: C.info, bold: true, fill: C.infoBg }, "科普、节气、久坐、用药/休息提醒、充电恢复邀请", "可忽略的轻提示；行驶中仅语音/极简卡片；不贴疾病标签，不打断导航", "记录曝光/忽略；不保存敏感推断"],
      [{ text: "M1 预警", color: C.warn, bold: true, fill: C.warnBg }, "持续疲劳、分心、压力/HRV/血压趋势异常、CO₂/PM2.5 过高", "分级声光/震动、座椅/空调/通风；建议停车休息、复测或导航；去休息点/医院需确认", "记录触发依据、确认/拒绝与处置结果；事件脱敏"],
      [{ text: "M2 紧急处理", color: C.danger, bold: true, fill: C.dangerBg }, "碰撞、驾驶员失能、疑似胸痛/卒中、严重低血糖、用户 SOS", "强警示 + 人工坐席/eCall/120；发送位置与紧急联系人；按既有安全功能双闪/解锁；持续语音确认", "事件记录/录音（依法告知）、救援回执、事后随访"],
      [{ text: "M3 未覆盖兜底", color: C.gray, bold: true, fill: C.grayBg }, "低置信、新症状、传感器异常、多模态冲突、离线、模型拒答、特殊人群", "明确说“无法判断”，不给病名/处方；转人工/互联网医生/120；引导停车或线下就医", "标记待复核，进入人工抽检与规则/知识库迭代"],
    ];
    table(s, rows, M, 1.64, CW, {
      colW: [1.55, 3.0, 4.75, 2.79],
      rowH: [0.4, 0.92, 1.02, 1.1, 1.02],
      fontSize: 8.3,
      headerSize: 8.8,
    });
    rect(s, M, 6.32, CW, 0.4, C.navy, { radius: 0.04 });
    txt(s, "统一闭环：提示 → 确认 → 记录 → 留痕 → 复盘     ｜     M0–M3 是消息级别，L0–L3 是数据授权级别，不可混写。", M + 0.2, 6.32, CW - 0.4, 0.4, { fontSize: 8.4, color: C.white, bold: true, valign: "middle" });
  }

  // P16 兜底
  {
    const s = base(pptx, 16, "03 场景与消息", "系统未覆盖与失效兜底：真正的安全设计，是知道自己“不知道”", "对未知症状、传感器失效、离线、授权撤回和特殊人群，必须有明确降级路径，不能让 AI 硬答。");
    const items = [
      ["新症状 / 罕见病", "不猜病名；标准急症问询 + 人工/120。", C.gray],
      ["传感器故障 / 遮挡", "降级语音/手动，提示检修，不伪造测量。", C.blue2],
      ["低置信 / 多模态冲突", "显示仅供参考，建议复测或人工确认。", C.teal],
      ["无网络 / 云端故障", "端侧规则、离线急救卡与基础语音继续可用。", C.green],
      ["未登录 / 撤回授权", "基础安全、SOS/eCall 不依赖健康授权。", C.brown],
      ["孕产 / 儿童 / 老人等", "保守阈值与通用建议，优先专业医疗评估。", C.warn],
      ["误报漏报 / 用户申诉", "一键反馈、人工复核、事件回放与 OTA 回滚。", C.danger],
      ["事故 / 断电 / 重启", "复用碰撞信号、独立 eCall 与备用电源（按配置）。", C.navy],
    ];
    items.forEach((it, i) => {
      const x = M + (i % 4) * 3.06, y = 1.64 + Math.floor(i / 4) * 1.76;
      card(s, x, y, 2.91, 1.6, { accent: it[2] });
      txt(s, it[0], x + 0.24, y + 0.2, 2.5, 0.3, { fontSize: 9.8, color: C.navy, bold: true });
      txt(s, it[1], x + 0.24, y + 0.62, 2.46, 0.78, { fontSize: 8.6, color: C.muted, lineSpacingMultiple: 1.16 });
    });
    card(s, M, 5.34, 7.72, 1.34, { fill: C.dangerBg, line: "EED4CF" });
    txt(s, "驾驶防打扰", M + 0.24, 5.54, 1.5, 0.28, { fontSize: 10.5, color: C.danger, bold: true });
    txt(s, "行驶中禁视频、长文、舌诊、问卷与支付；非安全通知合并；夜间免打扰；商业推荐不得进入 M1/M2。", M + 0.24, 5.9, 7.2, 0.58, { fontSize: 8.8, color: C.text, lineSpacingMultiple: 1.16 });
    card(s, 8.58, 5.34, 4.13, 1.34, { fill: C.navy, line: C.navy });
    txt(s, "责任边界", 8.82, 5.54, 2.0, 0.28, { fontSize: 10.5, color: C.teal3, bold: true });
    txt(s, "AI 不诊断、不直接控制转向/制动/动力；诊断由医疗机构负责，整车安全由既有安全体系兜底。", 8.82, 5.9, 3.62, 0.62, { fontSize: 8.5, color: "C9D6E6", lineSpacingMultiple: 1.14 });
  }

  // P17 技术实现路径
  {
    const s = base(pptx, 17, "04 技术与落地", "技术实现路径：先复用现有传感器，再按车型增加生理感知", "健康域只读取低压座舱与车辆只读信号；间接特征不得包装成医学诊断。");
    card(s, M, 1.64, 7.5, 4.58, {});
    txt(s, "六类输入", M + 0.24, 1.86, 2.0, 0.28, { fontSize: 11, color: C.blue, bold: true });
    const inputs = [
      ["视觉", "DMS/舱内摄像头：疲劳、分心、视线、情绪；舌诊/面色仅 P 挡 + 单独授权。"],
      ["语音", "麦克风阵列/声纹：交互、情绪与呼吸线索；咳嗽/呼吸声等不直接诊断。"],
      ["接触 / 雷达", "方向盘/座椅心率、HRV、呼吸、体动；毫米波存在/睡眠监测（按配置）。"],
      ["环境", "温度、湿度、PM2.5、CO₂、VOC、噪声、光照。"],
      ["车辆信号（只读）", "车速、挡位、驾驶时长、安全带、碰撞、充电状态、续航/里程。"],
      ["可选外设", "手表/手环、血压计、血糖仪、体脂秤；蓝牙或账号接入，非必需。"],
    ];
    inputs.forEach((it, i) => {
      const y = 2.28 + i * 0.63;
      if (i > 0) line(s, M + 0.24, y - 0.08, 7.0, "EDF1F5", 0.5);
      txt(s, it[0], M + 0.24, y, 1.42, 0.26, { fontSize: 9, color: C.navy, bold: true });
      txt(s, it[1], M + 1.72, y - 0.01, 5.5, 0.5, { fontSize: 8.4, color: C.muted, lineSpacingMultiple: 1.1 });
    });
    card(s, 8.36, 1.64, 4.35, 2.64, { fill: C.dangerBg, line: "EED4CF" });
    txt(s, "四条红线", 8.62, 1.88, 2.0, 0.28, { fontSize: 11, color: C.danger, bold: true });
    ["不接高压 / 三电控制", "不碰转向 / 制动", "不做疾病诊断", "不因拒绝授权停用基础安全"].forEach((t, i) => {
      circleNum(s, String(i + 1), 8.62, 2.34 + i * 0.44, 0.26, { fill: C.danger, fontSize: 7 });
      txt(s, t, 9.02, 2.34 + i * 0.44, 3.35, 0.26, { fontSize: 9, color: C.text, bold: true, valign: "middle" });
    });
    card(s, 8.36, 4.48, 4.35, 1.74, { fill: C.pale, line: "D5E2F0" });
    txt(s, "数据分级建议", 8.62, 4.68, 2.4, 0.26, { fontSize: 10, color: C.blue, bold: true });
    txt(s, "L0 公开内容\nL1 一般车况\nL2 个人健康 / 习惯\nL3 生物识别与精确行踪", 8.62, 5.04, 3.5, 1.02, { fontSize: 8.6, color: C.text, lineSpacingMultiple: 1.22 });
    rect(s, M, 6.38, CW, 0.34, C.teal2, { radius: 0.04 });
    txt(s, "最终分级与采集范围以吉利数据安全制度及法务评审为准。", M + 0.18, 6.38, CW - 0.36, 0.34, { fontSize: 8, color: C.teal, valign: "middle" });
  }

  // P18 架构
  {
    const s = base(pptx, 18, "04 技术与落地", "技术架构：端侧实时、车机编排、云端知识与服务", "不是把所有数据传到云端，而是按实时性、敏感度和服务责任分配算力与数据。");
    const layers = [
      ["端侧 / 安全域", "实时 + 本地", C.danger, ["信号采集与预处理", "疲劳/失能等实时规则", "语音唤醒、降噪、敏感特征本地处理", "离线急救卡与基础安全"]],
      ["车机健康域", "编排 + 交互", C.teal, ["统一账号、授权中心与档案索引", "对话与 Agent 编排、场景引擎", "语音/卡片/氛围/HMI", "审计日志与断点续传"]],
      ["云端", "知识 + 长期服务", C.blue2, ["医学/中医 RAG 知识库", "长期趋势、模型评测与训练", "互联网医院/急救/保险服务网关", "B 端脱敏看板"]],
    ];
    layers.forEach((l, i) => {
      const x = M + i * 4.13;
      card(s, x, 1.64, 3.94, 3.3, { topBar: l[2] });
      txt(s, l[0], x + 0.24, 1.92, 3.35, 0.32, { fontSize: 13, color: C.navy, bold: true });
      pill(s, l[1], x + 0.24, 2.32, 1.35, { fill: C.pale, color: l[2], fontSize: 7.8 });
      bullets(s, l[3], x + 0.24, 2.78, 3.42, 1.9, { fontSize: 8.8, gap: 7 });
      if (i < 2) txt(s, "→", x + 3.94, 3.0, 0.19, 0.3, { fontSize: 15, color: C.faint, align: "center" });
    });
    rect(s, M, 5.14, CW, 0.56, C.navy, { radius: 0.05 });
    txt(s, "外部服务：医疗机构 / 急救 / 体检药品 / 保险 / 充电与车队平台 —— 统一服务网关、资质审核、数据协议与 SLA", M + 0.24, 5.14, CW - 0.48, 0.56, { fontSize: 8.8, color: C.white, bold: true, valign: "middle" });
    const principles = [
      ["原始影像/声纹默认不出车", C.teal],
      ["健康库与营销/广告/UBI 核保隔离", C.danger],
      ["驻车/充电/Wi-Fi 同步，行驶中只传必要安全事件", C.blue2],
    ];
    principles.forEach((p, i) => {
      const x = M + i * 4.13;
      card(s, x, 5.92, 3.94, 0.72, { fill: C.white });
      txt(s, p[0], x + 0.2, 5.92, 3.54, 0.72, { fontSize: 8.3, color: p[1], bold: true, valign: "middle", align: "center" });
    });
  }

  // P19 技术演进
  {
    const s = base(pptx, 19, "04 技术与落地", "技术发展及作用：RAG → Agent → 具身大模型 → 世界大模型", "四级分别解决可信知识、任务执行、主动干预、预测与资源优化；红线不随技术升级放宽。");
    const stages = [
      ["L1", "大模型 + RAG", "现在–2027*", "说得准、有依据", ["健康科普与报告解读", "中医养生与分诊导诊", "引用来源、可拒答、专家审核"], "门槛：幻觉率与医学抽检", C.blue2],
      ["L2", "AI Agent", "2027–2028*", "办得成、可闭环", ["提醒、复测、预约、导航", "问诊、支付、家属通知", "权限、确认、撤销与留痕"], "门槛：工具调用安全与审计", C.teal],
      ["L3", "传感器 + 具身大模型", "2028–2030*", "看得见、会干预", ["视觉/语音/生理/环境融合", "座椅/空调/香氛/音响协同", "端侧实时与个性化"], "门槛：误报、成本与车规验证", C.brown],
      ["L4", "世界大模型 / 数字孪生", "2030+*", "可预测、可优化资源", ["人—车—路—环境—健康时序", "疲劳风险预测与干预模拟", "车队/城市医疗资源调度"], "门槛：因果验证与隐私计算", C.navy],
    ];
    stages.forEach((st, i) => {
      const x = M + i * 3.06;
      card(s, x, 1.64, 2.91, 4.52, { topBar: st[6] });
      txt(s, st[0], x + 0.22, 1.86, 0.55, 0.24, { fontSize: 8.4, color: st[6], bold: true });
      txt(s, st[2], x + 0.82, 1.86, 1.85, 0.24, { fontSize: 7.4, color: C.faint, align: "right" });
      txt(s, st[1], x + 0.22, 2.2, 2.5, 0.58, { fontSize: 12.2, color: C.navy, bold: true, lineSpacingMultiple: 1.05 });
      txt(s, st[3], x + 0.22, 2.88, 2.5, 0.3, { fontSize: 9.2, color: st[6], bold: true });
      bullets(s, st[4], x + 0.22, 3.34, 2.48, 1.72, { fontSize: 8.4, gap: 7 });
      line(s, x + 0.22, 5.24, 2.47, C.line, 0.6);
      txt(s, st[5], x + 0.22, 5.4, 2.48, 0.54, { fontSize: 7.8, color: C.muted, bold: true });
    });
    rect(s, M, 6.34, CW, 0.38, C.dangerBg, { radius: 0.04 });
    txt(s, "不变红线：不诊断 · 不直接控车 · 不越权采集 · 不做歧视性定价    ｜    *年份为规划示意，不是量产承诺。", M + 0.2, 6.34, CW - 0.4, 0.38, { fontSize: 8.3, color: C.danger, bold: true, valign: "middle" });
  }

  // P20 RAG + Agent
  {
    const s = base(pptx, 20, "04 技术与落地", "RAG 保证“说得准”，Agent 保证“办得成”", "知识脑与行动手分开治理：大模型不直接做安全判定，也不能无约束调用车控与支付工具。");
    card(s, M, 1.64, 5.92, 3.42, { accent: C.blue2 });
    txt(s, "RAG 知识脑", M + 0.26, 1.88, 3.0, 0.3, { fontSize: 12.5, color: C.blue, bold: true });
    txt(s, "可信知识 → 有据回答 → 风险分流", M + 0.26, 2.24, 5.2, 0.24, { fontSize: 8.6, color: C.muted });
    bullets(s, [
      "知识源：指南、药品说明书、急救规范、中医养生规范、合作医院内容；版本化与专家审核。",
      "检索：按人群、场景、地域、车型与授权范围；回答附来源和更新时间。",
      "生成：无可靠依据即拒答或转人工；禁止诊断、处方、疗效承诺与具体中药处方。",
      "评测：引用命中率、准确率、拒答率、有害输出率、幻觉率与医生抽检。",
      "升级：模型/知识库回归测试、灰度、版本回滚与内容安全评估。",
    ], M + 0.26, 2.64, 5.35, 2.2, { fontSize: 8.7, gap: 5 });

    card(s, 6.79, 1.64, 5.92, 3.42, { accent: C.teal });
    txt(s, "Agent 行动手", 7.05, 1.88, 3.0, 0.3, { fontSize: 12.5, color: C.teal, bold: true });
    txt(s, "理解意图 → 拆解任务 → 安全调用 → 回执归档", 7.05, 2.24, 5.3, 0.24, { fontSize: 8.6, color: C.muted });
    bullets(s, [
      "工具：座椅/空调/香氛、导航、提醒、电话、预约挂号、支付、档案写入。",
      "流程：意图识别 → 风险分级 → 生成计划 → 用户确认 → 调用工具 → 回执记录。",
      "权限：最小必要、单次授权、敏感操作二次确认、可撤销；不得自行支付或改安全设置。",
      "禁区：不得调用转向/制动/动力；不得修改 M0–M3 安全规则。",
      "商业隔离：医疗建议与广告推荐分库、分策略、分标识，不得因合作改变分级。",
    ], 7.05, 2.64, 5.35, 2.2, { fontSize: 8.7, gap: 5 });

    card(s, M, 5.28, CW, 1.38, { fill: C.navy, line: C.navy });
    txt(s, "统一调用链", M + 0.26, 5.48, 1.4, 0.26, { fontSize: 9.4, color: C.teal3, bold: true });
    const chain = ["意图", "风险分级", "任务计划", "用户确认", "工具执行", "回执 / 审计"];
    chain.forEach((c, i) => {
      const x = M + 1.55 + i * 1.72;
      pill(s, c, x, 5.86, 1.38, { fill: "123566", color: C.white, line: "2B4B76", fontSize: 8.4, h: 0.34 });
      if (i < chain.length - 1) txt(s, "→", x + 1.4, 5.9, 0.28, 0.24, { fontSize: 10, color: "6F8CAE" });
    });
    txt(s, "可审计 · 可降级 · 可回滚", M + 0.26, 6.36, 3.0, 0.2, { fontSize: 7.8, color: "9FB4CD" });
  }
};
