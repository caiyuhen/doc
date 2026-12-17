# -*- coding: utf-8 -*-
"""生成 5 张专利附图 PNG —— 纯黑白线条图风格（无底色、黑线、元件加编号 100/110…）。

编号规则：每图从 100 起递增；动态分支/总线等辅助元素用 200 段编号；
每图底部绘制「参考标记说明」将编号映射到中文名称。
"""
import os, math
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.path.join(BASE, "figures_bw")
os.makedirs(OUTDIR, exist_ok=True)
FONT = "C:/Windows/Fonts/msyh.ttc"

def F(sz):
    return ImageFont.truetype(FONT, sz)

def tc(d, cx, cy, s, f, fill="black"):
    w = d.textlength(s, font=f)
    d.text((cx - w/2, cy), s, font=f, fill=fill)

def num_w(d, s, f):
    return d.textlength(s, font=f)

def box(d, x, y, w, h, lines, f, num=None, radius=6, dashed=False):
    """白底黑框；num 置于框内右上角（避免与箭头冲突）。"""
    if dashed:
        # 虚线矩形
        _dashed_rect(d, x, y, x+w, y+h, "black", width=2, dash=8, gap=6)
    else:
        d.rounded_rectangle([x, y, x+w, y+h], radius=radius, fill="white", outline="black", width=2)
    lh = f.size + 4
    total = len(lines) * lh
    sy = y + (h - total) / 2
    for i, ln in enumerate(lines):
        tc(d, x + w/2, sy + i*lh, ln, f, fill="black")
    if num is not None:
        ns = str(num)
        nf = F(12)
        # 右上角内嵌编号
        nx = x + w - 4 - num_w(d, ns, nf)
        d.text((nx, y + 3), ns, font=nf, fill="black")

def _arrow_head(d, x2, y2, ang, color="black", head=9):
    p1 = (x2 - head*math.cos(ang - math.pi/6), y2 - head*math.sin(ang - math.pi/6))
    p2 = (x2 - head*math.cos(ang + math.pi/6), y2 - head*math.sin(ang + math.pi/6))
    d.polygon([(x2, y2), p1, p2], fill=color)

def arrow(d, x1, y1, x2, y2, color="black", width=2, head=9):
    d.line([x1, y1, x2, y2], fill=color, width=width)
    _arrow_head(d, x2, y2, math.atan2(y2-y1, x2-x1), color, head)

def poly_arrow(d, pts, color="black", width=2, head=9):
    for i in range(len(pts)-1):
        d.line([pts[i], pts[i+1]], fill=color, width=width)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    _arrow_head(d, x2, y2, math.atan2(y2-y1, x2-x1), color, head)

def dashed_line(d, x1, y1, x2, y2, color="black", width=2, dash=8, gap=6):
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

def _dashed_rect(d, x1, y1, x2, y2, color, width=2, dash=8, gap=6):
    dashed_line(d, x1, y1, x2, y1, color, width, dash, gap)
    dashed_line(d, x2, y1, x2, y2, color, width, dash, gap)
    dashed_line(d, x2, y2, x1, y2, color, width, dash, gap)
    dashed_line(d, x1, y2, x1, y1, color, width, dash, gap)

def canvas(w, h, title):
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    tc(d, w/2, 22, title, F(21), fill="black")
    return img, d

def legend(d, x, y, w, items, f=F(12)):
    """底部参考标记说明：按行绘制 编号 名称；items=[(num, name), ...]"""
    # 计算每行能放多少项（基于宽度）
    lines = []
    cur = []
    cur_w = 0
    for num, name in items:
        token = "%s %s" % (num, name)
        tw = num_w(d, token, f) + 24
        if cur_w + tw > w and cur:
            lines.append(cur)
            cur = []
            cur_w = 0
        cur.append(token)
        cur_w += tw
    if cur:
        lines.append(cur)
    lh = f.size + 6
    for i, ln in enumerate(lines):
        d.text((x, y + i*lh), "   ".join(ln), font=f, fill="black")
    return y + len(lines)*lh

