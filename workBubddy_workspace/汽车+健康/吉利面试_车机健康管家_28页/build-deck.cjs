"use strict";

const path = require("path");
const pptxgen = require("pptxgenjs");
const K = require("./kit.cjs");
const helpers = require("./pptxgenjs_helpers/layout.js");

const pptx = new pptxgen();
pptx.layout = "LAYOUT_WIDE";
pptx.author = "面试方案演示";
pptx.company = "Personal Interview Proposal";
pptx.subject = "医疗、中医、大健康、AI 与吉利汽车的车机原生产品设计";
pptx.title = "吉利汽车｜车机 AI 健康管家面试提案";
pptx.lang = "zh-CN";
pptx.theme = {
  headFontFace: K.F,
  bodyFontFace: K.F,
  lang: "zh-CN",
};
require("./pages-01-10.cjs")(pptx, K);
require("./pages-11-20.cjs")(pptx, K);
require("./pages-21-24.cjs")(pptx, K);
require("./pages-25-28.cjs")(pptx, K);

if (pptx._slides.length !== 28) {
  throw new Error(`Expected 28 slides, received ${pptx._slides.length}`);
}

for (const slide of pptx._slides) {
  helpers.warnIfSlideHasOverlaps(slide, pptx, { muteContainment: true });
  helpers.warnIfSlideElementsOutOfBounds(slide, pptx);
}

const output = path.join(__dirname, "吉利汽车_车机AI健康管家_面试提案_28页.pptx");

pptx.writeFile({ fileName: output })
  .then(() => {
    console.log(`PPTX written: ${output}`);
    console.log(`Slides: ${pptx._slides.length}`);
  })
  .catch((err) => {
    console.error(err);
    process.exitCode = 1;
  });
