# -*- coding: utf-8 -*-
"""
图2/4/5/6/7/8 交付化处理：尺寸修正 + 转 drawio 可编辑稿 + 光栅自检。
（图1/图3 由 _build_13.py 引擎另出；本脚本处理其余六幅。）
"""
import re, os, html, sys, subprocess

BASE = r'D:/d/workBubddy_workspace/数字孪生患者'
OUT = os.path.join(BASE, '附图')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

NAMES = {
    2: '附图_图2_多源数据融合与标准化流程图',
    4: '附图_图4_动态校准闭环时序图',
    5: '附图_图5_个体化预测与决策支持仿真图',
    6: '附图_图6_领域知识图谱示意图',
    7: '附图_图7_乳腺癌全周期管理实施例流程图',
    8: '附图_图8_科研诊疗双闭环架构图',
}
SRC = {n: 'fig%d.svg' % n for n in NAMES}


def esc(t):
    return html.escape(str(t), quote=True)


# ---------------------------------------------------------------- 尺寸修正 + 字號提升
def size_fix(text, print_w_cm=14.0, floor=18):
    m = re.search(r'viewBox="0 0 (\d+) (\d+)"', text)
    W, H = int(m.group(1)), int(m.group(2))
    # 小于 floor 的文字统一提到 floor，保证插页后尽量 ≥1.6mm
    def bump(mm):
        s = int(mm.group(1))
        return 'font-size="%d"' % max(s, floor) if s < floor else mm.group(0)
    text = re.sub(r'font-size="(\d+)"', bump, text)
    hcm = round(print_w_cm * H / W, 2)
    text = re.sub(r'(<svg[^>]*?)width="\d+"\s+height="\d+"',
                  r'\g<1>width="%.2fcm" height="%.2fcm"' % (print_w_cm, hcm), text, count=1)
    return text, W, H, print_w_cm, hcm


