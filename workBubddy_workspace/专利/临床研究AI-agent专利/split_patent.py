# -*- coding: utf-8 -*-
"""将合并版专利 docx 拆分为电子申请所需的独立文件：
  说明书.docx / 权利要求书.docx / 说明书摘要.docx / 说明书附图.docx / 摘要附图.png
用法：PYTHONPATH=.pylibs python split_patent.py [源docx路径]
"""
import os, sys, copy
from docx import Document
from docx.shared import Inches
from docx.oxml.ns import qn

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    BASE, "专利申请-临床研究AI-Agent辅助系统及方法(黑白附图版).docx")
OUTDIR = os.path.join(BASE, "filing_parts")
os.makedirs(OUTDIR, exist_ok=True)

# 章节 -> 目标文件
SECTION_MAP = {
    "发明名称": "说明书", "技术领域": "说明书", "背景技术": "说明书",
    "发明内容": "说明书", "附图说明": "说明书", "具体实施方式": "说明书",
    "说明书附图": "说明书附图",
    "权利要求书": "权利要求书",
    "说明书摘要": "说明书摘要",
}
TITLE_TO_FILE = {
    "说明书": "说明书.docx",
    "说明书附图": "说明书附图.docx",
    "权利要求书": "权利要求书.docx",
    "说明书摘要": "说明书摘要.docx",
}

def para_style(pEl):
    pPr = pEl.find(qn('w:pPr'))
    if pPr is None:
        return None
    pStyle = pPr.find(qn('w:pStyle'))
    if pStyle is None:
        return None
    return pStyle.get(qn('w:val'))

def para_text(pEl):
    return "".join(t.text or "" for t in pEl.iter(qn('w:t')))

def find_blip_rid(pEl):
    for blip in pEl.iter(qn('a:blip')):
        return blip.get(qn('r:embed'))
    return None

src = Document(SRC)
body = src.element.body

# 懒加载目标文档
targets = {}
def get_target(name):
    if name not in targets:
        targets[name] = Document()
    return targets[name]

current = None
abstract_img_blob = None      # 摘要附图（说明书附图中的第一张）
fig_counter = 0

for child in list(body):
    tag = child.tag
    if tag == qn('w:p'):
        style = para_style(child)
        text = para_text(child)
        if style in ("Heading1", "Heading 1", "1", "Heading2", "Heading 2", "2") and text.strip() in SECTION_MAP:
            current = SECTION_MAP[text.strip()]
            # 标题段落本身归入对应文档
            get_target(current).element.body.append(copy.deepcopy(child))
            continue
        # 说明书附图区段内抽取图片
        if current == "说明书附图":
            rid = find_blip_rid(child)
            if rid:
                blob = src.part.rels[rid].target_part.blob
                fig_counter += 1
                if abstract_img_blob is None:
                    abstract_img_blob = blob
                    with open(os.path.join(OUTDIR, "摘要附图.png"), "wb") as f:
                        f.write(blob)
                with open(os.path.join(OUTDIR, "说明书附图-%d.png" % fig_counter), "wb") as f:
                    f.write(blob)
        if current is not None:
            get_target(current).element.body.append(copy.deepcopy(child))
    elif tag == qn('w:tbl'):
        if current is not None:
            get_target(current).element.body.append(copy.deepcopy(child))

# 保存各文档
saved = []
for name, fname in TITLE_TO_FILE.items():
    if name in targets:
        targets[name].save(os.path.join(OUTDIR, fname))
        saved.append(fname)

# 说明书摘要.docx 末尾追加摘要附图
if "说明书摘要" in targets and abstract_img_blob:
    ab = targets["说明书摘要"]
    ap = ab.add_paragraph()
    ap.add_run().add_picture(os.path.join(OUTDIR, "摘要附图.png"), width=Inches(4.5))
    ab.save(os.path.join(OUTDIR, "说明书摘要.docx"))
    saved.append("(已嵌入摘要附图)")

print("源文件:", SRC)
print("拆分输出目录:", OUTDIR)
for s in saved:
    print("  -", s)
print("说明书附图张数:", fig_counter)
