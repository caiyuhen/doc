# -*- coding: utf-8 -*-
"""§2 权利要求结构完整性 + §3 表格 + §4 代码块 + §5 段落结构"""
import _verify_lib as V
import re, json, sys
sys.stdout.reconfigure(encoding='utf-8')

MDL = V.MD_LINES

def strip_md(t):
    t = re.sub(r'^#{1,6}\s*', '', t)
    t = re.sub(r'^\*\*(.+?)\*\*', r'\1', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'\1', t)
    t = re.sub(r'`([^`]*)`', r'\1', t)
    t = re.sub(r'^[-*]\s+', '', t)
    t = re.sub(r'^\d+\.\s+', '', t)
    return t.strip()

# ============================================================
# §2 权利要求结构
# ============================================================
print('=' * 88)
print('§2 权利要求结构完整性核对')
print('=' * 88)

# md 侧权项
md_claims = []
for ln in range(len(MDL)):
    m = re.match(r'^\*\*(\d+)\.\*\*\s*(.+)$', MDL[ln])
    if m:
        md_claims.append((int(m.group(1)), ln + 1, m.group(2)))

print('\n[2.1] md 权项清单')
for n, ln, txt in md_claims:
    kind = '独立' if re.search(r'其特征在于，', txt) and re.match(r'^(一种|一种计算机)', txt) and '根据权利要求' not in txt[:12] else '从属'
    print('   权%-3d md:%-5d %-6s %s' % (n, ln, kind, txt[:58]))
nums = [n for n, _, _ in md_claims]
print('   md 权项数=%d 编号=%s 连续=%s 无重复=%s' % (
    len(nums), nums, nums == list(range(1, len(nums) + 1)), len(set(nums)) == len(nums)))

# docx 侧权项
doc_claims = []
for i, t, st in V.PT:
    m = re.match(r'^(\d+)\.\s*(一种|根据权利要求)', t)
    if m and ('其特征在于' in t or '其特征是' in t):
        doc_claims.append((int(m.group(1)), i, t))
print('\n[2.2] docx 权项清单')
for n, i, t in doc_claims:
    print('   权%-3d 段%-4d %s' % (n, i, t[:64]))
dnums = [n for n, _, _ in doc_claims]
print('   docx 权项数=%d 编号=%s 连续=%s 无重复=%s' % (
    len(dnums), dnums, dnums == list(range(1, len(dnums) + 1)), len(set(dnums)) == len(dnums)))

md_nums = set(nums); doc_nums = set(dnums)
print('\n[2.3] 缺项/多出/串号')
print('   md 有 docx 无: %s' % sorted(md_nums - doc_nums))
print('   docx 有 md 无: %s' % sorted(doc_nums - md_nums))

# 逐项全文比对
print('\n[2.4] 17 项权项正文逐字比对（md 原文 vs docx 段落）')
mismatch = []
for n, ln, mt in md_claims:
    key = re.match(r'^\*\*\d+\.\*\*\s*', MDL[ln - 1])
    mdtxt = strip_md(MDL[ln - 1])
    # docx 中以 "n. " 开头且包含特征引导句的段
    cands = [(i, t) for n2, i, t in doc_claims if t.startswith('%d. ' % n)]
    if not cands:
        mismatch.append((n, ln, 'DOCX 未找到权 %d' % n, '')); continue
    ok = False; detail = ''
    for i, dt in cands:
        dn = strip_md(dt)
        if V.norm(dn).startswith(V.norm(mdtxt)[:60]):
            # 全文包含比对
            if V.norm(mdtxt) in V.norm(dt):
                ok = True; detail = '段%d 全文命中(%d字)' % (i, len(mdtxt)); break
            else:
                # 找最长公共前缀
                a = V.norm(mdtxt); b = V.norm(dt)
                lo = 0
                for k in range(1, min(len(a), len(b)) + 1):
                    if a[:k] == b[:k]: lo = k
                    else: break
                ok = False
                detail = '段%d 前缀匹配 %d/%d' % (i, lo, len(a))
    if not ok:
        mismatch.append((n, ln, detail, mdtxt))
    print('   权%-3d %s' % (n, 'OK  ' + detail if ok else 'DIFF ' + detail))
print('   权项正文不一致数: %d' % len(mismatch))
for n, ln, d, t in mismatch:
    print('     权%d md:%d %s | %s' % (n, ln, d, t[:80]))

