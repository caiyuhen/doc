# -*- coding: utf-8 -*-
"""生成数据采集图形化流程图 HTML（泳道+锁库放行决策分支），供 Chrome 截图后嵌入 SOP。"""
from pathlib import Path

W = Path(r"D:\d\workBubddy_workspace\CRO\output\20261130-data-collection-sop\working")

CSS = r"""
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Microsoft YaHei","微软雅黑",sans-serif; background:#ffffff; color:#1f2937; }
.canvas { width: 1480px; padding: 34px 40px 40px; background:#fff; }
.hd { display:flex; align-items:center; justify-content:space-between; border-bottom:4px solid #1e3a8a; padding-bottom:16px; margin-bottom:8px; }
.hd-l .kicker { font-size:13px; letter-spacing:2px; color:#2563eb; font-weight:700; }
.hd-l h1 { font-size:30px; color:#1e3a8a; margin-top:6px; }
.hd-r { text-align:right; font-size:12px; color:#6b7280; line-height:1.7; }
.hd-r b { color:#374151; }
.sub { font-size:13px; color:#6b7280; margin:12px 0 20px; line-height:1.6; }
.legend { display:flex; gap:18px; font-size:12px; color:#4b5563; margin-bottom:20px; flex-wrap:wrap; }
.legend span { display:inline-flex; align-items:center; gap:6px; }
.dot { width:12px; height:12px; border-radius:3px; display:inline-block; }

.flow { position:relative; }
.lane-head { display:grid; border:1px solid #d1d5db; border-radius:8px 8px 0 0; overflow:hidden; background:#f3f4f6; }
.lane-head .role { padding:10px 6px; text-align:center; font-size:12.5px; font-weight:700; color:#374151; border-right:1px solid #d1d5db; }
.lane-head .role:last-child { border-right:none; }
.lane-head .step-col { background:#1e3a8a; color:#fff; }
.row { display:grid; border:1px solid #d1d5db; border-top:none; min-height:120px; }
.row.alt { background:#fafbfc; }
.cell { border-right:1px solid #e5e7eb; padding:9px 8px; font-size:12px; line-height:1.5; color:#374151; position:relative; }
.cell:last-child { border-right:none; }
.cell .act { color:#4b5563; }
.cell .deliv { display:inline-block; margin-top:5px; background:#dbeafe; color:#1e40af; border:1px solid #93c5fd; border-radius:4px; padding:2px 6px; font-size:11px; font-weight:700; }
.cell .deliv.amber { background:#fef3c7; color:#92400e; border-color:#fcd34d; }
.step-cell { background:#eef2ff; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; border-right:2px solid #c7d2fe; }
.step-cell .num { width:34px; height:34px; border-radius:50%; background:#1e3a8a; color:#fff; font-size:16px; font-weight:800; display:flex; align-items:center; justify-content:center; margin-bottom:6px; }
.step-cell .nm { font-size:12px; font-weight:700; color:#1e3a8a; line-height:1.35; }
.arrow-row { display:flex; justify-content:center; align-items:center; height:20px; }
.arrow-row .arw { width:2px; height:20px; background:#94a3b8; position:relative; }
.arrow-row .arw::after { content:""; position:absolute; bottom:-1px; left:-4px; border-left:5px solid transparent; border-right:5px solid transparent; border-top:7px solid #94a3b8; }
.decision { margin:6px 0; display:flex; align-items:stretch; gap:0; }
.dbox { background:#fef2f2; border:2px solid #dc2626; color:#991b1b; border-radius:6px; padding:12px 16px; font-size:13px; font-weight:700; display:flex; align-items:center; gap:10px; }
.dbranch { display:flex; flex-direction:column; justify-content:center; font-size:12px; padding:0 16px; color:#6b7280; }
.dbranch .yes { color:#15803d; font-weight:700; }
.dbranch .no { color:#b91c1c; font-weight:700; }
.foot { margin-top:20px; display:flex; gap:14px; align-items:center; font-size:12px; color:#6b7280; }
.term { background:#065f46; color:#fff; border-radius:20px; padding:8px 18px; font-size:13px; font-weight:700; }
.note { margin-top:14px; border-left:4px solid #2563eb; background:#eff6ff; padding:10px 14px; font-size:12px; color:#1e40af; line-height:1.6; }
"""

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def render(title, kicker, col_widths, roles, steps, legend, note, term, decision=None):
    tmpl = " ".join(f"{w}px" for w in col_widths)
    hcells = ''.join(f'<div class="role">{esc(r)}</div>' for r in roles)
    head_html = f'<div class="lane-head" style="grid-template-columns:{tmpl}"><div class="role step-col">步骤</div>{hcells}</div>'
    rows_html = []
    for i, st in enumerate(steps):
        num, nm, cells = st
        ccells = ''.join(f'<div class="cell">{c}</div>' for c in cells)
        stepcell = f'<div class="cell step-cell"><div class="num">{num}</div><div class="nm">{esc(nm)}</div></div>'
        cls = "row" + (" alt" if i % 2 else "")
        rows_html.append(f'<div class="{cls}" style="grid-template-columns:{tmpl}">{stepcell}{ccells}</div>')
        if i < len(steps) - 1:
            rows_html.append('<div class="arrow-row"><div class="arw"></div></div>')
        if decision and decision["after"] == i:
            rows_html.append(decision["html"])
    legend_html = ''.join(f'<span><i class="dot" style="background:{c}"></i>{esc(t)}</span>' for c, t in legend)
    html = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="canvas">
