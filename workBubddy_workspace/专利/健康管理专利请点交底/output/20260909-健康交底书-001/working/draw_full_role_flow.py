# -*- coding: utf-8 -*-
"""全角色全流程泳道图（图11）：跨职能流程图。
关键修复：所有连线采用严格的"曼哈顿正交路由"，只沿两类「绝对无障碍」的网格线走线——
  · 纵向走线只发生在「阶段分界的竖向走廊」(x = X0 + k*STAGE_W)，该处无任何节点框（节点框在列内留白）；
  · 横向走线只发生在「泳道分界的横向走廊」(y = lane_top(j))，该处位于泳道间隙，无任何节点框。
因此任何连线都不会穿越或压住任一节点框。"""
import os, math
from PIL import Image, ImageDraw, ImageFont
from collections import defaultdict

FONT_PATH = r"C:\Windows\Fonts\simhei.ttf"
OUT = r"D:\d\workBubddy_workspace\专利\健康管理专利请点交底\output\20260909-健康交底书-001\stage2\images\fig11_full_role_flow.png"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ---------- 画布与布局 ----------
LANE_LABEL_W = 208
STAGE_W = 296
N_STAGE = 7
MARGIN_X = 24
HEADER_H = 84
LANE_H = 210
GAP = 18                      # 泳道之间的间隙（横向走线走廊）
TITLE_H = 64
HEAD_GAP = 14
MARGIN_TOP = TITLE_H + HEAD_GAP + HEADER_H
BOTTOM_LOOP = 190
MARGIN_BOT = 28

X0 = MARGIN_X + LANE_LABEL_W
IMG_W = MARGIN_X * 2 + LANE_LABEL_W + N_STAGE * STAGE_W
IMG_H = MARGIN_TOP + 7 * LANE_H + BOTTOM_LOOP + MARGIN_BOT

# ---------- 角色定义（泳道，自上而下）----------
ROLES = [
    ("转诊入口\n（医生/医院）",       "#8E24AA", "#F3E5F5"),
    ("外部数据源系统",               "#00897B", "#E0F2F1"),
    ("智能穿戴设备",                 "#3949AB", "#E8EAF6"),
    ("AI-Agent·大模型\n（编排中枢）", "#1565C0", "#E3F2FD"),
    ("个案管理师",                   "#E65100", "#FFF3E0"),
    ("患者",                         "#2E7D32", "#E8F5E9"),
    ("家属",                         "#C62828", "#FFEBEE"),
]
STAGES = [
    "A 入组建档",
    "B 多源采集与汇聚",
    "C 有效期校验·服务包匹配",
    "D 大模型生成计划·确认",
    "E 任务推送·双通道执行",
    "F 动态监测·两级预警",
    "G 七维评估·闭环迭代",
]

TXT = "#102A43"
LINE = "#455A64"

