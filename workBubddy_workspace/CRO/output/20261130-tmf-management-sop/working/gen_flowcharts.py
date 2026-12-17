# -*- coding: utf-8 -*-
"""生成 TMF 管理图形化流程图 HTML（泳道+完整性放行决策分支），供 Chrome 截图后嵌入 SOP。"""
from pathlib import Path

W = Path(r"D:\d\workBubddy_workspace\CRO\output\20261130-tmf-management-sop\working")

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
.row { display:grid; border:1px solid #d1d5db; border-top:none; min-height:118px; }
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
<div class="hd-r">文件编号：<b>〔填写〕</b>　版本：<b>V1.0</b><br>流程责任人：<b>〔PM / TMF 管理员〕</b>　受控状态：<b>受控</b></div></div>
<div class="sub">读法：每行为一个流程步骤，每列为一个角色泳道；单元格内为该角色在本步骤的动作与产出。带框标签为对应交付物模板名称，与 SOP 第 5 节及附录 A 一致。</div>
<div class="legend">{legend_html}</div>
<div class="flow">{head_html}{''.join(rows_html)}</div>
<div class="foot"><span>流程终点</span><span class="term">{esc(term)}</span></div>
<div class="note">{note}</div>
</div></body></html>'''
    return html

# ---------- TMF Management ----------
tmf_roles = ["申办方/PM", "TMF 管理员", "文档管理员", "CRA", "CRC/PI", "QC/QA", "各职能"]
tmf_w = [120, 190, 190, 175, 175, 190, 190, 170]
def cell(act, deliv=None, amber=False):
    s = f'<div class="act">{act}</div>'
    if deliv:
        s += f'<div class="deliv{" amber" if amber else ""}">{esc(deliv)}</div>'
    return s
tmf_steps = [
    (1,"TMF 规划",[cell("批准计划","TMF 管理与归档计划表",True),cell("提供结构建议"),cell("I"),cell("I"),cell("I"),cell("复核口径"),cell("编制计划","TMF 管理与归档计划表")]),
    (2,"目录与清单建立",[cell("审核"),cell("建立清单","TMF 文件清单与目录主表",True),cell("参与核对"),cell("I"),cell("I"),cell("C"),cell("I")]),
    (3,"系统权限与培训",[cell("I"),cell("授权登记","eTMF 系统权限与培训记录",True),cell("接受培训"),cell("I"),cell("I"),cell("复核权限"),cell("I")]),
    (4,"文件生成与移交",[cell("I"),cell("C"),cell("接收登记","文件生成与移交登记表"),cell("C 督促"),cell("生成移交","文件生成与移交登记表",True),cell("I"),cell("签署","文件生成与移交登记表")]),
    (5,"归档与命名",[cell("I"),cell("A 复核"),cell("归档核对","文件归档登记与命名核对表",True),cell("I"),cell("提交","文件归档登记与命名核对表"),cell("C"),cell("I")]),
    (6,"及时性台账",[cell("I"),cell("维护台账","文件归档及时性台账",True),cell("C"),cell("I"),cell("I"),cell("C"),cell("I")]),
    (7,"质量核查 QC",[cell("I"),cell("C"),cell("C"),cell("I"),cell("I"),cell("核查","TMF 文件质量核查（QC）记录",True),cell("I")]),
    (8,"缺失文件跟进",[cell("I"),cell("跟进","缺失文件跟进与关闭台账",True),cell("C"),cell("督促补齐","缺失文件跟进与关闭台账"),cell("补齐"),cell("I"),cell("I")]),
    (9,"更正与版本控制",[cell("审批"),cell("执行","文件更正与版本控制审批表",True),cell("C"),cell("I"),cell("I"),cell("C"),cell("I")]),
    (10,"定期审阅",[cell("阅知"),cell("C"),cell("I"),cell("C"),cell("I"),cell("审核","TMF 定期审阅报告"),cell("编制","TMF 定期审阅报告")]),
    (11,"完整性确认",[cell("批准","试验结束 TMF 完整性确认表",True),cell("执行","试验结束 TMF 完整性确认表"),cell("C"),cell("C"),cell("I"),cell("复核","试验结束 TMF 完整性确认表"),cell("I")]),
    (12,"归档移交与保存",[cell("批准移交","TMF 归档移交与保存登记单",True),cell("执行","TMF 归档移交与保存登记单"),cell("R"),cell("I"),cell("I"),cell("C"),cell("I")]),
]
tmf_decision = {"after":10,"html":'''<div class="decision"><div class="dbox">◆ 完整性放行判定：缺失清零 / 签署齐全 / 版本受控 / 电子审计轨迹完整？</div>
<div class="dbranch"><span class="yes">是 → 步骤 12 归档移交与长期保存</span><span class="no">否 → 缺失登记，TMF 管理员 1 个工作日内升级，不得判完整</span></div></div>'''}
tmf_legend = [("#dbeafe","交付物"),("#fef3c7","关键路径交付物"),("#eef2ff","流程步骤"),("#fef2f2","决策/放行点"),("#6b7280","R=负责 C=核查 A=复核 I=知悉")]
tmf_note = "步骤 11 完整性确认后进入放行判定：缺失未清零、签署缺失、版本未受控、轨迹不完整均不得判为完整；任一关键缺陷当日升级。交付物命名与本规程角色—交付物映射表及附录 A 一一对应。法规依据：ICH E6(R3) §5、现行 GCP、21 CFR Part 11。"
(W/"flow_tmf.html").write_text(render("临床试验主文件（TMF）管理流程图","CLINICAL OPERATIONS · TMF MANAGEMENT",tmf_w,tmf_roles,tmf_steps,tmf_legend,tmf_note,"TMF 完整，进入归档移交与长期保存",tmf_decision),encoding="utf-8")

print("generated flow_tmf.html")
