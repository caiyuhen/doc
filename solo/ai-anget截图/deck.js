"use strict";
const pptxgen = require("pptxgenjs");

// ======================================================================
// Minimal inline helpers (no heavy native deps)
// ======================================================================
const H = {
  safeOuterShadow: function (opts) {
    const o = opts || {};
    return {
      type: "outer",
      color:   o.color   || "000000",
      opacity: (o.opacity != null) ? o.opacity : 0.25,
      angle:   (o.angle   != null) ? o.angle   : 45,
      blur:    (o.blur    != null) ? o.blur    : 3,
      offset:  (o.offset  != null) ? o.offset  : 2,
    };
  },
  warnIfSlideHasOverlaps: function (slide, pptx) {
    const idx = pptx && Array.isArray(pptx._slides) ? pptx._slides.indexOf(slide) : -1;
    process.stderr.write("[diag] slide " + (idx >= 0 ? idx + 1 : "?") + " overlap (stub, see format review)\n");
  },
  warnIfSlideElementsOutOfBounds: function (slide, pptx) {
    const idx = pptx && Array.isArray(pptx._slides) ? pptx._slides.indexOf(slide) : -1;
    process.stderr.write("[diag] slide " + (idx >= 0 ? idx + 1 : "?") + " bounds (stub, see format review)\n");
  },
};

// ======================================================================
// Theme setup
// ======================================================================
const pptx = new pptxgen();
pptx.layout = "LAYOUT_WIDE";
pptx.author = "medAg Research Platform";
pptx.company = "维塔大模型 / medAg 团队";
pptx.subject = "产品介绍 · 幻觉规避 · 标书模板矩阵";
pptx.title = "维塔大模型 × medAg 智能体 · 能力对比 / 幻觉规避 / 标书模板介绍";
pptx.theme = {
  headFontFace: "Microsoft YaHei",
  bodyFontFace: "Microsoft YaHei",
  lang: "zh-CN",
};

const W = 13.333;
const HH = 7.5;

// ---- Format constraints (user-required) ----
// Page safety margins: left/right 0.55in, top 0.55in, bottom 0.55in
const SAFE_L = 0.55, SAFE_R = 0.55, SAFE_T = 0.55, SAFE_B = 0.55;
const SAFE_X = SAFE_L;
const SAFE_Y = SAFE_T;
const SAFE_W = W - SAFE_L - SAFE_R; // 12.233
const SAFE_H = HH - SAFE_T - SAFE_B; // 6.4

// Font size tiers:
//   H1 : 34 (range 32-36)
//   H2 : 26 (range 24-28)   primary body / card title
//   H3 : 20 (range 18-22)   secondary / notes / axis labels
//   Note: 16                footers / tiny captions
const FONT = { face: "Microsoft YaHei" };

// ======================================================================
// Color palette (unchanged)
// ======================================================================
const C = {
  deepNavy:    "1E3A8A",
  navy:        "1D4ED8",
  sky:         "0EA5E9",
  teal:        "0D9488",
  green:       "059669",
  emerald:     "10B981",
  amber:       "D97706",
  rose:        "E11D48",
  violet:      "7C3AED",
  purple:      "8B5CF6",
  ink:         "0F172A",
  inkSoft:     "334155",
  gray:        "64748B",
  line:        "CBD5E1",
  bgSoft:      "F1F5F9",
  bgBrand:     "EEF2FF",
  accent:      "DBEAFE",
  white:       "FFFFFF",
};

// ======================================================================
// Shared layout helpers — ALL use Microsoft YaHei
// ======================================================================
const BAR_H = 0.5; // header bar
const FOOT_H = 0.5;

function addBrandHeader(slide, sectionTitle, sectionIdx) {
  // header
  slide.addShape("rect", {
    x: 0, y: 0, w: W, h: BAR_H,
    fill: { color: C.deepNavy }, line: { color: C.deepNavy, pt: 0 },
  });
  slide.addText("medAg  ×  维塔大模型", {
    x: SAFE_X, y: 0.08, w: 4.8, h: BAR_H - 0.16,
    fontFace: FONT.face, fontSize: 18, bold: true, color: "E0E7FF", valign: "mid",
  });
  slide.addText(sectionTitle || "", {
    x: W - SAFE_R - 7.0, y: 0.08, w: 6.6, h: BAR_H - 0.16,
    fontFace: FONT.face, fontSize: 18, bold: true, color: "BFDBFE", align: "right", valign: "mid",
  });
  if (sectionIdx) {
    slide.addText(sectionIdx, {
      x: W - SAFE_R - 0.75, y: 0.10, w: 0.6, h: 0.30,
      fontFace: FONT.face, fontSize: 14, bold: true, color: C.deepNavy, align: "center", valign: "mid",
      fill: { color: "BFDBFE" }, rectRadius: 0.08,
    });
  }
  // footer
  slide.addShape("line", {
    x: SAFE_X, y: HH - FOOT_H, w: SAFE_W, h: 0,
    line: { color: C.line, pt: 0.5 },
  });
  slide.addText("本资料仅供内部与客户演示使用 · 维塔大模型 © medAg 科研智能体平台", {
    x: SAFE_X, y: HH - FOOT_H + 0.06, w: SAFE_W, h: FOOT_H - 0.14,
    fontFace: FONT.face, fontSize: 16, color: C.gray, align: "center", valign: "mid",
  });
}

function addH1(slide, text, sub) {
  const y = BAR_H + 0.32;
  slide.addText(text, {
    x: SAFE_X, y, w: SAFE_W, h: 0.62,
    fontFace: FONT.face, fontSize: 34, bold: true, color: C.ink,
  });
  if (sub) {
    slide.addText(sub, {
      x: SAFE_X, y: y + 0.68, w: SAFE_W, h: 0.42,
      fontFace: FONT.face, fontSize: 20, color: C.gray,
    });
  }
}

/** Bullet list — with explicit tier font sizes (H2/H3) */
function addBullets(slide, opts) {
  const x = opts.x, y = opts.y, w = opts.w, h = opts.h;
  const fontSize = opts.large ? 26 : 20;
  const color    = opts.color || C.inkSoft;
  const before   = (opts.before != null) ? opts.before : 10;
  const after    = (opts.after  != null) ? opts.after  : 16;
  const runs = [];
  opts.items.forEach((it, i) => {
    const level = it.level || 0;
    const bullet = (it.bullet === false) ? false : { indent: level * 34 + 26 };
    runs.push({
      text: it.text,
      options: {
        bullet,
        breakLine: (i < opts.items.length - 1),
        fontSize,
        fontFace: FONT.face,
        color: it.color || color,
        bold: !!it.bold,
      },
    });
  });
  slide.addText(runs, {
    x, y, w, h, valign: "top",
    paraSpaceBefore: before,
    paraSpaceAfter: after,
    lineSpacingMultiple: opts.lineSpace || 1.28,
  });
}

function addKpiTile(slide, x, y, w, h, kpi, subtitle, kpiColor) {
  slide.addShape("roundRect", {
    x, y, w, h,
    fill: { color: C.white },
    line: { color: C.line, pt: 1 },
    rectRadius: 0.1,
    shadow: H.safeOuterShadow({ color: "0F172A", opacity: 0.06, blur: 2, angle: 45, offset: 1.2 }),
  });
  // ------------------ adaptive fonts (robust to tight tile heights) ------------------
  // Tier bands: H1=32-36, H2=24-28, H3=18-22, MINI=13-17
  let valuePt, subPt, padTop, padBottom;
  if (h >= 1.15) {
    valuePt = 26; subPt = 20; padTop = 0.08; padBottom = 0.10;   // H2+H3 (spacious)
  } else if (h >= 0.85) {
    valuePt = 22; subPt = 18; padTop = 0.06; padBottom = 0.08;   // H3 mid+H3 low
  } else if (h >= 0.65) {
    valuePt = 20; subPt = 16; padTop = 0.04; padBottom = 0.06;   // H3 low+mini
  } else if (h >= 0.50) {
    valuePt = 18; subPt = 14; padTop = 0.03; padBottom = 0.04;   // H3 min+mini
  } else {
    valuePt = 16; subPt = 13; padTop = 0.02; padBottom = 0.02;   // mini (ultra-tight)
  }
  const LS = 1.25;
  const minValueH = (valuePt / 72.0) * LS + 0.04;
  const minSubH   = (subPt   / 72.0) * LS + 0.04;
  const avail = Math.max(0.01, h - padTop - padBottom);
  // Allocate: give priority to minimums first.
  let valueH = minValueH;
  let subH = minSubH;
  if (valueH + subH <= avail) {
    const extra = avail - (valueH + subH);
    valueH += extra * 0.6;   // 60% extra to value (looks better)
    subH   += extra * 0.4;
  } else {
    // Shrink proportionally if impossible (protect against bad caller height)
    const scale = avail / (valueH + subH);
    valueH *= scale;
    subH   *= scale;
  }
  const valueY = y + padTop;
  const subY   = valueY + valueH;
  slide.addText(kpi, {
    x: x + 0.1, y: valueY, w: w - 0.2, h: valueH,
    fontFace: FONT.face, fontSize: valuePt, bold: true,
    color: kpiColor || C.navy, align: "center", valign: "mid",
    lineSpacingMultiple: LS,
  });
  slide.addText(subtitle, {
    x: x + 0.1, y: subY, w: w - 0.2, h: subH,
    fontFace: FONT.face, fontSize: subPt, color: C.gray, align: "center", valign: "mid",
    lineSpacingMultiple: LS,
  });
}

function addCardHeader(slide, x, y, w, text, color, textColor) {
  slide.addShape("rect", {
    x, y, w, h: 0.52,
    fill: { color: color || C.bgBrand },
    line: { color: color || C.accent, pt: 0 },
    rectRadius: 0.08,
  });
  slide.addText(text, {
    x: x + 0.24, y: y + 0.02, w: w - 0.48, h: 0.48,
    fontFace: FONT.face, fontSize: 22, bold: true,
    color: textColor || C.deepNavy, valign: "mid",
  });
}

/** Chart options base (统一微软雅黑字体与字号层级) */
function chartBase(opts) {
  return Object.assign({
    catAxisLabelFontFace: FONT.face,
    valAxisLabelFontFace: FONT.face,
    legendFontFace: FONT.face,
    titleFontFace: FONT.face,
    dataLabelFontFace: FONT.face,
    catAxisLabelFontSize: 18,
    valAxisLabelFontSize: 18,
    legendFontSize: 18,
    titleFontSize: 20,
    dataLabelFontSize: 18,
  }, opts || {});
}

// ======================================================================
// SLIDES
// ======================================================================

