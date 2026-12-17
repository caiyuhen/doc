# -*- coding: utf-8 -*-
"""生成 SSU 与入组两张图形化流程图 HTML（泳道+决策分支），供 Chrome 截图后嵌入 SOP。"""
from pathlib import Path

W = Path(r"D:\d\workBubddy_workspace\CRO\output\20261130-ssu-enrollment-sop\working")

CSS = r"""
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Microsoft YaHei","微软雅黑",sans-serif; background:#ffffff; color:#1f2937; }
.canvas { width: 1320px; padding: 34px 40px 40px; background:#fff; }
.hd { display:flex; align-items:center; justify-content:space-between; border-bottom:4px solid #1e3a8a; padding-bottom:16px; margin-bottom:8px; }
.hd-l .kicker { font-size:13px; letter-spacing:2px; color:#2563eb; font-weight:700; }
.hd-l h1 { font-size:30px; color:#1e3a8a; margin-top:6px; }
.hd-r { text-align:right; font-size:12px; color:#6b7280; line-height:1.7; }
.hd-r b { color:#374151; }
.sub { font-size:13px; color:#6b7280; margin:12px 0 20px; line-height:1.6; }
.legend { display:flex; gap:18px; font-size:12px; color:#4b5563; margin-bottom:20px; flex-wrap:wrap; }
.legend span { display:inline-flex; align-items:center; gap:6px; }
.dot { width:12px; height:12px; border-radius:3px; display:inline-block; }

/* swimlane grid */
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
    # roles: list of role names (excluding step column)
    head = ''.join(f'<div class="role step-col" style="flex:0 0 {col_widths[0]}px">步骤</div>') if col_widths[0] else ''
    # grid template columns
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
<div class="hd-r">文件编号：<b>〔填写〕</b>　版本：<b>V1.0</b><br>流程责任人：<b>〔PM / PI〕</b>　受控状态：<b>受控</b></div></div>
<div class="sub">读法：每行为一个流程步骤，每列为一个角色泳道；单元格内为该角色在本步骤的动作与产出。带框标签为对应交付物模板名称，与 SOP 第 5 节及附录 A 一致。</div>
<div class="legend">{legend_html}</div>
<div class="flow">{head_html}{''.join(rows_html)}</div>
<div class="foot"><span>流程终点</span><span class="term">{esc(term)}</span></div>
<div class="note">{note}</div>
</div></body></html>'''
    return html

# ---------- SSU ----------
ssu_roles = ["PM", "CRA", "SSU 专员", "CRC", "PI", "申办方/法务", "文档管理员"]
ssu_w = [120, 156, 156, 170, 156, 156, 176, 176]
def cell(act, deliv=None, amber=False):
    s = f'<div class="act">{act}</div>'
    if deliv:
        s += f'<div class="deliv{" amber" if amber else ""}">{esc(deliv)}</div>'
    return s
ssu_steps = [
    (1,"中心筛选与调研",[cell("批准启动评估 → 立项决策"),cell("实地/电话调研"),cell("汇总中心信息", "中心可行性调研表"),cell("提供中心流程信息"),cell("评估承接意向与病源"),cell("确认预算与资质"),cell("归档调研件")]),
    (2,"机构立项",[cell("跟踪里程碑"),cell("协助材料准备"),cell("逐件核对并递交","机构立项资料递交清单"),cell("协助收集资质与签章"),cell("签署立项文件"),cell("提供资质证明"),cell("登记递交回执")]),
    (3,"伦理审查",[cell("跟踪上会排期"),cell("协助伦理意见回复"),cell("核对并递交","伦理递交资料核对清单"),cell("协助递交与跟进"),cell("确认 ICF 与方案版本"),cell("提供伦理资料"),cell("归档伦理批件")]),
    (4,"合同签署",[cell("审批谈判要点","合同谈判与签署进度表",True),cell("协助费用收集"),cell("起草与流转","合同谈判与签署进度表"),cell("确认 CRC 协议"),cell("确认研究者费"),cell("法务审核并签署"),cell("归档签署版合同")]),
    (5,"遗传办申报",[cell("确认申报路径"),cell("—"),cell("核对材料并递交","人类遗传资源申报材料清单"),cell("协助承诺书盖章"),cell("知悉"),cell("合规确认并出具文件"),cell("归档申报凭证")]),
    (6,"启动前准备",[cell("跟踪准备进度"),cell("核查准备到位","中心启动前准备核查表"),cell("协调物资与药品"),cell("落实账号/减免/首款"),cell("确认设备与人员资质"),cell("首款支付"),cell("归档资质文件")]),
    (7,"SIV 启动访视",[cell("出席/授权"),cell("主持 SIV","启动访视(SIV)执行核查表"),cell("协助会务"),cell("安排会议与签到"),cell("主持并签署授权"),cell("知悉"),cell("收集签署件")]),
    (8,"启动确认",[cell("批准启动 → 关闭 SSU"),cell("关闭遗留项"),cell("—"),cell("回填系统状态"),cell("确认可入组"),cell("知悉"),cell("登记里程碑","SSU关键里程碑与文档交付台账")]),
]
ssu_decision = {"after":7,"html":'''<div class="decision"><div class="dbox">◆ 启动放行判定：伦理批件 / 合同 / 遗传办 / 首款 / 授权 是否齐备？</div>
<div class="dbranch"><span class="yes">是 → 关闭 SSU，进入受试者入组流程</span><span class="no">否 → 遗留项登记，PM 1 个工作日内升级，不得放行入组</span></div></div>'''}
ssu_legend = [("#dbeafe","交付物"),("#fef3c7","关键路径交付物"),("#eef2ff","流程步骤"),("#fef2f2","决策/放行点")]
ssu_note = "任一环节阻塞由 PM 在 1 个工作日内升级；交付物命名与本规程角色—交付物映射表一一对应。步骤 8 放行后方可进入受试者入组流程。"
(W/"flow_ssu.html").write_text(render("SSU 中心启动流程图","CLINICAL OPERATIONS · STUDY START-UP",ssu_w,ssu_roles,ssu_steps,ssu_legend,ssu_note,"进入受试者入组流程",ssu_decision),encoding="utf-8")

# ---------- Enrollment ----------
en_roles = ["PI", "Sub-I", "CRC / 招募", "CRA", "申办方/统计", "DM"]
en_w = [120, 180, 180, 200, 180, 180, 180]
en_steps = [
    (1,"受试者预筛",[cell("知悉"),cell("—"),cell("初筛与登记","受试者预筛登记表"),cell("—"),cell("—"),cell("—")]),
    (2,"知情同意",[cell("告知并签署","知情同意过程记录表",True),cell("经授权告知并签署"),cell("安排会面与见证"),cell("I 核查"),cell("—"),cell("—")]),
    (3,"筛选期检查",[cell("确认检查项目"),cell("执行检查"),cell("协调检查与结果回写","筛选期检查执行核对表"),cell("C 核查"),cell("—"),cell("—")]),
    (4,"入排标准判定",[cell("逐条判定并签署","入排标准判定表",True),cell("提供检查依据"),cell("汇总资料供判定"),cell("C 核查"),cell("I 知悉"),cell("—")]),
    (5,"入组确认",[cell("签署入组结论"),cell("知悉"),cell("回填系统与登记"),cell("C 核查"),cell("I 知悉"),cell("—")]),
    (6,"随机化",[cell("确认分层因素"),cell("—"),cell("提交申请并登记","随机化申请与确认表"),cell("C 核查"),cell("执行随机化并回执"),cell("—")]),
    (7,"基线数据采集",[cell("审核基线"),cell("采集基线数据"),cell("录入与核对"),cell("C 核查"),cell("I 知悉"),cell("核查","入组关键数据核查表")]),
    (8,"入组监查核查",[cell("配合核查"),cell("配合核查"),cell("提供源文件"),cell("源文件核查","入组资格监查核查表"),cell("I 知悉"),cell("C 核查")]),
    (9,"进度台账维护",[cell("I"),cell("I"),cell("登记入组与失败","入组进度与筛选失败台账"),cell("复核并维护"),cell("I"),cell("I")]),
]
en_decision = {"after":3,"html":'''<div class="decision"><div class="dbox">◆ 入排标准判定：全部符合？</div>
<div class="dbranch"><span class="yes">是 → 继续步骤 5 入组确认</span><span class="no">否 → 进入筛选失败流程，CRC 登记原因，不进入后续步骤</span></div></div>'''}
en_legend = [("#dbeafe","交付物"),("#fef3c7","关键前置/关键数据交付物"),("#eef2ff","流程步骤"),("#fef2f2","决策/判定点"),("#6b7280","R=负责 C=核查 I=知悉")]
en_note = "步骤 2 知情同意为强制前置：未完成签署不得进入筛选检查；步骤 4 判定为「否」的受试者进入筛选失败流程。任一关键偏差须当日升级。"
(W/"flow_enroll.html").write_text(render("受试者入组流程图","CLINICAL OPERATIONS · ENROLLMENT",en_w,en_roles,en_steps,en_legend,en_note,"完成入组，进入治疗与随访",en_decision),encoding="utf-8")

print("generated flow_ssu.html & flow_enroll.html")