# =========================================================
# 图1 系统总体架构
# =========================================================
def fig1():
    W, H = 1000, 820
    img, d = canvas(W, H, "图1  系统总体架构示意图（C/S 架构）")
    box(d, 300, 60, 400, 60, ["桌面客户端", "(PyWebView 浅色主题 SPA)"], F(18), num=100)
    arrow(d, 500, 120, 500, 168)
    box(d, 60, 178, 880, 560, [], F(1), num=None)  # 外框（无文字）
    d.text((70, 186), "后端 FastAPI（127.0.0.1:8765）", font=F(16), fill="black")
    items = [
        ("111", "API 路由层（119 接口 + WS）"), ("112", "Hook+Loop 核心引擎"),
        ("113", "21 个功能模块"), ("114", "LLM 多提供商服务"),
        ("115", "LoopChecker 七维质检"), ("116", "AutoComplete 八阶段"),
        ("117", "认证与会员（用户隔离）"), ("118", "统计分析引擎（13 方法族）"),
        ("119", "扩展管理（Skill + MCP）"), ("120", "数据库（SQLite / PostgreSQL）"),
    ]
    c0, c1, w, h = 80, 520, 400, 72
    for i, (num, it) in enumerate(items):
        col = i % 2
        row = i // 2
        x = c0 if col == 0 else c1
        y = 235 + row*92
        box(d, x, y, w, h, [it], F(15), num=num)
    d.text((70, 728), "C/S：客户端经本地回环与后端通信，全部科研功能经对话统一触发", font=F(13), fill="black")
    legend(d, 70, 758, 860, [("100", "桌面客户端"), ("110", "后端 FastAPI 容器"),
                                ("111", "API 路由层"), ("112", "Hook+Loop 核心引擎"),
                                ("113", "21 个功能模块"), ("114", "LLM 多提供商服务"),
                                ("115", "LoopChecker 七维质检"), ("116", "AutoComplete 八阶段"),
                                ("117", "认证与会员"), ("118", "统计分析引擎"),
                                ("119", "扩展管理"), ("120", "数据库")], F(12))
    img.save(os.path.join(OUTDIR, "fig1_architecture_bw.png"))

# =========================================================
# 图2 Hook+Loop
# =========================================================
def fig2():
    W, H = 1000, 880
    img, d = canvas(W, H, "图2  Hook+Loop 核心引擎工作流程图")
    box(d, 350, 55, 300, 56, ["用户输入", "(自然语言对话)"], F(17), num=100)
    arrow(d, 500, 111, 500, 150)
    box(d, 350, 150, 300, 50, ["Hook 关键词智能路由"], F(16), num=110)
    arrow(d, 500, 200, 500, 235)
    box(d, 110, 235, 780, 215, [], F(1), num=120)  # Loop 容器
    d.text((125, 243), "Loop 闭环（感知 → 推理 → 决策 → 执行 → 反馈）", font=F(15), fill="black")
    steps = [("121", "感知"), ("122", "推理"), ("123", "决策"), ("124", "执行"), ("125", "反馈")]
    xs = []
    for i, (num, s) in enumerate(steps):
        x = 140 + i*150
        box(d, x, 320, 130, 90, [s], F(18), num=num)
        xs.append((x, x+130))
    for i in range(4):
        arrow(d, xs[i][1], 365, xs[i+1][0], 365)
    arrow(d, 805, 410, 500, 470)
    box(d, 350, 470, 300, 50, ["交付物"], F(17), num=130)
    arrow(d, 500, 520, 500, 545)
    box(d, 350, 545, 300, 50, ["LoopChecker 七维质检"], F(16), num=140)
    arrow(d, 500, 595, 500, 620)
    box(d, 330, 620, 340, 48, ["总分 ≥ 60 且 无 mock 通过?"], F(15), num=150)
    arrow(d, 500, 668, 500, 700)
    box(d, 400, 700, 200, 48, ["通过（输出）"], F(15), num=160)
    poly_arrow(d, [(330, 644), (170, 644), (170, 495), (350, 495)], color="black")
    d.text((60, 585), "未通过且 LLM 可用", font=F(13), fill="black")
    d.text((60, 604), "→ 重新生成", font=F(13), fill="black")
    d.text((178, 560), "170", font=F(12), fill="black")
    legend(d, 70, 800, 860, [("100", "用户输入"), ("110", "Hook 关键词智能路由"),
                                ("120", "Loop 闭环容器"), ("121", "感知"), ("122", "推理"),
                                ("123", "决策"), ("124", "执行"), ("125", "反馈"),
                                ("130", "交付物"), ("140", "LoopChecker 七维质检"),
                                ("150", "判定（通过条件）"), ("160", "通过输出"),
                                ("170", "未通过重新生成")], F(12))
    img.save(os.path.join(OUTDIR, "fig2_hook_loop_bw.png"))

