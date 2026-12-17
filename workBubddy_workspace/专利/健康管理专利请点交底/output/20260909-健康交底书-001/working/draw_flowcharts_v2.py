# -*- coding: utf-8 -*-
"""用 Pillow 追加绘制交底书两张全流程图：图8 AI-agent 管理流程、图9 数据调取到管理全流程。"""
import os
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = r"C:\Windows\Fonts\simhei.ttf"
OUT_DIR = r"D:\d\workBubddy_workspace\专利\健康管理专利请点交底\output\20260909-健康交底书-001\stage2\images"
os.makedirs(OUT_DIR, exist_ok=True)

SCALE = 110
W = 1100
C_PROC = "#E3F2FD"; E_PROC = "#1565C0"
C_DEC = "#FFE0B2";  E_DEC = "#E65100"
C_END = "#C8E6C9";  E_END = "#2E7D32"
C_AGT = "#EDE7F6";  E_AGT = "#5E35B1"
C_HUM = "#FFF3E0";  E_HUM = "#EF6C00"
TXT = "#102A43"; DTXT = "#5D4037"
LINE = "#607D8B"

FONTS = {9: 21, 8.5: 20, 8.2: 19, 8.0: 19, 11.5: 26, 9.5: 22}


def wrap_text(text, max_chars):
    out = []
    for para in text.split("\n"):
        if para == "":
            out.append("")
            continue
        while len(para) > max_chars:
            out.append(para[:max_chars])
            para = para[max_chars:]
        out.append(para)
    return out


class Chart:
    def __init__(self, h, fname):
        self.h = h
        self.fname = fname
        self.img = Image.new("RGB", (W, int(h * SCALE)), "white")
        self.d = ImageDraw.Draw(self.img)
        self._cache = {k: ImageFont.truetype(FONT_PATH, v) for k, v in FONTS.items()}

    def px(self, x):
        return x * SCALE

    def py(self, y):
        return (self.h - y) * SCALE

    def font(self, fs):
        return self._cache.get(fs, self._cache[9])

    def _text_block(self, cx_px, cy_px, lines, fs, color):
        lh = FONTS[fs] * 1.5
        f = self.font(fs)
        block = lh * len(lines)
        start = cy_px - block / 2 + lh / 2
        for i, ln in enumerate(lines):
            self.d.text((cx_px, start + i * lh), ln, font=f, fill=color, anchor="mm")

    def box(self, x, y, w, h, text, fc=C_PROC, ec=E_PROC, mc=13, fs=9):
        x0, y0 = self.px(x - w / 2), self.py(y + h / 2)
        x1, y1 = self.px(x + w / 2), self.py(y - h / 2)
        self.d.rounded_rectangle([x0, y0, x1, y1], radius=12, fill=fc, outline=ec, width=3)
        self._text_block(self.px(x), self.py(y), wrap_text(text, mc), fs, TXT)

    def endbox(self, x, y, w, h, text, fs=9, mc=13):
        self.box(x, y, w, h, text, fc=C_END, ec=E_END, mc=mc, fs=fs)

    def diamond(self, x, y, w, h, text, fc=C_DEC, ec=E_DEC, mc=9, fs=8.5):
        cx, cy = self.px(x), self.py(y)
        hw, hh = w * SCALE / 2, h * SCALE / 2
        self.d.polygon([(cx, cy - hh), (cx + hw, cy), (cx, cy + hh), (cx - hw, cy)],
                       fill=fc, outline=ec)
        self._text_block(cx, cy, wrap_text(text, mc), fs, DTXT)

    def seg(self, x1, y1, x2, y2):
        self.d.line([(self.px(x1), self.py(y1)), (self.px(x2), self.py(y2))], fill=LINE, width=3)

    def arrow(self, x1, y1, x2, y2, label=None, loff=0.0, dy=0.0, fs=8):
        self.seg(x1, y1, x2, y2)
        p2 = (self.px(x2), self.py(y2))
        ang = __import__("math").atan2(self.py(y2) - self.py(y1), self.px(x2) - self.px(x1))
        L = 17
        a1 = (p2[0] - L * __import__("math").cos(ang - 0.42), p2[1] - L * __import__("math").sin(ang - 0.42))
        a2 = (p2[0] - L * __import__("math").cos(ang + 0.42), p2[1] - L * __import__("math").sin(ang + 0.42))
        self.d.polygon([p2, a1, a2], fill=LINE)
        if label:
            self.plabel((self.px(x1) + p2[0]) / 2 + loff * SCALE,
                        (self.py(y1) + p2[1]) / 2 + dy * SCALE, label)

    def plabel(self, mx, my, text, fs=8):
        f = self.font(fs)
        box = self.d.textbbox((mx, my), text, font=f, anchor="mm")
        self.d.rectangle([box[0] - 4, box[1] - 2, box[2] + 4, box[3] + 2], fill="white")
        self.d.text((mx, my), text, font=f, fill="#37474F", anchor="mm")

    def note(self, x, y, text, fs=9.5):
        f = self.font(9.5)
        mx, my = self.px(x), self.py(y)
        box = self.d.textbbox((mx, my), text, font=f, anchor="mm")
        self.d.rectangle([box[0] - 6, box[1] - 3, box[2] + 6, box[3] + 3], fill="white")
        self.d.text((mx, my), text, font=f, fill="#1A237E", anchor="mm")

    def container(self, x0, y0, x1, y1, caption):
        self.d.rectangle([self.px(x0), self.py(y1), self.px(x1), self.py(y0)],
                         outline="#90A4AE", width=2)
        f = self.font(8.5)
        self.d.text((self.px(x1) - 10, self.py(y1) + 6), caption, font=f,
                    fill="#546E7A", anchor="ra")

    def title(self, t):
        self.d.text((W / 2, 34), t, font=self.font(11.5), fill="#1A237E", anchor="mm")

    def save(self):
        path = os.path.join(OUT_DIR, self.fname)
        self.img.save(path, "PNG")
        print("saved", path)