# ---------------------------------------------------------------- SVG -> drawio
def parse_elements(text):
    CW = int(re.search(r'viewBox="0 0 (\d+) (\d+)"', text).group(1))
    CH = int(re.search(r'viewBox="0 0 (\d+) (\d+)"', text).group(2))
    rects, ellipses, texts, edges = [], [], [], []

    for rm in re.finditer(r'<rect\b([^>]*)/>', text):
        a = rm.group(1)
        if re.search(r'x="0"\s+y="0"\s+width="%d"\s+height="%d"' % (CW, CH), a) and \
           not re.search(r'stroke="#000"', a):
            continue  # 画布白底，跳过
        d = {'x': 0, 'y': 0, 'w': 0, 'h': 0, 'rx': 0}
        for k in ('x', 'y', 'width', 'height', 'rx'):
            mm = re.search(r'%s="([\d.]+)"' % k, a)
            if mm:
                d[{'width': 'w', 'height': 'h'}.get(k, k)] = float(mm.group(1))
        d['stroke'] = re.search(r'stroke="([^"]+)"', a)
        d['stroke'] = d['stroke'].group(1) if d['stroke'] else 'none'
        d['dash'] = re.search(r'stroke-dasharray="([^"]+)"', a)
        d['dash'] = d['dash'].group(1) if d['dash'] else None
        d['sw'] = re.search(r'stroke-width="([\d.]+)"', a)
        d['sw'] = float(d['sw'].group(1)) if d['sw'] else 1.5
        d['lines'] = []
        rects.append(d)

    for rm in re.finditer(r'<ellipse\b([^>]*)/>', text):
        a = rm.group(1)
        d = {}
        for k in ('cx', 'cy', 'rx', 'ry'):
            mm = re.search(r'%s="([\d.]+)"' % k, a)
            if mm:
                d[k] = float(mm.group(1))
        d['lines'] = []
        ellipses.append(d)

    for rm in re.finditer(r'<text\b([^>]*)>(.*?)</text>', text, re.S):
        a, body = rm.group(1), rm.group(2)
        fs = re.search(r'font-size="(\d+)"', a)
        fs = int(fs.group(1)) if fs else 13
        bold = 'font-weight="bold"' in a
        anc = re.search(r'text-anchor="(\w+)"', a)
        anc = anc.group(1) if anc else 'middle'
        tr = re.search(r'transform="translate\(([-\d.]+),([-\d.]+)\)\s*rotate\(([-\d.]+)\)"', a)
        rot = 0
        if tr:
            x, y, rot = float(tr.group(1)), float(tr.group(2)), float(tr.group(3))
        else:
            xm = re.search(r'\bx="([\d.]+)"', a)
            ym = re.search(r'\by="([\d.]+)"', a)
            x = float(xm.group(1)) if xm else 0
            y = float(ym.group(1)) if ym else 0
        # SVG y 是基线；drawio y 是上沿，整体下移约 0.35*fs
        y_top = y - 0.35 * fs
        texts.append({'x': x, 'y': y_top, 'ybase': y, 'fs': fs, 'bold': bold,
                      'anc': anc, 'rot': rot, 'txt': re.sub(r'<[^>]+>', '', body)})

    def edge(pts, a):
        d = {'pts': pts}
        d['dash'] = bool(re.search(r'stroke-dasharray', a))
        d['end'] = 'block' if 'marker-end' in a else 'none'
        d['start'] = 'block' if 'marker-start' in a else 'none'
        d['sw'] = re.search(r'stroke-width="([\d.]+)"', a)
        d['sw'] = float(d['sw'].group(1)) if d['sw'] else 1.5
        edges.append(d)

    for rm in re.finditer(r'<line\b([^>]*)/>', text):
        a = rm.group(1)
        p = [float(re.search(r'x1="([\d.]+)"', a).group(1)), float(re.search(r'y1="([\d.]+)"', a).group(1)),
             float(re.search(r'x2="([\d.]+)"', a).group(1)), float(re.search(r'y2="([\d.]+)"', a).group(1))]
        edge([(p[0], p[1]), (p[2], p[3])], a)

    for rm in re.finditer(r'<polyline\b([^>]*)\s+points="([^"]+)"', text):
        a, pts = rm.group(1), rm.group(2)
        nums = list(map(float, re.findall(r'[-\d.]+', pts)))
        coords = [(nums[i], nums[i + 1]) for i in range(0, len(nums), 2)]
        edge(coords, a)

    for rm in re.finditer(r'<path\b([^>]*)\s+d="([^"]+)"', text):
        a, d = rm.group(1), rm.group(2)
        if 'A' in d:  # 圆弧（统一数据湖等装饰）：跳过，椭圆已表达
            continue
        nums = list(map(float, re.findall(r'[-\d.]+', d)))
        coords = [(nums[i], nums[i + 1]) for i in range(0, len(nums), 2)]
        if len(coords) >= 2:
            edge(coords, a)

    return CW, CH, rects, ellipses, texts, edges


def nearest_rect(rects, x, y, tol=40):
    best, bd = None, 1e9
    for r in rects:
        cx = max(r['x'], min(x, r['x'] + r['w']))
        cy = max(r['y'], min(y, r['y'] + r['h']))
        d = ((cx - x) ** 2 + (cy - y) ** 2) ** 0.5
        if d < bd:
            bd, best = d, r
    return best if bd <= tol else None