<div class="hd"><div class="hd-l"><div class="kicker">{esc(kicker)}</div><h1>{esc(title)}</h1></div>
<div class="hd-r">文件编号：<b>〔填写〕</b>　版本：<b>V1.0</b><br>流程责任人：<b>〔DM / 申办方〕</b>　受控状态：<b>受控</b></div></div>
<div class="sub">读法：每行为一个流程步骤，每列为一个角色泳道；单元格内为该角色在本步骤的动作与产出。带框标签为对应交付物模板名称，与 SOP 第 5 节及附录 A 一致。</div>
<div class="legend">{legend_html}</div>
<div class="flow">{head_html}{''.join(rows_html)}</div>
<div class="foot"><span>流程终点</span><span class="term">{esc(term)}</span></div>
<div class="note">{note}</div>
</div></body></html>'''
    return html

# ---------- Data Collection ----------
dc_roles = ["申办方/统计", "DM", "QC", "CRA", "CRC", "PI/Sub-I", "编码员"]
dc_w = [120, 190, 178, 178, 188, 178, 178, 178]
def cell(act, deliv=None, amber=False):
    s = f'<div class="act">{act}</div>'
    if deliv:
        s += f'<div class="deliv{" amber" if amber else ""}">{esc(deliv)}</div>'
    return s
dc_steps = [
    (1,"数据采集计划",[cell("批准 DMP","数据采集计划要点表",True),cell("编制采集要点","数据采集计划要点表"),cell("复核口径"),cell("知悉"),cell("知悉"),cell("确认变量释义"),cell("知悉")]),
    (2,"CRF/数据库设计",[cell("审核批准 / 确认导出"),cell("设计与字段审核","CRF/eCRF 设计审核表",True),cell("复核逻辑"),cell("知悉"),cell("知悉"),cell("确认临床可用性"),cell("知悉")]),
    (3,"UAT 与授权培训",[cell("知悉"),cell("执行 UAT","数据库 UAT 测试记录"),cell("独立复核","数据库 UAT 测试记录"),cell("知悉"),cell("参加培训"),cell("知悉"),cell("知悉")]),
    (4,"系统授权培训",[cell("知悉"),cell("授权与登记","系统用户授权与培训记录"),cell("复核权限"),cell("知悉"),cell("接受授权培训"),cell("知悉"),cell("知悉")]),
    (5,"源数据采集",[cell("知悉"),cell("知悉"),cell("知悉"),cell("C 核查"),cell("采集与自检","源数据采集与记录核查表"),cell("复核签署","源数据采集与记录核查表"),cell("知悉")]),
    (6,"eCRF 数据录入",[cell("知悉"),cell("复核","eCRF 数据录入完成确认表"),cell("I"),cell("I"),cell("录入与核对","eCRF 数据录入完成确认表"),cell("关键数据确认"),cell("I")]),
    (7,"数据核查",[cell("知悉"),cell("执行核查","数据核查执行记录",True),cell("C"),cell("I"),cell("配合"),cell("I"),cell("I")]),
    (8,"质疑管理回复",[cell("知悉"),cell("发出与关闭","数据质疑管理与回复台账",True),cell("I"),cell("C 追踪"),cell("回复","数据质疑管理与回复台账"),cell("医学判断回复"),cell("I")]),
    (9,"医学编码",[cell("知悉"),cell("复核","医学编码核对表"),cell("C"),cell("I"),cell("I"),cell("确认医学术语"),cell("编码","医学编码核对表")]),
    (10,"SDV 源数据核查",[cell("知悉"),cell("C"),cell("I"),cell("核查","源数据核查（SDV）记录表",True),cell("提供源文件"),cell("配合"),cell("I")]),
    (11,"审核与锁库",[cell("批准锁库","数据审核与锁库确认表",True),cell("执行锁库","数据审核与锁库确认表"),cell("C"),cell("C"),cell("I"),cell("确认"),cell("I")]),
]
dc_decision = {"after":9,"html":'''<div class="decision"><div class="dbox">◆ 锁库放行判定：质疑全部关闭 / 编码完成 / 关键 SDV 完成且发现关闭 / 缺失已确认？</div>
<div class="dbranch"><span class="yes">是 → 步骤 11 数据审核与锁库</span><span class="no">否 → 遗留项登记，DM 1 个工作日内升级，不得锁库</span></div></div>'''}
dc_legend = [("#dbeafe","交付物"),("#fef3c7","关键路径/关键数据交付物"),("#eef2ff","流程步骤"),("#fef2f2","决策/放行点"),("#6b7280","R=负责 C=核查 I=知悉")]
dc_note = "步骤 10 SDV 完成后进入锁库放行判定：质疑未清零、编码未完成、关键数据 SDV 未关闭均不得锁库；任一关键偏差当日升级。交付物命名与本规程角色—交付物映射表及附录 A 一一对应。"
(W/"flow_dc.html").write_text(render("临床试验数据采集流程图","CLINICAL OPERATIONS · DATA COLLECTION",dc_w,dc_roles,dc_steps,dc_legend,dc_note,"数据锁库，进入统计分析",dc_decision),encoding="utf-8")

print("generated flow_dc.html")