# 引导句 / 引用关系
print('\n[2.5] 引导句与引用关系核对')
for n, ln, mt in md_claims:
    has_guide = '其特征在于' in mt
    refm = re.search(r'根据权利要求(\d+)', mt)
    ref = int(refm.group(1)) if refm else None
    dt = next((t for n2, i, t in doc_claims if t.startswith('%d. ' % n)), '')
    d_guide = '其特征在于' in dt
    d_refm = re.search(r'根据权利要求(\d+)', dt)
    d_ref = int(d_refm.group(1)) if d_refm else None
    flag = ''
    if has_guide != d_guide: flag += ' 引导句不一致!'
    if ref != d_ref: flag += ' 引用号不一致!'
    if ref is not None and ref not in md_nums: flag += ' 引用目标%d不存在!' % ref
    print('   权%-3d md[引导=%s,引用=%s] docx[引导=%s,引用=%s]%s' % (
        n, has_guide, ref, d_guide, d_ref, flag if flag else ' OK'))

# 独立权项技术特征完整性
print('\n[2.6] 三项独立权项技术特征完整性')
# 权1：6 步
cl1 = next((t for n, i, t in doc_claims if n == 1), '')
steps = re.findall(r'步骤S(\d)', cl1)
print('   权1  长度=%d 步骤S序列=%s (期望 1-6 各一次: %s)' % (
    len(cl1), steps, steps == ['1'] * 6))
for kw in ['EMR', 'EDC', 'CDISC', 'OMOP', 'LIS/PACS', '人口学特征', '基因组数据',
           '领域知识图谱', '机理模型', '再校准', '临床试验入组筛选', 'RWE', '科研-诊疗双闭环',
           '不替代医生的诊断与治疗方案决策']:
    print('      %-28s %s' % (kw, '有' if kw in cl1 else '★缺★'))
# 权8：6 模块
cl8 = next((t for n, i, t in doc_claims if n == 8), '')
print('   权8  长度=%d' % len(cl8))
for kw in ['（110）', '（120）', '（130）', '（140）', '（150）', '（160）',
           '术语映射与归一化', '语义推理', '一致性约束', '个体化参数校准', '院外数据实时接入',
           '临床试验入组筛选', '真实世界疗效数据 RWE', '不替代医生的诊断与治疗方案决策']:
    print('      %-28s %s' % (kw, '有' if kw in cl8 else '★缺★'))
# 权16：介质
cl16 = next((t for n, i, t in doc_claims if n == 16), '')
print('   权16 长度=%d' % len(cl16))
for kw in ['计算机可读存储介质', '计算机程序', '处理器执行', '权利要求1至7', '数字孪生患者']:
    print('      %-28s %s' % (kw, '有' if kw in cl16 else '★缺★'))

# 附图标记一致性
print('\n[2.7] 附图标记 100–163 一致性')
md_marks = set()
for ln in range(len(MDL)):
    for m in re.finditer(r'[（(](\d{3})[）)]', MDL[ln]):
        n = int(m.group(1))
        if 100 <= n <= 163:
            md_marks.add(n)
doc_marks = set()
for i, t, st in V.PT:
    for m in re.finditer(r'[（(](\d{3})[）)]', t):
        n = int(m.group(1))
        if 100 <= n <= 163:
            doc_marks.add(n)
for bi, b in enumerate(V.BLOCKS):
    if b[0] == 'tbl':
        for row in b[1]:
            for c in row:
                for m in re.finditer(r'[（(](\d{3})[）)]', c):
                    n = int(m.group(1))
                    if 100 <= n <= 163:
                        doc_marks.add(n)
print('   md 出现标记数=%d docx=%d' % (len(md_marks), len(doc_marks)))
print('   md 有 docx 无: %s' % sorted(md_marks - doc_marks))
print('   docx 有 md 无: %s' % sorted(doc_marks - md_marks))
print('   全部标记: %s' % sorted(md_marks))

# 附图标记体系节 vs 权项/说明书
print('\n[2.8] 附图标记体系三方锁定核对')
for bi, b in enumerate(V.BLOCKS):
    if b[0] == 'tbl':
        flat = ' '.join(' '.join(r) for r in b[1])
        if '数字孪生患者系统' in flat and '数据接入与标准化模块' in flat:
            print('   标记体系表 block=%d 行=%d' % (bi, len(b[1])))
            for ri, row in enumerate(b[1][:14]):
                print('      ', [c[:44] for c in row])
            break
