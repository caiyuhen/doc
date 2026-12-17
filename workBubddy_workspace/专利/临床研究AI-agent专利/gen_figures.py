# -*- coding: utf-8 -*-
"""生成 5 张专利附图 PNG（系统架构 / Hook+Loop / 八阶段分流 / 七维质检 / 统一大纲收口）。"""
import os, math
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(BASE, "figures")
os.makedirs(OUTDIR, exist_ok=True)
FONT = "C:/Windows/Fonts/msyh.ttc"

def F(sz):
    return ImageFont.truetype(FONT, sz)

def text_center(d, cx, cy, s, f, fill="black"):
    w = d.textlength(s, font=f)
    d.text((cx - w/2, cy), s, font=f, fill=fill)

def box(d, x, y, w, h, lines, f, fill="#EAF1FB", outline="#2B5CA8"):
    d.rounded_rectangle([x, y, x+w, y+h], radius=8, fill=fill, outline=outline, width=2)
    lh = f.size + 4
    total = len(lines)*lh
    sy = y + (h-total)/2
    for i, ln in enumerate(lines):
        text_center(d, x+w/2, sy + i*lh, ln, f)

def _head(d, x2, y2, ang, color, head=9):
    p1 = (x2 - head*math.cos(ang - math.pi/6), y2 - head*math.sin(ang - math.pi/6))
    p2 = (x2 - head*math.cos(ang + math.pi/6), y2 - head*math.sin(ang + math.pi/6))
    d.polygon([(x2, y2), p1, p2], fill=color)

def arrow(d, x1, y1, x2, y2, color="#2B5CA8", width=2, head=9):
    d.line([x1, y1, x2, y2], fill=color, width=width)
    _head(d, x2, y2, math.atan2(y2-y1, x2-x1), color, head)

def poly_arrow(d, pts, color="#2B5CA8", width=2, head=9):
    for i in range(len(pts)-1):
        d.line([pts[i], pts[i+1]], fill=color, width=width)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    _head(d, x2, y2, math.atan2(y2-y1, x2-x1), color, head)

def dashed_arrow(d, x1, y1, x2, y2, color="#8E44AD", width=2, dash=8, gap=6):
    total = math.hypot(x2-x1, y2-y1)
    if total == 0:
        return
    ux, uy = (x2-x1)/total, (y2-y1)/total
    dist = 0
    while dist < total:
        sx, sy = x1+ux*dist, y1+uy*dist
        ex, ey = x1+ux*min(dist+dash, total), y1+uy*min(dist+dash, total)
        d.line([sx, sy, ex, ey], fill=color, width=width)
        dist += dash+gap
    _head(d, x2, y2, math.atan2(y2-y1, x2-x1), color)

def dashed_v(d, x, y1, y2, color="#C0392B", width=2, dash=8, gap=6):
    y = y1
    while y < y2:
        d.line([x, y, x, min(y+dash, y2)], fill=color, width=width)
        y += dash+gap

def canvas(w, h, title):
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    text_center(d, w/2, 22, title, F(22), fill="#1A2A44")
    return img, d

# ---------------- 图1 系统总体架构 ----------------
def fig1():
    img, d = canvas(1000, 760, "图1 系统总体架构示意图（C/S 架构）")
    box(d, 300, 60, 400, 64, ["桌面客户端", "(PyWebView 浅色主题 SPA)"], F(18))
    arrow(d, 500, 124, 500, 172)
    d.rounded_rectangle([60, 178, 940, 718], radius=10, fill="#F7FAFE", outline="#2B5CA8", width=2)
    text_center(d, 500, 196, "后端 FastAPI（127.0.0.1:8765）", F(16), fill="#1A2A44")
    items = [
        "API 路由层（119 接口 + WS）", "Hook+Loop 核心引擎",
        "21 个功能模块", "LLM 多提供商服务",
        "LoopChecker 七维质检", "AutoComplete 八阶段",
        "认证与会员（用户隔离）", "统计分析引擎（13 方法族）",
        "扩展管理（Skill+MCP）", "数据库（SQLite / PostgreSQL）",
    ]
    c0, c1, w, h = 80, 520, 400, 72
    for i, it in enumerate(items):
        col = i % 2
        row = i // 2
        x = c0 if col == 0 else c1
        y = 235 + row*92
        box(d, x, y, w, h, [it], F(15))
    d.text((70, 700), "C/S：客户端经本地回环与后端通信，全部科研功能经对话统一触发", font=F(13), fill="#555")
    img.save(os.path.join(OUTDIR, "fig1_architecture.png"))