# ---------- 节点 ----------
# (id, role_idx, stage_idx, text)
NODES = [
    ("A_ref", 0, 0, "接诊医生 / 合作医院\n转入·推荐患者\n（非开放式注册）"),
    ("A_cm",  4, 0, "工作台建档\n建立患者-管理师-\n机构关联"),
    ("B_ext", 1, 1, "HIS/EMR/LIS/PACS\n区域健康·医保平台\n经 MCP 授权调取"),
    ("B_dev", 2, 1, "自动连续采集体征\n(心率/血压/血氧/\n睡眠/运动)"),
    ("B_pat", 5, 1, "在线标准化测评\n主动上报症状/\n用药/不良事件"),
    ("B_ai",  3, 1, "调取+清洗标准化去重\n→患者整体信息\n(记忆)"),
    ("C_ai",  3, 2, "管理有效期校验(判断有效性)\n→服务包匹配(团体/基础/个案)\n→绑定服务边界"),
    ("D_ai",  3, 3, "输入患者整体信息\n→LLM 生成院外管理计划\n(RAG+规则校验)"),
    ("D_cm",  4, 3, "审核/确认管理计划\n→绑定管理路径"),
    ("E_ai1", 3, 4, "按管理路径·按病种\n差异化推送监测任务"),
    ("E_dev", 2, 4, "设备可完成任务\n自动执行回传"),
    ("E_pat", 5, 4, "自测/自评/打卡\n(人工任务)·逾期补录"),
    ("E_cm",  4, 4, "逾期任务\n人工兜底随访"),
    ("E_ai2", 3, 4, "更新任务状态\n产出回流患者整体信息"),
    ("F_ai",  3, 5, "动态监测回流数据\n两级预警判断"),
    ("F_cm1", 4, 5, "一般预警\n评估处置"),
    ("F_cm2", 4, 5, "危重协同\n应急响应"),
    ("F_pat", 5, 5, "接收危重\n紧急通知"),
    ("F_fam", 6, 5, "接收危重\n紧急通知"),
    ("G_ai1", 3, 6, "七维综合评估+原因分析\n→评估/疾病推测(仅管理师)"),
    ("G_ai2", 3, 6, "良好→正向激励·维持\n不佳→触发干预/迭代"),
    ("G_cm",  4, 6, "干预(随访/用药/心理)\n确认修改方案"),
]

# ---------- 连线（流程边）----------
EDGES = [
    ("A_ref", "A_cm"),
    ("A_cm", "B_ai"),
    ("B_ext", "B_ai"),
    ("B_dev", "B_ai"),
    ("B_pat", "B_ai"),
    ("B_ai", "C_ai"),
    ("C_ai", "D_ai"),
    ("D_ai", "D_cm"),
    ("D_cm", "E_ai1"),
    ("E_ai1", "E_dev"),
    ("E_ai1", "E_pat"),
    ("E_ai1", "E_cm"),
    ("E_dev", "E_ai2"),
    ("E_pat", "E_ai2"),
    ("E_cm", "E_ai2"),
    ("E_ai2", "F_ai"),
    ("F_ai", "F_cm1"),
    ("F_ai", "F_cm2"),
    ("F_ai", "F_pat"),
    ("F_pat", "F_fam"),
    ("F_ai", "G_ai1"),
    ("G_ai1", "G_ai2"),
    ("G_ai2", "G_cm"),
]

# ---------- 工具 ----------
img = Image.new("RGB", (IMG_W, IMG_H), "white")
d = ImageDraw.Draw(img)

def F(sz): return ImageFont.truetype(FONT_PATH, sz)

def stage_cx(i): return X0 + i * STAGE_W + STAGE_W / 2
def lane_top(j): return MARGIN_TOP + j * LANE_H

def wrap(text, maxc):
    out = []
    for para in text.split("\n"):
        if para == "":
            out.append(""); continue
        while len(para) > maxc:
            out.append(para[:maxc]); para = para[maxc:]
        out.append(para)
    return out

# 计算节点位置（同一 (lane,stage) 内纵向均分，且整体在泳道内容区内缩进 GAP/2）
groups = defaultdict(list)
for nid, ri, si, txt in NODES:
    groups[(ri, si)].append((nid, txt))
pos = {}
boxes = {}
meta = {}
content_top0 = lambda j: lane_top(j) + GAP / 2
content_h = LANE_H - GAP
for (ri, si), items in groups.items():
    n = len(items)
    sh = content_h / n
    for k, (nid, txt) in enumerate(items):
        cx = stage_cx(si)
        cy = content_top0(ri) + sh * (k + 0.5)
        lines = wrap(txt, 11)
        fs = 18
        lh = fs * 1.42
        bh = max(sh - 12, lh * len(lines) + 14)
        bw = STAGE_W - 42                       # 列内留白，保证阶段分界走廊与框边有足够间隙
        boxes[nid] = (cx, cy, bw, bh, ri, lines)
        pos[nid] = (cx, cy)
        meta[nid] = (ri, si, txt)

