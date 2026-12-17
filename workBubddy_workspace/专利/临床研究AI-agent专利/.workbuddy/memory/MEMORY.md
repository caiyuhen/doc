
## 项目约定：专利文档生成流程
- build_patent.py（python-docx：说明书/权利要求书/摘要/说明书附图）；gen_figures.py（Pillow 绘制附图）。
- 依赖隔离：pip install --target <工作区>/.pylibs python-docx Pillow；运行设 PYTHONPATH=.pylibs。中文字体 C:/Windows/Fonts/msyh.ttc。
- 结构：说明书(技术领域/背景技术/发明内容/附图说明/具体实施方式)+说明书附图+权利要求书(10项)+说明书摘要。
- 术语：DGP 已统一改为 DCP（数据管控计划）。

## 项目约定：专利文档生成流程
- build_patent.py（python-docx：说明书/权利要求书/摘要/说明书附图）；gen_figures.py（Pillow 绘制附图）。
- 依赖隔离：pip install --target <工作区>/.pylibs python-docx Pillow；运行设 PYTHONPATH=.pylibs。中文字体 C:/Windows/Fonts/msyh.ttc。
- 结构：说明书(技术领域/背景技术/发明内容/附图说明/具体实施方式)+说明书附图+权利要求书(10项)+说明书摘要。
- 术语：DGP 已统一改为 DCP（数据管控计划）。
- 附图两版：彩色示意图 figures/（gen_figures.py）；正式受理用纯黑白线条图 figures_bw/（gen_figures_bw.py：白底黑线、元件右上角编号 100/110…、底部参考标记说明）。
- build_patent.py 支持环境变量 PATENT_FIGDIR / PATENT_FIGSFX / PATENT_OUT 复用产出多版本 docx。
