# -*- coding: utf-8 -*-
"""
fix_docx_image_sizes.py — 修正 html_to_docx 生成 docx 中的图片显示尺寸。

问题：转换器按 72 DPI 把 PNG 像素尺寸直接换算为英寸写入 wp:extent/a:ext，
导致图片显示尺寸远超 A4 页面，预览中被裁切（"流程图不完整"的根因）。

做法：将 document.xml 中每对 (wp:extent, a:ext) 等比缩放到页面可打印区内，
保持宽高比；媒体文件本身不动。

用法：python fix_docx_image_sizes.py <in.docx> [out.docx]
      省略 out.docx 时原地覆盖。
"""
import re
import shutil
import sys
import zipfile

EMU_PER_IN = 914400
# A4: 11906 twips 宽、16838 twips 高；左右边距 1797、上下 1440 twips
MAX_W_IN = (11906 - 1797 * 2) / 1440.0 - 0.05   # ≈5.72 in
MAX_H_IN = (16838 - 1440 * 2) / 1440.0 - 0.15   # ≈9.54 in
MAX_W = int(MAX_W_IN * EMU_PER_IN)
MAX_H = int(MAX_H_IN * EMU_PER_IN)

EXTENT_RE = re.compile(r'<wp:extent cx="(\d+)" cy="(\d+)"/>')
AEXT_RE = re.compile(r'<a:ext cx="(\d+)" cy="(\d+)"/>')


def scale_pair(cx: int, cy: int) -> tuple[int, int]:
    s = min(MAX_W / cx if cx else 1, MAX_H / cy if cy else 1, 1.0)
    return max(1, int(cx * s)), max(1, int(cy * s))


def fix(path_in: str, path_out: str | None = None) -> None:
    path_out = path_out or path_in
    zin = zipfile.ZipFile(path_in, "r")
    xml = zin.read("word/document.xml").decode("utf-8")

    wp_vals = [(int(m.group(1)), int(m.group(2))) for m in EXTENT_RE.finditer(xml)]
    ae_vals = [(int(m.group(1)), int(m.group(2))) for m in AEXT_RE.finditer(xml)]
    if len(wp_vals) != len(ae_vals):
        raise SystemExit(f"wp:extent({len(wp_vals)}) 与 a:ext({len(ae_vals)}) 数量不一致，中止")

    n_fixed = 0
    new_sizes = []
    it_ae = AEXT_RE.finditer(xml)
    result, last = [], 0

    def repl_wp(m):
        nonlocal n_fixed
        cx, cy = int(m.group(1)), int(m.group(2))
        ncx, ncy = scale_pair(cx, cy)
        new_sizes.append((cx, cy, ncx, ncy))
        if (ncx, ncy) != (cx, cy):
            n_fixed += 1
        # 同步替换紧随其后的 a:ext（按文档顺序一一对应）
        global_idx = len(new_sizes) - 1
        ae = next(it_ae)
        result.append(xml[last:m.start()])
        result.append(f'<wp:extent cx="{ncx}" cy="{ncy}"/>')
        result.append(xml[m.end():ae.start()])
        result.append(f'<a:ext cx="{ncx}" cy="{ncy}"/>')
        return None  # 不用返回值，手动拼接

    # 上面闭包方式较绕，改为显式顺序配对替换
    result.clear()
    pos = 0
    for i, m in enumerate(EXTENT_RE.finditer(xml)):
        ae = list(AEXT_RE.finditer(xml))[i]
        if ae.start() < m.end():
            raise SystemExit("a:ext 未位于对应 wp:extent 之后，配对失败，中止")
        cx, cy = wp_vals[i]
        ncx, ncy = scale_pair(cx, cy)
        new_sizes.append((cx, cy, ncx, ncy))
        if (ncx, ncy) != (cx, cy):
            n_fixed += 1
        result.append(xml[pos:m.start()])
        result.append(f'<wp:extent cx="{ncx}" cy="{ncy}"/>')
        result.append(xml[m.end():ae.start()])
        result.append(f'<a:ext cx="{ncx}" cy="{ncy}"/>')
        pos = ae.end()
    result.append(xml[pos:])
    new_xml = "".join(result)

    tmp = path_out + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/document.xml":
                data = new_xml.encode("utf-8")
            zout.writestr(item, data)
    zin.close()
    shutil.move(tmp, path_out)

    print(f"共 {len(wp_vals)} 张图，修正 {n_fixed} 张：")
    for i, (cx, cy, ncx, ncy) in enumerate(new_sizes, 1):
        flag = "  <-缩放" if (ncx, ncy) != (cx, cy) else ""
        print(f"  图{i}: {cx/EMU_PER_IN:.2f}x{cy/EMU_PER_IN:.2f}in"
              f" -> {ncx/EMU_PER_IN:.2f}x{ncy/EMU_PER_IN:.2f}in{flag}")
    print("页面可用区: %.2f x %.2f in" % (MAX_W / EMU_PER_IN, MAX_H / EMU_PER_IN))


if __name__ == "__main__":
    fix(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
