# -*- coding: utf-8 -*-
"""用 Pillow 绘制交底书 6 张模块流程图 (图2-图7)，输出 PNG。
v2：修正行距重叠、重排坐标避免连线穿框。"""
import os
import math
from PIL import Image, ImageDraw, ImageFont

FONT_PATH = r"C:\Windows\Fonts\simhei.ttf"
OUT_DIR = r"D:\d\workBubddy_workspace\专利\健康管理专利请点交底\output\20260909-健康交底书-001\stage2\images"
os.makedirs(OUT_DIR, exist_ok=True)

SCALE = 110
W = 1100
C_PROC = "#E3F2FD"; E_PROC = "#1565C0"
C_DEC = "#FFE0B2";  E_DEC = "#E65100"
C_END = "#C8E6C9";  E_END = "#2E7D32"
TXT = "#102A43"; DTXT = "#5D4037"
LINE = "#607D8B"

# fs(数据字号) -> 像素字号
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

    def endbox(self, x, y, w, h, text, fs=9):
        self.box(x, y, w, h, text, fc=C_END, ec=E_END, mc=13, fs=fs)

    def diamond(self, x, y, w, h, text, fc=C_DEC, ec=E_DEC, mc=9, fs=8.5):
        cx, cy = self.px(x), self.py(y)
        hw, hh = w * SCALE / 2, h * SCALE / 2
        self.d.polygon([(cx, cy - hh), (cx + hw, cy), (cx, cy + hh), (cx - hw, cy)],
                       fill=fc, outline=ec)
        self._text_block(cx, cy, wrap_text(text, mc), fs, DTXT)

    def seg(self, x1, y1, x2, y2):
        """纯线段（无箭头），用于折线绕行。"""
        self.d.line([(self.px(x1), self.py(y1)), (self.px(x2), self.py(y2))],
                    fill=LINE, width=3)

    def arrow(self, x1, y1, x2, y2, label=None, loff=0.0, dy=0.0, fs=8):
        self.seg(x1, y1, x2, y2)
        p2 = (self.px(x2), self.py(y2))
        ang = math.atan2(self.py(y2) - self.py(y1), self.px(x2) - self.px(x1))
        L = 17
        a1 = (p2[0] - L * math.cos(ang - 0.42), p2[1] - L * math.sin(ang - 0.42))
        a2 = (p2[0] - L * math.cos(ang + 0.42), p2[1] - L * math.sin(ang + 0.42))
        self.d.polygon([p2, a1, a2], fill=LINE)
        if label:
            self.plabel((self.px(x1) + p2[0]) / 2 + loff * SCALE,
                        (self.py(y1) + p2[1]) / 2 + dy * SCALE, label)

    def plabel(self, mx, my, text, fs=8):
        f = self.font(fs)
        box = self.d.textbbox((mx, my), text, font=f, anchor="mm")
        self.d.rectangle([box[0] - 4, box[1] - 2, box[2] + 4, box[3] + 2],
                         fill="white")
        self.d.text((mx, my), text, font=f, fill="#37474F", anchor="mm")

    def note(self, x, y, text, fs=9.5):
        """带白底的注释行。"""
        f = self.font(9.5)
        mx, my = self.px(x), self.py(y)
        box = self.d.textbbox((mx, my), text, font=f, anchor="mm")
        self.d.rectangle([box[0] - 6, box[1] - 3, box[2] + 6, box[3] + 3], fill="white")
        self.d.text((mx, my), text, font=f, fill="#1A237E", anchor="mm")

    def container(self, x0, y0, x1, y1, caption):
        """虚线风格容器（浅灰实线框 + 右上角小标签）。"""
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
# 图2：信息采集数据逻辑 —— 并行通道用容器框表达，避免扇形连线交叉
# ---------------------------------------------------------------------------
def chart_collect():
    c = Chart(18.5, "fig2_collect.png")
    c.box(5, 16.8, 5.0, 1.2, "患者建档入组\n(医生/医院转入或推荐)", mc=13)
    c.box(5, 15.0, 5.4, 1.1, "多源并行采集 · 六类通道")
    c.container(0.55, 9.1, 9.45, 14.05, "六类并行采集通道")
    ch = [
        (2.8, 13.0, "① 用户导入诊疗资料\n(出院小结/病理/检验)"),
        (7.2, 13.0, "② 医生/医院转入或推荐\n管理师建档关联"),
        (2.8, 11.55, "③ 患者在线测评\n(症状/生活质量/心理)"),
        (7.2, 11.55, "④ 专属诊疗信息\n(专科随访字段)"),
        (2.8, 10.1, "⑤ 智能穿戴 / 物联网\n(体征连续采集)"),
        (7.2, 10.1, "⑥ 患者主动上报\n(症状/用药/不良事件)"),
    ]
    for cx, cy, txt in ch:
        c.box(cx, cy, 3.7, 1.1, txt, mc=12, fs=8.2)
    c.box(5, 7.9, 5.2, 1.2, "数据清洗 · 标准化 · 去重", mc=15)
    c.box(5, 6.1, 5.0, 1.2, "汇聚：患者信息采集结果")
    c.box(5, 4.2, 5.4, 1.4, "加工：患者整体信息\n(全维度画像)")
    c.endbox(5, 2.0, 6.0, 1.5, "供有效期校验 / 服务包匹配 /\n大模型计划生成 / 综合评估使用")
    c.arrow(5, 16.2, 5, 15.55)
    c.arrow(5, 14.45, 5, 14.05)
    c.arrow(5, 9.1, 5, 8.5)
    c.arrow(5, 7.3, 5, 6.7)
    c.arrow(5, 5.5, 5, 4.9)
    c.arrow(5, 3.5, 5, 2.75)
    c.title("图2  信息采集数据逻辑流程图（M1）")
    c.save()


