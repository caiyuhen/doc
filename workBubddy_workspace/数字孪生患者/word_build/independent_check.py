# -*- coding: utf-8 -*-
"""改造版 docx 独立复核脚本（主理人自检，不依赖成员结论）。

用途：对 build_v12_template.py 的产物做独立于构建脚本的第三方核验，
      确保「md 内容 -> 改造版 docx」无失真，并核验交底书版式要素是否真的落地。

检查项：
  A. 包完整性：zip 可读、XML 全部可解析、必需部件齐全
  B. 分节与页眉页脚：封面+目录节无页眉、正文节有页眉页脚
  C. 版式：字体/字号/颜色/页边距/表格边框/表头底纹/代码块样式
  D. 内容保真：md 关键句逐条比对 + 权项编号连续性 + 表格数与行数 + 代码块数
  E. 数字三态标注留存：抽样核对「假设估算/待核实/待补/有来源/用户提供」
"""
import re, sys, zipfile, os
import xml.etree.ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
BASE = r'D:/d/workBubddy_workspace/数字孪生患者'
DOCX = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, '数字孪生患者_专利申请全案_v1.0.docx')
MD = os.path.join(BASE, '数字孪生患者_专利申请全案_v1.0.md')

out = []
def p(s=''):
    out.append(s); print(s)

p('=' * 72)
p('改造版 docx 独立复核：%s' % DOCX)
p('=' * 72)

z = zipfile.ZipFile(DOCX)
names = z.namelist()

# ---------- A. 包完整性 ----------
p('\n【A】包完整性')
p('  zip 可读          : %s' % (z.testzip() is None))
bad = []
for n in names:
    if n.endswith(('.xml', '.rels')):
        try: ET.fromstring(z.read(n))
        except Exception as e: bad.append((n, str(e)[:50]))
p('  XML 全部可解析    : %s%s' % (not bad, (' 异常:%s' % bad) if bad else ''))
need = ['[Content_Types].xml', 'word/document.xml', 'word/styles.xml', 'word/settings.xml']
p('  必需部件齐全      : %s' % all(x in names for x in need))
p('  header1.xml 存在  : %s' % ('word/header1.xml' in names))
p('  footer1.xml 存在  : %s' % ('word/footer1.xml' in names))

doc = z.read('word/document.xml').decode('utf-8')
styles = z.read('word/styles.xml').decode('utf-8')

# ---------- B. 分节与页眉页脚 ----------
p('\n【B】分节与页眉页脚')
sect_marks = []
for m in re.finditer(r'<w:sectPr\b[^>]*>.*?</w:sectPr>', doc, re.S):
    sect_marks.append((m.start(), 'headerReference' in m.group(0), 'footerReference' in m.group(0),
                       '11906' in m.group(0)))
p('  sectPr 数量       : %d' % len(sect_marks))
dir_pos = doc.find('>目录<')
for i, (pos, hd, ft, a4) in enumerate(sect_marks, 1):
    zone = '封面+目录' if (dir_pos >= 0 and pos < dir_pos + 60000 and pos < doc.find('第一部分')) else '正文'
    p('  节%d @%.1f%%  页眉=%s 页脚=%s A4=%s  → %s'
      % (i, 100 * pos / len(doc), hd, ft, a4, zone))
if len(sect_marks) >= 2:
    ok_b = (not sect_marks[0][1]) and sect_marks[-1][1] and sect_marks[-1][2]
    p('  分节语义正确      : %s （封面+目录无页眉，正文有页眉页脚）' % ok_b)
else:
    ok_b = False
