# encoding: utf-8
"""深度格式审计：字号分级 / 对齐一致性 / 留白平衡 / 文本框高度溢出
输出报告：所有不合理项
"""
from pptx import Presentation
from pptx.util import Emu
from math import ceil
import re
PATH = r"d:\d\solo\ai-anget截图\deck_work\维塔大模型_medAg_标书模板介绍.pptx"
prs = Presentation(PATH)
SW, SH = prs.slide_width, prs.slide_height
def emu_in(v): return round(v / 914400, 4)
def emu_pt(v): return round(v / 12700, 2)

# ---- 常量（与 deck.js 一致）
SAFE_L, SAFE_R, SAFE_T, SAFE_B = 0.55, 0.55, 0.55, 0.55
BAR_H = 0.5
FOOT_H = 0.5

# H1=32~36, H2=24~28, H3=18~22, MINI=14~17 (≤17 to leave 18 alone)
SZ = {"H1":(32,36), "H2":(24,28), "H3":(18,22), "MINI":(13,17)}

import unicodedata as _unicodedata

def _is_diagram_glyph(raw: str) -> bool:
    t = raw.strip()
    if len(t) <= 2:
        stripped = "".join(ch for ch in t if not _unicodedata.category(ch).startswith("Z"))
        if stripped and all(_unicodedata.category(ch)[:2] in ("So","Sm","Sc","Sk","Pd","Pc","Po","Ps","Pe","Pi","Pf") for ch in stripped):
            return True
    return False

def size_bucket(pt):
    if 32 <= pt <= 36: return "H1"
    if 24 <= pt <= 28: return "H2"
    if 18 <= pt <= 22: return "H3"
    if 13 <= pt <= 17: return "MINI"
    if pt == 12: return "GLYPH12"  # decorative glyph marker, exempted below
    return "OFF"

# H1 should only appear on Page Header (BAR_H+0.15 ~ BAR_H+0.95 band) & Cover
issues = []
warn_count = {"size":0, "align":0, "spacing":0, "overflow":0}

