# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

CN_SONG = '宋体'
CN_HEI = '黑体'

def set_run(run, size=10.5, bold=False, font=CN_SONG, color=None):
    run.font.name = font
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    rFonts.set(qn('w:eastAsia'), font)
    rFonts.set(qn('w:ascii'), font)
    rFonts.set(qn('w:hAnsi'), font)
    run.font.size = Pt(size)
    run.font.bold = bold
    if color is not None:
        run.font.color.rgb = color

def para(doc, text, size=10.5, bold=False, font=CN_SONG, align=None,
         space_after=6, space_before=0, line=1.5, indent=None, first_line=None, color=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = line
    if align is not None:
        p.alignment = align
    if indent is not None:
        p.paragraph_format.left_indent = Cm(indent)
    if first_line is not None:
        p.paragraph_format.first_line_indent = Cm(first_line)
    r = p.add_run(text)
    set_run(r, size=size, bold=bold, font=font, color=color)
    return p

def heading(doc, text, size=13, space_before=10):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.4
    r = p.add_run(text)
    set_run(r, size=size, bold=True, font=CN_HEI)
    return p

def article(doc, num_cn, title):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.4
    r = p.add_run('第%s条 %s' % (num_cn, title))
    set_run(r, size=11.5, bold=True, font=CN_HEI)
    return p

def sub(doc, text, size=10.5, bold=False, indent=0.75, first_line=0.0, space_after=3):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.left_indent = Cm(indent)
    if first_line:
        p.paragraph_format.first_line_indent = Cm(first_line)
    r = p.add_run(text)
    set_run(r, size=size, bold=bold)
    return p

def bullet(doc, text, indent=1.1):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.left_indent = Cm(indent)
    r = p.add_run(text)
    set_run(r, size=10.5)
    return p

def set_cell(cell, text, bold=False, size=9.5, align=None):
    cell.text = ''
    p = cell.paragraphs[0]
    if align is not None:
        p.alignment = align
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    set_run(r, size=size, bold=bold, font=CN_SONG)

def style_table_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement('w:' + edge)
        e.set(qn('w:val'), 'single')
        e.set(qn('w:sz'), '4')
        e.set(qn('w:space'), '0')
        e.set(qn('w:color'), '000000')
        borders.append(e)
    tblPr.append(borders)

doc = Document()

# default font
style = doc.styles['Normal']
style.font.name = CN_SONG
style.font.size = Pt(10.5)
rpr = style.element.get_or_add_rPr()
rf = rpr.find(qn('w:rFonts'))
if rf is None:
    rf = OxmlElement('w:rFonts')
    rpr.append(rf)
rf.set(qn('w:eastAsia'), CN_SONG)
rf.set(qn('w:ascii'), CN_SONG)
rf.set(qn('w:hAnsi'), CN_SONG)

# margins
for s in doc.sections:
    s.left_margin = Cm(2.5)
    s.right_margin = Cm(2.5)
    s.top_margin = Cm(2.5)
    s.bottom_margin = Cm(2.5)

# ---------- Title ----------
tp = doc.add_paragraph()
tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
tp.paragraph_format.space_after = Pt(2)
tr = tp.add_run('服务采购合同')
set_run(tr, size=18, bold=True, font=CN_HEI)

sp = doc.add_paragraph()
sp.alignment = WD_ALIGN_PARAGRAPH.CENTER
sp.paragraph_format.space_after = Pt(10)
sr = sp.add_run('（中心服务·项目管理·中心访视·项目文档管理）')
set_run(sr, size=10.5, bold=False, font=CN_SONG, color=RGBColor(0x55,0x55,0x55))

# meta line
para(doc, '合同编号：______________________    签订地点：______________________    签订日期：______年____月____日',
     size=10, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)

# ---------- Parties ----------
def party_block(label, role, name):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run('%s（%s）：%s' % (label, role, name))
    set_run(r, size=11, bold=True, font=CN_HEI)
    for line in ['法定代表人：______________________',
                 '注册地址：______________________',
                 '联系地址：______________________',
                 '联系人：______________________    联系电话：______________________']:
        sub(doc, line, indent=0, first_line=0)

party_block('甲方', '采购方', 'A公司')
party_block('乙方', '服务提供方', 'CRO公司')

# ---------- 鉴于 ----------
heading(doc, '鉴于', space_before=10)
sub(doc, '1. 甲方因临床试验项目需要，拟委托乙方提供中心服务、项目管理、中心访视及项目文档管理等专业服务；', indent=0, first_line=0)
sub(doc, '2. 乙方为具备相应资质与履约能力的合同研究组织（CRO），同意按照本合同约定向甲方提供上述服务。', indent=0, first_line=0)
sub(doc, '双方本着平等、自愿、诚实信用的原则，经友好协商，就服务采购事宜达成如下协议，以资共同遵守。', indent=0, first_line=0)

# ---------- Articles ----------
nums = ['一','二','三','四','五','六','七','八','九','十','十一','十二','十三','十四','十五']

article(doc, nums[0], '定义与解释')
sub(doc, '1.1 本合同下列用语含义如下：')
bullet(doc, '（1）“服务”：指本合同第二条约定、由乙方向甲方提供的全部专业服务。')
bullet(doc, '（2）“交付物”：指乙方按本合同约定应当向甲方提交的工作成果，包括但不限于各类报告、文档、记录及归档材料。')
bullet(doc, '（3）“项目”：指甲方委托乙方提供服务的临床试验相关项目。')
bullet(doc, '（4）“GCP”：指《药物临床试验质量管理规范》及届时适用的同类法规、规范。')
sub(doc, '1.2 本合同中“天”“日”均指日历日；未特别说明的，均指工作日。')

article(doc, nums[1], '服务内容与范围')
sub(doc, '2.1 乙方应按照本合同约定及甲方确认的实施方案，向甲方提供下列四大模块服务，并交付相应交付物：')
# table
table = doc.add_table(rows=1, cols=3)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
style_table_borders(table)
hdr = table.rows[0].cells
for c, t in zip(hdr, ['服务模块', '服务内容', '交付物']):
    set_cell(c, t, bold=True, size=10)
rows = [
    ('一、中心服务\n（SSU 中心调研）', '中心调研', '中心调研报告'),
    ('二、项目管理服务', '项目进度跟进；项目各方协调', '项目计划文档；项目风险控制报告；项目进度汇报文档'),
    ('三、中心访视服务\n— 启动访视', '启动访视', '签署完成的人员授权表；设施核查记录；启动培训签到表与培训记录'),
    ('三、中心访视服务\n— 常规监查访视、特殊访视', '常规监查访视、特殊访视', '访视结束后向申办方提交的书面监查报告'),
    ('三、中心访视服务\n— 关中心访视', '关中心访视', '药品返还回执；伦理/机构试验结束通知回执'),
    ('四、项目文档管理\n— 文档管理要求', '明确全项目文档管理标准，统一命名与版本标识规则', '受控文件清单；版本规则说明'),
    ('四、项目文档管理\n— 文档管理执行监管', '记录所有文档的流转、修改、审批全流程，确保操作可追溯', '完整电子文档归档包；纸质归档卷宗；文档留存台账'),
    ('四、项目文档管理\n— 文档管理执行', '覆盖项目全流程所有文件，分类编号便于快速检索调取', '文档索引目录；调取响应记录'),
]
for a, b, c in rows:
    cells = table.add_row().cells
    set_cell(cells[0], a, bold=True, size=9.5)
    set_cell(cells[1], b, size=9.5)
    set_cell(cells[2], c, size=9.5)
# column widths
for row in table.rows:
    row.cells[0].width = Cm(4.2)
    row.cells[1].width = Cm(6.0)
    row.cells[2].width = Cm(6.8)
sub(doc, '2.2 上述服务的具体内容、标准、进度及人员配置，由双方在实施方案或项目计划中另行确认，作为本合同履行依据。', space_after=4)

article(doc, nums[2], '服务标准与质量要求')
bullet(doc, '（1）乙方提供的服务应符合适用的法律法规、GCP 及行业通行标准。')
bullet(doc, '（2）乙方应指派具备相应资质与经验的人员执行服务，并保持核心团队稳定。')
bullet(doc, '（3）乙方交付的交付物应内容完整、数据真实、格式规范，满足甲方及监管机构的归档与核查要求。')
bullet(doc, '（4）乙方应建立并执行质量控制流程，确保服务过程与交付物可追溯、可审计。')

article(doc, nums[3], '双方权利与义务')
sub(doc, '4.1 甲方权利义务')
bullet(doc, '（1）甲方应向乙方提供履行服务所必需的资料、授权、场地及配合。')
bullet(doc, '（2）甲方有权对乙方的服务进度、质量进行监督和检查，并要求乙方整改。')
bullet(doc, '（3）甲方应按约定及时验收交付物并支付服务费用。')
sub(doc, '4.2 乙方权利义务')
bullet(doc, '（1）乙方应按约定的范围、标准与进度提供服务并交付交付物。')
bullet(doc, '（2）乙方应妥善保管甲方提供的资料与项目数据，未经批准不得用于本项目之外的目的。')
bullet(doc, '（3）乙方发现项目风险或异常时，应及时向甲方书面报告并提出处置建议。')
bullet(doc, '（4）乙方不得将本合同项下核心服务擅自转包；确需分包的，应经甲方书面同意。')

article(doc, nums[4], '项目交付与验收')
sub(doc, '5.1 乙方应按双方确认的进度节点向甲方交付相应交付物。')
sub(doc, '5.2 甲方应在收到交付物后______个工作日内完成验收；逾期未提出书面异议的，视为验收合格。')
sub(doc, '5.3 验收不合格的，乙方应在甲方通知后______个工作日内免费整改并重新提交，直至合格。')
sub(doc, '5.4 因乙方原因导致交付延误或整改超期的，按第十条违约责任处理。')

article(doc, nums[5], '服务费用与支付')
sub(doc, '6.1 本合同服务费用总额为人民币________________元（大写：________________元整）。各服务模块的分项报价详见附件一《服务项目及费用报价单》。')
sub(doc, '6.2 上述费用包含乙方为履行本合同所必需的人工、差旅、管理、税费及合理支出；除附件一另有约定外，甲方无需另行支付其他费用。')
sub(doc, '6.3 付款进度（具体金额以附件一为准）：')
bullet(doc, '（1）首付款：本合同生效且乙方开具合规发票后______个工作日内，支付合同总费用的______%；')
bullet(doc, '（2）进度款：按项目里程碑/阶段交付物验收合格后，支付对应阶段费用；')
bullet(doc, '（3）尾款：全部服务完成并经甲方验收合格后______个工作日内，支付剩余费用。')
sub(doc, '6.4 乙方应在每次付款前向甲方开具等额、合法、有效的增值税专用发票。')
sub(doc, '6.5 因甲方需求变更导致服务范围或工作量调整的，双方应签订书面补充协议并据此调整费用。')

article(doc, nums[6], '保密条款')
sub(doc, '7.1 双方对在履行本合同过程中知悉的对方及项目相关的商业秘密、技术信息、受试者数据等保密信息负有保密义务。')
sub(doc, '7.2 未经披露方书面同意，接收方不得向任何第三方披露保密信息；法律法规、监管机构或司法程序要求披露的除外，但接收方应及时通知披露方。')
sub(doc, '7.3 保密期限：自本合同生效之日起至合同终止后满三（3）年止；涉及受试者个人信息的，按《个人信息保护法》等适用数据保护法规执行。')
sub(doc, '7.4 乙方应采取合理技术与组织措施，确保项目数据的安全与保密，防止泄露、篡改或丢失。')

article(doc, nums[7], '知识产权')
sub(doc, '8.1 乙方为履行本合同而专门创作、生成并向甲方交付的交付物（含报告、文档、记录等），其知识产权及相关权益归甲方所有。')
sub(doc, '8.2 乙方在提供服务过程中使用的自有方法论、通用工具及背景知识产权仍归乙方所有，甲方仅在本项目范围内享有非独占使用权。')
sub(doc, '8.3 乙方保证其交付物不侵犯任何第三方的知识产权；如发生侵权纠纷，由乙方负责处理并承担由此给甲方造成的损失。')

article(doc, nums[8], '陈述与保证')
bullet(doc, '（1）双方均具有签订和履行本合同的合法资格与能力。')
bullet(doc, '（2）乙方保证其具备提供本合同服务所需的资质、许可及专业人员。')
bullet(doc, '（3）一方违反陈述与保证给另一方造成损失的，应承担赔偿责任。')

article(doc, nums[9], '违约责任')
sub(doc, '10.1 甲方未按约定支付费用的，每逾期一日应按逾期金额的万分之五向乙方支付违约金；逾期超过______日的，乙方有权暂停服务且不承担由此导致的交付延误责任。')
sub(doc, '10.2 乙方未按约定时间、标准交付服务或交付物不符合约定的，每逾期一日应按该部分对应费用的______%向甲方支付违约金；给甲方造成损失的，乙方应予赔偿。')
sub(doc, '10.3 任何一方违反保密或知识产权约定的，应赔偿守约方因此遭受的全部损失。')
sub(doc, '10.4 除本合同另有约定外，任何一方因违约向对方承担的赔偿责任总额不超过本合同服务费用总额；但故意或重大过失、违反保密或知识产权义务的除外。')
sub(doc, '10.5 因不可抗力或守约方过错导致的损失，违约方不承担责任。')

article(doc, nums[10], '不可抗力')
sub(doc, '11.1 不可抗力指不能预见、不能避免且不能克服的客观情况。因不可抗力致使一方不能履行合同的，受影响方应及时通知对方并提供证明，可部分或全部免除责任。')
sub(doc, '11.2 不可抗力影响消除后，双方应协商恢复履行；持续超过______日致使合同目的无法实现的，任何一方均有权解除合同。')

article(doc, nums[11], '争议解决')
sub(doc, '12.1 因本合同引起的或与本合同有关的任何争议，双方应首先友好协商解决。')
sub(doc, '12.2 协商不成的，任何一方均有权向甲方所在地有管辖权的人民法院提起诉讼。')
sub(doc, '12.3 本合同适用中华人民共和国法律（不含冲突规范）。')

article(doc, nums[12], '合同生效、期限与终止')
sub(doc, '13.1 本合同自双方法定代表人或授权代表签字并加盖公章（或合同专用章）之日起生效。')
sub(doc, '13.2 本合同服务期限自______年____月____日起至______年____月____日止（或服务至项目全部完成止）。')
sub(doc, '13.3 出现下列情形之一，一方可书面通知对方解除本合同：（一）对方根本违约经催告未在合理期限内改正；（二）对方破产、解散或丧失履约能力；（三）不可抗力致合同目的无法实现。')
sub(doc, '13.4 合同终止后，乙方应移交全部交付物与项目资料、返还甲方提供的物品与数据，并结清费用；保密与知识产权条款继续有效。')

article(doc, nums[13], '通知与送达')
sub(doc, '14.1 双方按本合同载明的联系地址送达通知；地址变更应提前______日书面通知对方。')
sub(doc, '14.2 通知以专人递交、快递或电子邮件发出，到达对方时视为送达。')

article(doc, nums[14], '其他约定')
bullet(doc, '（1）本合同一式______份，甲乙双方各执______份，具有同等法律效力。')
bullet(doc, '（2）本合同附件为本合同不可分割的组成部分，与本合同具有同等效力。')
bullet(doc, '（3）本合同未尽事宜，双方可另行签订书面补充协议；补充协议与本合同不一致的，以补充协议为准。')
bullet(doc, '（4）本合同任何条款被认定无效或不可执行的，不影响其他条款的效力。')
bullet(doc, '（5）本合同取代双方此前就同一事项达成的所有口头或书面约定。')

# ---------- Attachments ----------
heading(doc, '附件一  服务项目及费用报价单（模板，双方确认后填列）', space_before=10)
para(doc, '（由双方根据第二条服务模块及实际工作量填列各分项名称、内容、数量、单价、小计及合计，作为第六条费用依据。）',
     size=9.5, color=RGBColor(0x55,0x55,0x55))
heading(doc, '附件二  交付物清单与验收标准（建议）', space_before=6)
para(doc, '（建议将第二条所列交付物逐项细化为可验收的标准、格式、提交时限与责任主体，作为第五条验收依据。）',
     size=9.5, color=RGBColor(0x55,0x55,0x55))

# ---------- Signature ----------
doc.add_paragraph().paragraph_format.space_after = Pt(8)
heading(doc, '（以下无正文，为签署页）', space_before=12)
sig = doc.add_table(rows=2, cols=2)
style_table_borders(sig)
sig.rows[0].cells[0].text=''
sig.rows[0].cells[1].text=''
set_cell(sig.rows[0].cells[0], '甲方：A公司', bold=True, size=10.5)
set_cell(sig.rows[0].cells[1], '乙方：CRO公司', bold=True, size=10.5)
for c in ['（盖章）', '（盖章）']:
    pass
set_cell(sig.rows[1].cells[0], '授权代表（签字）：____________\n日期：______年____月____日', size=10)
set_cell(sig.rows[1].cells[1], '授权代表（签字）：____________\n日期：______年____月____日', size=10)

out = r'D:/d/workBubddy_workspace/法务/服务采购合同_A公司与CRO公司.docx'
doc.save(out)
print('SAVED:', out)
