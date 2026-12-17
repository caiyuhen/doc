#!/usr/bin/env python3
# 以「蓝底白字」海军蓝主题重新生成竞标 PPT：
# 1) 注入自定义 navy 调色板；2) 生成；3) 后处理：背景蓝、标题栏深蓝、文字白、图表白底；
#    4) 统一微软雅黑字体（Latin + 东亚 + 复杂脚本）。
import importlib.util
import json
from pptx import Presentation
from pptx.util import Inches, Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.oxml.ns import qn

GEN_PATH = r"C:\Users\Administrator\.workbuddy\skills\pptx-generator\scripts\generate_pptx.py"
SLIDES = r"D:\d\workBubddy_workspace\上海龙华\专病库\deliverables\product-strategy\slides.json"
OUT = r"D:\d\workBubddy_workspace\上海龙华\专病库\deliverables\product-strategy\tcm-cancer-db-bidding-2026-09-18.pptx"

MEDIUM = RGBColor(0x1E, 0x40, 0x6E)   # 页面主体蓝底
NAVY = RGBColor(0x12, 0x2C, 0x4A)     # 标题栏 / 封面左栏深蓝
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARKTXT = RGBColor(0x12, 0x2C, 0x4A)  # 图表内文字（白底）
FONT = "微软雅黑"
CHART_SERIES = [
    RGBColor(0x4F, 0xB0, 0xE0), RGBColor(0xE8, 0x9A, 0x3C), RGBColor(0x5F, 0xC8, 0x8A),
    RGBColor(0x7F, 0xA8, 0xD0), RGBColor(0xC0, 0x7F, 0xB0), RGBColor(0xD9, 0x7B, 0x5A),
]

# ── 注入 navy 调色板 ──
spec = importlib.util.spec_from_file_location("gen_pptx", GEN_PATH)
gen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gen)

gen.PALETTES["navy"] = {
    "primary": RGBColor(0xFF, 0xFF, 0xFF),
    "secondary": RGBColor(0x6F, 0x9F, 0xC8),
    "accent": RGBColor(0x4F, 0xB0, 0xE0),
    "highlight": RGBColor(0xE8, 0x9A, 0x3C),
    "success": RGBColor(0x5F, 0xC8, 0x8A),
    "warning": RGBColor(0xE0, 0xA0, 0x40),
    "text_primary": RGBColor(0xFF, 0xFF, 0xFF),
    "text_secondary": RGBColor(0xC7, 0xD4, 0xE3),
    "bg_primary": MEDIUM,
    "bg_secondary": RGBColor(0x2B, 0x52, 0x86),
    "gradient_start": NAVY,
    "gradient_end": RGBColor(0x3E, 0x6E, 0x9E),
}

with open(SLIDES, "r", encoding="utf-8") as f:
    data = json.load(f)
data["style"] = "navy"
g = gen.build_from_json(data)
prs = g.prs
SW = prs.slide_width
SH = prs.slide_height


def _solid(shape, color):
    try:
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
    except Exception:
        pass


def _cellfill(cell, color):
    try:
        cell.fill.solid()
        cell.fill.fore_color.rgb = color
    except Exception:
        pass


# ── 后处理：蓝底白字 ──
for slide in prs.slides:
    # 1) 页面背景 → 蓝
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = MEDIUM

    for shape in slide.shapes:
        # 2) 所有文本 → 白
        if shape.has_text_frame:
            for para in shape.text_frame.paragraphs:
                for run in para.runs:
                    run.font.color.rgb = WHITE

        # 3) 标题栏（整宽、高≈1in、顶部）/ 封面左栏（宽≈6.667、满高）
        if shape.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
            try:
                w, h, l, t = shape.width, shape.height, shape.left, shape.top
            except Exception:
                w = h = l = t = None
            if w is not None:
                if abs(w - SW) < Emu(20000) and abs(h - Inches(1)) < Emu(20000) and t == 0:
                    _solid(shape, NAVY)
                if abs(w - Inches(6.667)) < Emu(30000) and abs(h - SH) < Emu(30000) and l == 0 and t == 0:
                    _solid(shape, NAVY)

        # 4) 表格：表头深蓝白字，表体蓝底白字
        if shape.has_table:
            tbl = shape.table
            ncols = len(tbl.columns)
            for ci in range(ncols):
                c = tbl.cell(0, ci)
                _cellfill(c, NAVY)
                for p in c.text_frame.paragraphs:
                    for r in p.runs:
                        r.font.color.rgb = WHITE
            for ri in range(1, len(tbl.rows)):
                for ci in range(ncols):
                    c = tbl.cell(ri, ci)
                    _cellfill(c, RGBColor(0x2B, 0x52, 0x86))
                    for p in c.text_frame.paragraphs:
                        for r in p.runs:
                            r.font.color.rgb = WHITE

        # 5) 图表：白底卡片 + 深色文字 + 高对比系列色
        if shape.has_chart:
            chart = shape.chart
            # 图表整体白底卡片（覆盖绘图区，保证深色标签可读）
            try:
                shape.fill.solid()
                shape.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            except Exception:
                pass
            try:
                chart.font.color.rgb = DARKTXT
                chart.font.size = Pt(11)
            except Exception:
                pass
            try:
                chart.plot_area.format.fill.solid()
                chart.plot_area.format.fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            except Exception:
                pass
            try:
                for i, s in enumerate(chart.series):
                    col = CHART_SERIES[i % len(CHART_SERIES)]
                    s.format.fill.solid()
                    s.format.fill.fore_color.rgb = col
                    try:
                        s.format.line.color.rgb = col
                    except Exception:
                        pass
            except Exception:
                pass

# ── 统一微软雅黑（含图表 part）──
for part in prs.part.package.iter_parts():
    try:
        root = part._element
    except Exception:
        continue
    if root is None:
        continue
    for tag in ("rPr", "defRPr"):
        for el in root.iter(qn("a:" + tag)):
            rf = el.find(qn("a:rFonts"))
            if rf is None:
                rf = el.makeelement(qn("a:rFonts"), {})
                el.insert(0, rf)
            rf.set("typeface", FONT)
            rf.set("ea", FONT)
            rf.set("cs", FONT)
    for rf in root.iter(qn("a:rFonts")):
        rf.set("typeface", FONT)
        rf.set("ea", FONT)
        rf.set("cs", FONT)

# ── 图表绘图区白底（直接改 chart XML，保证深色标签可读）──
from lxml import etree
C_NS = "http://schemas.openxmlformats.org/drawingml/2006/chart"
for part in prs.part.package.iter_parts():
    if "chart" in str(part.partname) and str(part.partname).endswith(".xml"):
        root = part._element
        for pa in root.iter(qn("c:plotArea")):
            spPr = pa.find(qn("c:spPr"))
            if spPr is None:
                spPr = etree.SubElement(pa, qn("c:spPr"))
                pa.insert(0, spPr)
            for child in list(spPr):
                if child.tag in (qn("a:noFill"), qn("a:solidFill"), qn("a:gradFill"),
                                 qn("a:blipFill"), qn("a:pattFill"), qn("a:grpFill")):
                    spPr.remove(child)
            sf = etree.SubElement(spPr, qn("a:solidFill"))
            clr = etree.SubElement(sf, qn("a:srgbClr"))
            clr.set("val", "FFFFFF")

prs.save(OUT)
print(f"✅ 已生成蓝底白字版：{OUT}  ({len(prs.slides.__iter__.__self__._sldIdLst)} 页)")
