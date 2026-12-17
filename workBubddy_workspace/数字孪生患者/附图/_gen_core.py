# -*- coding: utf-8 -*-
"""
数字孪生患者专利 · 附图生成器（核心）
=====================================
单一布局规格 -> 同时产出 .drawio (XML，代理人/drawio 可改) 与 .svg (直接插 Word)。

硬约束（对应交底书 7.6 格式约束）：
1. 黑白线条：填充 white/none，边框纯黑，无渐变、无阴影、无图片、无彩色。
2. 图中除必需词语外不加其他注释：**不写图名**（图名只写在说明书附图说明）。
3. 每幅图的形状携带 marks 字段，导出后可脚本核验，与 7.5 白名单逐一比对。

坐标系：左上为原点，单位 px；SVG 与 drawio 完全一致（drawio y 轴向下）。
"""
import io, os, html

BASE = r'D:/d/workBubddy_workspace/数字孪生患者'
OUT = os.path.join(BASE, '附图')
FONT = "SimSun, 'Songti SC', 'Noto Serif CJK SC', serif"


# ---------------------------------------------------------------- 图形模型

class Fig:
    """一幅图：持有形状与连线。"""

    def __init__(self, num, name, width, height):
        self.num = num
        self.name = name
        self.w = width
        self.h = height
        self.shapes = []
        self.edges = []
        self._n = 0

    def sid(self, p='s'):
        self._n += 1
        return '%s%d' % (p, self._n)

    # ---- 形状 ----
    def box(self, x, y, w, h, text='', marks=None, kind='rect', dashed=False,
            bold=False, align='center', fs=13, sub=None, sub_fs=10,
            extra='', border=1):
        """矩形类形状。text=主标题；sub=小字（另起一行，字体更小）。marks=该形状上的附图标记。"""
        s = dict(id=self.sid(), kind=kind, x=x, y=y, w=w, h=h, text=text,
                 marks=list(marks or []), dashed=dashed, bold=bold, align=align,
                 fs=fs, sub=sub, sub_fs=sub_fs, extra=extra, border=border)
        self.shapes.append(s)
        return s['id']

    def label(self, x, y, text, fs=11, bold=False, align='left', w=240, marks=None):
        """纯文字，无边框。"""
        s = dict(id=self.sid(), kind='label', x=x, y=y, w=w, h=fs + 6, text=text,
                 marks=list(marks or []), dashed=False, bold=bold, align=align,
                 fs=fs, sub=None, sub_fs=10, extra='', border=0)
        self.shapes.append(s)
        return s['id']

    # ---- 连线 ----
    def edge(self, src, dst, exit=None, entry=None, points=None, label='',
             dashed=False, arrow='block', start_arrow='none'):
        """exit/entry = (fx, fy) 源/目标形状上的归一化锚点（0~1）；
        points = 中间折点绝对坐标列表。"""
        e = dict(id=self.sid('e'), src=src, dst=dst, exit=exit, entry=entry,
                 points=points, label=label, dashed=dashed, arrow=arrow,
                 start_arrow=start_arrow)
        self.edges.append(e)
        return e['id']

    def all_marks(self):
        m = set()
        for s in self.shapes:
            m |= set(s['marks'])
        return m


# ---------------------------------------------------------------- drawio

def esc(t):
    return html.escape(str(t), quote=True)


def shape_style(s):
    st = ['rounded=0;', 'whiteSpace=wrap;', 'html=1;']
    if s['kind'] == 'ellipse':
        st.insert(0, 'ellipse;')
    elif s['kind'] == 'rhombus':
        st.insert(0, 'rhombus;')
    elif s['kind'] == 'cloud':
        st.insert(0, 'shape=cloud;')
    st.append('fillColor=%s;' % ('none' if s['kind'] == 'label' else 'white'))
    st.append('strokeColor=#000000;')
    st.append('strokeWidth=%d;' % s['border'])
    if s['dashed']:
        st.append('dashed=1;')
    st.append('fontSize=%d;' % s['fs'])
    st.append('fontFamily=SimSun;')
    if s['bold']:
        st.append('fontStyle=1;')
    st.append('align=%s;' % ('left' if s['align'] == 'left' else 'center'))
    st.append('verticalAlign=middle;')
    if s['extra']:
        st.append(s['extra'])
    return ''.join(st)


