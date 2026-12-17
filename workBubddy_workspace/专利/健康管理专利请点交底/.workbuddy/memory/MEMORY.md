# 项目长期记忆 — 健康管理专利

## 本项目概况
- 目标：为"基于大语言模型的患者院外智能健康管理方法及系统"（乳腺癌院外管理流程）申请发明专利。
- 核心流程资产：用户提供 Visio 流程图（多源采集→有效期→服务包→大模型计划→任务推送→设备/人工执行→两级预警→七维评估闭环）。
- 已交付：技术交底书 docx（output/20260909-健康交底书-001/stage3/），含 5 项待发明人确认事项与 10 项从属权利要求建议。

## 环境经验（可复用）
- 本机运行 venv 内 Python 子解释器会静默崩溃（0xC0000409）：uv 托管 3.12 与自建 venv 均受影响；**必须先把基础解释器所在目录加入 PATH** 再调用 venv 的 python.exe（DLL 查找问题）。
- tencent-docx 插件 html-to-docx 转换可用环境：`PATH=<managed-python目录> + venv: C:\Users\Administrator\.workbuddy\binaries\python\envs\html-to-docx + PYTHONPATH=<plugin_root>/skills/html-to-docx/scripts`，命令 `python -m html_to_docx convert in.html -o out.docx`。**插件版本会变更**（已从 5.5.3 → 5.6.2 → 0.3.0，旧目录被清理），先 ls `cache/workbuddy-builtin/tencent-docx/` 确认最新版本再拼路径；0.3.0 为 `html_to_docx` 包（`-m html_to_docx` 仍可用，含 `__main__.py`）。
- 隔离 venv 的 pip 索引受限（matplotlib 报 from versions: none 无法安装）；画中文流程图用 **Pillow + simhei.ttf** 自绘（脚本见 working/draw_flowcharts.py），行距须 ≥ 字号像素×1.5。
- Bash 工具在本机所有命令的外层退出码恒为 -1073740791，与实际成败无关；以 stdout 内容为准判断。

## 用户偏好补充
- 专利文档交付偏好 docx 格式；文档结构化、结论先行、附待确认清单。

## 后续线索
- 交底书备注第 5 项：正式申请前做专利查新（可用 OpenBoost 专利检索：AI 随访/慢病管理平台/可穿戴监测预警）。