# ---------------------------------------------------------------------------
# 图3：有效性判断（判断有效性 + 干预有效性）
# ---------------------------------------------------------------------------
def chart_validity():
    c = Chart(19, "fig3_validity.png")
    c.box(5, 17.6, 4.4, 1.2, "进入院外管理流程")
    c.diamond(5, 15.0, 4.0, 2.3, "管理有效期校验：\n是否在有效期内？", mc=10)
    c.box(5, 12.2, 4.8, 1.3, "给予正向鼓励\n+ 向个案管理师推送提示/预警")
    c.box(8.8, 15.0, 3.4, 1.2, "通知患者到期\n提示续期 / 结束管理", mc=10)
    c.box(5, 10.0, 5.0, 1.2, "进入按周期运行\n(监测 · 评估 · 干预)")
    c.note(5, 8.6, "—— 干预有效性判断（M7 综合评估驱动）——")
    c.diamond(5, 6.2, 4.0, 2.3, "综合评估：方案是否\n有效改善依从性\n与预后指标？", mc=10)
    c.box(5, 3.4, 4.6, 1.3, "维持现有管理计划\n强化正向激励")
    c.box(8.8, 6.2, 3.4, 1.5, "判定需修改方案\n→ LLM重新生成计划\n→ 绑定服务包", mc=9)
    c.endbox(5, 1.2, 5.0, 1.3, "闭环回到监测与评估\n持续迭代")
    c.arrow(5, 17.0, 5, 16.15)
    c.arrow(5, 13.85, 5, 12.85, label="是")
    c.arrow(7.0, 15.0, 7.1, 15.0, label="否 / 到期", dy=-0.42)
    c.arrow(5, 11.55, 5, 10.6)
    c.seg(8.8, 14.4, 8.8, 10.0)
    c.arrow(8.8, 10.0, 7.5, 10.0)
    c.plabel(c.px(8.8) + 42, (c.py(14.4) + c.py(10.0)) / 2 - 14, "续期后")
    c.arrow(5, 9.4, 5, 7.35)
    c.arrow(5, 5.05, 5, 4.05, label="是 / 有效", loff=0.85)
    c.arrow(7.0, 6.2, 7.1, 6.2, label="否 / 无效", dy=-0.42)
    c.seg(8.8, 5.45, 8.8, 1.2)
    c.arrow(8.8, 1.2, 7.5, 1.2)
    c.plabel(c.px(8.8) + 40, c.py(3.2), "继续")
    c.title("图3  有效性判断流程图（判断有效性 + 干预有效性）")
    c.save()


