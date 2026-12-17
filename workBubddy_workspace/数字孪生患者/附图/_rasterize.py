# -*- coding: utf-8 -*-
"""SVG -> PNG 光栅化（headless Chrome），用于出图后的自检。"""
import os, subprocess, sys, shutil

CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'


def svg_to_png(svg_path, png_path, scale=2):
    """把 SVG 渲染成 PNG（放大 scale 倍，便于看清细节）。返回 True/False。"""
    if not os.path.exists(CHROME):
        return False
    # 从 SVG 读出画布尺寸
    import re
    head = open(svg_path, encoding='utf-8').read(600)
    m = re.search(r'width="(\d+)"\s+height="(\d+)"', head)
    if not m:
        return False
    w, h = int(m.group(1)), int(m.group(2))
    sw, sh = w * scale, h * scale
    # 临时 HTML 包一层，按 scale 缩放
    tmp_html = os.path.splitext(svg_path)[0] + '_wrap.html'
    with open(tmp_html, 'w', encoding='utf-8') as f:
        f.write('<!DOCTYPE html><html><head><meta charset="utf-8"><style>'
                'html,body{margin:0;padding:0;background:#fff;}'
                'img{width:%dpx;height:%dpx;display:block;}</style></head>'
                '<body><img src="%s"></body></html>' % (sw, sh, os.path.basename(svg_path)))
    html_url = 'file:///' + os.path.abspath(tmp_html).replace('\\', '/')
    png_url = os.path.abspath(png_path)
    cmd = [CHROME, '--headless', '--disable-gpu', '--hide-scrollbars',
           '--screenshot=' + png_url, '--window-size=%d,%d' % (sw, sh), html_url]
    try:
        subprocess.run(cmd, capture_output=True, timeout=120)
    except Exception:
        return False
    ok = os.path.exists(png_path) and os.path.getsize(png_path) > 0
    # 不删除临时文件：删除动作会触发环境的安全删除保护，导致进程异常退出
    return ok


if __name__ == '__main__':
    for a in sys.argv[1:]:
        p = os.path.splitext(a)[0] + '.png'
        print(('OK  ' if svg_to_png(a, p) else 'FAIL') , a, '->', p)
