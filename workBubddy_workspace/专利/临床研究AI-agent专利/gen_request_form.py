# -*- coding: utf-8 -*-
"""生成《发明专利请求书》信息收集清单（docx），供填写后用于提交。
填写项以 [待填] 占位；标 * 为必填。"""
import os
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "filing_parts", "发明专利请求书_信息收集清单.docx")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

doc = Document()
doc.styles['Normal'].font.name = '宋体'
doc.styles['Normal'].font.size = Pt(11)

def H(t):
    p = doc.add_heading(t, level=1)
    return p

def row(label, placeholder="[待填]"):
    p = doc.add_paragraph()
    r = p.add_run(label + "：")
    r.bold = True
    p.add_run(placeholder)
    return p

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
tr = title.add_run("发明专利请求书 — 信息收集清单")
tr.bold = True
tr.font.size = Pt(16)

note = doc.add_paragraph()
note.add_run("说明：本清单用于收集提交《发明专利请求书》所需的全部信息。填写完成后，可据此在专利电子申请客户端（CPC）或专利电子申请网录入。标 * 为必填项；本案不涉及优先权、生物材料、核苷酸/氨基酸序列表，故未列。").italic = True

H("一、发明名称 *")
row("发明名称", "一种面向临床研究全流程的AI智能体辅助系统及方法（建议与说明书、权利要求书保持一致）")

H("二、申请人 *")
doc.add_paragraph("（申请人可为个人或单位；多个申请人用『及』连接。单位须填统一社会信用代码，个人填身份证号）")
row("申请人1 名称/姓名 *")
row("证件号（统一社会信用代码 / 身份证号）*")
row("申请人类型", "□ 个人   □ 企业   □ 事业单位/高校   □ 其他")
row("地址 *", "省 市 区 街道 门牌")
row("邮政编码 *")
row("国籍/注册地 *", "中国")
row("是否请求费用减缴", "□ 是（需另附费用减缴请求书及证明）   □ 否")

H("三、发明人 *")
doc.add_paragraph("（发明人必须是自然人，不填单位；每件最多可填若干人）")
row("发明人1 姓名 *")
row("身份证号 *")
row("国籍 *", "中国")
row("地址（可与申请人同）")
row("发明人2/3 …", "如有多个，依次补充")

H("四、联系人 / 代理机构")
row("联系人姓名")
row("联系电话")
row("电子邮箱")
doc.add_paragraph("如委托专利代理机构：")
row("代理机构名称")
row("代理机构代码")
row("专利代理师姓名")
row("代理师资格证号")

H("五、申请类型与附图 *")
row("申请类型", "□ 发明专利申请（本案）")
row("摘要附图指定", "图1（系统总体架构示意图）— 已随拆分文件生成 摘要附图.png")
row("请求实质审查", "□ 是（发明默认请求实审，可在申请时或申请后3年内提出）")

H("六、其他声明（本案适用项打勾）")
doc.add_paragraph("□ 说明书有附图（5 张，已拆分至 说明书附图.docx）")
doc.add_paragraph("□ 提前公开请求（可选，利于加快审查）")
doc.add_paragraph("□ 同日申请实用新型（可选策略，非必须）")

H("七、递交方式")
doc.add_paragraph("□ 专利电子申请网（https://cponline.cnipa.gov.cn）在线提交")
doc.add_paragraph("□ 专利电子申请客户端（CPC）提交")
doc.add_paragraph("□ 纸件递交（国家知识产权局受理大厅或代办处）")

doc.save(OUT)
print("已生成请求书信息清单:", OUT)