# ---------------------------------------------------------------------------
# 图4：服务包匹配逻辑
# ---------------------------------------------------------------------------
def chart_service():
    c = Chart(17, "fig4_service.png")
    c.box(5, 15.4, 4.6, 1.3, "患者整体信息\n(含病种/风险/需求)")
    c.diamond(5, 12.8, 4.0, 2.3, "是否持有对应\n[团体]服务包？", mc=9)
    c.box(5, 10.0, 5.0, 1.3, "按订阅模式识别\n(按月 / 整体打包 / 模块化)")
    c.box(5, 7.8, 5.0, 1.3, "按需推送：基础服务包\n+ 个案管理师服务包")
    c.box(5, 5.6, 5.2, 1.3, "绑定为管理路径的\n服务边界 (自动/人工)")
    c.box(8.9, 12.8, 3.4, 1.2, "未持有：引导订阅\n或免费基础能力运行", mc=10)
    c.endbox(5, 3.4, 4.8, 1.3, "进入管理路径执行\n与任务推送")
    c.arrow(5, 14.75, 5, 13.95)
    c.arrow(5, 11.65, 5, 10.65, label="是")
    c.arrow(7.0, 12.8, 7.2, 12.8, label="否", dy=-0.38)
    c.arrow(5, 9.35, 5, 8.45)
    c.arrow(5, 7.15, 5, 6.25)
    c.seg(8.9, 12.2, 8.9, 5.6)
    c.arrow(8.9, 5.6, 7.6, 5.6)
    c.plabel(c.px(8.9) + 45, (c.py(12.2) + c.py(5.6)) / 2, "订阅 / 免费")
    c.arrow(5, 4.95, 5, 4.05)
    c.title("图4  服务包匹配逻辑流程图（M2）")
    c.save()


# ---------------------------------------------------------------------------
# 图5：推送与执行评估逻辑
# ---------------------------------------------------------------------------
def chart_push():
    c = Chart(18, "fig5_push.png")
    c.box(5, 16.6, 5.2, 1.2, "管理路径 + 服务包绑定结果", mc=15)
    c.diamond(5, 14.2, 4.0, 2.2, "是否需推送\n监测任务？", mc=8)
    c.box(5, 11.5, 5.2, 1.2, "生成监测任务\n(按病种差异化)")
    c.box(5, 9.6, 4.8, 1.2, "推送任务至患者端 / 设备")
    c.diamond(5, 7.2, 4.6, 2.2, "执行双判据：\n能否设备完成\n且未逾期？", mc=8)
    c.box(2.2, 4.4, 4.2, 1.4, "设备自动执行\n(穿戴/物联网自动采集回传)", mc=12)
    c.box(7.8, 4.4, 4.4, 1.5, "人工完成 / 人工兜底\n(患者自测自评 或\n管理师人工随访)", mc=11)
    c.box(5, 2.4, 5.4, 1.3, "更新任务完成状态\n(完成/逾期/转人工/关闭)")
    c.endbox(5, 0.7, 5.2, 1.2, "任务产出回流患者整体信息")
    c.box(8.9, 14.2, 3.2, 1.1, "无需推送：按计划\n周期轮询/等待触发", mc=10, fs=8.2)
    c.arrow(5, 16.0, 5, 15.3)
    c.arrow(5, 13.1, 5, 12.1, label="是")
    c.arrow(7.0, 14.2, 7.3, 14.2, label="否", dy=-0.38)
    c.arrow(5, 10.9, 5, 10.2)
    c.arrow(5, 9.0, 5, 8.3)
    c.arrow(2.7, 7.2, 2.2, 5.1, label="是 / 可设备", loff=-0.7, dy=-0.2)
    c.arrow(7.3, 7.2, 7.8, 5.15, label="否 / 逾期", loff=0.75, dy=-0.2)
    c.arrow(2.2, 3.7, 4.2, 3.05)
    c.arrow(7.8, 3.65, 5.8, 3.05)
    c.arrow(5, 1.75, 5, 1.3)
    c.seg(8.9, 13.65, 8.9, 9.6)
    c.arrow(8.9, 9.6, 7.4, 9.6)
    c.title("图5  推送与执行评估逻辑流程图（M4+M5）")
    c.save()