# ---------------- 图2 Hook+Loop ----------------
def fig2():
    img, d = canvas(1000, 820, "图2 Hook+Loop 核心引擎工作流程图")
    box(d, 350, 55, 300, 56, ["用户输入", "(自然语言对话)"], F(17))
    arrow(d, 500, 111, 500, 150)
    box(d, 350, 150, 300, 50, ["Hook 关键词智能路由"], F(16))
    arrow(d, 500, 200, 500, 235)
    d.rounded_rectangle([110, 235, 890, 450], radius=10, fill="#F7FAFE", outline="#2B5CA8", width=2)
    text_center(d, 500, 246, "Loop 闭环（感知 → 推理 → 决策 → 执行 → 反馈）", F(15), fill="#1A2A44")
    steps = ["感知", "推理", "决策", "执行", "反馈"]
    bxs = []
    for i, s in enumerate(steps):
        x = 140 + i*150
        box(d, x, 320, 130, 90, [s], F(18))
        bxs.append((x, x+130))
    for i in range(4):
        arrow(d, bxs[i][1], 365, bxs[i+1][0], 365)
    arrow(d, 805, 410, 500, 470)
    box(d, 350, 470, 300, 50, ["交付物"], F(17))
    arrow(d, 500, 520, 500, 545)
    box(d, 350, 545, 300, 50, ["LoopChecker 七维质检"], F(16))
    arrow(d, 500, 595, 500, 620)
    box(d, 330, 620, 340, 48, ["总分 ≥ 60 且 无 mock 通过?"], F(15))
    arrow(d, 500, 668, 500, 700)
    box(d, 400, 700, 200, 48, ["通过（输出）"], F(15), fill="#E6F4EA", outline="#27AE60")
    # 未通过 → 重生成（左侧回边，指向交付物）
    poly_arrow(d, [(330, 644), (170, 644), (170, 495), (350, 495)], color="#C0392B")
    d.text((62, 585), "未通过且 LLM 可用", font=F(13), fill="#C0392B")
    d.text((62, 604), "→ 重新生成", font=F(13), fill="#C0392B")
    img.save(os.path.join(OUTDIR, "fig2_hook_loop.png"))

# ---------------- 图3 八阶段分流 ----------------
def fig3():
    img, d = canvas(1000, 640, "图3 项目自动完成八阶段流水线及研究类型动态分流示意图")
    labels = ["文献检索", "样本量计算", "研究方案", "eCRF 设计", "数据管理计划\n(DMP)",
              "SAP 统计计划", "CSR 报告", "课题标书"]
    n = 8
    w, h, gap, x0, y0 = 104, 72, 14, 22, 130
    xs = [x0 + i*(w+gap) for i in range(n)]
    for i, lb in enumerate(labels):
        lines = lb.split("\n")
        is_skip = i >= 6
        box(d, xs[i], y0, w, h, lines, F(13),
            fill="#EDEDED" if is_skip else "#EAF1FB",
            outline="#999" if is_skip else "#2B5CA8")
        if i < n-1:
            arrow(d, xs[i]+w, y0+h/2, xs[i+1], y0+h/2)
        if is_skip:
            text_center(d, xs[i]+w/2, y0+h+6, "skipped", F(11), fill="#888")
    # 默认截断线（SAP 之后）
    cut = xs[5] + w + gap//2
    dashed_v(d, cut, 112, 245)
    text_center(d, cut, 96, "默认截断（至 SAP）", F(13), fill="#C0392B")
    # 图例
    lx, ly, lw, lh = 70, 300, 860, 170
    d.rounded_rectangle([lx, ly, lx+lw, ly+lh], radius=10, fill="#F7FAFE", outline="#8E44AD", width=2)
    d.text((lx+16, ly+10), "研究类型动态改写（真实世界研究 RWE）", font=F(15), fill="#5B2C6F")
    d.text((lx+20, ly+44), "· 阶段4：eCRF 设计   →   数据源适用性评估", font=F(14), fill="#333")
    d.text((lx+20, ly+74), "· 阶段5：DMP（数据管理计划）  →  DCP（数据管控计划）", font=F(14), fill="#333")
    d.text((lx+20, ly+104), "· 阶段7：CSR（ICH E3）  →   真实世界研究报告", font=F(14), fill="#333")
    d.text((lx+20, ly+136), "阶段7 需经数据闸校验（真实入组数据与统计结果）方可生成；阶段8 属基金申报环节，默认排除。", font=F(12), fill="#777")
    # 三个改写阶段下引虚线箭头
    for idx, tx in [(3, 240), (4, 500), (6, 800)]:
        dashed_arrow(d, xs[idx]+w/2, y0+h+22, tx, ly)
    img.save(os.path.join(OUTDIR, "fig3_auto_complete.png"))