def rect_edge(cx, cy, w, h, tx, ty):
    """从矩形 (cx,cy,w,h) 中心朝 (tx,ty) 方向的边界交点。"""
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0: return (cx, cy)
    hw, hh = w / 2.0, h / 2.0
    scale = 1e9
    if dx != 0: scale = min(scale, hw / abs(dx))
    if dy != 0: scale = min(scale, hh / abs(dy))
    return (cx + dx * scale, cy + dy * scale)

def arrow_poly(tip, ang, L=15, spread=0.42):
    a1 = (tip[0] - L * math.cos(ang - spread), tip[1] - L * math.sin(ang - spread))
    a2 = (tip[0] - L * math.cos(ang + spread), tip[1] - L * math.sin(ang + spread))
    d.polygon([tip, a1, a2], fill=LINE)

def draw_path(points, color=LINE, width=2):
    for i in range(len(points) - 1):
        d.line([points[i], points[i+1]], fill=color, width=width)
    # 箭头（朝向最后一段方向）
    p1, p2 = points[-2], points[-1]
    ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
    arrow_poly(p2, ang)

def lane_clear_between(stage, r1, r2):
    """在给定阶段列内，r1 与 r2 之间的泳道是否都没有节点（可直连竖向通道）。"""
    lo, hi = min(r1, r2), max(r1, r2)
    for r in range(lo + 1, hi):
        if (r, stage) in groups:
            return False
    return True

def stage_clear_between(lane, s1, s2):
    """在给定泳道内，s1 与 s2 之间的阶段是否都没有节点（可直连横向通道）。"""
    lo, hi = min(s1, s2), max(s1, s2)
    for s in range(lo + 1, hi):
        if (lane, s) in groups:
            return False
    return True

def cell_count(ri, si):
    return len(groups.get((ri, si), []))

def cell_sibling_index(nid):
    ri, si, _ = meta[nid]
    items = [x[0] for x in groups[(ri, si)]]
    return items.index(nid), len(items)

def boundary_y(nid, toward_lane):
    """返回该节点所在 (lane,stage) 单元的「出口/入口」边界 y。
    - 若单元格有 2 个节点：上节点从上边界出/入，下节点从下边界出/入（避免穿越兄弟节点）。
    - 若只有 1 个节点：朝目标泳道方向选择上/下边界。"""
    ri, si, _ = meta[nid]
    idx, n = cell_sibling_index(nid)
    if n > 1:
        return lane_top(ri) if idx == 0 else lane_top(ri) + LANE_H
    if toward_lane is None:
        return lane_top(ri)
    return lane_top(ri) if toward_lane < ri else lane_top(ri) + LANE_H