def shape_value(s):
    if s['kind'] == 'label':
        return esc(s['text'])
    if s['sub']:
        return ('&lt;div style=&quot;font-size:%dpx;&quot;&gt;&lt;b&gt;%s&lt;/b&gt;&lt;br&gt;'
                '&lt;span style=&quot;font-size:%dpx;&quot;&gt;%s&lt;/span&gt;&lt;/div&gt;'
                % (s['fs'], esc(s['text']), s['sub_fs'], esc(s['sub']).replace('\n', '&lt;br&gt;')))
    return esc(s['text'])


def to_drawio(figs, path):
    o = ['<mxfile host="app.diagrams.net" agent="patent-drawing" version="24.7.17" type="device">']
    for f in figs:
        o.append('  <diagram id="fig%d" name="%s">' % (f.num, esc(f.name)))
        o.append('    <mxGraphModel dx="1100" dy="800" grid="1" gridSize="10" guides="1" '
                 'tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" '
                 'pageWidth="%d" pageHeight="%d" math="0" shadow="0">' % (f.w, f.h))
        o.append('      <root>')
        o.append('        <mxCell id="0" />')
        o.append('        <mxCell id="1" parent="0" />')
        for s in f.shapes:
            o.append('        <mxCell id="%s" value="%s" style="%s" vertex="1" parent="1">'
                     % (s['id'], shape_value(s), shape_style(s)))
            o.append('          <mxGeometry x="%g" y="%g" width="%g" height="%g" as="geometry" />'
                     % (s['x'], s['y'], s['w'], s['h']))
            o.append('        </mxCell>')
        for e in f.edges:
            st = ['edgeStyle=none;', 'html=1;', 'strokeColor=#000000;', 'strokeWidth=1;']
            if e['dashed']:
                st.append('dashed=1;')
            st.append('endArrow=%s;' % e['arrow'])
            if e['start_arrow'] != 'none':
                st.append('startArrow=%s;' % e['start_arrow'])
            if e['exit']:
                st.append('exitX=%g;exitY=%g;exitDx=0;exitDy=0;' % e['exit'])
            if e['entry']:
                st.append('entryX=%g;entryY=%g;entryDx=0;entryDy=0;' % e['entry'])
            else:
                st.append('entryX=0.5;entryY=0.5;entryDx=0;entryDy=0;')
            if not e['exit']:
                st.append('exitX=0.5;exitY=0.5;exitDx=0;exitDy=0;')
            if e['points']:
                st.append('edgeStyle=orthogonalEdgeStyle;')
            if e['label']:
                st.append('labelBackgroundColor=#FFFFFF;')
                st.append('fontSize=11;')
                st.append('fontFamily=SimSun;')
            o.append('        <mxCell id="%s" value="%s" style="%s" edge="1" parent="1" '
                     'source="%s" target="%s">' % (e['id'], esc(e['label']), ''.join(st), e['src'], e['dst']))
            if e['points']:
                o.append('          <mxGeometry relative="1" as="geometry">')
                o.append('            <Array as="points">')
                for p in e['points']:
                    o.append('              <mxPoint x="%g" y="%g" />' % (p[0], p[1]))
                o.append('            </Array>')
                o.append('          </mxGeometry>')
            else:
                o.append('          <mxGeometry relative="1" as="geometry" />')
            o.append('        </mxCell>')
        o.append('      </root>')
        o.append('    </mxGraphModel>')
        o.append('  </diagram>')
    o.append('</mxfile>')
    io.open(path, 'w', encoding='utf-8').write('\n'.join(o))


# ---------------------------------------------------------------- SVG

def anchor(s, fr):
    """按归一化锚点取形状上的坐标。"""
    fx, fy = fr
    return (s['x'] + fx * s['w'], s['y'] + fy * s['h'])


