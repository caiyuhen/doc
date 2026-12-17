# encoding: utf-8
"""S14 geometry check after deck changes"""
from pptx import Presentation
PATH = r"d:\d\solo\ai-anget截图\deck_work\维塔大模型_medAg_标书模板介绍.pptx"
prs = Presentation(PATH)
slide = prs.slides[13]  # S14
SW, SH = prs.slide_width, prs.slide_height
def emu_in(v): return round(v / 914400, 4)
# collect item rows (roundRect inside grid)
item_rows = []
for shp in slide.shapes:
    if shp.has_text_frame:
        x, y, w, h = shp.left, shp.top, shp.width, shp.height
        txt = shp.text_frame.text[:20] if shp.text_frame else ""
        item_rows.append((emu_in(y), emu_in(h), shp.name, txt, emu_in(x), emu_in(w)))
item_rows.sort()
print("S14 shapes (by Y):")
minY, maxY = 99, 0
for r in item_rows:
    y,h,name,t,x,w = r
    minY = min(minY, y); maxY = max(maxY, y+h)
    print(f"  y={y:6.3f} h={h:6.3f} x={x:6.3f} w={w:6.3f} [{name:18s}] {t!r}")
print(f"Y range = [{minY:.3f}, {maxY:.3f}] span={maxY-minY:.3f} in")
