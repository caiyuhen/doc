# -*- coding: utf-8 -*-
"""
图1（系统总体架构）与图3（数字孪生体构建流程图）—— 摘要附图
严格按交底书 7.3 布局描述 + 7.5 标记白名单出图；黑白线条，无图名。
字号已放大：插页 14cm 宽时，最小字号 ≥1.6mm。
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _gen_core import Fig, export, report, OUT
from _rasterize import svg_to_png

# ================================================================ 图 1

def build_fig1():
    f = Fig(1, '数字孪生患者系统总体架构图', 1420, 1060)

    # 系统 100 外框：包住六层模块（100 = 数字孪生患者系统）
    f.box(140, 40, 1000, 980, '', marks=['100'])
    f.label(156, 52, '100 数字孪生患者系统', fs=18, bold=True, w=320, marks=['100'])

    # 六层堆叠矩形：110 / 120 / 130 / 140 / 150 / 160
    CX, CW = 250, 620
    b110 = f.box(CX, 120, CW, 175, '110 多源数据接入与标准化模块',
                 marks=['110', '111', '112', '113', '114', '115', '116'],
                 sub='111 EMR\n112 EDC\n113 院外随访\n114 可穿戴\n115 LIS/PACS\n116 术语映射与归一化单元',
                 fs=18, bold=True, sub_fs=17)
    b120 = f.box(CX, 320, CW, 52, '120 患者画像模块', marks=['120'], fs=18, bold=True)
    b130 = f.box(CX, 420, CW, 86, '130 知识图谱模块', marks=['130', '134', '135'],
                 sub='134 语义推理引擎\n135 一致性约束单元', fs=18, bold=True, sub_fs=17)
    b140 = f.box(CX, 556, CW, 150, '140 数字孪生体构建模块',
                 marks=['140', '141', '142', '143', '144'],
                 sub='141 机理模型骨架\n142 数据驱动校准子模型\n143 融合引擎\n144 状态更新器',
                 fs=18, bold=True, sub_fs=17)
    b150 = f.box(CX, 724, CW, 104, '150 动态校准闭环模块',
                 marks=['150', '151', '152', '153'],
                 sub='151 院外数据回流通道\n152 参数辨识器\n153 反馈推送单元',
                 fs=18, bold=True, sub_fs=17)
    b160 = f.box(CX, 878, CW, 116, '160 决策支持模块',
                 marks=['160', '161', '162', '163'],
                 sub='161 用药方案推演\n162 不良反应预警\n163 临床试验入组筛选单元',
                 fs=18, bold=True, sub_fs=17)

    # 层间竖向箭头（自上而下）
    f.edge(b110, b120, exit=(0.5, 1.0), entry=(0.5, 0.0))
    f.edge(b120, b130, exit=(0.5, 1.0), entry=(0.5, 0.0))
    f.edge(b130, b140, exit=(0.5, 1.0), entry=(0.5, 0.0))
    f.edge(b140, b150, exit=(0.5, 1.0), entry=(0.5, 0.0))
    f.edge(b150, b160, exit=(0.5, 1.0), entry=(0.5, 0.0))

    # 140 与 150 之间双向闭环箭头（右侧回路）
    f.edge(b150, b140, exit=(1.0, 0.35), entry=(1.0, 0.65),
           points=[(930, 760), (930, 630)])

    # 左侧：真实患者云形框 → 110
    cloud = f.box(20, 150, 130, 92, '真实患者', kind='cloud', fs=18, bold=True)
    f.edge(cloud, b110, exit=(1.0, 0.5), entry=(0.0, 0.5))
    f.label(18, 122, '真实患者侧', fs=18, bold=True, w=120)

    # 右侧：160 → 三条虚线箭头
    t1 = f.box(1190, 770, 200, 50, '临床诊疗端', fs=18)
    t2 = f.box(1190, 836, 200, 50, '研究端', fs=18)
    t3 = f.box(1190, 902, 200, 50, '临床试验', fs=18)
    f.edge(b160, t1, exit=(1.0, 0.20), entry=(0.0, 0.5), dashed=True)
    f.edge(b160, t2, exit=(1.0, 0.50), entry=(0.0, 0.5), dashed=True)
    f.edge(b160, t3, exit=(1.0, 0.80), entry=(0.0, 0.5), dashed=True)
    f.label(1186, 716, '孪生体侧/决策侧', fs=18, bold=True, w=220)
    return f


# ================================================================ 图 3

def build_fig3():
    f = Fig(3, '数字孪生体构建流程图', 1200, 820)

    # 模块 140 虚线外框（框即模块140，不另行编号）
    f.box(70, 80, 700, 600, '', marks=[], dashed=True)
    f.label(86, 92, '数字孪生体构建模块（140）', fs=18, bold=True, w=340, marks=['140'])

    # 框内四元件
    b141 = f.box(115, 170, 250, 85, '141 机理模型骨架', marks=['141'],
                 sub='Gompertz/Friberg 方程示意', fs=18, bold=True, sub_fs=14)
    b142 = f.box(115, 380, 250, 85, '142 数据驱动校准子模型', marks=['142'],
                 sub='粒子滤波/贝叶斯', fs=18, bold=True, sub_fs=14)
    b143 = f.box(390, 290, 180, 130, '143 融合引擎', marks=['143'],
                 kind='rhombus', fs=18, bold=True)
    b144 = f.box(590, 300, 140, 100, '144 状态更新器', marks=['144'], fs=18, bold=True)

    # 框外：130 知识图谱模块（约束与解释）；数字孪生患者（不编号）
    b130 = f.box(820, 140, 250, 85, '130 知识图谱模块', marks=['130'],
                 sub='约束与解释', fs=18, bold=True, sub_fs=14)
    out = f.box(820, 430, 250, 85, '数字孪生患者', marks=[], fs=18, bold=True)

    # 连接关系：141、142、130 → 143；143 → 144；144 → 数字孪生患者
    f.edge(b141, b143, exit=(1.0, 0.5), entry=(0.0, 0.30))
    f.edge(b142, b143, exit=(1.0, 0.5), entry=(0.0, 0.70))
    f.edge(b130, b143, exit=(0.0, 0.5), entry=(0.80, 0.15))
    f.edge(b143, b144, exit=(1.0, 0.5), entry=(0.0, 0.5))
    f.edge(b144, out, exit=(1.0, 0.5), entry=(0.0, 0.5))
    # 144 → 142 再校准回环
    f.edge(b144, b142, exit=(0.5, 1.0), entry=(0.5, 1.0),
           points=[(660, 600), (240, 600)])
    return f


if __name__ == '__main__':
    figs = [build_fig1(), build_fig3()]
    ok, rep = report(figs)
    print(rep)
    print()
    stems = {1: '附图_图1_数字孪生患者系统总体架构图', 3: '附图_图3_数字孪生体构建流程图'}
    for f in figs:
        d, s = export(f, stems[f.num])
        print('输出:', os.path.basename(d), '|', os.path.basename(s))
        png = os.path.splitext(s)[0] + '.png'
        if svg_to_png(s, png, scale=2):
            print('   PNG:', os.path.basename(png))
        else:
            print('   PNG 生成失败')
    print()
    print('标记核验:', '全部吻合' if ok else '有不吻合，需修')