# =========================================================
# 图3 八阶段分流
# =========================================================
def fig3():
    W, H = 1000, 720
    img, d = canvas(W, H, "图3  项目自动完成八阶段流水线及研究类型动态分流示意图")
    labels = [("100", "文献检索"), ("110", "样本量计算"), ("120", "研究方案"),
              ("130", "eCRF 设计"), ("140", "数据管理计划\n(DMP)"), ("150", "SAP 统计计划"),
              ("160", "CSR 报告"), ("170", "课题标书")]
    n = 8
    w, h, gap, x0, y0 = 104, 72, 14, 22, 130
    xs = [x0 + i*(w+gap) for i in range(n)]
    for i, (num, lb) in enumerate(labels):
        lines = lb.split("\n")
        is_skip = i >= 6
        box(d, xs[i], y0, w, h, lines, F(13), num=num)
        if i < n-1:
            arrow(d, xs[i]+w, y0+h/2, xs[i+1], y0+h/2)
        if is_skip:
            tc(d, xs[i]+w/2, y0+h+6, "skipped", F(11), fill="black")
    # 默认截断线（SAP 之后）
    cut = xs[5] + w + gap//2
    dashed_line(d, cut, 112, cut, 245, "black", 2, 8, 6)
    tc(d, cut, 96, "默认截断（至 SAP）", F(13), fill="black")
    # 图例框（RWE 动态改写）
    lx, ly, lw, lh = 70, 300, 860, 200
    box(d, lx, ly, lw, lh, [], F(1), num=210, dashed=False)
    d.text((lx+16, ly+10), "研究类型动态改写（真实世界研究 RWE）", font=F(15), fill="black")
    d.text((lx+20, ly+46), "· 阶段4：eCRF 设计   →   数据源适用性评估", font=F(14), fill="black")
    d.text((lx+20, ly+78), "· 阶段5：DMP（数据管理计划）  →  DCP（数据管控计划）", font=F(14), fill="black")
    d.text((lx+20, ly+110), "· 阶段7：CSR（ICH E3）  →   真实世界研究报告", font=F(14), fill="black")
    d.text((lx+20, ly+146), "阶段7 需经数据闸校验（真实入组数据与统计结果）方可生成；阶段8 属基金申报环节，默认排除。", font=F(12), fill="black")
    d.text((lx+20, ly+170), "211：eCRF→数据源适用性评估   212：DMP→DCP   213：CSR→真实世界研究报告", font=F(12), fill="black")
    for idx, tx in [(3, 240), (4, 500), (6, 800)]:
        dashed_line(d, xs[idx]+w/2, y0+h+22, xs[idx]+w/2, ly)
        arrow(d, xs[idx]+w/2, ly-1, xs[idx]+w/2, ly, "black", 2, 9)
    legend(d, 70, 560, 860, [("100", "文献检索"), ("110", "样本量计算"), ("120", "研究方案"),
                                ("130", "eCRF 设计"), ("140", "数据管理计划 DMP"), ("150", "SAP 统计计划"),
                                ("160", "CSR 报告"), ("170", "课题标书(默认排除)"),
                                ("200", "默认截断线"), ("210", "RWE 动态改写说明"),
                                ("211", "eCRF→数据源评估"), ("212", "DMP→DCP"), ("213", "CSR→RWE 报告")], F(12))
    img.save(os.path.join(OUTDIR, "fig3_auto_complete_bw.png"))

