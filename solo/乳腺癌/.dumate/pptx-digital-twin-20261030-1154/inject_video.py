# -*- coding: utf-8 -*-
"""把疗效对比 MP4 内嵌到单页 PPT 的第 1 页预留位（rect 495,172,425,239）。"""

import os
import zipfile

from pptx import Presentation
from pptx.util import Inches

WD = "D:/d/solo/乳腺癌/.dumate/pptx-digital-twin-20261030-1154"
SRC = os.path.join(WD, "build", "custom.pptx")
DST = os.path.join(WD, "build", "output.pptx")
VIDEO = os.path.join(WD, "build", "疗效对比视频.mp4")
POSTER = os.path.join(WD, "images", "video-poster.png")

CANVAS_W = 960
PX_TO_EMU = Inches(13.333) / CANVAS_W

prs = Presentation(SRC)
print("slide size EMU:", prs.slide_width, prs.slide_height)
print("px scale: PX_TO_EMU =", float(PX_TO_EMU))

slide = prs.slides[0]

left_px, top_px, w_px, h_px = 495, 172, 425, 239
target = dict(l=left_px, t=top_px, w=w_px, h=h_px)
matched = None
for shp in slide.shapes:
    try:
        l = float(shp.left) / float(PX_TO_EMU)
        t = float(shp.top) / float(PX_TO_EMU)
        w = float(shp.width) / float(PX_TO_EMU)
        h = float(shp.height) / float(PX_TO_EMU)
    except TypeError:
        continue
    if (
        abs(l - left_px) < 2
        and abs(t - top_px) < 2
        and abs(w - w_px) < 2
        and abs(h - h_px) < 2
    ):
        matched = shp
        target = dict(l=l, t=t, w=w, h=h)
        break

print(
    "placeholder matched:",
    matched is not None,
    (
        round(target["l"], 1),
        round(target["t"], 1),
        round(target["w"], 1),
        round(target["h"], 1),
    ),
)

movie = slide.shapes.add_movie(
    VIDEO,
    left=int(target["l"] * PX_TO_EMU),
    top=int(target["t"] * PX_TO_EMU),
    width=int(target["w"] * PX_TO_EMU),
    height=int(target["h"] * PX_TO_EMU),
    poster_frame_image=POSTER,
    mime_type="video/mp4",
)
movie.name = "疗效对比视频"

prs.save(DST)
print("saved:", DST, os.path.getsize(DST), "bytes")

with zipfile.ZipFile(DST) as z:
    names = z.namelist()
print("media parts:", [n for n in names if "/media/" in n])
with zipfile.ZipFile(DST) as z:
    sx = z.read("ppt/slides/slide1.xml").decode("utf-8")
print("slide1 has videoFile:", "videoFile" in sx)
print("slide1 has p:timing:", "<p:timing" in sx)
print("slide1 has a:videoFile r:link:", "r:link" in sx)
with zipfile.ZipFile(DST) as z:
    rels = z.read("ppt/slides/_rels/slide1.xml.rels").decode("utf-8")
print(
    "rels video entry:",
    "media1.mp4" in rels,
    "| video type:",
    'type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/video"'
    in rels,
)
with zipfile.ZipFile(DST) as z:
    ct = z.read("[Content_Types].xml").decode("utf-8")
print("content-type mp4:", "mp4" in ct)
