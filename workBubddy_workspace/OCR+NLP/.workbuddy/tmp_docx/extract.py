import re, os
src = r"D:/d/workBubddy_workspace/OCR+NLP/OCR_LNLP_电子病历结构化方案.html"
outdir = r"D:/d/workBubddy_workspace/OCR+NLP/.workbuddy/tmp_docx"
html = open(src, encoding='utf-8').read()
svgs = re.findall(r'<svg\b[^>]*>.*?</svg>', html, re.S)
ms = re.search(r'<script>(.*?)</script>', html, re.S)
script = ms.group(1) if ms else ""
print("svg count:", len(svgs), "script len:", len(script))
def wrap(svg, w, h, js=""):
    return ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>'
            'html,body{margin:0;padding:0;background:#fff;}'
            'svg{display:block;width:%dpx;height:%dpx;font-family:"Microsoft YaHei","PingFang SC",sans-serif;}'
            '</style></head><body>%s%s</body></html>') % (w,h,svg,js)
open(os.path.join(outdir,"_flow.html"),"w",encoding="utf-8").write(wrap(svgs[0],1400,880))
open(os.path.join(outdir,"_gantt.html"),"w",encoding="utf-8").write(wrap(svgs[1],1400,700,"<script>"+script+"</script>"))
print("written")