def to_drawio(CW, CH, rects, ellipses, texts, edges, name):
    # 文本分组：归入包含其锚点的矩形 / 椭圆
    shapes = []
    for r in rects:
        shapes.append(('rect', r))
    for e in ellipses:
        shapes.append(('ellipse', e))
    for t in texts:
        host = nearest_rect(rects, t['x'], t['ybase'], tol=30)
        if host is not None:
            host['lines'].append(t)
        else:
            t['free'] = True
            shapes.append(('text', t))

    o = ['<mxfile host="app.diagrams.net" agent="patent-drawing" version="24.7.17" type="device">']
    o.append('  <diagram id="fig" name="%s">' % esc(name))
    o.append('    <mxGraphModel dx="1100" dy="800" grid="1" gridSize="10" guides="1" '
             'tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" '
             'pageWidth="%d" pageHeight="%d" math="0" shadow="0">' % (CW, CH))
    o.append('      <root>')
    o.append('        <mxCell id="0" />')
    o.append('        <mxCell id="1" parent="0" />')
    nid = [10]

    def nid_next():
        nid[0] += 1
        return 'n%d' % nid[0]

    node_ids = {}
    for kind, s in shapes:
        i = nid_next()
        if kind == 'rect':
            rx = s.get('rx', 0) or 0
            st = 'rounded=%d;whiteSpace=wrap;html=1;' % (1 if rx > 0 else 0)
            st += 'fillColor=none;strokeColor=#000000;strokeWidth=%s;' % s['sw']
            if s['dash']:
                st += 'dashed=1;'
            st += 'fontSize=%d;fontFamily=SimSun;' % (s['lines'][0]['fs'] if s['lines'] else 13)
            st += 'verticalAlign=middle;align=center;'
            val = ''
            if s['lines']:
                ls = sorted(s['lines'], key=lambda t: t['ybase'])
                divs = []
                for t in ls:
                    sz = 'font-size:%dpx;' % t['fs']
                    b = 'font-weight:bold;' if t['bold'] else ''
                    divs.append('<div style="%s%s">%s</div>' % (sz, b, esc(t['txt'])))
                val = ''.join(divs)
            o.append('        <mxCell id="%s" value="%s" style="%s" vertex="1" parent="1">'
                     % (i, val, st))
            o.append('          <mxGeometry x="%g" y="%g" width="%g" height="%g" as="geometry" />'
                     % (s['x'], s['y'], s['w'], s['h']))
            o.append('        </mxCell>')
            node_ids[s.get('x', 0)] = i
        elif kind == 'ellipse':
            st = 'ellipse;whiteSpace=wrap;html=1;fillColor=none;strokeColor=#000000;strokeWidth=1.5;'
            st += 'fontSize=22;fontFamily=SimSun;verticalAlign=middle;align=center;'
            val = ''
            if s['lines']:
                divs = ['<div style="font-size:%dpx;">%s</div>' % (t['fs'], esc(t['txt']))
                        for t in sorted(s['lines'], key=lambda t: t['ybase'])]
                val = ''.join(divs)
            o.append('        <mxCell id="%s" value="%s" style="%s" vertex="1" parent="1">'
                     % (i, val, st))
            o.append('          <mxGeometry x="%g" y="%g" width="%g" height="%g" as="geometry" />'
                     % (s['cx'] - s['rx'], s['cy'] - s['ry'], s['rx'] * 2, s['ry'] * 2))
            o.append('        </mxCell>')
        else:  # free text
            t = s
            st = 'text;html=1;fillColor=none;strokeColor=none;fontSize=%d;fontFamily=SimSun;' % t['fs']
            st += 'fontStyle=%d;align=%s;verticalAlign=middle;' % (
                1 if t['bold'] else 0, 'left' if t['anc'] == 'start' else 'center')
            if t['rot']:
                st += 'horizontal=0;'  # 竖排近似
            w = max(40, len(t['txt']) * t['fs'] * 0.9)
            o.append('        <mxCell id="%s" value="%s" style="%s" vertex="1" parent="1">'
                     % (i, esc(t['txt']), st))
            x = t['x'] - (w / 2 if t['anc'] != 'start' else 0)
            o.append('          <mxGeometry x="%g" y="%g" width="%g" height="%g" as="geometry" />'
                     % (x, t['y'], w, t['fs'] + 6))
            o.append('        </mxCell>')
        s['_id'] = i

    # 边
    for e in edges:
        st = ['edgeStyle=none;html=1;strokeColor=#000000;strokeWidth=%s;' % e['sw']]
        if e['dash']:
            st.append('dashed=1;')
        if e['end'] == 'block':
            st.append('endArrow=block;')
        if e['start'] == 'block':
            st.append('startArrow=block;')
        p1, p2 = e['pts'][0], e['pts'][-1]
        src = nearest_rect(rects, p1[0], p1[1], tol=25)
        dst = nearest_rect(rects, p2[0], p2[1], tol=25)
        i = nid_next()
        o.append('        <mxCell id="%s" value="" style="%s" edge="1" parent="1"%s%s>'
                 % (i, ''.join(st), ' source="%s"' % src['_id'] if src else '',
                    ' target="%s"' % dst['_id'] if dst else ''))
        if src and dst:
            o.append('          <mxGeometry relative="1" as="geometry" />')
        else:
            pts = e['pts'] if len(e['pts']) > 2 else None
            if pts:
                o.append('          <mxGeometry relative="1" as="geometry">')
                o.append('            <Array as="points">')
                for p in pts:
                    o.append('              <mxPoint x="%g" y="%g" />' % (p[0], p[1]))
                o.append('            </Array>')
                o.append('          </mxGeometry>')
            else:
                o.append('          <mxGeometry relative="1" as="geometry">')
                o.append('            <mxPoint x="%g" y="%g" as="sourcePoint" />' % p1)
                o.append('            <mxPoint x="%g" y="%g" as="targetPoint" />' % p2)
                o.append('          </mxGeometry>')
        o.append('        </mxCell>')

    o.append('      </root>')
    o.append('    </mxGraphModel>')
    o.append('  </diagram>')
    o.append('</mxfile>')
    return '\n'.join(o)


