# encoding: utf-8
"""Validate pptx V2:
- 允许 header/footer/背景/section-divider 全页面元素越界（shape 位于 4 条边或 2 条边全边界）
- 字体：文本框/表格/chart 全部统一为 微软雅黑（或 Microsoft YaHei / 空默认名）
- 安全区：除页眉页脚（top<BAR_H 或 bottom>HH-FOOT_H）及全页背景外，所有元素必须在安全边距内
"""
from pptx import Presentation
from pptx.util import Emu
import sys

PATH = r"d:\d\solo\ai-anget截图\deck_work\维塔大模型_medAg_标书模板介绍.pptx"
prs = Presentation(PATH)
SW, SH = prs.slide_width, prs.slide_height
BAR_H  = Emu(int(0.50 * 914400))
FOOT_H = Emu(int(0.50 * 914400))
# safety margin for content (inside header/footer band):
ML = Emu(int(0.55 * 914400))
MR = Emu(int(0.55 * 914400))
MT = BAR_H  + Emu(int(0.05 * 914400))   # 0.55
MB = SH - FOOT_H - Emu(int(0.05 * 914400))  # HH - 0.55

ALLOWED_FONTS = {"Microsoft YaHei", "微软雅黑", None, ""}

issues = []
def emu_in(v): return round(v / 914400, 3)

def is_full_background(x,y,w,h):
    """全页背景：贴住4条边"""
    TOL = 350  # EMU tolerance for floating point widths
    return x<=TOL and y<=TOL and (x+w)>=SW-TOL and (y+h)>=SH-TOL

def is_header_or_footer_shape(x,y,w,h):
    """贴住左右两侧的全宽 header/footer 条带"""
    TOL = 350
    in_top = (y <= TOL) and (y+h <= BAR_H + 80000) and (x <= TOL) and (x+w >= SW - TOL)
    in_bot = (y + h >= SH - TOL) and (y >= SH - FOOT_H - 80000) and (x <= TOL) and (x+w >= SW - TOL)
    return in_top or in_bot

def is_in_header_band(y, h):
    """内容完全在页眉条带内（Y=0 到 BAR_H+eps）— 只豁免 Y 方向检查"""
    return (y + h) <= BAR_H + 80000

def is_in_footer_band(y, h):
    """顶部已经在页脚条带内（仅豁免 Y 方向）— 但如果顶仍在内容区则不豁免"""
    return y >= SH - FOOT_H - 80000

for idx, slide in enumerate(prs.slides, 1):
    for shp in slide.shapes:
        x, y, w, h = shp.left, shp.top, shp.width, shp.height
        if x is None or y is None: continue
        name = shp.name
        right = x + w
        bottom = y + h
        # 1) Full page backgrounds (section dividers / page backgrounds) → skip entirely
        if is_full_background(x,y,w,h):
            continue
        # 2) Header / Footer bands (full-width) → skip entirely
        if is_header_or_footer_shape(x,y,w,h):
            continue
        in_header = is_in_header_band(y, h)
        in_footer = is_in_footer_band(y, h)
        # 4) Content safety bounds
        if x < ML:
            issues.append(f"[S{idx}] 左边越界 '{name}' left={emu_in(x)} (需>={emu_in(ML)})")
        if not in_header and y < MT:
            issues.append(f"[S{idx}] 上边越界 '{name}' top={emu_in(y)} (需>={emu_in(MT)})")
        if right > SW - MR:
            issues.append(f"[S{idx}] 右边越界 '{name}' right={emu_in(right)} (需<={emu_in(SW-MR)})")
        if not in_footer and bottom > MB:
            issues.append(f"[S{idx}] 下边越界 '{name}' bottom={emu_in(bottom)} (需<={emu_in(MB)})")
        # Fonts check
        def text_check(tf, where):
            for p in tf.paragraphs:
                for r in p.runs:
                    f = r.font.name
                    if f not in ALLOWED_FONTS:
                        issues.append(f"[S{idx}] 字体异常 in {where} of '{name}': {f!r} -> {r.text[:18]!r}")
        if shp.has_text_frame:
            text_check(shp.text_frame, "text-frame")
        if shp.has_table:
            for row in shp.table.rows:
                for cell in row.cells:
                    text_check(cell.text_frame, "table-cell")

print(f"=== 检查报告 V2 · {len(prs.slides)} 页 · 画布 {emu_in(SW)}×{emu_in(SH)} in ===")
print(f"安全内容区:  X∈[{emu_in(ML)},{emu_in(SW-MR)}] in   Y∈[{emu_in(MT)},{emu_in(MB)}] in")
print(f"页眉区 Y[0,{emu_in(BAR_H)}]   页脚区 Y[{emu_in(SH-FOOT_H)},{emu_in(SH)}]")
print(f"允许字体: 微软雅黑 / Microsoft YaHei / 空(继承主题)")
if not issues:
    print("✓ 全部通过：内容区无越界 & 所有字体统一为微软雅黑家族。")
    sys.exit(0)
else:
    print(f"✗ 发现 {len(issues)} 项问题：")
    for it in issues[:300]:
        print(" - " + it)
    sys.exit(2)