# ---------------------------------------------------------------------------
# 图8：全病程管理 AI-agent 管理流程（六层 + 人工协同旁路 + 方案迭代闭环）
# ---------------------------------------------------------------------------
def chart_agent():
    c = Chart(21.5, "fig8_agent.png")
    c.title("图8  全病程管理 AI-Agent 管理流程（感知-记忆-决策-执行-监测-反思闭环）")
    # AI-agent 中枢
    c.box(4.5, 19.5, 5.6, 1.6, "全病程管理 AI-Agent 中枢\n规划·工具调用·记忆·反思",
          fc=C_AGT, ec=E_AGT, mc=19)
    # 六层主干
    c.box(4.5, 17.0, 5.4, 1.3, "① 感知 / 数据调取\n工具调用：对接外部系统", mc=16)
    c.box(4.5, 14.6, 5.2, 1.3, "② 记忆：患者整体信息汇聚\n主数据视图 · 时序留存", mc=16)
    c.box(4.5, 12.2, 5.4, 1.3, "③ 决策：LLM 生成/调整计划\n规划 + 规则校验", mc=19)
    c.box(4.5, 9.8, 5.4, 1.3, "④ 执行：任务编排·推送·执行\n调度 M4 / M5", mc=19)
    c.box(4.5, 7.4, 5.2, 1.3, "⑤ 监测：动态预警\n调度 M6 两级预警", mc=16)
    c.box(4.5, 5.0, 5.4, 1.4, "⑥ 反思：综合评估 + 原因分析\n调度 M7 七维评估", mc=17)
    c.diamond(4.5, 2.7, 3.6, 1.9, "是否需\n调整方案？", mc=7)
    c.endbox(4.5, 0.7, 5.2, 1.2, "持续全病程管理运行\n(自动为主 · 人工协同兜底)", mc=16)
    # 主干箭头
    c.arrow(4.5, 18.7, 4.5, 17.65)
    c.arrow(4.5, 16.35, 4.5, 15.25)
    c.arrow(4.5, 13.95, 4.5, 12.85)
    c.arrow(4.5, 11.55, 4.5, 10.45)
    c.arrow(4.5, 9.15, 4.5, 8.05)
    c.arrow(4.5, 6.7, 4.5, 5.7)
    c.arrow(4.5, 4.3, 4.5, 3.65)
    c.arrow(4.5, 1.75, 4.5, 1.3, label="否 / 维持")
    # 闭环：是 → 重新规划
    c.seg(2.7, 2.7, 0.8, 2.7)
    c.seg(0.8, 2.7, 0.8, 12.2)
    c.arrow(0.8, 12.2, 1.8, 12.2, label="是 → 重新规划")
    # 右侧人工协同
    c.box(8.7, 12.2, 2.6, 1.4, "个案管理师\n审核 / 确认计划", fc=C_HUM, ec=E_HUM, mc=9)
    c.box(8.7, 7.4, 2.6, 1.4, "预警处置\n(一般 / 危重)", fc=C_HUM, ec=E_HUM, mc=9)
    c.box(8.7, 5.0, 2.6, 1.4, "干预 · 心理疏导\n方案调整建议", fc=C_HUM, ec=E_HUM, mc=9)
    c.note(8.7, 16.6, "人工协同层")
    c.seg(7.2, 12.2, 7.4, 12.2)
    c.seg(7.2, 7.4, 7.4, 7.4)
    c.seg(7.2, 5.0, 7.4, 5.0)
    c.save()