def rasterize(svg_path, png_path, scale=2):
    if not os.path.exists(CHROME):
        return False
    import tempfile
    sw, sh = 0, 0
    mm = re.search(r'width="([\d.]+)cm"\s+height="([\d.]+)cm"', open(svg_path, encoding='utf-8').read())
    if mm:
        # cm -> px @96dpi * scale
        sw = int(float(mm.group(1)) / 2.54 * 96 * scale)
        sh = int(float(mm.group(2)) / 2.54 * 96 * scale)
    else:
        return False
    tmp = os.path.splitext(svg_path)[0] + '_wrap.html'
    open(tmp, 'w', encoding='utf-8').write(
        '<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;'
        'background:#fff;}img{width:%dpx;height:%dpx;display:block;}</style></head>'
        '<body><img src="%s"></body></html>' % (sw, sh, os.path.basename(svg_path)))
    url = 'file:///' + os.path.abspath(tmp).replace('\\', '/')
    subprocess.run([CHROME, '--headless', '--disable-gpu', '--hide-scrollbars',
                    '--screenshot=' + os.path.abspath(png_path),
                    '--window-size=%d,%d' % (sw, sh), url], capture_output=True, timeout=120)
    return os.path.exists(png_path) and os.path.getsize(png_path) > 0


def main():
    report_rows = []
    for n in (2, 4, 5, 6, 7, 8):
        src = os.path.join(OUT, SRC[n])
        raw = open(src, encoding='utf-8').read()
        floor = 21 if n == 4 else 18
        fixed, W, H, wcm, hcm = size_fix(raw, floor=floor)
        stem = NAMES[n]
        svg_out = os.path.join(OUT, stem + '.svg')
        open(svg_out, 'w', encoding='utf-8').write(fixed)
        CW, CH, rects, ellipses, texts, edges = parse_elements(fixed)
        dio = to_drawio(CW, CH, rects, ellipses, texts, edges, stem)
        dio_out = os.path.join(OUT, stem + '.drawio')
        open(dio_out, 'w', encoding='utf-8').write(dio)
        png_out = os.path.join(OUT, stem + '.png')
        ok = rasterize(svg_out, png_out, scale=2)
        # 最小字号（cm 下）
        minfs = min((t['fs'] for t in texts), default=18)
        min_mm = round(minfs * 0.2646 * (wcm * 10) / (W * 0.2646), 2)
        report_rows.append((n, W, H, wcm, hcm, len(rects), len(ellipses),
                            len(texts), len(edges), ok, minfs, min_mm))
        print('图%d  svg=%s  drawio=%s  png=%s  最小字号%dpx≈%.2fmm %s'
              % (n, os.path.exists(svg_out), os.path.exists(dio_out), ok, minfs, min_mm,
                 '(偏小)' if min_mm < 1.6 else ''))
    print('\n---- 尺寸字号核查表 ----')
    print('图  原始px(W×H)        打印cm(W×H)   矩形 椭圆 文字 边  PNG  最小字号  mm')
    for r in report_rows:
        n, W, H, wcm, hcm, nr, ne, nt, nee, ok, mf, mm = r
        print('%d  %5d×%-5d  %5.2f×%-5.2f  %4d %4d %4d %4d  %s  %2dpx  %.2f'
              % (n, W, H, wcm, hcm, nr, ne, nt, nee, ok, mf, mm))


if __name__ == '__main__':
    main()
