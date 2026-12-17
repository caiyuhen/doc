# encoding: utf-8
"""Validate pptx: out-of-bounds geometry + font consistency."""
from pptx import Presentation
from pptx.util import Emu
import sys

PATH = r"d:\d\solo\ai-anget截图\deck_work\维塔大模型_medAg_标书模板介绍.pptx"
prs = Presentation(PATH)

SLIDE_W = prs.slide_width  # EMU
SLIDE_H = prs.slide_height

# Safety margins (inch -> EMU, 1 inch = 914400 EMU)
MARGIN_L_IN = 0.55
MARGIN_R_IN = 0.55
MARGIN_T_IN = 0.55
MARGIN_B_IN = 0.55

MARGIN_L = Emu(int(MARGIN_L_IN * 914400))
MARGIN_R = Emu(int(MARGIN_R_IN * 914400))
MARGIN_T = Emu(int(MARGIN_T_IN * 914400))
MARGIN_B = Emu(int(MARGIN_B_IN * 914400))

ALLOWED_FONTS = {"Microsoft YaHei", "微软雅黑"}

issues = []

def emu_to_in(v):
    return round(v / 914400, 3)

for idx, slide in enumerate(prs.slides, 1):
    for shp in slide.shapes:
        x, y, w, h = shp.left, shp.top, shp.width, shp.height
        if x is None or y is None or w is None or h is None:
            continue
        # bounds
        if x < MARGIN_L:
            issues.append(f"[S{idx}] shape {shp.name}: left={emu_to_in(x)}in 越界 (need>={MARGIN_L_IN})")
        if y < MARGIN_T:
            issues.append(f"[S{idx}] shape {shp.name}: top={emu_to_in(y)}in 越界 (need>={MARGIN_T_IN})")
        if x + w > SLIDE_W - MARGIN_R:
            issues.append(f"[S{idx}] shape {shp.name}: right={emu_to_in(x+w)}in 越界 (need<={emu_to_in(SLIDE_W - MARGIN_R)})")
        if y + h > SLIDE_H - MARGIN_B:
            issues.append(f"[S{idx}] shape {shp.name}: bottom={emu_to_in(y+h)}in 越界 (need<={emu_to_in(SLIDE_H - MARGIN_B)})")
        # fonts (text frames)
        if shp.has_text_frame:
            for para in shp.text_frame.paragraphs:
                for r in para.runs:
                    f = r.font.name
                    if f and f not in ALLOWED_FONTS:
                        issues.append(f"[S{idx}] 字体不一致: '{f}' in shape '{shp.name}' text: {r.text[:24]!r}")
        # table fonts
        if shp.has_table:
            for row in shp.table.rows:
                for cell in row.cells:
                    for para in cell.text_frame.paragraphs:
                        for r in para.runs:
                            f = r.font.name
                            if f and f not in ALLOWED_FONTS:
                                issues.append(f"[S{idx}] 表格字体不一致: '{f}' -> {r.text[:20]!r}")
        # chart fonts: python-pptx doesn't expose labels easily; note chart shapes
        if shp.has_chart:
            pass  # chart fonts are set via PptxGenJS chart options; verified in JS

# Overall counts
print(f"=== 检查报告 · 共 {len(prs.slides)} 页 · Slide size {emu_to_in(SLIDE_W)} x {emu_to_in(SLIDE_H)} in ===")
print(f"安全边距: L/R={MARGIN_L_IN}in  T/B={MARGIN_T_IN}in  |  允许字体: {sorted(ALLOWED_FONTS)}")
if not issues:
    print("✓ 全部通过：无越界 & 无字体不一致（文本框+表格）。")
    sys.exit(0)
else:
    print(f"✗ 发现 {len(issues)} 项问题：")
    for it in issues[:200]:
        print(" - " + it)
    if len(issues) > 200:
        print(f"（省略 {len(issues)-200} 条）")
    sys.exit(2)
