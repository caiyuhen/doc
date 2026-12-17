# encoding: utf-8
"""Diagnose S1 only"""
from pptx import Presentation
PATH = r"d:\d\solo\ai-anget截图\deck_work\维塔大模型_medAg_标书模板介绍.pptx"
prs = Presentation(PATH)
SW, SH = prs.slide_width, prs.slide_height
def emu_in(v): return round(v / 914400, 3)
slide = prs.slides[0]
print(f"S1 shapes: {len(slide.shapes)}")
for i, shp in enumerate(slide.shapes):
    x, y, w, h = shp.left, shp.top, shp.width, shp.height
    r, b = x+w, y+h
    tag = ""
    if x < 0 or y < 0 or r > SW+1 or b > SH+1: tag += " [BEYOND_CANVAS!]"
    print(f"{i:3d} [{shp.name:22s}] pos ({emu_in(x):>7.4f},{emu_in(y):>7.4f}) size ({emu_in(w):>7.4f}x{emu_in(h):>7.4f})  br=({emu_in(r):>7.4f},{emu_in(b):>7.4f}) {tag}")
    if shp.has_text_frame:
        t = shp.text_frame.text.replace("\n","\\n")
        if len(t) > 55: t = t[:55] + "..."
        print(f"        txt: {t!r}")
