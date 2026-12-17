"use strict";

const C = {
  navy: "071E46",
  navy2: "0D2B5C",
  blue: "0B3C8C",
  blue2: "2E6FB7",
  teal: "0E7C86",
  teal2: "E7F4F3",
  teal3: "C9E7E4",
  brown: "A66A2E",
  brown2: "F7EEE4",
  bg: "F4F7FB",
  white: "FFFFFF",
  text: "1B2733",
  muted: "5C6B7A",
  faint: "8A98A6",
  line: "DCE4ED",
  pale: "EAF1F8",
  info: "2E6FB7",
  infoBg: "EAF2FC",
  warn: "C77B16",
  warnBg: "FCF2E2",
  danger: "AE3A30",
  dangerBg: "FBEDEB",
  gray: "667085",
  grayBg: "EEF1F4",
  green: "2E7D5B",
  greenBg: "EAF5EF",
};

const F = "Microsoft YaHei";
const W = 13.333;
const H = 7.5;
const M = 0.62;
const CW = W - M * 2;
const TOP = 1.6;
const BOTTOM = 6.84;

function txt(slide, text, x, y, w, h, opt = {}) {
  slide.addText(text, {
    x, y, w, h,
    fontFace: opt.fontFace || F,
    fontSize: opt.fontSize || 10.5,
    color: opt.color || C.text,
    bold: !!opt.bold,
    italic: !!opt.italic,
    align: opt.align || "left",
    valign: opt.valign || "top",
    margin: opt.margin === undefined ? 0 : opt.margin,
    lineSpacingMultiple: opt.lineSpacingMultiple || 1.12,
    paraSpaceAfterPt: opt.paraSpaceAfterPt || 0,
    charSpacing: opt.charSpacing || 0,
    breakLine: opt.breakLine,
    transparency: opt.transparency,
    rotate: opt.rotate,
  });
}

function rect(slide, x, y, w, h, fill, opt = {}) {
  slide.addShape(opt.shape || "roundRect", {
    x, y, w, h,
    rectRadius: opt.radius === undefined ? 0.06 : opt.radius,
    fill: { color: fill, transparency: opt.transparency || 0 },
    line: opt.line ? { color: opt.line, width: opt.lineWidth || 0.8 } : { color: fill, width: 0 },
  });
}

function line(slide, x, y, w, color = C.line, width = 0.8) {
  slide.addShape("line", { x, y, w, h: 0, line: { color, width } });
}

function card(slide, x, y, w, h, opt = {}) {
  rect(slide, x, y, w, h, opt.fill || C.white, {
    line: opt.line === undefined ? C.line : opt.line,
    radius: opt.radius === undefined ? 0.07 : opt.radius,
  });
  if (opt.accent) {
    rect(slide, x, y + 0.18, 0.055, h - 0.36, opt.accent, {
      shape: "rect", radius: 0,
    });
  }
  if (opt.topBar) {
    rect(slide, x + 0.16, y, w - 0.32, 0.055, opt.topBar, {
      shape: "rect", radius: 0,
    });
  }
}

function pill(slide, label, x, y, w, opt = {}) {
  const h = opt.h || 0.27;
  rect(slide, x, y, w, h, opt.fill || C.pale, { radius: h / 2, line: opt.line });
  txt(slide, label, x + 0.06, y, w - 0.12, h, {
    fontSize: opt.fontSize || 8.4,
    color: opt.color || C.blue,
    bold: opt.bold !== false,
    align: "center",
    valign: "middle",
  });
}

function circleNum(slide, label, x, y, d, opt = {}) {
  slide.addShape("ellipse", {
    x, y, w: d, h: d,
    fill: { color: opt.fill || C.blue },
    line: { color: opt.fill || C.blue, width: 0 },
  });
  txt(slide, label, x, y, d, d, {
    fontSize: opt.fontSize || 10,
    color: opt.color || C.white,
    bold: true,
    align: "center",
    valign: "middle",
  });
}

function bullets(slide, items, x, y, w, h, opt = {}) {
  const size = opt.fontSize || 9.8;
  const runs = [];
  items.forEach((item, i) => {
    let text = item;
    let runOpts = {};
    if (Array.isArray(item)) {
      text = item[0];
      runOpts = item[1] || {};
    }
    runs.push({
      text,
      options: {
        bullet: { code: "2022", indent: opt.indent || 12 },
        breakLine: true,
        paraSpaceAfterPt: opt.gap === undefined ? 4 : opt.gap,
        ...runOpts,
      },
    });
  });
  slide.addText(runs, {
    x, y, w, h,
    fontFace: F,
    fontSize: size,
    color: opt.color || C.text,
    valign: "top",
    margin: 0,
    lineSpacingMultiple: opt.lineSpacingMultiple || 1.1,
  });
}

