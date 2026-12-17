# -*- coding: utf-8 -*-
"""缺失分类器：定位每个缺失片段在 docx 中的实际断点，判定是「真丢字」还是「引号/加粗/转义差异」"""
import _verify_lib as V
import json, re, difflib

rs = json.load(open('_verify_samples.json', encoding='utf-8'))
PLAIN_N = V.norm(V.PLAIN)

def smartmap(s):
    """把 md 的直角引号/中文引号统一到 docx 可能的形式，做多形态匹配"""
    forms = [s]
    # md 用的 "..." → 中文引号 “...”
    f2 = re.sub(r'"([^"]*)"', r'“\1”', s)
    forms.append(f2)
    # 去掉所有引号
    forms.append(re.sub(r'[""“”]', '', s))
    # 去掉所有 ** 与 *
    forms.append(s.replace('**', '').replace('*', ''))
    forms.append(re.sub(r'[""“”]', '', s.replace('**', '')))
    return forms

def locate(frag):
    """在 docx 中找最长匹配前缀，返回 (匹配长度, 最接近的段落序号, 该段文本)"""
    best = (0, -1, '')
    for f in smartmap(frag):
        nf = V.norm(f)
        if not nf: continue
        # 滑窗找最长公共前缀
        lo, hi = 1, len(nf)
        # 二分最大前缀长度
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if nf[:mid] in PLAIN_N:
                lo = mid
            else:
                hi = mid - 1
        if lo > best[0]:
            # 找到段落
            pi = -1; pt = ''
            for i, t, st in V.PT:
                if V.norm(nf[:lo]) and V.norm(nf[:lo]) in V.norm(t):
                    pi = i; pt = t; break
            if pi < 0:
                for i, t, st in V.PT:
                    if V.norm(nf[:lo][-30:]) and V.norm(nf[:lo][-30:]) in V.norm(t):
                        pi = i; pt = t; break
            best = (lo, pi, pt)
    return best

def norm_marks(s):
    """归一化：去引号、去加粗星号"""
    s = re.sub(r'[""“”]', '', s)
    s = s.replace('**', '')
    return s

cat = {'真丢字': [], '引号差异': [], '加粗标记': [], '空白/换行差异': [], 'md语法残留': []}
details = []
for r in rs:
    if r['hit']: continue
    frag = r['frag']
    lo, pi, pt = locate(frag)
    nf = V.norm(frag)
    # 分类
    kind = None
    if lo >= len(nf) - 2:
        kind = '引号差异'  # 匹配到几乎全部，差在引号/星号
    elif lo >= 0.6 * len(nf):
        kind = '部分丢失'
    else:
        kind = '真丢字'
    # 进一步：去引号后是否全文命中
    nq = V.norm(norm_marks(frag))
    full_nq = nq in PLAIN_N
    # 去所有空白后
    tight = re.sub(r'\s+', '', frag)
    full_tight = re.sub(r'\s+', '', V.PLAIN).find(tight[:60]) >= 0 if len(tight) > 60 else tight in re.sub(r'\s+', '', V.PLAIN)
    details.append(dict(tag=r['tag'], cat=r['cat'], mdline=r['mdline'], frag=frag,
                        prefix=lo, total=len(nf), para=pi,
                        full_nq=full_nq, kind=kind,
                        tail_docx=(pt[max(0, len(pt)-90):] if pt else ''),
                        head_docx=(pt[:90] if pt else '')))
    cat.setdefault(kind, []).append(r)

print('=' * 90)
print('缺失分类（%d 个缺失样本）' % len(details))
print('=' * 90)
from collections import Counter
print(Counter(d['kind'] for d in details))
print()
for d in details:
    print('[%s] %-6s %-24s md:%-5d 前缀匹配 %d/%d  段=%s' % (
        d['kind'], d['cat'], d['tag'], d['mdline'], d['prefix'], d['total'], d['para']))
    if d['kind'] in ('真丢字', '部分丢失'):
        print('    md片段尾部: ...%s' % d['frag'][-70:])
        print('    docx段尾  : ...%s' % d['tail_docx'])
    print()

json.dump(details, open('_verify_miss_detail.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
