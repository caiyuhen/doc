# -*- coding: utf-8 -*-
"""专利附图画布：黑白线条图，符合专利附图形式要求（无彩底、线宽均匀、标注附图标记）。"""
import html

FONT = "SimSun,serif"
SW = 2.4


def est(s, fs):
    w = 0.0
    for ch in s:
        w += fs * 1.0 if ord(ch) > 127 else fs * 0.56
    return w


class Fig:
    def __init__(self, w, h, name):
        self.w, self.h, self.name = w, h, name
        self.o = []
        self.o.append(
            '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
            'viewBox="0 0 %d %d">' % (w, h, w, h))
        self.o.append(
            '<defs>'
            '<marker id="ar" viewBox="0 0 10 10" refX="9.6" refY="5" markerWidth="6" '
            'markerHeight="6" orient="auto-start-reverse">'
            '<path d="M0.5,1 L10,5 L0.5,9 Z" fill="#000"/></marker>'
            '</defs>')
        self.o.append('<rect x="0" y="0" width="%d" height="%d" fill="#ffffff"/>' % (w, h))

    # ---------- 基本图元 ----------
    def rect(self, x, y, w, h, rx=0, dash=None, sw=SW, fill="none"):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.o.append(
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s" '
            'stroke="#000" stroke-width="%.1f"%s/>' % (x, y, w, h, rx, fill, sw, d))

    def line(self, x1, y1, x2, y2, dash=None, sw=SW):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.o.append(
            '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" '
            'stroke-width="%.1f"%s/>' % (x1, y1, x2, y2, sw, d))

    def arrow(self, x1, y1, x2, y2, dash=None, both=False, sw=SW):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        ms = ' marker-start="url(#ar)"' if both else ''
        self.o.append(
            '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" '
            'stroke-width="%.1f"%s marker-end="url(#ar)"%s/>' % (x1, y1, x2, y2, sw, d, ms))

    def parrow(self, pts, dash=None, sw=SW, both=False):
        d = ' '.join('%.1f,%.1f' % p for p in pts)
        da = ' stroke-dasharray="%s"' % dash if dash else ''
        ms = ' marker-start="url(#ar)"' if both else ''
        self.o.append(
            '<polyline points="%s" fill="none" stroke="#000" stroke-width="%.1f"%s '
            'marker-end="url(#ar)"%s/>' % (d, sw, da, ms))

    def poly(self, pts, dash=None, sw=SW, fill="none"):
        d = ' '.join('%.1f,%.1f' % p for p in pts)
        da = ' stroke-dasharray="%s"' % dash if dash else ''
        self.o.append(
            '<polygon points="%s" fill="%s" stroke="#000" stroke-width="%.1f"%s/>'
            % (d, fill, sw, da))

    # ---------- 文本 ----------
    def text(self, x, y, s, fs=22, anchor="middle", bold=False, fill="#000", rot=None):
        fw = ' font-weight="bold"' if bold else ''
        tr = ' transform="translate(%.1f,%.1f) rotate(%d)"' % (x, y, rot) if rot is not None else ''
        xx, yy = (0, 0) if rot is not None else (x, y)
        self.o.append(
            '<text x="%.1f" y="%.1f" font-family="%s" font-size="%d" text-anchor="%s" '
            'fill="%s"%s%s>%s</text>' % (xx, yy, FONT, fs, anchor, fill, fw, tr, html.escape(s)))

    def textbox(self, cx, cy, lines, fs=22, lh=None, anchor="middle"):
        lh = lh or fs * 1.4
        n = len(lines)
        y0 = cy - (n - 1) * lh / 2.0 + fs * 0.35
        for i, l in enumerate(lines):
            self.text(cx, y0 + i * lh, l, fs=fs, anchor=anchor)

    def box(self, x, y, w, h, lines, fs=22, rx=0, dash=None, sw=SW, lh=None):
        self.rect(x, y, w, h, rx=rx, dash=dash, sw=sw)
        if lines:
            self.textbox(x + w / 2, y + h / 2, lines, fs=fs, lh=lh)

    def ell(self, cx, cy, rx, ry, lines, fs=22):
        self.o.append(
            '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="#000" '
            'stroke-width="%.1f"/>' % (cx, cy, rx, ry, SW))
        if lines:
            self.textbox(cx, cy, lines, fs=fs)

    def diamond(self, cx, cy, w, h, lines, fs=22):
        self.poly([(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)])
        self.textbox(cx, cy, lines, fs=fs)

    def ico(self, cx, cy, r, lines, fs=20):
        """双边框矩形：用于不良反应类节点，形状上与症状节点区分（黑白图不能靠颜色区分）。"""
        self.rect(cx - r, cy - r * 0.62, r * 2, r * 1.24, rx=6)
        self.rect(cx - r + 7, cy - r * 0.62 + 7, r * 2 - 14, r * 1.24 - 14, rx=4)
        if lines:
            self.textbox(cx, cy, lines, fs=fs)

    def cylinder(self, x, y, w, h, lines, fs=22):
        ry = h * 0.13
        self.o.append(
            '<path d="M%.1f,%.1f L%.1f,%.1f A%.1f,%.1f 0 0 0 %.1f,%.1f L%.1f,%.1f" fill="none" '
            'stroke="#000" stroke-width="%.1f"/>' % (
                x, y + ry, x, y + h - ry, w / 2.0, ry, x + w, y + h - ry, x + w, y + ry, SW))
        self.o.append(
            '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="#000" '
            'stroke-width="%.1f"/>' % (x + w / 2.0, y + ry, w / 2.0, ry, SW))
        if lines:
            self.textbox(x + w / 2.0, y + h / 2.0 + ry * 0.5, lines, fs=fs)

    def elabel(self, x, y, s, fs=19, bg=True):
        """连线上的关系标签，白底断线。"""
        if bg:
            wd = est(s, fs)
            self.rect(x - wd / 2 - 5, y - fs * 0.82, wd + 10, fs * 1.24, fill="#ffffff", sw=0.6)
        self.text(x, y, s, fs=fs, fill="#000")

    def note(self, x, y, s, fs=18, anchor="start"):
        self.text(x, y, s, fs=fs, anchor=anchor)

    def save(self, path):
        self.o.append('</svg>')
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(self.o))
        return path