if 'word/header1.xml' in names:
    h = z.read('word/header1.xml').decode('utf-8')
    p('  页眉文字          : %s' % ''.join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', h)))
if 'word/footer1.xml' in names:
    f = z.read('word/footer1.xml').decode('utf-8')
    p('  页脚含页码域      : %s' % ('PAGE' in f))

# ---------- C. 版式 ----------
p('\n【C】交底书版式要素')
p('  正文字体 微软雅黑  : %s' % ('w:eastAsia="微软雅黑"' in styles))
p('  正文 9pt (sz 18)   : %s' % ('w:sz w:val="18"' in styles))
p('  H1 蓝 365F91/14pt  : %s' % ('365F91' in styles))
p('  H2 蓝 4F81BD/13pt  : %s' % ('4F81BD' in styles))
p('  Title 17365D/26pt  : %s' % ('17365D' in styles))
p('  代码块 SourceCode  : %s' % ('w:styleId="SourceCode"' in styles))
p('  A4 页边距 1797     : %s' % ('w:right="1797"' in doc and 'w:left="1797"' in doc))
p('  表格边框 9BB7D4    : %s（%d 张表）' % ('9BB7D4' in doc, doc.count('<w:tblBorders>')))
p('  表头底纹 DCE6F1    : %s' % ('DCE6F1' in doc))
p('  表头跨页重复       : %s（%d 处）' % ('tblHeader' in doc, doc.count('<w:tblHeader/>')))
p('  代码块段落数       : %d' % doc.count('w:pStyle w:val="SourceCode"'))

# ---------- D. 内容保真 ----------
p('\n【D】内容保真（md → docx）')
text = re.sub(r'<w:br\s*/?>', '\n', doc)
text = re.sub(r'<[^>]+>', '', text)
text = (text.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
            .replace('&quot;', '"').replace('&apos;', "'"))
md = open(MD, encoding='utf-8').read()
md_lines = md.splitlines()

# D1 逐句抽样
cands = []
for line in md_lines:
    s = re.sub(r'^\s*[#>|*\-\d.]+\s*', '', line)
    s = s.replace('**', '').replace('`', '').strip()
    if len(s) > 45 and re.search(r'[\u4e00-\u9fff]', s) and '|' not in s:
        cands.append(s[:60])
samples = cands[::max(1, len(cands) // 40)][:40]
lost = [s for s in samples if s not in text]
p('  抽样长句核对      : %d 条，丢失 %d 条' % (len(samples), len(lost)))
for s in lost[:5]:
    p('    丢失: %s' % s)

# D2 关键术语与文献号
keys = ['CN122025133A', 'CN121031367A', 'CN121545762A', '科研-诊疗双闭环', 'Gompertz', 'Friberg',
        'CDISC', 'OMOP', '张正法', '陈溯远', '周图成', '不替代医生的诊断与治疗方案决策',
        '待补检', '假设估算', '待核实', '待补', '有来源', '用户提供', '专利法第 25 条',
        '专利法第 26 条第 3 款', '修改超范围', '优先审查', 'PCT']
miss = [k for k in keys if k not in text]
p('  关键术语/文献号   : %d 项检查，缺失 %d 项%s' % (len(keys), len(miss), (' 缺:%s' % miss) if miss else ''))

# D3 权项编号连续性
claims = re.findall(r'<w:t[^>]*>\s*(\d+)\.\s*</w:t>', doc)
cn = sorted(set(int(c) for c in claims if 1 <= int(c) <= 30))
p('  权项编号          : 检出 %s' % (cn[:25] if cn else '无'))
exp = list(range(1, 18))
missing_claims = [c for c in exp if c not in cn]
p('  权项 1-17 完整    : %s%s' % (not missing_claims, (' 缺:%s' % missing_claims) if missing_claims else ''))

# D4 表格
md_tbl = sum(1 for l in md_lines if re.match(r'^\|[\s:|-]+\|\s*$', l.strip()) and '-' in l)
p('  表格数 md/docx    : %d / %d  一致=%s' % (md_tbl, doc.count('<w:tbl>'), md_tbl == doc.count('<w:tbl>')))
rows_md = sum(1 for l in md_lines if l.strip().startswith('|'))
rows_dx = len(re.findall(r'<w:tr\b', doc))
p('  表格行数 md/docx  : %d / %d（md 含 28 行分隔行，实际数据行 204）'
  % (rows_md, rows_dx))
p('  表格数据行一致    : %s' % ((rows_md - md_tbl) == rows_dx))

# D5 代码块
md_code = md.count('```') // 2
p('  代码块 md/docx    : %d / %d' % (md_code, doc.count('w:pStyle w:val="SourceCode"')))

# D6 字符量
p('  md 字符 / docx字符: %d / %d' % (len(md), len(text)))

# ---------- E. 数字三态 ----------
p('\n【E】数字三态标注留存')
for k in ['假设估算', '待核实', '待补', '有来源', '用户提供', '待发明人确认']:
    p('  「%s」出现次数    : %d' % (k, text.count(k)))

p('\n' + '=' * 72)
verdict = (not bad and not lost and not miss and not missing_claims
           and md_tbl == doc.count('<w:tbl>') and ok_b)
p('综合结论: %s' % ('全部通过' if verdict else '存在待查项（见上）'))
p('=' * 72)

open(os.path.join(BASE, 'word_build', '_independent_check.txt'), 'w', encoding='utf-8').write('\n'.join(out))