def route(S, T):
    """生成 S->T 的正交路径点（不含 S/T 中心点，终点为 T 框边入口）。"""
    sx, sy = pos[S]; tx, ty = pos[T]
    rs, ss, _ = meta[S]; rt, st, _ = meta[T]
    if rs == rt and ss == st:
        # 同一单元格内（如 G_ai1->G_ai2）：直接竖向短连，不穿越
        sb = boxes[S]; tb = boxes[T]
        y1 = sb[1] + sb[3] / 2 if sb[1] < tb[1] else sb[1] - sb[3] / 2
        y2 = tb[1] - tb[3] / 2 if sb[1] < tb[1] else tb[1] + tb[3] / 2
        return [(sx, y1), (sx, y2)]
    # ---- 同向（同阶段或同泳道）直连优化：若中间单元格为空且两端单元格均为单节点，可直接直连 ----
    if ss == st and lane_clear_between(ss, rs, rt) and cell_count(rs, ss) == 1 and cell_count(rt, st) == 1:
        sb = boxes[S]; tb = boxes[T]
        if rt > rs:
            return [(sx, sb[1] + sb[3] / 2), (tx, tb[1] - tb[3] / 2)]
        else:
            return [(sx, sb[1] - sb[3] / 2), (tx, tb[1] + tb[3] / 2)]
    if rs == rt and stage_clear_between(rs, ss, st) and cell_count(rs, ss) == 1 and cell_count(rt, st) == 1:
        sb = boxes[S]; tb = boxes[T]
        if st > ss:
            return [(sb[0] + sb[2] / 2, sy), (tb[0] - tb[2] / 2, ty)]
        else:
            return [(sb[0] - sb[2] / 2, sy), (tb[0] + tb[2] / 2, ty)]
    # ---- 否则走「边界走廊」正交路由（保证不穿越任何框）----
    s_exit = boundary_y(S, rt)
    t_entry = boundary_y(T, rs)
    # 纵向走廊 x：目标在右侧则走 S 所在阶段的右边界，否则左边界
    bx = X0 + (ss + 1) * STAGE_W if tx >= sx else X0 + ss * STAGE_W
    P1 = (sx, s_exit)                                   # S 竖向短桩（在 S 单元内）
    P2 = (bx, s_exit)                                   # 沿 S 边界横向走廊
    P3 = (bx, t_entry)                                  # 沿纵向走廊
    P4 = (tx, t_entry)                                  # 沿 T 边界横向走廊
    Tend = rect_edge(*boxes[T][:4], tx, t_entry)         # 进入 T 框
    return [P1, P2, P3, P4, Tend]

# ---------- 绘制泳道背景与标签 ----------
for j, (label, edge, fill) in enumerate(ROLES):
    top = lane_top(j)
    d.rectangle([MARGIN_X, top, IMG_W - MARGIN_X, top + LANE_H], fill="#FBFCFE" if j % 2 == 0 else "#F4F7FB", outline="#D7DEE8", width=1)
    # 左侧角色标签块
    d.rectangle([MARGIN_X, top, MARGIN_X + LANE_LABEL_W, top + LANE_H], fill=fill, outline=edge, width=2)
    ll = wrap(label, 9)
    lh = 19 * 1.4
    ty = top + LANE_H / 2 - lh * len(ll) / 2 + lh / 2
    for ln in ll:
        d.text((MARGIN_X + LANE_LABEL_W / 2, ty), ln, font=F(19), fill=edge, anchor="mm")
        ty += lh

# 竖分割线（阶段间）——即纵向走线走廊所在位置
for i in range(N_STAGE + 1):
    x = X0 + i * STAGE_W
    d.line([(x, MARGIN_TOP), (x, MARGIN_TOP + 7 * LANE_H)], fill="#E3E8EF", width=1)

# ---------- 阶段表头 ----------
HEAD_TOP = TITLE_H + HEAD_GAP
d.rectangle([MARGIN_X, HEAD_TOP, IMG_W - MARGIN_X, HEAD_TOP + HEADER_H], fill="#ECEFF4", outline="#D7DEE8", width=1)
for i, st in enumerate(STAGES):
    x = X0 + i * STAGE_W
    d.line([(x, HEAD_TOP), (x, HEAD_TOP + HEADER_H)], fill="#D7DEE8", width=1)
    ll = wrap(st, 9)
    lh = 17 * 1.35
    ty = HEAD_TOP + 10
    for ln in ll:
        d.text((x + STAGE_W / 2, ty), ln, font=F(17), fill="#263238", anchor="mm")
        ty += lh

# ---------- 绘制连线（先于节点，使线在框下层）----------
for e in EDGES:
    draw_path(route(*e))

# ---------- 绘制节点框 ----------
for nid, (cx, cy, bw, bh, ri, lines) in boxes.items():
    _, edge, fill = ROLES[ri]
    d.rounded_rectangle([int(cx - bw/2), int(cy - bh/2), int(cx + bw/2), int(cy + bh/2)], radius=12, fill=fill, outline=edge, width=2)
    lh = 18 * 1.42
    ty = cy - lh * len(lines) / 2 + lh / 2
    for ln in lines:
        d.text((cx, ty), ln, font=F(18), fill=TXT, anchor="mm")
        ty += lh