# ---------------- 图4 七维质检 ----------------
def fig4():
    img, d = canvas(1000, 640, "图4 LoopChecker 七维质量检查引擎示意图")
    box(d, 350, 80, 300, 54, ["交付物（生成）"], F(16))
    dims = ["格式检查 15%", "显示形式 10%", "交付逻辑 20%", "交付数量 20%",
            "方法+结果 15%", "无 mock 数据 15%", "LLM 补充 5%"]
    bw, bh, bgap, bx0, by = 118, 70, 8, 20, 200
    centers = [bx0 + i*(bw+bgap) + bw/2 for i in range(7)]
    # 分发总线
    d.line([500, 134, 500, 175], fill="#2B5CA8", width=2)
    d.line([centers[0], 175, centers[-1], 175], fill="#2B5CA8", width=2)
    for c in centers:
        arrow(d, c, 175, c, by)
    for i, lab in enumerate(dims):
        box(d, bx0 + i*(bw+bgap), by, bw, bh, [lab], F(13))
    # 汇集总线
    for c in centers:
        d.line([c, by+bh, c, 300], fill="#2B5CA8", width=2)
    d.line([centers[0], 300, centers[-1], 300], fill="#2B5CA8", width=2)
    arrow(d, 500, 300, 500, 340)
    box(d, 350, 340, 300, 50, ["加权评分（总分）"], F(15))
    arrow(d, 500, 390, 500, 415)
    box(d, 340, 415, 320, 48, ["总分 ≥ 60 且 无 mock 通过?"], F(14))
    arrow(d, 480, 463, 300, 490)
    box(d, 180, 490, 240, 46, ["通过（输出）"], F(15), fill="#E6F4EA", outline="#27AE60")
    arrow(d, 520, 463, 700, 490)
    box(d, 580, 490, 260, 46, ["追加报告 + 重生成"], F(14), fill="#FDEDEC", outline="#C0392B")
    poly_arrow(d, [(840, 513), (965, 513), (965, 107), (650, 107)], color="#C0392B")
    d.text((890, 300), "未通过", font=F(12), fill="#C0392B")
    d.text((890, 316), "→ 重生成", font=F(12), fill="#C0392B")
    img.save(os.path.join(OUTDIR, "fig4_loop_checker.png"))

# ---------------- 图5 统一大纲收口 ----------------
def fig5():
    img, d = canvas(1000, 620, "图5 统一大纲与章节化长文生成收口流程图")
    box(d, 310, 55, 380, 54, ["统一大纲（单一事实来源）"], F(16))
    arrow(d, 500, 109, 500, 150)
    box(d, 290, 150, 420, 50, ["chapter_writer 逐章生成"], F(15))
    arrow(d, 500, 200, 500, 240)
    box(d, 230, 240, 540, 96,
        ["收口处理", "· 章节 id 对齐   · 缺章补齐", "· 回吐上下文剥离   · 层级归一"], F(14))
    arrow(d, 500, 336, 500, 400)
    box(d, 290, 400, 420, 70, ["双链路结构一致", "LLM 链路 / 降级链路"], F(15))
    img.save(os.path.join(OUTDIR, "fig5_unified_outline.png"))

if __name__ == "__main__":
    fig1(); fig2(); fig3(); fig4(); fig5()
    print("figures generated ->", OUTDIR)