# =========================================================
# 图4 七维质检
# =========================================================
def fig4():
    W, H = 1000, 720
    img, d = canvas(W, H, "图4  LoopChecker 七维质量检查引擎示意图")
    box(d, 350, 80, 300, 54, ["交付物（生成）"], F(16), num=100)
    dims = [("111", "格式检查 15%"), ("112", "显示形式 10%"), ("113", "交付逻辑 20%"),
            ("114", "交付数量 20%"), ("115", "方法+结果 15%"), ("116", "无 mock 数据 15%"),
            ("117", "LLM 补充 5%")]
    bw, bh, bgap, bx0, by = 118, 70, 8, 20, 200
    centers = [bx0 + i*(bw+bgap) + bw/2 for i in range(7)]
    # 分发总线
    d.line([500, 134, 500, 175], fill="black", width=2)
    d.line([centers[0], 175, centers[-1], 175], fill="black", width=2)
    d.text((centers[-1] + 4, 168), "110", font=F(12), fill="black")
    for c in centers:
        arrow(d, c, 175, c, by)
    for i, (num, lab) in enumerate(dims):
        box(d, bx0 + i*(bw+bgap), by, bw, bh, [lab], F(13), num=num)
    # 汇集总线
    for c in centers:
        d.line([c, by+bh, c, 300], fill="black", width=2)
    d.line([centers[0], 300, centers[-1], 300], fill="black", width=2)
    d.text((centers[-1] + 4, 293), "120", font=F(12), fill="black")
    arrow(d, 500, 300, 500, 340)
    box(d, 350, 340, 300, 50, ["加权评分（总分）"], F(15), num=130)
    arrow(d, 500, 390, 500, 415)
    box(d, 340, 415, 320, 48, ["总分 ≥ 60 且 无 mock 通过?"], F(14), num=140)
    arrow(d, 480, 463, 300, 490)
    box(d, 180, 490, 240, 46, ["通过（输出）"], F(15), num=150)
    arrow(d, 520, 463, 700, 490)
    box(d, 580, 490, 260, 46, ["追加报告 + 重生成"], F(14), num=160)
    poly_arrow(d, [(840, 513), (965, 513), (965, 107), (650, 107)], color="black")
    d.text((890, 300), "未通过", font=F(12), fill="black")
    d.text((890, 316), "→ 重生成", font=F(12), fill="black")
    d.text((890, 332), "170", font=F(12), fill="black")
    legend(d, 70, 600, 860, [("100", "交付物（生成）"), ("110", "分发总线"),
                                ("111", "格式检查"), ("112", "显示形式"), ("113", "交付逻辑"),
                                ("114", "交付数量"), ("115", "方法+结果"), ("116", "无 mock 数据"),
                                ("117", "LLM 补充"), ("120", "汇集总线"), ("130", "加权评分"),
                                ("140", "判定（通过条件）"), ("150", "通过输出"), ("160", "追加报告+重生成"),
                                ("170", "未通过重新生成")], F(12))
    img.save(os.path.join(OUTDIR, "fig4_loop_checker_bw.png"))

# =========================================================
# 图5 统一大纲收口
# =========================================================
def fig5():
    W, H = 1000, 680
    img, d = canvas(W, H, "图5  统一大纲与章节化长文生成收口流程图")
    box(d, 310, 55, 380, 54, ["统一大纲（单一事实来源）"], F(16), num=100)
    arrow(d, 500, 109, 500, 150)
    box(d, 290, 150, 420, 50, ["chapter_writer 逐章生成"], F(15), num=110)
    arrow(d, 500, 200, 500, 240)
    box(d, 230, 240, 540, 96,
        ["收口处理", "· 章节 id 对齐   · 缺章补齐", "· 回吐上下文剥离   · 层级归一"], F(14), num=120)
    arrow(d, 500, 336, 500, 400)
    box(d, 290, 400, 420, 70, ["双链路结构一致", "LLM 链路 / 降级链路"], F(15), num=130)
    legend(d, 70, 560, 860, [("100", "统一大纲"), ("110", "chapter_writer 逐章生成"),
                                ("120", "收口处理"), ("130", "双链路结构一致")], F(12))
    img.save(os.path.join(OUTDIR, "fig5_unified_outline_bw.png"))

if __name__ == "__main__":
    fig1(); fig2(); fig3(); fig4(); fig5()
    print("B/W figures generated ->", OUTDIR)