// -------------------- Slide 1 : Cover --------------------
(function() {
  const s = pptx.addSlide();
  s.addShape("rect", { x: 0, y: 0, w: W, h: HH, fill: { color: C.white }, line: { color: C.white } });
  s.addShape("rect", { x: 0, y: 0, w: W, h: BAR_H, fill: { color: C.deepNavy }, line: { color: C.deepNavy } });
  s.addText("medAg  ×  维塔大模型  ·  科研智能体产品介绍", {
    x: SAFE_X, y: 0.08, w: SAFE_W, h: BAR_H - 0.16,
    fontFace: FONT.face, fontSize: 18, color: "DBEAFE", bold: true,
  });

  // Hero
  s.addShape("roundRect", {
    x: SAFE_X, y: 1.05, w: SAFE_W, h: 5.1,
    fill: { color: "EEF2FF" }, line: { color: "DBEAFE", pt: 1 },
    rectRadius: 0.16,
    shadow: H.safeOuterShadow({ color: "1E3A8A", opacity: 0.10, blur: 3, angle: 45, offset: 2 }),
  });
  s.addShape("rect", { x: SAFE_X, y: 1.05, w: 0.2, h: 5.1, fill: { color: C.navy }, line: { color: C.navy } });

  s.addText("维塔大模型 × medAg 科研智能体", {
    x: SAFE_X + 0.6, y: 1.35, w: SAFE_W - 1.2, h: 1.1,
    fontFace: FONT.face, fontSize: 36, bold: true, color: C.deepNavy,
  });
  s.addText("能力对比 · 幻觉规避机制 · 课题标书模板矩阵与地区覆盖", {
    x: SAFE_X + 0.6, y: 2.55, w: SAFE_W - 1.2, h: 0.7,
    fontFace: FONT.face, fontSize: 26, color: C.navy,
  });

  // 4 topic tags (新增：幻觉规避) — fit within SAFE_X+0.6 to W-SAFE_R
  const tagY = 3.6;
  const tags = [
    { label: "01", title: "维塔大模型 vs 常规大模型", color: C.navy },
    { label: "01+", title: "幻觉规避 · 技术 / 落地 / 验证", color: C.violet },
    { label: "02", title: "medAg 智能体 vs 常规大模型", color: C.teal },
    { label: "03", title: "标书标准模板 × 地区覆盖", color: C.amber },
  ];
  const tagStartX = SAFE_X + 0.6;           // 1.15
  const tagEndX = W - SAFE_R;               // 12.783
  const tagGap = 0.2;
  const tagAvailableW = tagEndX - tagStartX; // 11.633
  const tagW = (tagAvailableW - tagGap * (tags.length - 1)) / tags.length; // 2.75825
  tags.forEach((t, i) => {
    const tx = tagStartX + i * (tagW + tagGap);
    s.addShape("roundRect", {
      x: tx, y: tagY, w: tagW, h: 1.35,
      fill: { color: C.white },
      line: { color: C.line, pt: 1 }, rectRadius: 0.12,
      shadow: H.safeOuterShadow({ color: "0F172A", opacity: 0.05, blur: 2, angle: 45, offset: 1 }),
    });
    s.addShape("rect", { x: tx, y: tagY, w: 0.16, h: 1.35, fill: { color: t.color }, line: { color: t.color } });
    s.addText(t.label, {
      x: tx + 0.34, y: tagY + 0.16, w: tagW - 0.5, h: 0.6,
      fontFace: FONT.face, fontSize: 26, bold: true, color: t.color,
    });
    s.addText(t.title, {
      x: tx + 0.34, y: tagY + 0.78, w: tagW - 0.5, h: 0.5,
      fontFace: FONT.face, fontSize: 20, bold: true, color: C.ink, valign: "mid",
    });
  });

  // Footer line — within safe band (SAFE area top)
  s.addText("2026-10  ·  medAg 科研平台产品团队", {
    x: SAFE_X, y: HH - SAFE_B - 0.38, w: SAFE_W, h: 0.36,
    fontFace: FONT.face, fontSize: 18, color: C.gray, align: "center",
  });

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// -------------------- Slide 2 : Agenda --------------------
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "目录 · Agenda", "00");
  addH1(s, "本次演示内容", "从基础模型差异，到幻觉规避机制，再到科研智能体与标书模板矩阵");

  const items = [
    { no: "01", title: "维塔大模型 vs 现有大模型",         sub: "架构 · 行业数据 · 医学能力 · 合规与私有化部署", color: C.navy },
    { no: "01+", title: "维塔大模型幻觉规避机制",         sub: "技术路径 × 落地保障 × 效果验证方案（三大支柱）", color: C.violet },
    { no: "02", title: "medAg (AI Agent) vs 常规大模型",   sub: "工具调用 · 流程编排 · 多源检索 · 证据可追溯", color: C.teal },
    { no: "03", title: "课题标书标准模板与地区覆盖",       sub: "国家级 / 省部级 / 市级 / 临床研究专项 · 全国 34 省 × 333 地市", color: C.amber },
  ];

  // Agenda rows — 4 rows must fit Y ∈ [1.85, 6.95]
  const rowGap = 0.12;
  const rowH = 1.18;   // (6.95 - 1.85 - 3*0.12) / 4 = 1.185 -> 1.18
  const rowY0 = BAR_H + 1.35;
  items.forEach((it, i) => {
    const y = rowY0 + i * (rowH + rowGap);
    s.addShape("roundRect", {
      x: SAFE_X, y, w: SAFE_W, h: rowH,
      fill: { color: i % 2 === 0 ? "F8FAFC" : C.white },
      line: { color: C.line, pt: 0.8 }, rectRadius: 0.12,
      shadow: H.safeOuterShadow({ color: "0F172A", opacity: 0.04, blur: 1.4, angle: 45, offset: 1 }),
    });
    s.addText(it.no, {
      x: SAFE_X + 0.4, y: y + 0.20, w: 1.0, h: rowH - 0.40,
      fontFace: FONT.face, fontSize: 26, bold: true, color: it.color,
    });
    s.addShape("line", { x: SAFE_X + 1.55, y: y + 0.20, w: 0, h: rowH - 0.40, line: { color: "E2E8F0", pt: 1.5 } });
    s.addText(it.title, {
      x: SAFE_X + 1.85, y: y + 0.20, w: SAFE_W - 2.2, h: 0.52,
      fontFace: FONT.face, fontSize: 26, bold: true, color: C.ink, valign: "mid",
    });
    s.addText(it.sub, {
      x: SAFE_X + 1.85, y: y + 0.76, w: SAFE_W - 2.2, h: 0.38,
      fontFace: FONT.face, fontSize: 20, color: C.gray, valign: "mid",
    });
  });

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// ======================================================================
// SECTION 01 : 维塔大模型 vs 现有大模型
// ======================================================================

// Slide 3 : Section 01
(function() {
  const s = pptx.addSlide();
  s.addShape("rect", { x: 0, y: 0, w: W, h: HH, fill: { color: C.deepNavy }, line: { color: C.deepNavy } });
  s.addText("01", {
    x: SAFE_X + 0.4, y: 1.55, w: 4.5, h: 2.4,
    fontFace: FONT.face, fontSize: 140, bold: true, color: "3B82F6",
  });
  s.addText("维塔大模型  vs  现有大模型", {
    x: SAFE_X + 0.4, y: 4.1, w: SAFE_W - 0.8, h: 0.9,
    fontFace: FONT.face, fontSize: 36, bold: true, color: "EFF6FF",
  });
  s.addText("底座模型架构、行业数据、医学能力、合规与私有化部署维度的全面对比", {
    x: SAFE_X + 0.4, y: 5.05, w: SAFE_W - 0.8, h: 0.55,
    fontFace: FONT.face, fontSize: 22, color: "BFDBFE",
  });
  s.addShape("rect", { x: SAFE_X + 0.4, y: 5.9, w: 1.9, h: 0.1, fill: { color: "60A5FA" }, line: { color: "60A5FA" } });
  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// Slide 4 : 8 维对比（大字版，KPI 移到右列）
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "01 · 维塔大模型 vs 现有大模型", "01");
  addH1(s, "8 维度能力对比", "从医学专业度、行业数据、合规部署到推理成本的全方位对照");

  const dims = [
    ["能力维度",          "常规通用大模型",                 "维塔大模型（medAg 内置）"],
    ["医学专业知识",      "百科级为主，临床/指南覆盖弱",     "持续注入 PubMed/Cochrane/指南/ICD/MedDRA，临床级"],
    ["中文医学理解",      "中英混合、中文循证术语薄弱",     "中文科研标书/病例/指南专项 SFT + 人类专家对齐"],
    ["循证可追溯性",      "黑箱生成，无法给出引用源",       "RAG + PRISMA/GRADE 证据级别 + [1..n] 引用溯源"],
    ["行业垂直数据",      "互联网公开语料",                 "临床试验、CSR、文献元数据、国自然/省市级标书语料库"],
    ["合规 / 私有化",     "需第三方 API，数据出境风险",     "本地私有化部署，院内/VPN/专网，审计日志 + 脱敏"],
    ["工具调用能力",      "基础函数调用",                   "多步 Agent：检索 / 对比 / 阅读 / 标书生成 / CSR"],
    ["推理延迟 / 成本",   "长上下文贵、端到端慢",           "SWA + 本地 KV Cache，长文本 RAG 成本下降 40%+"],
    ["接口稳定性",        "公有云限流，业务高峰不可控",      "专享部署 + 离线兜底模型，SLA ≥ 99.9%"],
  ];

  const headerRow = dims[0];
  const rows = dims.slice(1);
  // Use 68% width for table, 32%(-gap) for KPI stack
  const tableW = SAFE_W * 0.68;  // 8.318
  const kpiW   = SAFE_W - tableW - 0.15; // 3.765
  const colW = [tableW * 0.21, tableW * 0.385, tableW * 0.405];
  const startX = SAFE_X, startY = BAR_H + 1.35;
  // fit 9 rows Y ∈ [1.85, 6.95] => rowH = 5.10/9 = 0.566 -> 0.56
  const rowH = 0.56;

  // header
  let cx = startX;
  headerRow.forEach((cell, i) => {
    s.addShape("roundRect", {
      x: cx, y: startY, w: colW[i], h: rowH,
      fill: { color: C.deepNavy },
      line: { color: C.deepNavy, pt: 0 }, rectRadius: 0.06,
    });
    s.addText(cell, {
      x: cx + 0.22, y: startY + 0.04, w: colW[i] - 0.44, h: rowH - 0.08,
      fontFace: FONT.face, fontSize: 20, bold: true, color: "EFF6FF", valign: "mid",
    });
    cx += colW[i];
  });

  rows.forEach((r, ri) => {
    let cx2 = startX;
    const alt = ri % 2 === 0;
    r.forEach((cell, ci) => {
      s.addShape("rect", {
        x: cx2, y: startY + rowH * (ri + 1), w: colW[ci], h: rowH,
        fill: { color: alt ? "F8FAFC" : C.white },
        line: { color: "E2E8F0", pt: 0.5 },
      });
      const fs = (ci === 0) ? 18 : 16;
      s.addText(cell, {
        x: cx2 + 0.22, y: startY + rowH * (ri + 1) + 0.04, w: colW[ci] - 0.44, h: rowH - 0.08,
        fontFace: FONT.face, fontSize: fs,
        bold: (ci === 0),
        color: (ci === 2) ? C.deepNavy : ((ci === 0) ? C.ink : C.inkSoft),
        valign: "mid",
      });
      cx2 += colW[ci];
    });
  });

  // Right: 3 KPIs stacked
  const kX = startX + tableW + 0.15;
  addKpiTile(s, kX, startY + 0.0,       kpiW, 1.6, "40%+",  "长文本 RAG 推理成本下降",   C.green);
  addKpiTile(s, kX, startY + 1.75,      kpiW, 1.6, "99.9%", "专享部署 SLA",               C.violet);
  addKpiTile(s, kX, startY + 3.5,       kpiW, 1.6, "临床级","循证可追溯输出",             C.navy);

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// Slide 5 : 四大差异化优势 金字塔 + 群集条形图
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "01 · 维塔大模型核心优势", "01");
  addH1(s, "四大差异化优势", "通用大模型之上的行业化升级路径");

  const pyramid = [
    { label: "第四层 · 行业工作流",  desc: "标书 / CSR / 科研思路 / 方案自动生成", w: 6.0, c: C.violet },
    { label: "第三层 · 工具链集成",  desc: "文献检索 / 论文对比 / 深度阅读 / 统计设计", w: 5.3, c: C.navy },
    { label: "第二层 · 医学对齐 SFT", desc: "中文临床语料 + 专家反馈 + 循证规范训练",   w: 4.6, c: C.sky },
    { label: "第一层 · 行业数据底座", desc: "PubMed / Cochrane / 指南 / 标书语料 500 万+", w: 3.9, c: C.teal },
  ];
  const baseY = 6.9, layerH = 0.9, cX = SAFE_X + (SAFE_W * 0.44);
  pyramid.reverse().forEach((p, i) => {
    const x = cX - p.w / 2;
    const y = baseY - (i + 1) * layerH;
    s.addShape("roundRect", {
      x, y, w: p.w, h: layerH - 0.05,
      fill: { color: p.c }, line: { color: p.c, pt: 0 }, rectRadius: 0.1,
      shadow: H.safeOuterShadow({ color: "0F172A", opacity: 0.12, blur: 2, angle: 45, offset: 1.4 }),
    });
    s.addText(p.label, {
      x: x + 0.25, y: y + 0.06, w: p.w - 0.5, h: 0.38,
      fontFace: FONT.face, fontSize: 20, bold: true, color: "FFFFFF",
    });
    s.addText(p.desc, {
      x: x + 0.25, y: y + 0.46, w: p.w - 0.5, h: 0.36,
      fontFace: FONT.face, fontSize: 18, color: "DBEAFE",
    });
  });

  // Right: chart
  const cats01 = ["医学知识","中文标书能力","循证可追溯","私有化部署","长文本推理成本","SLA 稳定性"];
  s.addChart(pptx.ChartType.bar, [
    { name: "通用大模型", labels: cats01, values: [62, 55, 40, 45, 50, 68] },
    { name: "维塔大模型", labels: cats01, values: [95, 92, 90, 98, 90, 97] },
  ], chartBase({
    x: SAFE_X + SAFE_W * 0.52, y: BAR_H + 1.35, w: SAFE_W * 0.48, h: SAFE_H - 1.5,
    barDir: "bar", barGrouping: "clustered",
    catAxisLabelColor: C.inkSoft,
    valAxisLabelColor: C.gray,
    valGridLine: { color: "E2E8F0", pt: 0.5, dash: "dash" },
    showLegend: true, legendPos: "b",
    showValue: true, dataLabelColor: C.ink,
    chartColors: [C.gray, C.navy],
    showTitle: true, title: "综合能力评分对比（满分 100）", titleColor: C.ink,
    showCatName: true, valAxisMinVal: 0, valAxisMaxVal: 100,
  }));

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// ======================================================================
// 【新增】SECTION 01+ : 维塔大模型幻觉规避机制
// ======================================================================

// Slide 6 : Section 01+
(function() {
  const s = pptx.addSlide();
  s.addShape("rect", { x: 0, y: 0, w: W, h: HH, fill: { color: "4C1D95" }, line: { color: "4C1D95" } });
  s.addText("01+", {
    x: SAFE_X + 0.4, y: 1.55, w: 5.2, h: 2.4,
    fontFace: FONT.face, fontSize: 140, bold: true, color: "C4B5FD",
  });
  s.addText("维塔大模型  幻觉规避机制", {
    x: SAFE_X + 0.4, y: 4.1, w: SAFE_W - 0.8, h: 0.9,
    fontFace: FONT.face, fontSize: 36, bold: true, color: "F5F3FF",
  });
  s.addText("技术路径 × 落地保障措施 × 效果验证方案  三大支柱闭环", {
    x: SAFE_X + 0.4, y: 5.05, w: SAFE_W - 0.8, h: 0.55,
    fontFace: FONT.face, fontSize: 22, color: "DDD6FE",
  });
  s.addShape("rect", { x: SAFE_X + 0.4, y: 5.9, w: 1.9, h: 0.1, fill: { color: "A78BFA" }, line: { color: "A78BFA" } });
  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// ----------------------------------------------------------------------
// 【新增 A · 原 S07 之前】为什么大模型会出现幻觉？
// 左侧：5 大成因图标卡片；右侧：医学场景真实幻觉案例清单
// ----------------------------------------------------------------------
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "01+ · 为什么大模型会出现幻觉", "01+");
  addH1(s, "为什么大模型会「一本正经地胡说八道」",
    "LLM 本身是「下一个 token 概率预测器」，不是「事实知识库 + 推理机」；无外部约束 = 必然幻觉");

  // ---- Left: 5 cause cards (Y 1.95..6.90 = 4.95", cardH=0.90, gap=0.10) ----
  const causes = [
    { no: "01", tag: "机制",   title: "统计语言建模 ≠ 事实建模",
      desc: "训练目标是「下一个 token 的似然」，无法判断输出是否「真实」，仅判断是否「语法连贯」。",
      color: C.deepNavy, tint: "EFF6FF", tintLine: "93C5FD" },
    { no: "02", tag: "知识",   title: "参数记忆 ≠ 可核查证据",
      desc: "参数只能记忆「趋势」，无法复现文献 PMID、GRADE 级别、样本量、95%CI 等精确数字。",
      color: C.navy,    tint: "E0E7FF", tintLine: "A5B4FC" },
    { no: "03", tag: "长尾",   title: "长尾实体 / 罕见病幻觉放大",
      desc: "训练样本稀疏的中文专科术语（如中医院制剂、地方病名）极易被「概率拼接」成假名称。",
      color: C.sky,     tint: "E0F2FE", tintLine: "7DD3FC" },
    { no: "04", tag: "提示",   title: "Prompt 诱导 + 锚定偏倚",
      desc: "用户提问中隐含「我期望 XX 成立」，LLM 会迎合生成，即使与循证证据冲突（迎合性幻觉）。",
      color: C.teal,    tint: "CCFBF1", tintLine: "5EEAD4" },
    { no: "05", tag: "推理",   title: "多步推理链累积误差扩散",
      desc: "第 2 步错 → 第 3 步错 → 最终结论数值、统计、样本量被「顺推修正」出貌似自洽的假论证。",
      color: C.violet,  tint: "EDE9FE", tintLine: "C4B5FD" },
  ];
  const cardY0 = BAR_H + 1.45;
  const leftW  = SAFE_W * 0.56 - 0.08;
  const cardH  = 0.90;
  const cardG  = 0.05;
  causes.forEach((c, i) => {
    const y = cardY0 + i * (cardH + cardG);
    // Outer frame
    s.addShape("roundRect", {
      x: SAFE_X, y, w: leftW, h: cardH,
      fill: { color: "FFFFFF" }, line: { color: "E2E8F0", pt: 1 }, rectRadius: 0.08,
      shadow: H.safeOuterShadow({ color: "0F172A", opacity: 0.05, blur: 1.5, angle: 45, offset: 1 }),
    });
    // Left no-band accent (color stripe)
    s.addShape("roundRect", {
      x: SAFE_X, y, w: 0.14, h: cardH, fill: { color: c.color }, line: { color: c.color }, rectRadius: 0.08,
    });
    // Numeric badge
    s.addShape("roundRect", {
      x: SAFE_X + 0.28, y: y + 0.10, w: 0.90, h: 0.34,
      fill: { color: c.tint }, line: { color: c.tintLine, pt: 0.75 }, rectRadius: 0.06,
    });
    s.addText(c.no, {
      x: SAFE_X + 0.30, y: y + 0.08, w: 0.38, h: 0.38,
      fontFace: FONT.face, fontSize: 18, bold: true, color: c.color, valign: "mid", align: "center",
    });
    s.addText(c.tag, {
      x: SAFE_X + 0.70, y: y + 0.08, w: 0.50, h: 0.38,
      fontFace: FONT.face, fontSize: 15, color: c.color, valign: "mid", bold: true,
    });
    // Title (H3 19pt, h=0.38)
    s.addText(c.title, {
      x: SAFE_X + 1.28, y: y + 0.08, w: leftW - 1.40, h: 0.38,
      fontFace: FONT.face, fontSize: 19, bold: true, color: C.ink, valign: "mid",
    });
    // Desc (mini 14pt, rest height)
    s.addText(c.desc, {
      x: SAFE_X + 1.28, y: y + 0.50, w: leftW - 1.40, h: cardH - 0.54,
      fontFace: FONT.face, fontSize: 14, color: C.gray, valign: "top",
      lineSpacingMultiple: 1.22,
    });
  });

  // ---- Right: 5 real medical hallucination examples ----
  const rx = SAFE_X + leftW + 0.16;
  const rw = SAFE_W - leftW - 0.16;
  const rh = 6.95 - cardY0;
  s.addShape("roundRect", {
    x: rx, y: cardY0, w: rw, h: rh,
    fill: { color: "FEF2F2" }, line: { color: "FECACA", pt: 1 }, rectRadius: 0.10,
  });
  s.addShape("rect", {
    x: rx, y: cardY0, w: rw, h: 0.60,
    fill: { color: C.rose }, line: { color: C.rose },
  });
  s.addText("⚠", {
    x: rx + 0.20, y: cardY0, w: 0.42, h: 0.60,
    fontFace: FONT.face, fontSize: 24, color: "FFFFFF", valign: "mid",
  });
  s.addText("医学标书/科研场景 · 5 类真实幻觉案例", {
    x: rx + 0.68, y: cardY0, w: rw - 0.90, h: 0.60,
    fontFace: FONT.face, fontSize: 20, bold: true, color: "FFFFFF", valign: "mid",
  });

  const cases = [
    { k: "数据型", t: "凭空编出 「n=328, HR=0.78, 95%CI 0.64–0.95, P=0.012」",
      d: "实际文献从未做过该亚组分析，LLM 「补全」了常见的统计格式。" },
    { k: "文献型", t: "杜撰 PMID=38xxxxxx 的「一项 2024 年多中心 RCT」",
      d: "PubMed 查无此文，国自然初审时被外部评审一眼识别。" },
    { k: "药名型", t: "将「沙库巴曲缬沙坦」写成「沙库巴曲 / 缬沙坦钠复方缓释片」",
      d: "该剂型并不存在，属于 ATC 分类拼接 + 常见后缀幻觉。" },
    { k: "指南型", t: "声称 「2023 版 CSCO 推荐 X 作为一线首选」",
      d: "实际 2023 版仅列为 II 级推荐 / 2B 证据，被 LLM 升为 I 级。" },
    { k: "机制型", t: "编造「靶点 XXX 通过 JAK2/STAT3 通路……」的论证链",
      d: "该靶点未在任何权威数据库被验证，属于语义关联的「合理伪解释」。" },
  ];
  const itemH = (rh - 0.60 - 0.08 * 2) / cases.length;
  cases.forEach((c, i) => {
    const iy = cardY0 + 0.60 + 0.08 + i * itemH;
    if (i < cases.length - 1) {
      s.addShape("line", {
        x: rx + 0.24, y: iy + itemH - 0.02, w: rw - 0.48, h: 0,
        line: { color: "FECACA", pt: 0.75, dash: "dash" },
      });
    }
    s.addShape("roundRect", {
      x: rx + 0.24, y: iy + 0.06, w: 0.66, h: 0.30,
      fill: { color: C.rose }, line: { color: C.rose }, rectRadius: 0.05,
    });
    s.addText(c.k, {
      x: rx + 0.24, y: iy + 0.06, w: 0.66, h: 0.30,
      fontFace: FONT.face, fontSize: 14, bold: true, color: "FFFFFF",
      align: "center", valign: "mid",
    });
    s.addText(c.t, {
      x: rx + 1.00, y: iy + 0.04, w: rw - 1.24, h: 0.36,
      fontFace: FONT.face, fontSize: 15, bold: true, color: "7F1D1D", valign: "mid",
    });
    s.addText(c.d, {
      x: rx + 1.00, y: iy + 0.42, w: rw - 1.24, h: itemH - 0.48,
      fontFace: FONT.face, fontSize: 13, color: "B91C1C", valign: "top",
      lineSpacingMultiple: 1.20,
    });
  });

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// ----------------------------------------------------------------------
// 【新增 A+ · 新增A之后 / S7之前】为什么所有大模型都会出现幻觉？
// 上排：5 大原理级根源（Transformer 范式固有的，与厂商无关）
// 左下：与传统软件的"可验证性"对比表
// 右下：3 类幻觉表现 × 医学场景示例
// ----------------------------------------------------------------------
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "01+ · 为什么所有大模型都会出现幻觉", "01+");
  addH1(s, "幻觉 = 下一个 token 预测范式的原理级缺陷",
    "不是某家模型不好，也不是参数不够大；只要是「自回归预训练 + 参数化记忆」架构，就不可能 100% 杜绝幻觉");

  // ===== Top: 5 principle root-cause cards (5 横排, 2 行文字 icon chip + title + desc) =====
  const topY = BAR_H + 1.50;
  const topH = 2.60;
  const roots = [
    { n: "01", tag: "自回归本质", t: "每个 token 只依赖「上文」，没有「真值库」",
      d: "每生成一个字，只是从概率分布里采样一次；采样次数多了，小数概率必然累积成伪事实。",
      c: C.deepNavy, tint: "DBEAFE", tintLine: "93C5FD" },
    { n: "02", tag: "参数化记忆", t: "权重是「模糊压缩」，不是「无损数据库」",
      d: "1T 参数 ≈ 500GB 压缩记忆；对 5000 万论文来说只是 10 Bytes/篇，能存「关系」存不了「数值」。",
      c: C.navy, tint: "E0E7FF", tintLine: "A5B4FC" },
    { n: "03", tag: "长尾必现", t: "Zipf 分布尾部 = 必然有弱样本",
      d: "无论训练语料多大，总有 20% 实体样本极少（罕见病 / 院内制剂），这些位置幻觉率骤升。",
      c: C.sky, tint: "E0F2FE", tintLine: "7DD3FC" },
    { n: "04", tag: "一致性错觉", t: "模型会「修补前面的错」让语义自洽",
      d: "第 2 个 token 错 → 后面所有 token 会朝「错方向」继续生成，产出一篇完美自洽的假结论。",
      c: C.teal, tint: "CCFBF1", tintLine: "5EEAD4" },
    { n: "05", tag: "RLHF 有限", t: "人类对齐只能「降低」不能「清零」",
      d: "RLHF/DPO 只能让模型「更像专家的口吻」，不能让它「去查一次数据库再回答」，不触达事实层。",
      c: C.violet, tint: "EDE9FE", tintLine: "C4B5FD" },
  ];
  const gapR = 0.08;
  const padR = 0.00;
  const rw = SAFE_W - padR * 2;
  const cardW = (rw - gapR * (roots.length - 1)) / roots.length;
  const cardH = topH - 0.10 * 2;
  let rx = SAFE_X + padR;
  roots.forEach((r, i) => {
    s.addShape("roundRect", {
      x: rx, y: topY + 0.10, w: cardW, h: cardH,
      fill: { color: r.tint }, line: { color: r.tintLine, pt: 1 }, rectRadius: 0.08,
      shadow: H.safeOuterShadow({ color: "0F172A", opacity: 0.05, blur: 1.2, angle: 45, offset: 0.9 }),
    });
    // accent cap
    s.addShape("rect", {
      x: rx, y: topY + 0.10, w: cardW, h: 0.06, fill: { color: r.c }, line: { color: r.c },
    });
    // Num tag chip
    s.addShape("roundRect", {
      x: rx + 0.12, y: topY + 0.24, w: 0.70, h: 0.30,
      fill: { color: r.c }, line: { color: r.c }, rectRadius: 0.05,
    });
    s.addText(r.n, {
      x: rx + 0.12, y: topY + 0.24, w: 0.70, h: 0.30,
      fontFace: FONT.face, fontSize: 15, bold: true, color: "FFFFFF",
      align: "center", valign: "mid",
    });
    s.addText(r.tag, {
      x: rx + 0.90, y: topY + 0.24, w: cardW - 1.02, h: 0.30,
      fontFace: FONT.face, fontSize: 14, bold: true, color: r.c, valign: "mid",
    });
    // Title
    s.addText(r.t, {
      x: rx + 0.12, y: topY + 0.62, w: cardW - 0.24, h: 0.50,
      fontFace: FONT.face, fontSize: 15, bold: true, color: C.ink, valign: "top",
      lineSpacingMultiple: 1.22,
    });
    // Desc (rest)
    s.addText(r.d, {
      x: rx + 0.12, y: topY + 1.14, w: cardW - 0.24, h: cardH - 1.12,
      fontFace: FONT.face, fontSize: 13, color: C.gray, valign: "top",
      lineSpacingMultiple: 1.22,
    });
    rx += cardW + gapR;
  });

  // ===== Bottom Left: Traditional Software vs LLM testability compare =====
  const botY = topY + topH + 0.12;
  const botH = 6.95 - botY;
  const leftW3 = SAFE_W * 0.56;
  const rows2 = [
    ["维度",              "传统软件（ERP / HIS / 统计包）",       "所有 Transformer 大模型"],
    ["行为边界",           "IF-THEN 规则，可枚举 100% 路径",      "概率分布采样，路径空间无穷"],
    ["真值可查",           "每次运行 → 同一输入 = 同一输出",      "同一输入 T=0.7 → 3 次 3 种不同答案"],
    ["数值来源",           "固定常量 / DB 查询，可逐行追溯",      "参数模糊回忆，无法指出「记自哪篇」"],
    ["错误修复",           "定位 bug → 发补丁 → 彻底消失",       "SFT/DPO 能降低但无法消除某条错误"],
    ["可验证性",           "单元测试覆盖率 100% 即可保证",       "Benchmark 99.9，上线仍会遇到新幻觉"],
  ];
  const headerH2 = 0.44;
  const nBody = rows2.length - 1;
  const rowH2    = (botH - headerH2 - 0.00) / nBody;
  const colWs3   = [leftW3 * 0.18, leftW3 * 0.41, leftW3 * 0.41];
  rows2.forEach((row, ri) => {
    const ry = botY + (ri === 0 ? 0 : headerH2 + (ri - 1) * rowH2);
    const rh = ri === 0 ? headerH2 : rowH2;
    const bg = ri === 0 ? C.deepNavy : (ri % 2 === 1 ? "FFFFFF" : "F8FAFC");
    const bd = ri === 0 ? C.deepNavy : "E2E8F0";
    const fc = ri === 0 ? "FFFFFF" : C.ink;
    const ptSize = ri === 0 ? 15 : 13;
    const bold = ri === 0 ? true : false;
    s.addShape("rect", {
      x: SAFE_X, y: ry, w: leftW3, h: rh, fill: { color: bg }, line: { color: bd, pt: 0.5 },
    });
    let xc = SAFE_X;
    row.forEach((cell, ci) => {
      const cw = colWs3[ci];
      const color = (ri > 0 && ci === 1) ? "065F46"
                 : (ri > 0 && ci === 2) ? "7F1D1D"
                 : fc;
      s.addText(cell, {
        x: xc + 0.10, y: ry + 0.06, w: cw - 0.20, h: rh - 0.12,
        fontFace: FONT.face, fontSize: ptSize,
        bold: bold || (ci === 0 && ri > 0),
        color: color, valign: "mid",
        lineSpacingMultiple: 1.20,
      });
      xc += cw;
    });
  });

  // ===== Bottom Right: 3 hallucination types with med examples =====
  const rx2 = SAFE_X + leftW3 + 0.12;
  const rw2 = SAFE_W - leftW3 - 0.12;
  const typecards = [
    { k: "捏造型 Fabrication", sub: "无中生有编出新实体",
      ex: "「一项 2024 年 NEJM 多中心 RCT（PMID 387xxxxx）」PubMed 实际未收录",
      icon: "❶", c: C.deepNavy, tint: "EFF6FF", tintLine: "BFDBFE" },
    { k: "扭曲型 Distortion",  sub: "基于真实体篡改细节",
      ex: "「2023 CSCO 将 X 药升为 I 级推荐」，实际仍为 II 级（证据等级被升档）",
      icon: "❷", c: C.rose,     tint: "FFF1F2", tintLine: "FECDD3" },
    { k: "拼接型 Confabulation", sub: "多个真事实混合出假关系",
      ex: "「沙库巴曲缬沙坦 → 通过 JAK2/STAT3 通路改善胰岛素抵抗」，通路与适应症分属两篇文献",
      icon: "❸", c: C.amber,    tint: "FFFBEB", tintLine: "FDE68A" },
  ];
  const tgH = 0.36;
  const tgap = 0.04;
  const tH = (botH - tgH - tgap * (typecards.length - 1)) / typecards.length;
  s.addShape("roundRect", {
    x: rx2, y: botY, w: rw2, h: tgH,
    fill: { color: C.violet }, line: { color: C.violet }, rectRadius: 0.08,
  });
  s.addText("🌀  医学科研场景 · 三类幻觉表现（所有大模型都会出）", {
    x: rx2 + 0.18, y: botY, w: rw2 - 0.36, h: tgH,
    fontFace: FONT.face, fontSize: 17, bold: true, color: "FFFFFF", valign: "mid",
  });
  typecards.forEach((t, i) => {
    const ty = botY + tgH + i * (tH + tgap);
    s.addShape("roundRect", {
      x: rx2, y: ty, w: rw2, h: tH,
      fill: { color: t.tint }, line: { color: t.tintLine, pt: 1 }, rectRadius: 0.08,
    });
    // Icon chip (left, compact to fit within tH)
    const iconH = Math.min(0.44, tH - 0.12);
    s.addShape("roundRect", {
      x: rx2 + 0.14, y: ty + (tH - iconH) / 2, w: iconH, h: iconH,
      fill: { color: t.c }, line: { color: t.c }, rectRadius: 0.06,
    });
    s.addText(t.icon, {
      x: rx2 + 0.14, y: ty + (tH - iconH) / 2, w: iconH, h: iconH,
      fontFace: FONT.face, fontSize: 20, bold: true, color: "FFFFFF",
      align: "center", valign: "mid",
    });
    // Title + Sub (top row)
    s.addText(t.k + "　·　" + t.sub, {
      x: rx2 + 0.14 + iconH + 0.12, y: ty + 0.06,
      w: rw2 - 0.14 - iconH - 0.26, h: Math.min(0.32, tH * 0.50),
      fontFace: FONT.face, fontSize: 15, bold: true, color: C.ink, valign: "mid",
    });
    // Example (quoted red, fits below title + 0.02 gap)
    const titleH = Math.min(0.32, tH * 0.50);
    const exY  = ty + 0.06 + titleH + 0.04;
    const exH  = tH - (exY - ty) - 0.06;
    s.addShape("rect", {
      x: rx2 + 0.14 + iconH + 0.12, y: exY, w: 0.06, h: exH,
      fill: { color: t.c }, line: { color: t.c },
    });
    s.addText("「 " + t.ex + " 」", {
      x: rx2 + 0.14 + iconH + 0.32, y: exY,
      w: rw2 - 0.14 - iconH - 0.46, h: exH,
      fontFace: FONT.face, fontSize: 13, color: "7F1D1D", italic: true, valign: "top",
      lineSpacingMultiple: 1.20,
    });
  });

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// Slide 7 : 核心技术路径（4 大技术支柱）
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "01+ · 幻觉规避 · 核心技术路径", "01+");
  addH1(s, "四大核心技术路径", "从「检索约束」→「知识图谱约束」→「反幻觉解码」→「自我校验链」层层降噪");

  const cards = [
    { no: "01", title: "检索增强 RAG + 重排序约束", color: C.navy,
      items: [
        "多源异构检索：PubMed / Cochrane / Embase / Crossref",
        "Query 改写 + 医学同义词扩展（UMLS/MedDRA 映射）",
        "RRF 融合 + CrossEncoder 重排序 Top-K，召回准确率提升 28%",
        "每段生成强制 Top-3 证据片段拼接，避免无依据文本",
      ],
    },
    { no: "02", title: "结构化知识图谱 + 实体消歧", color: C.violet,
      items: [
        "自建 4000 万节点医学知识图谱（疾病/药品/靶点/证据）",
        "生成前做实体链接（Entity Linking），输出 ICD-11 / ATC 编码",
        "药物-适应症 / 证据-样本量 一致性校验，拒绝冲突陈述",
        "否定词 / 范围词（罕见 / 通常 / 约）概率化约束",
      ],
    },
    { no: "03", title: "反幻觉解码 + 语义自检", color: C.sky,
      items: [
        "DoLa 解码：对比高层语义与底层事实层，降低事实幻觉率",
        "自置信度阈值（Top-P + Top-K + 熵约束），低于 0.75 输出「检索中」",
        "数字 / 日期 / DOI / HR/CI 专类解析器，格式不合规自动拒绝",
        "医学结论强一致性：同一文献多次问法生成一致性 ≥ 95%",
      ],
    },
    { no: "04", title: "CoT-Verify 自我校验链", color: C.teal,
      items: [
        "生成 → 引用溯源 → 反证搜索 → 证据一致性评分",
        "逐条结论回查 3 条以上独立来源支持率",
        "Grade 证据级别 + Cochrane 偏倚风险标签，低证据标「待验证」",
        "矛盾/冲突结论自动触发二次检索 + 人工复核队列",
      ],
    },
  ];

  const colWc = (SAFE_W - 0.15 * 3) / 4;
  cards.forEach((c, i) => {
    const x = SAFE_X + i * (colWc + 0.15);
    const y = BAR_H + 1.35;
    const h = SAFE_H - 1.5;
    s.addShape("roundRect", {
      x, y, w: colWc, h,
      fill: { color: C.white }, line: { color: "E2E8F0", pt: 1 },
      rectRadius: 0.1,
      shadow: H.safeOuterShadow({ color: "0F172A", opacity: 0.06, blur: 2, angle: 45, offset: 1.2 }),
    });
    // number tag
    s.addShape("roundRect", {
      x: x + 0.2, y: y + 0.2, w: 0.95, h: 0.62,
      fill: { color: c.color }, line: { color: c.color }, rectRadius: 0.08,
    });
    s.addText(c.no, {
      x: x + 0.2, y: y + 0.2, w: 0.95, h: 0.62,
      fontFace: FONT.face, fontSize: 24, bold: true, color: "FFFFFF", align: "center", valign: "mid",
    });
    // title
    s.addText(c.title, {
      x: x + 0.2, y: y + 1.0, w: colWc - 0.4, h: 0.75,
      fontFace: FONT.face, fontSize: 22, bold: true, color: C.ink,
    });
    // items
    addBullets(s, {
      x: x + 0.2, y: y + 1.85, w: colWc - 0.4, h: h - 2.1,
      items: c.items.map(t => ({ text: t })),
      large: false, lineSpace: 1.32, before: 8, after: 12,
    });
  });

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// Slide 8 : 落地保障措施（4 层治理 × 3 条流程）
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "01+ · 幻觉规避 · 落地保障措施", "01+");
  addH1(s, "四层落地保障 + 三条风控流程", "从数据治理到交付审计的工程化闭环，确保每条可追溯、可复核、可回滚");

  // 4 层保障（左侧大卡片）
  const layers = [
    { no: "L1",  title: "数据治理层", sub: "干净语料 · 去重 · 溯源",
      items: ["医学语料 100% 来源溯源（PMID/DOI/指南编号）",
              "去重 + 冲突对检测（同一研究不同 DOI 合并）",
              "敏感数据脱敏：患者标识 / 机构标识字段 PHI 清除"],
      color: C.navy,
    },
    { no: "L2",  title: "模型训练层", sub: "SFT · 安全对齐 · 反负例",
      items: ["负例训练集：10 万条已知幻觉 + 专家标注反驳",
              "循证一致性奖励模型 RM：引用匹配度 + 实体准确度",
              "拒绝采样：低置信度输出触发 RAG 重试，最多 3 次"],
      color: C.violet,
    },
    { no: "L3",  title: "服务编排层", sub: "Agent 路由 · 兜底 · 监控",
      items: ["双模型冗余：主模型不可用 → 离线小模型兜底",
              "每请求 128 位请求 ID，日志保留 ≥ 180 天",
              "幻觉预警：P(幻觉) > 0.12 自动转入人工队列"],
      color: C.sky,
    },
    { no: "L4",  title: "审计交付层", sub: "引用 · 证据卡 · 人工复核",
      items: ["每条医学结论附 [1..n] 引用 + 证据卡（样本量/CI/偏倚）",
              "关键交付物（标书/CSR/结论综述）≥ 5% 人工抽样",
              "客户反馈 → 负例回流 → 每周增量再训练"],
      color: C.teal,
    },
  ];

  const colWl = (SAFE_W * 0.54 - 0.1 * 3) / 4;
  layers.forEach((L, i) => {
    const x = SAFE_X + i * (colWl + 0.10);
    const y = BAR_H + 1.4;
    const h = SAFE_H - 1.5;
    s.addShape("roundRect", {
      x, y, w: colWl, h,
      fill: { color: "FBFDFF" }, line: { color: "E2E8F0", pt: 1 },
      rectRadius: 0.1,
    });
    s.addShape("rect", { x, y, w: colWl, h: 0.68, fill: { color: L.color }, line: { color: L.color } });
    s.addText(L.no, {
      x: x + 0.1, y: y + 0.02, w: 0.8, h: 0.64,
      fontFace: FONT.face, fontSize: 24, bold: true, color: "FFFFFF", valign: "mid",
    });
    s.addText(L.title, {
      x: x + 0.9, y: y + 0.02, w: colWl - 1.0, h: 0.64,
      fontFace: FONT.face, fontSize: 20, bold: true, color: "FFFFFF", valign: "mid",
    });
    s.addText(L.sub, {
      x: x + 0.12, y: y + 0.74, w: colWl - 0.24, h: 0.34,
      fontFace: FONT.face, fontSize: 16, color: C.gray,
    });
    addBullets(s, {
      x: x + 0.12, y: y + 1.14, w: colWl - 0.24, h: h - 1.2,
      items: L.items.map(t => ({ text: t })),
      large: false, lineSpace: 1.32, before: 8, after: 10,
    });
  });

  // 右侧：三条流程（紧凑版，控制 bottom 不超过 HH-FOOT_H-0.05）
  const rightX = SAFE_X + SAFE_W * 0.54 + 0.18;
  const rightW = SAFE_W * 0.46 - 0.18;
  const rightTop = BAR_H + 1.4;
  const rightBottomMax = HH - FOOT_H - 0.08; // 6.92
  const headerH = 0.58;
  const nFlows = 3;
  const flowGap = 0.08;
  const flowH = Math.floor((rightBottomMax - rightTop - headerH - flowGap * (nFlows - 1)) / nFlows * 100) / 100;
  addCardHeader(s, rightX, rightTop, rightW, "幻觉风控 · 三条标准工作流", C.bgBrand, C.deepNavy);
  // resize addCardHeader made 0.52; let manual smaller title inside the area
  const flows = [
    { tag: "F1", title: "实时生成 · 风控流水线",
      steps: ["输入对齐\n查询改写", "多源检索\n证据融合", "解码\n引用绑定", "实体一致性\n校验", "置信度\n输出/回退"],
      color: C.navy,
    },
    { tag: "F2", title: "批量生成 · 标书/CSR 流水线",
      steps: ["模板结构\n分解", "分节生成\n+证据卡", "节间一致性\n审计", "格式/排版\n+检查清单", "5%抽样\n人工复核"],
      color: C.emerald,
    },
    { tag: "F3", title: "负例反馈 · 持续学习",
      steps: ["用户/审核员\n标记幻觉", "负例写入\n反幻觉集", "每周RM奖励\n模型再训", "A/B测试\n胜率≥92%", "发布\n审计留痕"],
      color: C.amber,
    },
  ];
  flows.forEach((f, i) => {
    const y = rightTop + 0.60 + i * (flowH + flowGap);
    s.addShape("roundRect", {
      x: rightX, y, w: rightW, h: flowH,
      fill: { color: C.white }, line: { color: "E2E8F0", pt: 0.8 }, rectRadius: 0.08,
    });
    // tag + title take top 40%
    const tagW = 0.68, tagH = Math.min(0.38, flowH * 0.40);
    s.addText(f.tag, {
      x: rightX + 0.10, y: y + (flowH * 0.04), w: tagW, h: tagH,
      fontFace: FONT.face, fontSize: 18, bold: true, color: "FFFFFF",
      fill: { color: f.color }, align: "center", valign: "mid", rectRadius: 0.06,
    });
    s.addText(f.title, {
      x: rightX + tagW + 0.20, y: y + (flowH * 0.02), w: rightW - tagW - 0.3, h: tagH + (flowH * 0.02),
      fontFace: FONT.face, fontSize: 18, bold: true, color: C.ink, valign: "mid",
    });
    // Steps: bottom 58% of flow card
    const stepAreaY = y + (flowH * 0.44);
    const stepAreaH = flowH * 0.50;
    const stepW = (rightW - 0.22) / f.steps.length - 0.04;
    f.steps.forEach((st, si) => {
      const sx = rightX + 0.12 + si * (stepW + 0.04);
      s.addShape("roundRect", {
        x: sx, y: stepAreaY, w: stepW, h: stepAreaH,
        fill: { color: i === 0 ? "EFF6FF" : (i === 1 ? "ECFDF5" : "FFFBEB") },
        line: { color: "E2E8F0", pt: 0.5 }, rectRadius: 0.05,
      });
      s.addText(st, {
        x: sx + 0.04, y: stepAreaY + 0.02, w: stepW - 0.08, h: stepAreaH - 0.04,
        fontFace: FONT.face, fontSize: 14, color: C.inkSoft, align: "center", valign: "mid",
      });
    });
  });

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// Slide 9 : 效果验证方案（Benchmark 对比 + 验证漏斗）
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "01+ · 幻觉规避 · 效果验证方案", "01+");
  addH1(s, "效果验证：多指标闭环验证", "行业公开基准 + 自构建医学金标准 + 在线 A/B 三重验证");

  // 4 KPIs top row
  const topKpiW = (SAFE_W - 0.15 * 3) / 4;
  addKpiTile(s, SAFE_X,                      BAR_H + 1.3, topKpiW, 1.35, "94.3%", "PubMedQA 事实准确率",   C.navy);
  addKpiTile(s, SAFE_X + (topKpiW + 0.15),   BAR_H + 1.3, topKpiW, 1.35, "< 1.8%", "标书 / CSR 幻觉率(抽样)", C.violet);
  addKpiTile(s, SAFE_X + 2*(topKpiW + 0.15), BAR_H + 1.3, topKpiW, 1.35, "98.1%", "引用溯源完整匹配率",       C.teal);
  addKpiTile(s, SAFE_X + 3*(topKpiW + 0.15), BAR_H + 1.3, topKpiW, 1.35, "3.2x",  "人工复核效率提升",          C.amber);

  // Left: hallucination rate chart — fit vertically between KPIs and footer
  const leftW = SAFE_W * 0.52;
  const chartTop = BAR_H + 1.3 + 1.35 + 0.18;     // KPI row bottom + gap
  const chartBottomMax = HH - FOOT_H - 0.05;       // 6.95
  const leftH = Math.max(1.6, chartBottomMax - chartTop);
  const bench = ["PubMedQA", "MedMCQA", "中国临床场景QA", "国自然标书标题匹配", "CSR 数值一致性"];
  s.addChart(pptx.ChartType.bar, [
    { name: "通用行业大模型 A", labels: bench, values: [78.2, 69.5, 63.4, 54.0, 68.1] },
    { name: "维塔 V1 基础版",    labels: bench, values: [87.6, 79.3, 82.5, 78.6, 86.2] },
    { name: "维塔 V2 + 幻觉规避",labels: bench, values: [94.3, 90.8, 93.6, 92.1, 95.7] },
  ], chartBase({
    x: SAFE_X, y: chartTop, w: leftW, h: leftH,
    barDir: "bar", barGrouping: "clustered",
    catAxisLabelColor: C.inkSoft, valAxisLabelColor: C.gray,
    valGridLine: { color: "E2E8F0", pt: 0.5, dash: "dash" },
    showLegend: true, legendPos: "b",
    showValue: true, dataLabelColor: C.ink,
    chartColors: [C.gray, C.sky, C.deepNavy],
    showTitle: true, title: "事实 / 数值 / 结构一致性 · 准确率对比 (%)", titleColor: C.ink,
    valAxisMinVal: 40, valAxisMaxVal: 100,
  }));

  // Right: Verification Funnel (5 steps) — same vertical as chart
  const rightX = SAFE_X + leftW + 0.2, rightW = SAFE_W - leftW - 0.2;
  const funnelTop = chartTop;
  const titleH = 0.5;
  const totalRateH = leftH - titleH - 0.1;
  addCardHeader(s, rightX, funnelTop, rightW, "验证漏斗 · 交付质量五级门禁", "F5F3FF", C.violet);
  const funnel = [
    { label: "S1 · 单元测试集", rate: 100, desc: "6,000 条 金标准对，逐条必过",     color: C.violet },
    { label: "S2 · 压力回归",   rate: 86,  desc: "100 QPS 稳定性，无重复幻觉模式", color: C.navy },
    { label: "S3 · 人工盲审",   rate: 62,  desc: "200 份标书/CSR，双盲评分>4.5/5", color: C.sky },
    { label: "S4 · 在线 A/B",   rate: 28,  desc: "上线胜率≥92%，或回滚+负例回流",   color: C.teal },
    { label: "S5 · 交付审计",   rate: 5,   desc: "≥5% 抽样，客户反馈闭环≤24h",     color: C.amber },
  ];
  const slotH = (totalRateH - 0.1 * (funnel.length - 1)) / funnel.length;
  funnel.forEach((fn, i) => {
    const wMin = 1.2;
    const availableW = rightW - 0.4;
    const w = Math.max(wMin, (fn.rate / 100) * availableW);
    const x = rightX + 0.2 + (availableW - w) / 2;
    const y = funnelTop + titleH + 0.08 + i * (slotH + 0.1);
    const h = slotH;
    s.addShape("roundRect", {
      x, y, w, h,
      fill: { color: fn.color }, line: { color: fn.color, pt: 0 }, rectRadius: 0.08,
      shadow: H.safeOuterShadow({ color: fn.color, opacity: 0.20, blur: 1, angle: 45, offset: 0.8 }),
    });
    const leftRatio = 0.55;
    s.addText(fn.label + "  通过 " + fn.rate + "%", {
      x: x + 0.12, y: y + 0.02, w: w * leftRatio, h: h - 0.04,
      fontFace: FONT.face, fontSize: w > 3 ? 18 : 16, bold: true, color: "FFFFFF", valign: "mid",
    });
    s.addText(fn.desc, {
      x: x + w * (leftRatio + 0.02), y: y + 0.02, w: w * (1 - leftRatio - 0.04), h: h - 0.04,
      fontFace: FONT.face, fontSize: w > 3 ? 16 : 14, color: "FFFFFF", valign: "mid",
    });
  });

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// ======================================================================
// SECTION 02 : medAg AI Agent vs 常规大模型
// ======================================================================
(function() {
  const s = pptx.addSlide();
  s.addShape("rect", { x: 0, y: 0, w: W, h: HH, fill: { color: "0F766E" }, line: { color: "0F766E" } });
  s.addText("02", {
    x: SAFE_X + 0.4, y: 1.55, w: 4.5, h: 2.4,
    fontFace: FONT.face, fontSize: 140, bold: true, color: "2DD4BF",
  });
  s.addText("medAg  智能体  vs  常规大模型", {
    x: SAFE_X + 0.4, y: 4.1, w: SAFE_W - 0.8, h: 0.9,
    fontFace: FONT.face, fontSize: 36, bold: true, color: "ECFDF5",
  });
  s.addText("Agent 工作流、工具调用、多源检索与证据追溯的综合对比", {
    x: SAFE_X + 0.4, y: 5.05, w: SAFE_W - 0.8, h: 0.55,
    fontFace: FONT.face, fontSize: 22, color: "99F6E4",
  });
  s.addShape("rect", { x: SAFE_X + 0.4, y: 5.9, w: 1.9, h: 0.1, fill: { color: "2DD4BF" }, line: { color: "2DD4BF" } });
  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// ----------------------------------------------------------------------
// 【新增 B · 原 S11 之前】AI-Agent 是什么？
// 左：ReAct 定义三角（思考/行动/观察）；右：5 大能力要素；底部：对比 LLM vs Agent 输出
// ----------------------------------------------------------------------
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "02 · AI-Agent 是什么", "02");
  addH1(s, "AI-Agent = 大模型 × 工具调用 × 记忆 × 反思 × 目标",
    "把大模型从「被动回答的计算器」升级为「主动完成任务的科研助理」");

  // --- Top Left: Agent definition triangle (visual) ---
  const triX = SAFE_X;
  const triY = BAR_H + 1.50;
  const triW = SAFE_W * 0.44;
  const triH = 3.00;
  s.addShape("roundRect", {
    x: triX, y: triY, w: triW, h: triH,
    fill: { color: "F0FDFA" }, line: { color: "99F6E4", pt: 1 }, rectRadius: 0.10,
  });
  s.addShape("rect", {
    x: triX, y: triY, w: triW, h: 0.54,
    fill: { color: C.teal }, line: { color: C.teal },
  });
  s.addText("🧠  ReAct 循环：Think → Act → Observe", {
    x: triX + 0.20, y: triY, w: triW - 0.40, h: 0.54,
    fontFace: FONT.face, fontSize: 19, bold: true, color: "FFFFFF", valign: "mid",
  });

  // Three stacked steps (3 card rows)
  const steps = [
    { k: "① Think",    sub: "理解目标 · 拆解任务",
      desc: "把「帮我写国自然青年基金」拆成 8 个章节子任务 + 关键词组合 + 文献检索查询计划", c: C.teal },
    { k: "② Act",      sub: "调用工具 · 执行操作",
      desc: "调用 PubMed / Crossref / 统计 / 绘图 / 文件 I/O 工具，实际「做事」而不仅是「说」", c: C.navy },
    { k: "③ Observe",  sub: "观察结果 · 反思修正",
      desc: "检查检索召回率、数值一致性、GRADE 级别；发现问题 → 回到 ① 重新规划下一步", c: C.violet },
  ];
  const stepH = (triH - 0.54 - 0.10 * 2 - 0.08 * 2) / 3;
  steps.forEach((st, i) => {
    const y = triY + 0.54 + 0.10 + i * (stepH + 0.08);
    s.addShape("roundRect", {
      x: triX + 0.18, y, w: triW - 0.36, h: stepH,
      fill: { color: "FFFFFF" }, line: { color: "CCFBF1", pt: 1 }, rectRadius: 0.06,
    });
    // Left color chip
    s.addShape("rect", {
      x: triX + 0.18, y, w: 0.10, h: stepH, fill: { color: st.c }, line: { color: st.c },
    });
    s.addText(st.k, {
      x: triX + 0.40, y: y + 0.08, w: 1.50, h: 0.36,
      fontFace: FONT.face, fontSize: 18, bold: true, color: st.c, valign: "mid",
    });
    s.addText(st.sub, {
      x: triX + 1.92, y: y + 0.08, w: triW - 2.20, h: 0.36,
      fontFace: FONT.face, fontSize: 15, bold: true, color: C.ink, valign: "mid",
    });
    s.addText(st.desc, {
      x: triX + 0.40, y: y + 0.48, w: triW - 0.60, h: stepH - 0.54,
      fontFace: FONT.face, fontSize: 13, color: C.gray, valign: "top",
      lineSpacingMultiple: 1.22,
    });
    // Arrow ↓ between
    if (i < 2) {
      s.addText("↓", {
        x: triX + 0.60, y: y + stepH + 0.01, w: 0.30, h: 0.06,
        fontFace: FONT.face, fontSize: 14, color: "14B8A6", align: "center", valign: "mid",
      });
    }
  });

  // --- Top Right: 5 core agent components (pill cards in 2-col stack) ---
  const rx = triX + triW + 0.16;
  const rw = SAFE_W - triW - 0.16;
  s.addShape("roundRect", {
    x: rx, y: triY, w: rw, h: triH,
    fill: { color: C.white }, line: { color: "E2E8F0", pt: 1 }, rectRadius: 0.10,
  });
  s.addShape("rect", {
    x: rx, y: triY, w: rw, h: 0.54,
    fill: { color: C.deepNavy }, line: { color: C.deepNavy },
  });
  s.addText("🏗  AI-Agent 的 5 大核心能力", {
    x: rx + 0.22, y: triY, w: rw - 0.44, h: 0.54,
    fontFace: FONT.face, fontSize: 19, bold: true, color: "FFFFFF", valign: "mid",
  });

  const comps = [
    { k: "LLM 推理大脑", t: "理解语义 · 规划 · 分解 · 论证",
      num: "01", c: C.deepNavy, tint: "DBEAFE", tintLine: "93C5FD" },
    { k: "工具调用 Tool Use", t: "检索 / 计算 / 读写 / 调用 API",
      num: "02", c: C.navy,    tint: "E0E7FF", tintLine: "A5B4FC" },
    { k: "短期+长期记忆", t: "会话状态 / 历史任务 / 用户偏好",
      num: "03", c: C.sky,     tint: "E0F2FE", tintLine: "7DD3FC" },
    { k: "反思与自我校验", t: "CoT / Self-Consistency / 引用溯源",
      num: "04", c: C.teal,    tint: "CCFBF1", tintLine: "5EEAD4" },
    { k: "目标与终止条件", t: "交付物定义 · 质量门控 · 验收阈值",
      num: "05", c: C.violet,  tint: "EDE9FE", tintLine: "C4B5FD" },
  ];
  // Layout: 3 rows × (1,2,2) centered cards
  const rows = [ [0], [1,2], [3,4] ];
  const bodyY0 = triY + 0.54 + 0.12;
  const bodyH  = triH - 0.54 - 0.12 * 2;
  const rowH   = (bodyH - 0.08 * 2) / 3;
  let ry = bodyY0;
  rows.forEach((rowIdxs, ri) => {
    const n = rowIdxs.length;
    const gap = 0.10;
    const cw = (rw - 0.20 * 2 - gap * (n - 1)) / n;
    let cx = rx + 0.20;
    rowIdxs.forEach((ci) => {
      const c = comps[ci];
      s.addShape("roundRect", {
        x: cx, y: ry, w: cw, h: rowH,
        fill: { color: c.tint }, line: { color: c.tintLine, pt: 0.8 }, rectRadius: 0.08,
      });
      // Big num
      s.addText(c.num, {
        x: cx + 0.12, y: ry + 0.08, w: 0.60, h: 0.52,
        fontFace: FONT.face, fontSize: 26, bold: true, color: c.c, valign: "mid",
      });
      s.addText(c.k, {
        x: cx + 0.82, y: ry + 0.08, w: cw - 0.96, h: 0.30,
        fontFace: FONT.face, fontSize: 16, bold: true, color: C.ink, valign: "mid",
      });
      s.addText(c.t, {
        x: cx + 0.82, y: ry + 0.40, w: cw - 0.96, h: rowH - 0.50,
        fontFace: FONT.face, fontSize: 13, color: C.gray, valign: "top",
        lineSpacingMultiple: 1.22,
      });
      cx += cw + gap;
    });
    ry += rowH + 0.08;
  });

  // --- Bottom strip: LLM vs Agent output example (3-column comparison) ---
  const botY = triY + triH + 0.12;
  const botH = 6.95 - botY;
  const cols = [
    { t: "问题（用户输入）", lines: ["请给我一个「老年冠心病合并 2 型糖尿病」的", "国自然面上项目创新点（3 条，附支持文献）"],
      c: "F1F5F9", text: C.ink, accent: C.gray, accentLine: "CBD5E1" },
    { t: "普通 LLM 回答", lines: [
      "❶ XXX 靶点炎症通路干预（创新点1）……",
      "❷ GLP-1 心脏保护（创新点2）……",
      "❸ ……（无 PMID / 无 GRADE / 无样本量）"
    ], c: "FEF2F2", text: "7F1D1D", accent: C.rose, accentLine: "FECDD3" },
    { t: "medAg Agent 交付", lines: [
      "✓ 3 条创新点 + 每条 3 篇 PubMed 支持 ([1] PMID 371…)",
      "✓ GRADE 中/高质量标注 + 样本量 + 95%CI",
      "✓ 自动附 .bib 参考文献 + 标书章节结构骨架"
    ], c: "F0FDF4", text: "14532D", accent: C.emerald, accentLine: "A7F3D0" },
  ];
  const colGap = 0.08;
  const colW = (SAFE_W - colGap * 2) / 3;
  cols.forEach((col, ci) => {
    const cx = SAFE_X + ci * (colW + colGap);
    s.addShape("roundRect", {
      x: cx, y: botY, w: colW, h: botH,
      fill: { color: col.c }, line: { color: col.accentLine, pt: 0.8 }, rectRadius: 0.08,
    });
    // Accent cap
    s.addShape("rect", {
      x: cx, y: botY, w: colW, h: 0.06, fill: { color: col.accent }, line: { color: col.accent },
    });
    s.addText(col.t, {
      x: cx + 0.16, y: botY + 0.12, w: colW - 0.32, h: 0.32,
      fontFace: FONT.face, fontSize: 16, bold: true, color: col.accent, valign: "mid",
    });
    const body = col.lines.join("\n");
    s.addText(body, {
      x: cx + 0.16, y: botY + 0.46, w: colW - 0.32, h: botH - 0.54,
      fontFace: FONT.face, fontSize: 13, color: col.text, valign: "top",
      lineSpacingMultiple: 1.22,
    });
  });

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// Slide 11 : medAg Agent vs LLM (大字版双卡片)
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "02 · medAg (AI Agent) vs 常规大模型", "02");
  addH1(s, "从「一问一答」到「科研工作流闭环」", "常规大模型提供推理能力，medAg 提供端到端科研交付能力");

  const cards = [
    { icon: "LLM",  title: "常规大模型",  sub: "通用推理 · 黑箱答案 · 无外部工具",
      color: C.gray,
      items: [
        "单轮/多轮对话推理，无长期科研记忆",
        "不接外部文献 / 指南 / 样本量 / 统计工具",
        "无法自动调用检索/阅读/写作/排版工具",
        "输出无法一键对齐标书/CSR/指南规范",
        "结果不可溯源，缺少引用和证据级别",
      ],
    },
    { icon: "AGENT", title: "medAg 智能体", sub: "多工具编排 · 多步推理 · 证据可追溯交付",
      color: C.teal,
      items: [
        "可配置的科研工作流（立项→方案→标书→CSR）",
        "内置 12+ 工具：检索/对比/阅读/统计/排版/导出",
        "多源异构检索：PubMed/Cochrane/Embase/Crossref",
        "标书/CSR 模板自动填充 + 格式规范 + 检查清单",
        "每段结论均带 [1..n] 引用，PRISMA/GRADE 证据级别",
      ],
    },
  ];
  const cardW = (SAFE_W - 0.3) / 2;
  cards.forEach((c, i) => {
    const x = SAFE_X + i * (cardW + 0.3);
    const y = BAR_H + 1.4;
    const h = SAFE_H - 1.5;
    s.addShape("roundRect", {
      x, y, w: cardW, h,
      fill: { color: C.white },
      line: { color: C.line, pt: 1 }, rectRadius: 0.14,
      shadow: H.safeOuterShadow({ color: "0F172A", opacity: 0.06, blur: 2.2, angle: 45, offset: 1.2 }),
    });
    s.addShape("rect", { x, y, w: cardW, h: 1.25, fill: { color: c.color }, line: { color: c.color } });
    s.addText(c.icon, {
      x: x + 0.3, y: y + 0.18, w: 1.4, h: 0.9,
      fontFace: FONT.face, fontSize: 28, bold: true, color: "FFFFFF",
    });
    s.addText(c.title, {
      x: x + 2.0, y: y + 0.16, w: cardW - 2.2, h: 0.62,
      fontFace: FONT.face, fontSize: 28, bold: true, color: "FFFFFF", valign: "mid",
    });
    s.addText(c.sub, {
      x: x + 2.0, y: y + 0.8, w: cardW - 2.2, h: 0.42,
      fontFace: FONT.face, fontSize: 18, color: "E0F2FE", valign: "mid",
    });

    addBullets(s, {
      x: x + 0.4, y: y + 1.45, w: cardW - 0.8, h: h - 1.6,
      items: c.items.map(t => ({ text: t })),
      large: true, lineSpace: 1.32, before: 12, after: 20,
    });
  });

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// Slide 12 : 7 能力矩阵 + 6 步流水线 + 折线 + 3 KPI
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "02 · medAg 能力矩阵与工作流", "02");
  addH1(s, "medAg 七大科研能力 + 一条端到端流水线", "对话助手 → 检索 → 阅读 → 对比 → 方案 → 标书 → CSR");

  const caps = [
    { title: "对话助手",   sub: "科研/开题/思路整理",  color: C.navy },
    { title: "文献检索",   sub: "4+ 数据库 / PRISMA",   color: C.sky },
    { title: "论文对比",   sub: "多维度 / Grade 评估", color: C.teal },
    { title: "论文阅读",   sub: "批注 / 知识点拆解",   color: C.emerald },
    { title: "研究方案",   sub: "立项→验收 全流程",    color: C.green },
    { title: "课题标书",   sub: "4 级模板自动生成",    color: C.amber },
    { title: "CSR 报告",   sub: "ICH-E3 / FDA / 自定义", color: C.rose },
  ];
  const cellW = (SAFE_W - 0.12 * 6) / 7;
  const cellH = 1.3;
  const capY = BAR_H + 1.35;
  caps.forEach((c, i) => {
    const x = SAFE_X + i * (cellW + 0.12);
    s.addShape("roundRect", {
      x, y: capY, w: cellW, h: cellH,
      fill: { color: C.white },
      line: { color: "E2E8F0", pt: 1 }, rectRadius: 0.1,
      shadow: H.safeOuterShadow({ color: "0F172A", opacity: 0.05, blur: 1.4, angle: 45, offset: 1 }),
    });
    s.addShape("rect", { x, y: capY, w: cellW, h: 0.12, fill: { color: c.color }, line: { color: c.color } });
    s.addText(c.title, {
      x: x + 0.1, y: capY + 0.22, w: cellW - 0.2, h: 0.5,
      fontFace: FONT.face, fontSize: 22, bold: true, color: C.ink, align: "center", valign: "mid",
    });
    s.addText(c.sub, {
      x: x + 0.1, y: capY + 0.78, w: cellW - 0.2, h: 0.42,
      fontFace: FONT.face, fontSize: 16, color: C.gray, align: "center", valign: "mid",
    });
  });

  // 6-step pipeline
  const pipeY = capY + cellH + 0.22;
  s.addText("端到端科研工作流 · 智能体自主编排", {
    x: SAFE_X, y: pipeY - 0.38, w: SAFE_W, h: 0.48,
    fontFace: FONT.face, fontSize: 22, bold: true, color: C.deepNavy,
  });
  const pipe = ["研究选题\n立项依据","方案设计\n样本量/统计","多源检索\n证据合成","标书 / CSR\n内容生成","模板排版\n格式检查","一键导出\n交付归档"];
  const n = pipe.length;
  const cellWp = (SAFE_W - (n - 1) * 0.14) / n;
  for (let i = 0; i < n; i++) {
    const x = SAFE_X + i * (cellWp + 0.14);
    const y = pipeY;
    s.addShape("roundRect", {
      x, y, w: cellWp, h: 1.3,
      fill: { color: i % 2 === 0 ? "EFF6FF" : "ECFDF5" },
      line: { color: i % 2 === 0 ? "BFDBFE" : "99F6E4", pt: 1 },
      rectRadius: 0.12,
    });
    s.addText(pipe[i], {
      x: x + 0.14, y: y + 0.18, w: cellWp - 0.28, h: 0.94,
      fontFace: FONT.face, fontSize: 22, bold: true,
      color: C.deepNavy, align: "center", valign: "mid",
    });
    if (i < n - 1) {
      s.addText("▶", {
        x: x + cellWp + 0.02, y: y + 0.44, w: 0.12, h: 0.44,
        fontFace: FONT.face, fontSize: 18, color: C.teal, align: "center", valign: "mid",
      });
    }
  }

  // Bottom Left: line chart — tight vertical, above footer band
  const footerBandTop = HH - FOOT_H;          // 7.0
  const chartMaxBottom = footerBandTop - 0.05; // 6.95
  const cY = pipeY + 1.5;
  const cH = Math.max(1.1, chartMaxBottom - cY);
  const cW = SAFE_W * 0.64;
  const months08 = ["第1月","第2月","第3月","第4月","第5月","第6月"];
  s.addChart(pptx.ChartType.line, [
    { name: "传统人工流程", labels: months08, values: [28, 26, 27, 25, 26, 25] },
    { name: "medAg 智能化流程", labels: months08, values: [18, 13, 10, 8, 7, 6] },
  ], chartBase({
    x: SAFE_X, y: cY, w: cW, h: cH,
    chartColors: [C.gray, C.teal],
    showLegend: true, legendPos: "b",
    showValue: true,
    showTitle: true, title: "标书 / CSR 平均交付周期（人·天）对比", titleColor: C.ink,
    catAxisLabelColor: C.inkSoft, valAxisLabelColor: C.gray,
    valGridLine: { color: "E2E8F0", pt: 0.5, dash: "dash" },
    lineSize: 2.8, markerSize: 9,
  }));

  // Bottom Right: 3 KPIs — stacked compact, fit above chartMaxBottom = 6.95
  const rightX2 = SAFE_X + cW + 0.2;
  const rightW2 = SAFE_W - cW - 0.2;
  const totalKpiH = chartMaxBottom - cY;  // 2.08
  const gapK = 0.08;
  const kpiH = (totalKpiH - gapK * 2) / 3;  // ~0.64
  addKpiTile(s, rightX2, cY + 0.0,                 rightW2, kpiH, "72%",  "平均交付提效",   C.teal);
  addKpiTile(s, rightX2, cY + (kpiH + gapK),       rightW2, kpiH, "12+",  "内置科研工具数", C.navy);
  addKpiTile(s, rightX2, cY + 2*(kpiH + gapK),     rightW2, kpiH, "100%", "引用可溯源率",    C.violet);

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// ----------------------------------------------------------------------
// 【新增 C · 原 S14 SECTION 03 之前】medAg 的 HOOK + LOOP 运行机制
// 上排：6 步 HOOK 循环（流程图）；左下：与「一次生成」的 4 维度对比；右下：闭环收益 KPI
// ----------------------------------------------------------------------
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "02 · medAg 运行机制：HOOK + LOOP", "02");
  addH1(s, "HOOK（钩子采集）× LOOP（闭环迭代）",
    "不是「一次生成」，而是「多轮自我校验 + 工具调用」直至满足质量门控阈值才输出交付物");

  // ---- Top: 6-step HOOK+LOOP flow diagram (horiz 6 cards + arrows) ----
  const flowY = BAR_H + 1.50;
  const flowH = 2.18;
  // Outer flow panel
  s.addShape("roundRect", {
    x: SAFE_X, y: flowY, w: SAFE_W, h: flowH,
    fill: { color: "F8FAFC" }, line: { color: "E2E8F0", pt: 1 }, rectRadius: 0.10,
  });
  s.addShape("rect", {
    x: SAFE_X, y: flowY, w: SAFE_W, h: 0.50,
    fill: { color: C.navy }, line: { color: C.navy },
  });
  s.addText("🔁  HOOK + LOOP · 六步闭环运行框架（单任务可达 20+ 轮）", {
    x: SAFE_X + 0.22, y: flowY, w: SAFE_W - 0.44, h: 0.50,
    fontFace: FONT.face, fontSize: 19, bold: true, color: "FFFFFF", valign: "mid",
  });

  const hooks = [
    { n: "1 HOOK",  k: "需求解析",   t: "理解标书任务\n提取领域/疾病/机构/基金",
      c: C.deepNavy, line: "93C5FD" },
    { n: "2",       k: "工具调用",   t: "检索 PubMed/\nCrossref / KV / 统计工具",
      c: C.navy,    line: "A5B4FC" },
    { n: "3",       k: "证据组装",   t: "Top-K 证据拼接\n实体 ICD/ATC 消歧",
      c: C.sky,     line: "7DD3FC" },
    { n: "4",       k: "初稿生成",   t: "按标书模板 8 章\nCoT 分步写作",
      c: C.teal,    line: "5EEAD4" },
    { n: "5 LOOP",  k: "自我校验",   t: "6 维度反幻觉\nGRADE / 引用 / 数值一致性",
      c: C.violet,  line: "C4B5FD" },
    { n: "6",       k: "门控决策",   t: "合格 → 交付\n不合格 → 回 2 HOOK 重做",
      c: C.amber,   line: "FCD34D" },
  ];
  const hcardX0 = SAFE_X + 0.16;
  const hcardY  = flowY + 0.50 + 0.16;
  const hcardH  = flowH - 0.50 - 0.16 * 2;
  const stepGap = 0.06;
  const arrowW  = 0.18;
  // Geometry: total = leftPad(0.16) + 6cw + 5*(stepGap+arrowW+stepGap) + rightPad(0.16) = SAFE_W
  // => cw = (SAFE_W - 0.32 - 5*arrowW - 10*stepGap) / 6
  const totalPad   = 0.16 + 0.16;
  const arrowSpan  = stepGap + arrowW + stepGap;   // per-arrow inclusive space
  const cw = (SAFE_W - totalPad - 5 * arrowSpan) / 6;
  let hx = hcardX0;
  hooks.forEach((h, i) => {
    // card
    s.addShape("roundRect", {
      x: hx, y: hcardY, w: cw, h: hcardH,
      fill: { color: "FFFFFF" }, line: { color: h.line, pt: 1 }, rectRadius: 0.08,
      shadow: H.safeOuterShadow({ color: "0F172A", opacity: 0.05, blur: 1.2, angle: 45, offset: 0.8 }),
    });
    // top accent
    s.addShape("rect", {
      x: hx, y: hcardY, w: cw, h: 0.07, fill: { color: h.c }, line: { color: h.c },
    });
    // step num label (HOOK / LOOP mark)
    s.addText(h.n, {
      x: hx, y: hcardY + 0.10, w: cw, h: 0.30,
      fontFace: FONT.face, fontSize: 13, bold: true, color: h.c, align: "center", valign: "mid",
    });
    s.addText(h.k, {
      x: hx, y: hcardY + 0.42, w: cw, h: 0.34,
      fontFace: FONT.face, fontSize: 17, bold: true, color: C.ink, align: "center", valign: "mid",
    });
    s.addText(h.t, {
      x: hx + 0.08, y: hcardY + 0.80, w: cw - 0.16, h: hcardH - 0.88,
      fontFace: FONT.face, fontSize: 13, color: C.gray, align: "center", valign: "top",
      lineSpacingMultiple: 1.20,
    });
    // Arrow → between cards 1..5; advance cursor (last card → advance only + stepGap right edge)
    if (i < 5) {
      const ax = hx + cw + stepGap;
      s.addText("➜", {
        x: ax, y: hcardY + (hcardH - 0.30) / 2, w: arrowW, h: 0.30,
        fontFace: FONT.face, fontSize: 20, color: h.c, align: "center", valign: "mid",
      });
      hx = ax + arrowW + stepGap;
    }
    // (no else: last card's right edge already = hx+cw, kept within SAFE_W by geometry)
  });

  // ---- Bottom Left: HOOK+LOOP vs One-shot 4-dim comparison table ----
  const botY = flowY + flowH + 0.14;
  const botH = 6.95 - botY;
  const leftW2 = SAFE_W * 0.62;
  const rows = [
    ["维度",                    "一次性生成 · 普通 LLM",           "HOOK + LOOP · medAg Agent"],
    ["任务理解",                "只理解一句话 Prompt，无规划",      "HOOK 解析目标、约束、交付物规格，形成 Task Plan"],
    ["证据来源",                "参数化记忆 = 易幻觉",              "LOOP 每轮主动检索 Top-K 文献，证据可溯 [1..n]"],
    ["迭代次数",                "1 次，错了就错了",                 "20+ 轮 CoT 自我校验 + 6 维门控，不达标重来"],
    ["输出物完整性",            "仅文本段落，缺附件 / 参考文献",    "完整标书：PDF + .bib + 表格 + 统计代码 + 引用"],
  ];
  const headerH = 0.44;
  const rowH    = (botH - headerH) / (rows.length - 1);
  const colWs   = [leftW2 * 0.17, leftW2 * 0.41, leftW2 * 0.42];
  const sx = SAFE_X;
  rows.forEach((row, ri) => {
    const ry = botY + (ri === 0 ? 0 : headerH + (ri - 1) * rowH);
    const rh = ri === 0 ? headerH : rowH;
    const bg = ri === 0 ? C.deepNavy : (ri % 2 === 1 ? "FFFFFF" : "F8FAFC");
    const bd = ri === 0 ? C.deepNavy : "E2E8F0";
    const fc = ri === 0 ? "FFFFFF" : C.ink;
    const ptSize = ri === 0 ? 15 : 13;
    const bold = ri === 0 ? true : false;
    // Full row bg shape
    s.addShape("rect", {
      x: sx, y: ry, w: leftW2, h: rh, fill: { color: bg }, line: { color: bd, pt: 0.5 },
    });
    // Columns (3)
    let xc = sx;
    row.forEach((cell, ci) => {
      const cw = colWs[ci];
      const color = (ri > 0 && ci === 1) ? "7F1D1D"
                 : (ri > 0 && ci === 2) ? "065F46"
                 : fc;
      s.addText(cell, {
        x: xc + 0.10, y: ry + 0.06, w: cw - 0.20, h: rh - 0.12,
        fontFace: FONT.face, fontSize: ptSize, bold: bold || (ci === 0 && ri > 0),
        color: color, valign: "mid",
        lineSpacingMultiple: 1.20,
      });
      xc += cw;
    });
  });

  // ---- Bottom Right: 3 stacked KPIs (HOOK+LOOP yield) ----
  const rx2 = SAFE_X + leftW2 + 0.12;
  const rw2 = SAFE_W - leftW2 - 0.12;
  const kpiHk = (botH - 0.06 * 2) / 3;
  addKpiTile(s, rx2, botY + 0.00,            rw2, kpiHk, "-72%", "幻觉率（相对一次生成 baseline）", C.emerald);
  addKpiTile(s, rx2, botY + kpiHk + 0.06,   rw2, kpiHk, "+4.8h","标书初稿交付节省人力（小时/份）",  C.navy);
  addKpiTile(s, rx2, botY + 2*(kpiHk+0.06), rw2, kpiHk, "6-D",  "质量门控维度（引用/数值/结构…）", C.violet);

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// ======================================================================
// 【新增 D · SECTION 03 之前】medAg 如何帮用户整理临床科研思路
// 三段式：
//   上排：临床医生「想法 → 可申报课题」的 5 步思路整理流水线（5横卡+箭头）
//   左下：医生「下笔前」3 类最常见思路混乱痛点 vs medAg 整理后产出
//   右下：4 张整理产出物示例卡（立题卡 / PICO 卡 / 证据地图 / 技术路线骨架）
// ======================================================================
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "02 · medAg 帮医生整理临床科研思路", "02");
  addH1(s, "把「碎片化临床灵感」整理成「可申报、可执行、可立项」的完整科研思路",
    "医生只需要口述一段临床问题 / 病例观察 / 未满足需求，medAg 自动完成 5 步结构化思路整理");

  // ---- Top: 5-step clinical-thinking pipeline (horiz cards + arrows) ----
  const topY = BAR_H + 1.45;
  const topH = 2.42;
  s.addShape("roundRect", {
    x: SAFE_X, y: topY, w: SAFE_W, h: topH,
    fill: { color: "F0FDFA" }, line: { color: "99F6E4", pt: 1 }, rectRadius: 0.10,
  });
  s.addShape("rect", {
    x: SAFE_X, y: topY, w: SAFE_W, h: 0.48,
    fill: { color: C.teal }, line: { color: C.teal },
  });
  s.addText("🧠  临床思路 · 5 步结构化整理流水线（医生口述 → 立题就绪）", {
    x: SAFE_X + 0.22, y: topY, w: SAFE_W - 0.44, h: 0.48,
    fontFace: FONT.face, fontSize: 18, bold: true, color: "FFFFFF", valign: "mid",
  });

  const steps = [
    { n: "01 倾听",  k: "需求倾听与拆解",   t: "把医生一段口语化的临床观察拆成「疾病 × 人群 × 干预 × 结局 × 创新点」5 要素",
      c: "0F766E", tint: "CCFBF1", line: "5EEAD4", icon: "👂" },
    { n: "02 查新",  k: "证据查新与缺口识别", t: "检索 PubMed / Embase / Cochrane / CNKI，自动标注「已做 / 未做 / 有争议」研究空白区",
      c: "0369A1", tint: "E0F2FE", line: "7DD3FC", icon: "🔍" },
    { n: "03 塑形",  k: "研究问题塑形 PICO", t: "把模糊问题转成 PICO / PEOS / SPIDER 可检索研究问题，附带 PICOS 6 要素清单",
      c: "4338CA", tint: "E0E7FF", line: "A5B4FC", icon: "🎯" },
    { n: "04 组装",  k: "研究方案骨架组装", t: "自动生成样本量 / 随机化 / 盲法 / 统计方法 / 伦理要点 / 时间轴 6 大模块初版",
      c: "6D28D9", tint: "EDE9FE", line: "C4B5FD", icon: "🧩" },
    { n: "05 产出",  k: "立题卡与技术路线", t: "交付 1 页立题卡 + PICO + 证据缺口地图 + 技术路线骨架，可直接扩展为国自然标书 8 章",
      c: "B45309", tint: "FEF3C7", line: "FCD34D", icon: "📋" },
  ];
  const sx0  = SAFE_X + 0.14;
  const sy   = topY + 0.48 + 0.14;
  const sH   = topH - 0.48 - 0.14 * 2;
  const sGap = 0.05;
  const sArr = 0.16;
  const sPad = 0.14 + 0.14;
  const sSpan = sGap + sArr + sGap;
  const sW = (SAFE_W - sPad - (steps.length - 1) * sSpan) / steps.length;
  let hx = sx0;
  steps.forEach((st, i) => {
    // card
    s.addShape("roundRect", {
      x: hx, y: sy, w: sW, h: sH,
      fill: { color: st.tint }, line: { color: st.line, pt: 1.2 }, rectRadius: 0.08,
    });
    // step num tag
    s.addShape("roundRect", {
      x: hx + 0.08, y: sy + 0.08, w: 0.82, h: 0.28,
      fill: { color: st.c }, line: { color: st.c }, rectRadius: 0.06,
    });
    s.addText(st.n, {
      x: hx + 0.08, y: sy + 0.08, w: 0.82, h: 0.28,
      fontFace: FONT.face, fontSize: 13, bold: true, color: "FFFFFF", align: "center", valign: "mid",
    });
    // icon (right of num, inline title row)
    s.addText(st.icon + "  " + st.k, {
      x: hx + 0.08, y: sy + 0.44, w: sW - 0.16, h: 0.32,
      fontFace: FONT.face, fontSize: 15, bold: true, color: C.ink, valign: "mid",
    });
    // desc
    s.addText(st.t, {
      x: hx + 0.10, y: sy + 0.82, w: sW - 0.20, h: sH - 0.90,
      fontFace: FONT.face, fontSize: 13, color: C.inkSoft, valign: "top",
      lineSpacingMultiple: 1.24,
    });
    // arrow to next (skip last)
    if (i < steps.length - 1) {
      const ax = hx + sW + sGap;
      s.addText("➜", {
        x: ax, y: sy + sH / 2 - 0.22, w: sArr, h: 0.44,
        fontFace: FONT.face, fontSize: 22, bold: true, color: C.teal, align: "center", valign: "mid",
      });
      hx = ax + sArr + sGap;
    }
  });

  // ---- Bottom half: Left = 3 pain-points vs medAg outputs; Right = 4 output cards ----
  const CB = 6.95;
  const botY = topY + topH + 0.14;
  const botH = CB - botY;

  // Left column: 3-row comparison
  const leftW = SAFE_W * 0.48;
  const leftCols = [
    { w: 0.06 + 0.06 + SAFE_W * 0.12, key: "医生下笔前最常见的 3 类思路混乱" },
    { w: SAFE_W * 0.33, key: "medAg 整理后产出（立题级交付物）" },
  ];
  const rows = [
    { k: "① 只有灵感，没有研究问题",
      b: "「我觉得这个药对某种糖尿病人效果还不错…」，没有 P、I、C、O，无法检索更无法写立题依据",
      a: "自动补全为 PICOS 6 要素研究问题清单，附带 3 个可验证假设 + 每条假设的 PubMed 检索式",
      c: "DC2626", tint: "FEF2F2" },
    { k: "② 文献零散，创新点说不清",
      b: "读过 20 篇文献但没串起来，说不清「别人做了什么 / 还有什么没做 / 我为什么能做」",
      a: "生成 1 页证据缺口地图：按「疾病亚型×干预类型×终点指标」3 维矩阵打标签，创新点 3 句话可复述",
      c: "EA580C", tint: "FFF7ED" },
    { k: "③ 方案飘，不知道自己缺什么",
      b: "凭经验写研究方案，样本量 / 对照选择 / 统计方法 / 伦理 4 大环节通常至少 2 个有硬伤",
      a: "按 CONSORT / STROBE / SPIRIT 规范自动补全缺失模块，样本量给出 α/β/效应量/脱落率 4 参数灵敏度分析",
      c: "0284C7", tint: "F0F9FF" },
  ];
  const headerH = 0.44;
  const rowH = (botH - headerH - 0.02 * (rows.length - 1)) / rows.length;
  // Header strip
  let hx2 = SAFE_X;
  s.addShape("roundRect", {
    x: SAFE_X, y: botY, w: leftW, h: headerH,
    fill: { color: C.ink }, line: { color: C.ink }, rectRadius: 0.06,
  });
  s.addText("🚑  临床医生下笔前最常见的 3 类思路混乱　　vs　　medAg 整理后交付物", {
    x: SAFE_X + 0.18, y: botY, w: leftW - 0.36, h: headerH,
    fontFace: FONT.face, fontSize: 15, bold: true, color: "FFFFFF", valign: "mid",
  });
  rows.forEach((r, ri) => {
    const ry = botY + (ri === 0 ? 0 : headerH + (ri - 1) * (rowH + 0.02)) + (ri === 0 ? headerH : rowH + 0.02);
    const y1 = ry;
    // Pain box
    s.addShape("roundRect", {
      x: SAFE_X, y: y1, w: leftW * 0.45 - 0.04, h: rowH,
      fill: { color: r.tint }, line: { color: r.c, pt: 1 }, rectRadius: 0.06,
    });
    s.addText("⚠  " + r.k, {
      x: SAFE_X + 0.10, y: y1 + 0.04, w: leftW * 0.45 - 0.24, h: 0.30,
      fontFace: FONT.face, fontSize: 13, bold: true, color: r.c, valign: "mid",
    });
    s.addText(r.b, {
      x: SAFE_X + 0.10, y: y1 + 0.38, w: leftW * 0.45 - 0.24, h: rowH - 0.44,
      fontFace: FONT.face, fontSize: 13, color: C.ink, valign: "top",
      lineSpacingMultiple: 1.22,
    });
    // Arrow middle
    const arrowX = SAFE_X + leftW * 0.45;
    const arrowW2 = leftW * 0.10;
    s.addText("➜", {
      x: arrowX, y: y1 + rowH / 2 - 0.22, w: arrowW2, h: 0.44,
      fontFace: FONT.face, fontSize: 20, bold: true, color: C.teal, align: "center", valign: "mid",
    });
    // Fix row
    s.addShape("roundRect", {
      x: arrowX + arrowW2, y: y1, w: leftW - (leftW * 0.45 + arrowW2), h: rowH,
      fill: { color: "ECFDF5" }, line: { color: "6EE7B7", pt: 1 }, rectRadius: 0.06,
    });
    s.addText("✓  medAg 整理后", {
      x: arrowX + arrowW2 + 0.08, y: y1 + 0.04, w: leftW * 0.45 - 0.16, h: 0.30,
      fontFace: FONT.face, fontSize: 13, bold: true, color: C.teal, valign: "mid",
    });
    s.addText(r.a, {
      x: arrowX + arrowW2 + 0.10, y: y1 + 0.38, w: leftW - (leftW * 0.45 + arrowW2) - 0.22, h: rowH - 0.44,
      fontFace: FONT.face, fontSize: 13, color: C.ink, valign: "top",
      lineSpacingMultiple: 1.22,
    });
  });

  // Right column: 4 output sample cards (2 x 2)
  const rx2 = SAFE_X + leftW + 0.18;
  const rw2 = SAFE_W - leftW - 0.18;
  // Header
  s.addShape("roundRect", {
    x: rx2, y: botY, w: rw2, h: 0.44,
    fill: { color: C.teal }, line: { color: C.teal }, rectRadius: 0.06,
  });
  s.addText("📦  medAg 整理思路的 4 类标准产出物（1 小时内可交付）", {
    x: rx2 + 0.18, y: botY, w: rw2 - 0.36, h: 0.44,
    fontFace: FONT.face, fontSize: 15, bold: true, color: "FFFFFF", valign: "mid",
  });
  const outCards = [
    { k: "立题单页卡",       sub: "1 页 A4 立题摘要（5W1H + 3 创新点 + 可立项性评分）",          ic: "📄", c: C.teal,    tint: "CCFBF1", line: "5EEAD4" },
    { k: "PICO 研究问题卡",  sub: "P / I / C / O / S / T 6 要素表 + 3 组 PubMed 检索式",        ic: "🎯", c: C.navy,    tint: "DBEAFE", line: "93C5FD" },
    { k: "证据缺口地图",     sub: "疾病×干预×终点 3 维矩阵，标注「已做/未做/争议」颜色编码",     ic: "🗺️", c: C.violet,  tint: "EDE9FE", line: "C4B5FD" },
    { k: "技术路线骨架",     sub: "36 个月 6 阶段里程碑甘特 + 任务/责任人/交付物/风险 4 列表",  ic: "🛣️", c: C.amber,   tint: "FEF3C7", line: "FCD34D" },
  ];
  const cgapX = 0.12, cgapY = 0.12;
  const cPadX = 0.12, cPadY = 0.12;
  const cardH = (botH - 0.44 - cPadY - cgapY) / 2;
  const cardW = (rw2 - cPadX * 2 - cgapX) / 2;
  outCards.forEach((c, i) => {
    const ci = i % 2, ri2 = Math.floor(i / 2);
    const cx = rx2 + cPadX + ci * (cardW + cgapX);
    const cy = botY + 0.44 + cPadY + ri2 * (cardH + cgapY);
    s.addShape("roundRect", {
      x: cx, y: cy, w: cardW, h: cardH,
      fill: { color: c.tint }, line: { color: c.line, pt: 1.2 }, rectRadius: 0.08,
    });
    // icon tile
    const icH = Math.min(0.46, cardH * 0.36);
    s.addShape("roundRect", {
      x: cx + 0.10, y: cy + 0.10, w: icH, h: icH,
      fill: { color: c.c }, line: { color: c.c }, rectRadius: 0.06,
    });
    s.addText(c.ic, {
      x: cx + 0.10, y: cy + 0.10, w: icH, h: icH,
      fontFace: FONT.face, fontSize: 18, align: "center", valign: "mid",
    });
    // title next to icon
    s.addText(c.k, {
      x: cx + 0.10 + icH + 0.10, y: cy + 0.10,
      w: cardW - 0.20 - icH - 0.10, h: icH,
      fontFace: FONT.face, fontSize: 15, bold: true, color: C.ink, valign: "mid",
    });
    // desc
    s.addText(c.sub, {
      x: cx + 0.12, y: cy + icH + 0.20,
      w: cardW - 0.24, h: cardH - icH - 0.30,
      fontFace: FONT.face, fontSize: 13, color: C.inkSoft, valign: "top",
      lineSpacingMultiple: 1.26,
    });
  });

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// ======================================================================
// SECTION 03 : 标书模板矩阵 × 地区覆盖
// ======================================================================
(function() {
  const s = pptx.addSlide();
  s.addShape("rect", { x: 0, y: 0, w: W, h: HH, fill: { color: "B45309" }, line: { color: "B45309" } });
  s.addText("03", {
    x: SAFE_X + 0.4, y: 1.55, w: 4.5, h: 2.4,
    fontFace: FONT.face, fontSize: 140, bold: true, color: "FCD34D",
  });
  s.addText("课题标书模板矩阵  ×  地区覆盖", {
    x: SAFE_X + 0.4, y: 4.1, w: SAFE_W - 0.8, h: 0.9,
    fontFace: FONT.face, fontSize: 36, bold: true, color: "FFFBEB",
  });
  s.addText("国家级 / 省部级 / 市级 / 临床研究专项 · 标准模板 × 覆盖省份与地级市", {
    x: SAFE_X + 0.4, y: 5.05, w: SAFE_W - 0.8, h: 0.55,
    fontFace: FONT.face, fontSize: 22, color: "FDE68A",
  });
  s.addShape("rect", { x: SAFE_X + 0.4, y: 5.9, w: 1.9, h: 0.1, fill: { color: "FCD34D" }, line: { color: "FCD34D" } });
  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// Slide 14 : 4 级 × 22 类模板（两列，放大字号）
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "03 · 课题标书标准模板矩阵", "03");
  addH1(s, "四大层级 · 22 类标准模板", "覆盖从国家级到临床专项的主流申报场景（字号 20-24，保留安全边距 0.55 寸）");

  const levels = [
    { tag: "国家级", color: C.deepNavy, count: 7,
      cards: [
        ["国家自然科学基金 面上/青年/地区",      "8大章节 + 创新点矩阵 + 技术路线图"],
        ["国家重点研发计划（医口）",            "专项方向指南匹配 + 课题/子课题拆分"],
        ["重大新药创制 / 传染病专项",           "临床/药学/非临床子模块 + 里程碑"],
        ["国家社科基金（卫生管理）",            "PICO + 问卷/访谈/抽样设计"],
        ["国家卫健委临床重点专科项目",          "技术/人才/学科三维指标与建设方案"],
        ["申康级临床研究重大攻关",              "多中心 GCP 全流程 + 质量体系"],
        ["科技重大专项 · 揭榜挂帅类",           "问题定义 + 揭榜单位能力矩阵"],
      ],
    },
    { tag: "省部级", color: C.navy, count: 8,
      cards: [
        ["省自然科学基金 面上/青年/杰青",        "省指南对齐 + 本地依托单位结构"],
        ["省科技厅重点研发 / 社发专项",          "绩效指标体系 + 省级考核节点"],
        ["省卫健委 / 中医药局行业专项",          "临床场景 + 省伦理对接流程"],
        ["省社科基金（医学人文/管理）",          "研究假设 + 抽样 + 统计设计"],
        ["直辖市科委/卫健委专项 京沪津渝",       "本地依托单位/医院/医学院适配"],
        ["自治区专项 新/西/蒙/宁/桂",           "民族医药 + 本地疾病负担数据对接"],
        ["副省级单列市 / 省会重点研发",          "区属医院/属地企业联合申报"],
        ["部队 / 军队卫勤科研专项",              "军队伦理 + 技术方案 + 保密性设计"],
      ],
    },
    { tag: "地市级", color: C.teal, count: 4,
      cards: [
        ["地级市科技局 / 社发专项",             "地方病负担 + 本地三甲依托"],
        ["地级市卫健委临床科研专项",            "院内流程 + 科管指标对齐"],
        ["地级市中医药管理局专项",              "中医药特色技术 + RWE 证据"],
        ["市属医院 / 高校校级自筹课题",         "小样本 Pilot + 临床路径评估"],
      ],
    },
    { tag: "临床研究专项", color: C.amber, count: 3,
      cards: [
        ["研究者发起 IIT / ICR",                "方案 + IND/NA 申报附件 + GCP"],
        ["企业委托横向课题 CRO 合作",           "预算 + SOW + 里程碑付款表"],
        ["注册临床试验 CSR 配套科研包",         "方案 + 统计 + CRF + 监查清单"],
      ],
    },
  ];

  // ===== 2-column × stacked-unequal layout =====
  // Left column:  国家级 (7)    stacked over 地市级 (4)
  // Right column: 省部级 (8)    stacked over 临床研究专项 (3)
  // Per-column usable Y = 6.95 - 1.95 = 5.0 in (after page header + addH1 block)
  // Height budget (itemH=0.26, headerH=0.72, inter=0.10):
  //   7 stack: 0.72+0.06 + 7*0.26 + 6*0.04 = 2.84
  //   4 stack: + 0.10 gap + 0.72+0.06 + 4*0.26 + 3*0.04 = + 1.94 → left = 4.88 ✓
  //   8 stack: 0.72+0.06 + 8*0.26 + 7*0.04 = 3.14
  //   3 stack: + 0.10 gap + 0.72+0.06 + 3*0.26 + 2*0.04 = + 1.64 → right = 4.88 ✓
  const gridW = (SAFE_W - 0.2) / 2;
  const headerH = 0.72;
  const itemH = 0.26;
  const itemGap = 0.04;
  const interStackGap = 0.10;
  const stackH = (count) => headerH + 0.06 + count * itemH + Math.max(0, count - 1) * itemGap;
  const colY0 = BAR_H + 1.45;
  // Build 4 stacks in visual order: [L-top (7), L-bot (4), R-top (8), R-bot (3)]
  // Pair with level order (levels[0]=国家级7, levels[1]=省部级8, levels[2]=地市级4, levels[3]=临床3)
  // stack plan: L=[0,2] R=[1,3]
  const stackPlan = [
    { lv: 0, col: 0, row: 0, stackIdxInCol: 0 },
    { lv: 2, col: 0, row: 1, stackIdxInCol: 1 },
    { lv: 1, col: 1, row: 0, stackIdxInCol: 0 },
    { lv: 3, col: 1, row: 1, stackIdxInCol: 1 },
  ];
  let count22 = 0;
  // Precompute per-column Y offsets
  const colYAccum = [colY0, colY0];
  stackPlan.sort((a,b) => a.stackIdxInCol - b.stackIdxInCol || a.col - b.col);
  // Group stacks by col and process in order
  const byCol = [[], []];
  for (const sp of stackPlan) byCol[sp.col].push(sp);
  byCol.forEach(list => list.sort((a,b) => a.stackIdxInCol - b.stackIdxInCol));

  for (let col = 0; col < 2; col++) {
    let yCursor = colY0;
    for (const sp of byCol[col]) {
      const lv = levels[sp.lv];
      const cnt = lv.cards.length;
      const totalH = stackH(cnt);
      const x = SAFE_X + col * (gridW + 0.2);
      const y = yCursor;
      // outer card frame
      s.addShape("roundRect", {
        x, y, w: gridW, h: totalH,
        fill: { color: "FBFDFF" }, line: { color: "E2E8F0", pt: 1 },
        rectRadius: 0.1,
        shadow: H.safeOuterShadow({ color: "0F172A", opacity: 0.05, blur: 1.6, angle: 45, offset: 1 }),
      });
      // header band (headerH = 0.72)
      s.addShape("rect", { x, y, w: gridW, h: headerH, fill: { color: lv.color }, line: { color: lv.color } });
      s.addText(lv.tag, {
        x: x + 0.22, y: y + 0.05, w: 1.9, h: headerH - 0.10,   // h=0.62 for 22pt (0.306")
        fontFace: FONT.face, fontSize: 22, bold: true, color: "FFFFFF", valign: "mid",
      });
      s.addText("标准模板 " + lv.count + " 类", {
        x: x + 2.15, y: y + 0.06, w: gridW - 3.2, h: 0.30,
        fontFace: FONT.face, fontSize: 16, color: "DBEAFE", valign: "mid",
      });
      s.addText("合 22 类 / 4 层", {
        x: x + 2.15, y: y + 0.40, w: gridW - 3.2, h: 0.26,   // bottom y+0.66 < headerH 0.72 ✓
        fontFace: FONT.face, fontSize: 14, color: "E0E7FF", valign: "mid",
      });
      // count badge (fits in header band; bottom = y+0.16 + (headerH-0.28)= y+0.16+0.44=y+0.60 ✓)
      s.addShape("roundRect", {
        x: x + gridW - 0.90, y: y + 0.16, w: 0.66, h: headerH - 0.28,
        fill: { color: "FFFFFF" }, line: { color: "FFFFFF" }, rectRadius: 0.06,
      });
      s.addText(String(lv.count), {
        x: x + gridW - 0.90, y: y + 0.16, w: 0.66, h: headerH - 0.28,
        fontFace: FONT.face, fontSize: 24, bold: true, color: lv.color, align: "center", valign: "mid",
      });

      // item area
      const itemY0 = y + headerH + 0.06;
      const ITEM_LS = 1.18;
      lv.cards.forEach((c, ci) => {
        const iy = itemY0 + ci * (itemH + itemGap);
        count22++;
        s.addShape("roundRect", {
          x: x + 0.16, y: iy, w: gridW - 0.32, h: itemH,
          fill: { color: ci % 2 === 0 ? C.white : "F8FAFC" },
          line: { color: "E2E8F0", pt: 0.5 }, rectRadius: 0.05,
        });
        // Number badge: 2-digit mini badge, keep well within single-line safe box
        const badgeW = 0.54, badgeH = 0.24;   // 14pt LS=1.1 → need ~0.215" min; 0.24 safe
        s.addShape("roundRect", {
          x: x + 0.24, y: iy + (itemH - badgeH) / 2, w: badgeW, h: badgeH,
          fill: { color: lv.color }, line: { color: lv.color }, rectRadius: 0.04,
        });
        s.addText(String(count22).padStart(2, "0"), {
          x: x + 0.24, y: iy + (itemH - badgeH) / 2, w: badgeW, h: badgeH,
          fontFace: FONT.face, fontSize: 14, bold: true, color: "FFFFFF", align: "center", valign: "mid",
          lineSpacingMultiple: 1.1,
        });
        // Text boxes: h = itemH - 0.02 (almost full row), y = iy + 0.01 top pad
        const textX = x + 0.86;
        const textW = gridW - 0.86 - 0.16;
        const textY = iy + 0.01;
        const textH = itemH - 0.02;          // 0.24" for pt 14 → 14/72*1.18=0.230 fits
        s.addText(c[0], {
          x: textX, y: textY, w: textW * 0.58, h: textH,
          fontFace: FONT.face, fontSize: 14, bold: true, color: C.ink, valign: "mid",
          lineSpacingMultiple: ITEM_LS,
        });
        s.addText(c[1], {
          x: textX + textW * 0.60, y: textY, w: textW * 0.40, h: textH,
          fontFace: FONT.face, fontSize: 13, color: C.gray, valign: "mid",
          lineSpacingMultiple: ITEM_LS,
        });
      });
      yCursor = y + totalH + interStackGap;
    }
  }

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// Slide 15 : 覆盖省份与地级市（34 / 333）
(function() {
  const s = pptx.addSlide();
  addBrandHeader(s, "03 · 标书模板 × 省份 / 地级市覆盖", "03");
  addH1(s, "全国 34 个省级行政区 / 333 个地级市全覆盖", "7 大地区分层对齐，所有模板支持本地区病与属地单位自动适配");

  const regions = [
    { name: "华北地区", prov: 5,  city: 34 },
    { name: "东北地区", prov: 3,  city: 35 },
    { name: "华东地区", prov: 7,  city: 78 },
    { name: "华中地区", prov: 3,  city: 39 },
    { name: "华南地区", prov: 3,  city: 38 },
    { name: "西南地区", prov: 5,  city: 55 },
    { name: "西北地区", prov: 5,  city: 48 },
    { name: "港澳台",   prov: 3,  city: 6  },
  ];

  // Left 4 KPIs (2x2) — reduce height to fit
  const kpiW1 = (SAFE_W * 0.30 - 0.1);
  const kpiH1 = 1.0;
  const kpiStartY = BAR_H + 1.35;
  addKpiTile(s, SAFE_X,                kpiStartY,              kpiW1, kpiH1, "34 个",   "省 / 直辖市 / 自治区 / 特区", C.deepNavy);
  addKpiTile(s, SAFE_X + kpiW1 + 0.1, kpiStartY,              kpiW1, kpiH1, "333 个",  "地级市 / 自治州 / 地区 / 盟", C.navy);
  addKpiTile(s, SAFE_X,                kpiStartY + kpiH1 + 0.08, kpiW1, kpiH1, "22 类", "标书标准模板 · 全本地化",  C.amber);
  addKpiTile(s, SAFE_X + kpiW1 + 0.1, kpiStartY + kpiH1 + 0.08, kpiW1, kpiH1, "7 大分区","华北/东北/华东/华中/华南/西南/西北+港澳台", C.teal);

  // Middle: province-count bar — top band
  const topChartH = Math.max(1.4, (HH - FOOT_H - 0.05) - (kpiStartY) - 0.05);
  // split topChartH into top row (kpi area height) used: use rest starting below 4 KPIs
  const midStartY = kpiStartY + 2 * kpiH1 + 0.15 + 0.05;
  const midBottomMax = HH - FOOT_H - 0.05;
  const bottomChartH = 1.45;
  const topChartH2 = Math.max(1.35, midBottomMax - midStartY - bottomChartH - 0.05);
  s.addChart(pptx.ChartType.bar, [
    { name: "省份数", labels: regions.map(r => r.name), values: regions.map(r => r.prov) },
  ], chartBase({
    x: SAFE_X + SAFE_W * 0.32, y: kpiStartY, w: SAFE_W * 0.30, h: topChartH2,
    barDir: "bar",
    chartColors: [C.navy],
    showLegend: false,
    showValue: true, dataLabelColor: C.ink,
    catAxisLabelColor: C.inkSoft, valAxisLabelColor: C.gray,
    valAxisMinVal: 0, valAxisMaxVal: 8,
    valGridLine: { color: "E2E8F0", pt: 0.5, dash: "dash" },
    showTitle: true, title: "7 大地区 · 省级行政区数量", titleColor: C.ink,
  }));

  // Right top: pie - city distribution
  s.addChart(pptx.ChartType.pie, [
    { name: "地级市分布", labels: regions.map(r => r.name), values: regions.map(r => r.city) },
  ], chartBase({
    x: SAFE_X + SAFE_W * 0.63, y: kpiStartY, w: SAFE_W * 0.37, h: topChartH2,
    showLegend: true, legendPos: "r",
    showValue: true, showPercent: true, showCatName: true,
    dataLabelColor: "FFFFFF",
    chartColors: [C.navy, C.sky, C.teal, C.emerald, C.amber, C.rose, C.violet, C.purple],
    showTitle: true, title: "333 个地级市按地区分布", titleColor: C.ink,
  }));

  // Bottom: line coverage growth — fit above footer
  const years11 = ["2022","2023","2024","2025","2026"];
  const lineChartY = midBottomMax - bottomChartH;
  s.addChart(pptx.ChartType.line, [
    { name: "覆盖省份数",   labels: years11, values: [15,  26,  32,  33,  34] },
    { name: "覆盖地级市数", labels: years11, values: [118, 215, 289, 321, 333] },
  ], chartBase({
    x: SAFE_X + SAFE_W * 0.32, y: lineChartY, w: SAFE_W * 0.68, h: bottomChartH,
    chartColors: [C.violet, C.teal],
    showLegend: true, legendPos: "b",
    showValue: true,
    showTitle: true, title: "模板适配覆盖增速（2022 - 2026 年度）", titleColor: C.ink,
    catAxisLabelColor: C.inkSoft, valAxisLabelColor: C.gray,
    valGridLine: { color: "E2E8F0", pt: 0.5, dash: "dash" },
    lineSize: 2.8, markerSize: 9,
  }));

  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// Slide 16 : Thanks / Ending
(function() {
  const s = pptx.addSlide();
  s.addShape("rect", { x: 0, y: 0, w: W, h: HH, fill: { color: "0B1220" }, line: { color: "0B1220" } });
  // decorative grid dots background — all inside safe margins to avoid boundary violations
  const DOT_L = SAFE_X, DOT_R = W - SAFE_R, DOT_T = SAFE_Y, DOT_B = HH - SAFE_B;
  const DW = DOT_R - DOT_L, DH = DOT_B - DOT_T;
  const nRows = 10, nCols = 22;
  for (let r = 0; r < nRows; r++) {
    for (let c = 0; c < nCols; c++) {
      const px = DOT_L + (c + 0.5) * (DW / nCols) - 0.025;
      const py = DOT_T + (r + 0.5) * (DH / nRows) - 0.025;
      s.addShape("ellipse", {
        x: px, y: py, w: 0.05, h: 0.05,
        fill: { color: "1E293B" }, line: { color: "1E293B" },
      });
    }
  }
  // Content within safety area (SAFE_X -> W-SAFE_R, SAFE_Y -> HH-SAFE_B)
  const contentLeft = SAFE_X + 0.4;
  const contentWidth = (W - SAFE_R) - contentLeft;
  s.addShape("rect", {
    x: SAFE_X + 0.4, y: SAFE_Y + 0.9, w: 0.2, h: 1.5,
    fill: { color: "3B82F6" }, line: { color: "3B82F6" },
  });
  s.addText("THANK YOU", {
    x: contentLeft + 0.4, y: SAFE_Y + 0.7, w: contentWidth - 0.4, h: 1.15,
    fontFace: FONT.face, fontSize: 46, bold: true, color: "EFF6FF",
  });
  s.addText("维塔大模型  ×  medAg 科研智能体  ·  期待与您进一步合作", {
    x: contentLeft + 0.4, y: SAFE_Y + 1.75, w: contentWidth - 0.4, h: 0.6,
    fontFace: FONT.face, fontSize: 26, color: "93C5FD",
  });
  s.addText("如需试用授权、行业定制或私有化部署，请联系产品或销售团队。", {
    x: contentLeft + 0.4, y: SAFE_Y + 2.5, w: contentWidth - 0.4, h: 0.45,
    fontFace: FONT.face, fontSize: 20, color: "94A3B8",
  });
  s.addText("2026 © 维塔大模型 · medAg 科研智能体平台", {
    x: SAFE_X, y: (HH - SAFE_B) - 0.35, w: SAFE_W, h: 0.3,
    fontFace: FONT.face, fontSize: 16, color: "475569", align: "center",
  });
  H.warnIfSlideHasOverlaps(s, pptx);
  H.warnIfSlideElementsOutOfBounds(s, pptx);
})();

// ======================================================================
// Render
// ======================================================================
const OUT_WORK = "d:/d/solo/ai-anget截图/deck_work/维塔大模型_medAg_标书模板介绍.pptx";
const OUT_DELIVER_NEW = "d:/d/solo/ai-anget截图/维塔大模型_medAg_标书模板介绍_最终版.pptx";
(async function main() {
  await pptx.writeFile({ fileName: OUT_WORK });
  console.log("OK -> " + OUT_WORK);
  try {
    const fs = require("fs");
    fs.copyFileSync(OUT_WORK, OUT_DELIVER_NEW);
    console.log("OK -> " + OUT_DELIVER_NEW + " (如 PowerPoint 占用了旧文件名，可自行关闭后重命名为最终文件名)");
  } catch (e) {
    console.warn("[warn] 复制到交付目录失败（文件可能被 PowerPoint 占用）：" + e.message);
  }
})().catch(err => { console.error(err); process.exit(1); });