def svg_text(s):
    """主标题 + 小字，整体在框内垂直居中。"""
    out = []
    if not s['text']:
        return ''
    lines = str(s['text']).split('\n')
    lh = s['fs'] + 4
    sub_lines = str(s['sub']).split('\n') if s['sub'] else []
    slh = s['sub_fs'] + 3
    # 实际占用高度：标题行 + 标题与小字间距 + 小字行
    total = lh * len(lines)
    if sub_lines:
        total += s['sub_fs'] + 4
        total += slh * (len(sub_lines) - 1)
    cy = s['y'] + s['h'] / 2 - total / 2 + lh / 2 - 2
    tx = s['x'] + 4 if s['align'] == 'left' else s['x'] + s['w'] / 2
    anc = 'start' if s['align'] == 'left' else 'middle'
    for i, ln in enumerate(lines):
        out.append('<text x="%g" y="%g" font-family="%s" font-size="%d" fill="#000000" '
                   'text-anchor="%s"%s>%s</text>'
                   % (tx, cy + i * lh, FONT, s['fs'], anc,
                      ' font-weight="bold"' if s['bold'] else '', html.escape(ln)))
    if sub_lines:
        by = cy + lh * len(lines) + s['sub_fs'] + 2
        for j, ln in enumerate(sub_lines):
            out.append('<text x="%g" y="%g" font-family="%s" font-size="%d" fill="#000000" '
                       'text-anchor="%s">%s</text>'
                       % (tx, by + j * slh, FONT, s['sub_fs'], anc, html.escape(ln)))
    return '\n'.join(out)


def shape_svg(s):
    x, y, w, h = s['x'], s['y'], s['w'], s['h']
    if s['kind'] == 'label':
        return svg_text(s)
    st = 'fill="#ffffff" stroke="#000000" stroke-width="%d"' % s['border']
    if s['dashed']:
        st += ' stroke-dasharray="6 3"'
    if s['kind'] == 'ellipse':
        body = '<ellipse cx="%g" cy="%g" rx="%g" ry="%g" %s/>' % (x + w / 2, y + h / 2, w / 2, h / 2, st)
    elif s['kind'] == 'rhombus':
        body = '<polygon points="%g,%g %g,%g %g,%g %g,%g" %s/>' % (
            x + w / 2, y, x + w, y + h / 2, x + w / 2, y + h, x, y + h / 2, st)
    elif s['kind'] == 'cloud':
        # 云形：底边平直 + 顶部三个外凸圆瓣（三次贝塞尔），瓣高可达 h 的 80%
        n = 3
        seg = w / n
        H = h * 0.80
        base = y + h
        d = 'M %g %g ' % (x, base)
        for i in range(n):
            x0 = x + i * seg
            d += ('C %g %g %g %g %g %g '
                  % (x0 + seg * 0.10, base - H,
                     x0 + seg * 0.90, base - H,
                     x0 + seg, base))
        d += 'Z'
        body = '<path d="%s" %s/>' % (d, st)
        # 文字落在云瓣下部的空白区
        t = svg_text(dict(s, y=y + h * 0.30, h=h * 0.70))
        return body + ('\n' + t if t else '')
    else:
        body = '<rect x="%g" y="%g" width="%g" height="%g" %s/>' % (x, y, w, h, st)
    t = svg_text(s)
    return body + ('\n' + t if t else '')


def edge_svg(f, e):
    idmap = {s['id']: s for s in f.shapes}
    src, dst = idmap[e['src']], idmap[e['dst']]
    p1 = anchor(src, e['exit']) if e['exit'] else None
    p2 = anchor(dst, e['entry']) if e['entry'] else None
    if p1 is None or p2 is None:
        # 自动：取相对方向的一侧中点
        sx, sy = src['x'] + src['w'] / 2, src['y'] + src['h'] / 2
        dx, dy = dst['x'] + dst['w'] / 2 - sx, dst['y'] + dst['h'] / 2 - sy
        if p1 is None:
            if abs(dx) >= abs(dy):
                p1 = (src['x'] + src['w'], sy) if dx > 0 else (src['x'], sy)
            else:
                p1 = (sx, src['y'] + src['h']) if dy > 0 else (sx, src['y'])
        if p2 is None:
            if abs(dx) >= abs(dy):
                p2 = (dst['x'], dst['y'] + dst['h'] / 2) if dx > 0 else (dst['x'] + dst['w'], dst['y'] + dst['h'] / 2)
            else:
                p2 = (dst['x'] + dst['w'] / 2, dst['y']) if dy > 0 else (dst['x'] + dst['w'] / 2, dst['y'] + dst['h'])
    pts = [p1] + list(e['points'] or []) + [p2]
    d = 'M ' + ' L '.join('%g %g' % p for p in pts)
    st = 'stroke="#000000" stroke-width="1" fill="none"'
    if e['dashed']:
        st += ' stroke-dasharray="6 3"'
    mk = ' marker-end="url(#ar)"'
    if e['start_arrow'] != 'none':
        mk = ' marker-start="url(#ar)"' + mk
    out = ['<path d="%s" %s%s/>' % (d, st, mk)]
    if e['label']:
        mx = (p1[0] + p2[0]) / 2
        my = (p1[1] + p2[1]) / 2
        out.append('<rect x="%g" y="%g" width="%g" height="16" fill="#ffffff" stroke="none"/>'
                   % (mx - 70, my - 10, 140))
        out.append('<text x="%g" y="%g" font-family="%s" font-size="11" fill="#000000" '
                   'text-anchor="middle">%s</text>' % (mx, my + 2, FONT, html.escape(e['label'])))
    return '\n'.join(out)