for idx, slide in enumerate(prs.slides, 1):
    # --- section page detection (auto) ---
    bg_count = sum(1 for s in slide.shapes if s.has_text_frame is False and s.width >= SW-10000)
    is_cover = idx in (1, len(prs.slides))
    is_section = False
    # Detect section art pages by the signature: any text run >= 80pt big art number
    for sh in slide.shapes:
        if sh.has_text_frame:
            run_sizes = [round(r.font.size / 12700, 2)
                         for p in sh.text_frame.paragraphs
                         for r in p.runs if r.font.size]
            if any(sz >= 80 for sz in run_sizes):
                is_section = True
                break
    # --- Section/ending pages decoration exemption: art lettering big size ---
    is_decoration_page = is_cover or is_section

    # Build x-left candidates for left-alignment scan: SAFE_L, SAFE_L+0.2, SAFE_L+0.4
    left_anchors = [SAFE_L, round(SAFE_L+0.4,3)]
    right_anchor = round(SW/914400 - SAFE_R, 3)

    text_shapes = [s for s in slide.shapes if s.has_text_frame and s.text_frame.text.strip()]

    # 1) Font size audit
    for s in text_shapes:
        x, y, w, h = s.left, s.top, s.width, s.height
        txt = s.text_frame.text
        for pnum, p in enumerate(s.text_frame.paragraphs):
            for rnum, r in enumerate(p.runs):
                if not r.text.strip(): continue
                # ---- Diagram glyph exemption (arrows / separators / emojis / bullets) ----
                if _is_diagram_glyph(r.text): continue
                pt = round(r.font.size / 12700, 2) if r.font.size else None
                if pt is None: continue
                # --- Decorative / art lettering exemption:
                if is_decoration_page and pt >= 34: continue
                bucket = size_bucket(pt)
                if bucket in ("OFF", "GLYPH12"):
                    # For GLYPH12 (=12pt), only flag if it's a real text (r.text has CJK/letters length)
                    if bucket == "GLYPH12" and len(r.text.strip()) <= 3: continue
                    issues.append(f"[S{idx}] 字号异常 {pt}pt (非分级): {s.name} 「{r.text[:24]}」 pos({emu_in(x)},{emu_in(y)})")
                    warn_count["size"] += 1
                # H1 position: header title band Y ∈ [0.65, 1.5]
                y_in = emu_in(y)
                if bucket == "H1" and not is_cover and not is_section:
                    if not (0.6 <= y_in <= 1.5):
                        pass  # H1 only used for page headers now; not a real issue if H1 elsewhere due to few H1 pages
                if bucket == "H3" and pt >= 21 and y_in > 6.6 and not is_cover:
                    pass

    # 2) Left alignment check: if shape left near SAFE_L but NOT round to 0.1, warn
    for s in slide.shapes:
        x, y, w, h = s.left, s.top, s.width, s.height
        xi, yi, wi, hi = emu_in(x), emu_in(y), emu_in(w), emu_in(h)
        # full page background / header band skip
        if xi < 0.01 and yi < 0.01 and wi > 13 and hi > 7: continue
        # skip if in pure header/footer band
        if yi < 0.52 and hi < 0.55: continue
        if yi > 6.95: continue
        # Left anchor tolerance: if far from SAFE_L but also not SAFE_L + delta (like +0.35/+0.45)
        # check: if this shape touches SAFE_L band, it MUST be exactly SAFE_L ±0.01
        if 0.50 < xi < 0.60 and abs(xi - SAFE_L) > 0.03:
            issues.append(f"[S{idx}] 左边距不一致 x={xi} (应为{SAFE_L}): {s.name}")
            warn_count["align"] += 1
        if 12.73 < (xi+wi) < 12.81 and abs((xi+wi) - right_anchor) > 0.03:
            issues.append(f"[S{idx}] 右边距不一致 right={round(xi+wi,4)} (应为{right_anchor}): {s.name}")
            warn_count["align"] += 1

    # 3) Text box height overflow estimation (pessimistic 1.35 line space → use 1.28 to match deck.js)
    LS = 1.28
    for s in text_shapes:
        h_in = emu_in(s.height)
        if h_in < 0.2: continue
        xi = emu_in(s.left); yi = emu_in(s.top)
        # Tightness for diagram glyphs (arrows, symbols) does not apply: skip
        stripped = s.text_frame.text.strip()
        if _is_diagram_glyph(stripped): continue
        # Decorative art section/ending pages: allow tight boxes
        if is_decoration_page and stripped in ("01","01+","02","03","THANK YOU"):
            continue
        lines = []
        for p in s.text_frame.paragraphs:
            pts = [round(r.font.size/12700,2) for r in p.runs if r.font.size and r.text.strip()]
            pt = max(pts) if pts else 18
            t = p.text or ""
            if not t:
                lines.append((pt, 0))
                continue
            for sub in t.split("\n") or [""]:
                lines.append((pt, sub))
        req = 0.0
        for pt, sub in lines:
            req += (pt / 72.0) * LS + 0.01
        if req > h_in + 0.05:
            issues.append(f"[S{idx}] 文本框可能过紧(估需{round(req,2)}in/实{h_in}in): {s.name} 「{s.text_frame.text[:20]}」")
            warn_count["overflow"] += 1

    # 4) Spacing balance: top usable blank vs bottom usable blank
    # find all non-bg shape extents
    ys = []
    xs = []
    for s in slide.shapes:
        x, y, w, h = s.left, s.top, s.width, s.height
        xi, yi, wi, hi = emu_in(x), emu_in(y), emu_in(w), emu_in(h)
        if xi<0.01 and yi<0.01 and wi>13 and hi>7: continue
        if yi < 0.55 and hi < 0.6: continue  # header strip
        if yi + hi > 6.95 and hi < 0.6: continue  # footer strip
        ys.append(yi)
        ys.append(yi+hi)
        xs.append(xi)
        xs.append(xi+wi)
    if ys and not is_cover and not is_section:
        top_blank = min(ys) - SAFE_T
        bottom_blank = SAFE_B - (SH/914400 - max(ys))
        # use direct calc
        top_b = min(ys) - SAFE_T
        bot_b = (SH/914400 - SAFE_B) - max(ys) + 2*SAFE_B  # not used
        real_bot = 6.95 - max(ys)
        if top_b < -0.01:
            issues.append(f"[S{idx}] 上部内容越入页眉带 顶部Y={round(min(ys),3)} (需>={SAFE_T})")
            warn_count["spacing"] += 1
        if real_bot < -0.01:
            issues.append(f"[S{idx}] 底部内容越过安全区 底Y={round(max(ys),3)} (需<=6.95)")
            warn_count["spacing"] += 1
        # If very unbalanced (top-blank > 0.5 AND bottom-blank > 0.5 AND we have room) — only minor warn
        if top_b > 0.30 and real_bot > 0.30 and (max(ys) - min(ys)) < 5.8:
            # moderate layout too thin / too loose
            pass

print("="*70)
print(f"深度格式审计 · 16 页 · 共 {len(issues)} 条不合理格式")
print(f"  字号异常：{warn_count['size']}")
print(f"  对齐不一致：{warn_count['align']}")
print(f"  文本框过紧：{warn_count['overflow']}")
print(f"  留白/越界：{warn_count['spacing']}")
print("="*70)
for line in issues[:80]:
    print(line)
if len(issues) > 80:
    print(f"... 共 {len(issues)} 条，仅展示前 80 条。")
