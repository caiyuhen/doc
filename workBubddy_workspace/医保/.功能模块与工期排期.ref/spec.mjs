import { readFileSync } from 'node:fs';

const tsvPath = 'D:/d/workBubddy_workspace/医保/.sheet-materials/20261228_175133/work_items.tsv';
const lines = readFileSync(tsvPath, 'utf8').trim().split(/\r?\n/);
const header = lines[0].split('\t');
const data = lines.slice(1).map(line => {
  const cells = line.split('\t');
  cells[3] = Number(cells[3]);
  return cells;
});

const summary = [
  ['后端开发小计', null, null, { f: '=SUMIF($A$2:$A$21,"后端开发",$D$2:$D$21)' }, '第1-7周', null, '后端开发', '7项工作项', null],
  ['前端开发小计', null, null, { f: '=SUMIF($A$2:$A$21,"前端开发",$D$2:$D$21)' }, '第2-10周', null, '前端开发', '7项工作项', null],
  ['AI/NLP小计', null, null, { f: '=SUMIF($A$2:$A$21,"AI/NLP",$D$2:$D$21)' }, '第2-11周', null, 'AI/NLP', '6项工作项', null],
  ['总计', null, null, { f: '=SUM(D22:D24)' }, '第1-11周', null, null, null, '分类并行，总工期以最长链路为准；仅使用相对周次与人天估算'],
];

export default {
  sheets: [
    {
      name: '功能模块与工期排期',
      rows: [header, ...data, ...summary],
      styles: {
        th: { bold: true, fill: '#4472C4', color: '#FFFFFF', align: 'center', valign: 'center', wrap: true, font: '微软雅黑', size: 10, border: 'thin' },
        td: { align: 'left', valign: 'top', wrap: true, font: '微软雅黑', size: 10, border: 'thin' },
        num: { align: 'right', valign: 'center', format: '0', font: '微软雅黑', size: 10, border: 'thin' },
        sum: { bold: true, fill: '#D9E2F3', color: '#1F3864', align: 'left', valign: 'center', wrap: true, font: '微软雅黑', size: 10, border: 'thin' },
        sumNum: { bold: true, fill: '#D9E2F3', color: '#1F3864', align: 'right', valign: 'center', format: '0', font: '微软雅黑', size: 10, border: 'thin' },
        total: { bold: true, fill: '#2F5597', color: '#FFFFFF', align: 'left', valign: 'center', wrap: true, font: '微软雅黑', size: 10, border: 'thin' },
        totalNum: { bold: true, fill: '#2F5597', color: '#FFFFFF', align: 'right', valign: 'center', format: '0', font: '微软雅黑', size: 10, border: 'thin' },
      },
      styleRanges: [
        { range: 'A1:I1', style: 'th' },
        { range: 'A2:I21', style: 'td' },
        { range: 'D2:D21', style: 'num' },
        { range: 'A22:I24', style: 'sum' },
        { range: 'D22:D24', style: 'sumNum' },
        { range: 'A25:I25', style: 'total' },
        { range: 'D25', style: 'totalNum' },
      ],
      freeze: { rows: 1, cols: 0 },
      filter: 'A1:I21',
      columns: {
        A: 14,
        B: 20,
        C: 36,
        D: 16,
        E: 14,
        F: 34,
        G: 14,
        H: 30,
        I: 44,
      },
    },
  ],
};