def to_svg(fig, path, print_w_cm=14.0):
    # 保持 viewBox（设计坐标系），仅把 width/height 改写为打印 cm，使默认插页尺寸合规
    W, H = fig.w, fig.h
    hcm = round(print_w_cm * H / W, 2)
    o = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<svg xmlns="http://www.w3.org/2000/svg" width="%.2fcm" height="%.2fcm" viewBox="0 0 %d %d">'
         % (print_w_cm, hcm, W, H),
         '<defs><marker id="ar" markerWidth="10" markerHeight="8" refX="9" refY="4" '
         'orient="auto" markerUnits="strokeWidth"><path d="M 0 0 L 10 4 L 0 8 z" fill="#000000"/>'
         '</marker></defs>',
         '<rect x="0" y="0" width="%d" height="%d" fill="#ffffff" stroke="none"/>' % (fig.w, fig.h)]
    for s in fig.shapes:
        o.append(shape_svg(s))
    for e in fig.edges:
        o.append(edge_svg(fig, e))
    o.append('</svg>')
    io.open(path, 'w', encoding='utf-8').write('\n'.join(o))


# ---------------------------------------------------------------- 白名单核验

# 取自交底书 7.5「每图标记范围清单」，由脚本自权威源复算校验过
WHITELIST = {
    1: ['100', '110', '111', '112', '113', '114', '115', '116', '120', '130', '134', '135',
        '140', '141', '142', '143', '144', '150', '151', '152', '153', '160', '161', '162', '163'],
    2: ['111', '112', '113', '114', '115', '116'],
    3: ['130', '140', '141', '142', '143', '144'],
    4: ['113', '114', '140', '142', '144', '151', '152', '153'],
    5: ['140', '141', '142', '143', '144', '160', '161', '162', '163'],
    6: ['130', '134', '135'],
    7: ['111', '112', '113', '114', '140', '141', '142', '143', '144', '150', '151', '152',
        '160', '161', '162', '163'],
    8: ['110', '111', '112', '113', '114', '115', '116', '120', '130', '134', '135',
        '140', '141', '142', '143', '144', '150', '151', '152', '153', '160', '161', '162', '163'],
}


def verify(fig):
    """比对 figure 标记集合与 7.5 白名单。"""
    actual = fig.all_marks()
    expect = set(WHITELIST[fig.num])
    extra = sorted(actual - expect)
    missing = sorted(expect - actual)
    return (not extra and not missing), sorted(actual, key=int), sorted(expect, key=int), extra, missing


def report(figs):
    ok_all = True
    lines = []
    for f in figs:
        ok, actual, expect, extra, missing = verify(f)
        ok_all &= ok
        lines.append('图%d  %-30s  标记 %2d 个   %s'
                     % (f.num, f.name, len(actual),
                        '吻合' if ok else 'FAIL  多=%s 少=%s' % (extra, missing)))
    lines.append('---')
    lines.append('合计 %d/%d 幅与 7.5 白名单吻合' % (sum(1 for f in figs if verify(f)[0]), len(figs)))
    return ok_all, '\n'.join(lines)


def export(fig, fname_stem):
    """输出 .drawio 与 .svg，返回两个路径。"""
    os.makedirs(OUT, exist_ok=True)
    d = os.path.join(OUT, fname_stem + '.drawio')
    s = os.path.join(OUT, fname_stem + '.svg')
    to_drawio([fig], d)
    to_svg(fig, s)
    return d, s