# ---------------------------------------------------------------------------
# 图6：动态监测预警逻辑
# ---------------------------------------------------------------------------
def chart_monitor():
    c = Chart(17.5, "fig6_monitor.png")
    c.box(5, 16.2, 5.4, 1.2, "任务回流数据\n(设备/上报/测评)")
    c.box(5, 14.2, 5.2, 1.2, "动态监测患者数据")
    c.diamond(5, 11.4, 4.0, 2.3, "是否达到\n一般预警规则？", mc=8)
    c.box(1.5, 11.4, 2.9, 1.3, "预警通知\n个案管理师\n(评估处置)", mc=8)
    c.diamond(5, 8.6, 4.0, 2.3, "是否达到\n危重判定规则？", mc=8)
    c.box(1.5, 5.8, 3.2, 1.4, "危重：紧急通知\n患者/家属/\n个案管理师三方", mc=8)
    c.box(8.4, 8.6, 3.0, 1.3, "正常：维持监测\n事件记录入档", mc=9)
    c.box(5, 3.6, 5.4, 1.3, "预警/危重事件及处置\n结果记录入档 (供综合评估)")
    c.endbox(5, 1.4, 4.8, 1.2, "持续动态监测循环")
    c.arrow(5, 15.6, 5, 14.8)
    c.arrow(5, 13.6, 5, 12.55)
    c.arrow(3.0, 11.4, 2.95, 11.4, label="是", dy=-0.42)
    c.arrow(5, 10.25, 5, 9.75, label="否", loff=0.35)
    c.arrow(3.0, 8.6, 1.5, 6.5, label="是", loff=-0.3)
    c.arrow(7.0, 8.6, 6.9, 8.6, label="否", dy=-0.42)
    c.seg(1.5, 10.75, 1.5, 8.0)
    c.arrow(1.5, 8.0, 1.5, 5.1)
    c.arrow(1.5, 5.1, 3.4, 4.25)
    c.arrow(8.4, 7.95, 6.6, 4.25)
    c.seg(1.4, 11.4, 1.5, 11.4)
    c.arrow(5, 2.95, 5, 2.0)
    c.title("图6  动态监测预警逻辑流程图（M6）")
    c.save()


# ---------------------------------------------------------------------------
# 图7：综合评估与闭环干预评估逻辑
# ---------------------------------------------------------------------------
def chart_eval():
    c = Chart(19.5, "fig7_eval.png")
    c.box(5, 18.2, 5.2, 1.2, "触发综合评估\n(定期 / 条件触发)")
    c.box(5, 15.9, 5.4, 1.5, "七维综合评估\n(生理/症状/依从性/运动/\n骨健康/认知/基因)")
    c.box(5, 13.7, 5.2, 1.3, "原因分析\n(定位异常成因关联)")
    c.box(5, 11.5, 5.2, 1.3, "生成评估结果与疾病推测\n(仅供个案管理师参考)", mc=13)
    c.diamond(5, 9.2, 3.6, 2.2, "综合评估\n结果是否良好？", mc=8)
    c.box(5, 6.9, 3.8, 1.3, "良好：正向鼓励\n+ 管理师提示\n维持计划", mc=9)
    c.endbox(5, 1.6, 5.2, 1.2, "闭环：回到动态监测与综合评估")
    c.box(8.4, 9.2, 2.8, 1.3, "不佳：预警通知\n个案管理师干预", mc=9)
    c.diamond(8.4, 6.9, 2.8, 1.9, "是否需修改\n管理方案？", mc=7)
    c.box(8.4, 4.6, 3.0, 1.4, "LLM重新生成计划\n→ 绑定服务包\n→ 继续下发", mc=9)
    c.arrow(5, 17.6, 5, 16.65)
    c.arrow(5, 15.15, 5, 14.35)
    c.arrow(5, 13.05, 5, 12.15)
    c.arrow(5, 10.85, 5, 10.3)
    c.arrow(5, 8.1, 5, 7.55, label="是", loff=0.35)
    c.arrow(6.8, 9.2, 7.0, 9.2, label="否", dy=-0.4)
    c.arrow(5, 6.25, 5, 2.2)
    c.arrow(8.4, 8.55, 8.4, 7.85)
    c.arrow(8.4, 5.95, 8.4, 5.3, label="是", loff=0.3)
    c.note(8.4, 3.6, "否：同“良好”分支维持计划")
    c.seg(8.4, 3.9, 8.4, 3.3)
    c.seg(8.4, 3.3, 8.4, 1.6)
    c.arrow(8.4, 1.6, 7.6, 1.6)
    c.title("图7  综合评估与闭环干预评估逻辑流程图（M7）")
    c.save()


if __name__ == "__main__":
    chart_collect()
    chart_validity()
    chart_service()
    chart_push()
    chart_monitor()
    chart_eval()
    print("ALL DONE")