function label(slide, text, x, y, opt = {}) {
  txt(slide, text, x, y, opt.w || 4.5, opt.h || 0.26, {
    fontSize: opt.fontSize || 9,
    color: opt.color || C.teal,
    bold: true,
    charSpacing: opt.charSpacing || 0.6,
  });
}

function base(pptx, no, section, title, core, opt = {}) {
  const slide = pptx.addSlide();
  slide.background = { color: opt.bg || C.bg };
  if (opt.dark) {
    return slide;
  }
  rect(slide, M, 0.36, 0.24, 0.055, C.teal, { shape: "rect", radius: 0 });
  txt(slide, section, M + 0.34, 0.27, 6.8, 0.24, {
    fontSize: 8.3, color: C.teal, bold: true, charSpacing: 0.8,
  });
  txt(slide, "GEELY × HEALTH", W - M - 2.3, 0.27, 2.3, 0.24, {
    fontSize: 7.8, color: C.faint, bold: true, align: "right", charSpacing: 1,
  });
  txt(slide, title, M, 0.55, CW, 0.46, {
    fontSize: opt.titleSize || 21.5, color: C.navy, bold: true,
  });
  if (core) {
    txt(slide, core, M, 1.05, CW, 0.32, {
      fontSize: 9.8, color: C.muted,
    });
  }
  line(slide, M, 1.45, CW, C.line, 0.7);
  line(slide, M, 7.03, CW, C.line, 0.6);
  txt(slide, "吉利汽车面试 · 车机 AI 健康管家｜方案示意，车型与合作以官方口径为准", M, 7.1, 9.4, 0.2, {
    fontSize: 7.2, color: C.faint,
  });
  txt(slide, `${String(no).padStart(2, "0")} / 28`, W - M - 1.1, 7.09, 1.1, 0.2, {
    fontSize: 7.6, color: C.faint, align: "right", bold: true,
  });
  return slide;
}

function table(slide, rows, x, y, w, opt = {}) {
  const colW = opt.colW;
  const headerH = opt.headerH || 0.4;
  const fontSize = opt.fontSize || 8.8;
  const headerSize = opt.headerSize || 8.8;
  const tableRows = rows.map((row, ri) => {
    return row.map((cell, ci) => {
      const isHead = ri === 0;
      const co = typeof cell === "object" && cell !== null && !Array.isArray(cell) ? cell : { text: cell };
      return {
        text: co.text === undefined ? "" : String(co.text),
        options: {
          fontFace: F,
          fontSize: co.fontSize || (isHead ? headerSize : fontSize),
          bold: co.bold !== undefined ? co.bold : isHead,
          color: co.color || (isHead ? C.white : C.text),
          fill: { color: co.fill || (isHead ? C.navy : (ri % 2 === 0 ? "F8FAFD" : C.white)) },
          align: co.align || (ci === 0 ? "left" : "left"),
          valign: "middle",
          margin: co.margin === undefined ? 0.055 : co.margin,
          lineSpacingMultiple: 1.05,
          border: { type: "solid", color: C.line, pt: 0.55 },
        },
      };
    });
  });
  const rowH = opt.rowH;
  slide.addTable(tableRows, {
    x, y, w,
    colW,
    rowH: rowH || undefined,
    margin: 0,
    border: { type: "solid", color: C.line, pt: 0.55 },
    autoPage: false,
  });
}

function stepCard(slide, no, title, body, x, y, w, h, opt = {}) {
  card(slide, x, y, w, h, { accent: opt.accent || C.teal });
  circleNum(slide, no, x + 0.18, y + 0.18, 0.32, {
    fill: opt.accent || C.blue, fontSize: 8.5,
  });
  txt(slide, title, x + 0.6, y + 0.18, w - 0.78, 0.32, {
    fontSize: opt.titleSize || 11, bold: true, color: C.navy,
  });
  txt(slide, body, x + 0.2, y + 0.62, w - 0.4, h - 0.76, {
    fontSize: opt.bodySize || 9.2, color: C.muted, lineSpacingMultiple: 1.15,
  });
}

function source(slide, text, y = 6.78) {
  txt(slide, text, M, y, CW, 0.18, { fontSize: 6.9, color: C.faint });
}

module.exports = {
  C, F, W, H, M, CW, TOP, BOTTOM,
  txt, rect, line, card, pill, circleNum, bullets, label, base, table, stepCard, source,
};