# ---------------------------------------------------------------------------
# 图9：从数据调取到管理的端到端全流程
# ---------------------------------------------------------------------------
def chart_pipeline():
    c = Chart(21, "fig9_pipeline.png")
    c.title("图9  从数据调取到管理的全流程（端到端全病程管理链路）")
    c.container(0.5, 14.2, 9.5, 18.6, "数据调取层（外部系统对接 · 工具调用）")
    src = [
        (2.0, 16.8, "① HIS / EMR\n诊疗记录"),
        (5.0, 16.8, "② LIS / PACS\n检验 · 影像"),
        (8.0, 16.8, "③ 区域健康 /\n医保平台"),
        (2.0, 15.2, "④ 可穿戴 / IoT\n连续体征"),
        (5.0, 15.2, "⑤ 患者端\n主动上报"),
        (8.0, 15.2, "⑥ 在线测评\n量表"),
    ]
    for cx, cy, txt in src:
        c.box(cx, cy, 2.7, 1.2, txt, mc=12, fs=8.2)
    c.arrow(5, 14.2, 5, 13.65, label="汇聚")
    c.box(5, 13.0, 5.4, 1.3, "数据汇聚与治理\n清洗·标准化·主数据匹配·去标识化", mc=18)
    c.box(5, 10.8, 5.4, 1.3, "患者整体信息\n(主数据视图 · 时序)", mc=16)
    c.box(5, 8.6, 5.6, 1.3, "大模型管理计划生成\n(RAG + 规则校验)", mc=16)
    c.box(5, 6.4, 5.6, 1.3, "任务编排 · 推送 · 执行\n(自动 / 人工)", mc=16)
    c.box(5, 4.2, 5.4, 1.3, "动态监测预警\n(两级)", mc=16)
    c.box(5, 2.2, 5.6, 1.4, "综合评估 · 闭环迭代\n(七维)", mc=16)
    c.endbox(5, 0.7, 5.8, 1.2, "全病程管理目标：依从性提升 + 预后改善", mc=20)
    c.arrow(5, 12.35, 5, 11.45)
    c.arrow(5, 10.15, 5, 9.25)
    c.arrow(5, 7.95, 5, 7.05)
    c.arrow(5, 5.75, 5, 4.85)
    c.arrow(5, 3.55, 5, 2.9)
    c.arrow(5, 1.5, 5, 1.3)
    c.save()


if __name__ == "__main__":
    chart_agent()
    chart_pipeline()
    print("ALL DONE")