# ---------- 闭环回路（G_ai2 -> D_ai，虚线正交返回，沿最右纵向走廊与底部走线）----------
g = boxes["G_ai2"]; dd = boxes["D_ai"]
by = MARGIN_TOP + 7 * LANE_H + 70                      # 底部环路走廊（位于所有泳道下方，无框）
rx = X0 + N_STAGE * STAGE_W                            # 最右阶段分界（列边界，无框）
dx = X0 + 3 * STAGE_W                                  # 阶段2/3 分界（D_ai 左侧，无框）
loop_pts = [
    (g[0] + g[2] / 2, g[1]),   # G_ai2 右边缘中点
    (rx, g[1]),                # 右行入最右走廊（列边界，在框右侧留白内）
    (rx, by),                  # 下行至底部
    (dx, by),                  # 左行至 D_ai 左侧分界
    (dx, dd[1]),               # 上行至 D_ai 中线高度
]
# 虚线折线
dash = (11, 7); acc = 0.0
for i in range(len(loop_pts) - 1):
    x1, y1 = loop_pts[i]; x2, y2 = loop_pts[i + 1]
    seg_len = math.hypot(x2 - x1, y2 - y1)
    steps = max(1, int(seg_len / 4))
    for s in range(steps):
        t0 = s / steps; t1 = (s + 1) / steps
        px0, py0 = x1 + (x2 - x1) * t0, y1 + (y2 - y1) * t0
        px1, py1 = x1 + (x2 - x1) * t1, y1 + (y2 - y1) * t1
        acc += math.hypot(px1 - px0, py1 - py0)
        if int(acc / (dash[0] + dash[1])) % 2 == 0:
            d.line([(px0, py0), (px1, py1)], fill="#1565C0", width=2)
# 末端箭头（指向 D_ai 左侧）
ang = math.atan2(dd[1] - loop_pts[-2][1], dd[0] - loop_pts[-2][0])
tip = (dd[0] - dd[2] / 2 - 2, dd[1])
Lh, wd = 24, 11
ux, uy = math.cos(ang), math.sin(ang)
px, py = -uy, ux
bx2, by2 = tip[0] - Lh * ux, tip[1] - Lh * uy
b1 = (bx2 + wd * px, by2 + wd * py); b2 = (bx2 - wd * px, by2 - wd * py)
d.polygon([tip, b1, b2], fill="#1565C0")
d.text(((dx + rx) / 2, by - 14), "闭环迭代：评估不佳且需修改方案 → 重新生成管理计划",
       font=F(16), fill="#1565C0", anchor="mm")

# ---------- 标题 ----------
d.text((IMG_W / 2, 30), "图11  基于大语言模型的院外智能健康管理 — 全角色全流程泳道图",
       font=F(24), fill="#1A237E", anchor="mm")

# ---------- 图例 ----------
leg_y = IMG_H - MARGIN_BOT - 70
d.rectangle([MARGIN_X, leg_y, IMG_W - MARGIN_X, leg_y + 60], fill="#FAFAFB", outline="#D7DEE8", width=1)
d.text((MARGIN_X + 14, leg_y + 12), "角色图例：", font=F(16), fill="#263238", anchor="lm")
x = MARGIN_X + 110
for j, (label, edge, fill) in enumerate(ROLES):
    short = label.split("\n")[0]
    d.rectangle([x, leg_y + 14, x + 18, leg_y + 32], fill=fill, outline=edge, width=2)
    d.text((x + 26, leg_y + 23), short, font=F(15), fill="#37474F", anchor="lm")
    x += 26 + len(short) * 15 + 22

img.save(OUT)
print("saved", OUT, IMG_W, IMG_H)
