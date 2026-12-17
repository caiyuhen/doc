# -*- coding: utf-8 -*-
"""绘制交底书图10：AI-Agent 经 MCP 调用功能模块 / 外部系统的时序图。"""
import os
from PIL import Image, ImageDraw, ImageFont

FONT = r"C:\Windows\Fonts\simhei.ttf"
OUT = r"D:\d\workBubddy_workspace\专利\健康管理专利请点交底\output\20260909-健康交底书-001\stage2\images"
os.makedirs(OUT, exist_ok=True)

W, H = 1300, 1230
IMG = Image.new("RGB", (W, H), "white")
D = ImageDraw.Draw(IMG)
F = {s: ImageFont.truetype(FONT, s) for s in (22, 18, 16, 15, 13)}


def wrap(s, n):
    out = []
    while len(s) > n:
        out.append(s[:n])
        s = s[n:]
    out.append(s)
    return out


def text_lines(cx, cy, lines, fs, color, lh=None):
    lh = lh or (F[fs].size * 1.5)
    block = lh * len(lines)
    start = cy - block / 2 + lh / 2
    for i, ln in enumerate(lines):
        D.text((cx, start + i * lh), ln, font=F[fs], fill=color, anchor="mm")


def label_above(mx, y, text, fs=13, color=(55, 71, 79)):
    lines = wrap(text, 15)
    yy = y - 20 - (len(lines) - 1) * F[fs].size * 0.75
    text_lines(mx, yy, lines, fs, color)


# 泳道定义
cols = [
    ("AI-Agent\n编排中枢", 195, (237, 231, 246), (94, 53, 177)),
    ("MCP Client\n协议适配", 520, (225, 245, 254), (21, 101, 192)),
    ("MCP Server\n工具网关", 845, (255, 224, 178), (230, 81, 0)),
    ("功能模块 /\n外部系统", 1170, (200, 230, 201), (46, 125, 50)),
]
head_y0, head_y1 = 36, 104
for name, cx, fc, ec in cols:
    D.rounded_rectangle([cx - 132, head_y0, cx + 132, head_y1], radius=12, fill=fc, outline=ec, width=3)
    text_lines(cx, (head_y0 + head_y1) / 2, name.split("\n"), 16, (16, 42, 67))
    D.line([(cx, head_y1), (cx, H - 70)], fill=(150, 150, 150), width=2)


def arrow_h(x1, x2, y, color=(96, 125, 139)):
    D.line([(x1, y), (x2, y)], fill=color, width=3)
    if x2 >= x1:
        ax = x2
        wings = [(ax - 16, y - 8), (ax - 16, y + 8)]
    else:
        ax = x2
        wings = [(ax + 16, y - 8), (ax + 16, y + 8)]
    D.polygon([(ax, y)] + wings, fill=color)


def msg(x_from, x_to, y, text):
    arrow_h(x_from, x_to, y)
    label_above((x_from + x_to) / 2, y, text)


def self_msg(cx, y, text):
    r = 26
    D.line([(cx, y - 52), (cx + r, y - 52), (cx + r, y), (cx, y)], fill=(96, 125, 139), width=3)
    D.polygon([(cx, y), (cx + 14, y - 8), (cx + 14, y + 8)], fill=(96, 125, 139))
    text_lines(cx + r + 78, y - 26, wrap(text, 12), 13, (55, 71, 79))


# 时序消息（从上到下）
ys = [180, 300, 420, 520, 610, 700, 800, 920]
cxA, cxC, cxS, cxM = 195, 520, 845, 1170

msg(cxA, cxC, ys[0], "规划生成调用意图 (目标/参数/约束)")
msg(cxC, cxS, ys[1], "tools/list 能力发现 / 缓存命中")
msg(cxS, cxM, ys[2], "调度功能模块/外部系统 (数据·任务·预警·评估)")
msg(cxM, cxS, ys[3], "返回结构化结果 (JSON)")
msg(cxS, cxC, ys[4], "封装结果 resources/call")
msg(cxC, cxA, ys[5], "回传结果 + 执行状态")
self_msg(cxA, ys[6], "决策 / 反思 (LLM 推理)")
msg(cxA, cxC, ys[7], "下一轮调用 (闭环迭代 →)")

# 人工审核分支（虚线，标注在右侧）
D.line([(cxS, 560), (cxS + 150, 560)], fill=(230, 81, 0), width=2)
D.text((cxS + 158, 555), "pending：需人工审核", font=F[13], fill=(230, 81, 0), anchor="lm")

# 图例
D.text((40, H - 46), "注：MCP = Model Context Protocol（模型上下文协议）；橙色 pending 分支表示需个案管理师审核确认的写操作。",
       font=F[13], fill=(84, 110, 122), anchor="lm")

D.text((W / 2, 20), "图10  AI-Agent 经 MCP 调用功能模块 / 外部系统的时序图",
       font=F[22], fill=(26, 35, 126), anchor="mm")

path = os.path.join(OUT, "fig10_mcp_seq.png")
IMG.save(path, "PNG")
print("saved", path)
