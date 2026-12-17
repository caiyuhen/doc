#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
OMOP CDM concept_name -> concept_name_cn LLM 翻译脚本 - 后台运行版本

启动方式：
nohup python D:\d\sql\translate_concepts_bg.py > D:\d\sql\translate_bg.log 2>&1 &
"""

import sys
import os
sys.path.insert(0, os.getcwd())

# 直接导入脚本内容
with open(r'D:\d\sql\translate_concepts.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 修改 LOG_FILE 指向后台日志
code = code.replace(
    "LOG_FILE = r'D:\\d\\sql\\translate_progress.log'",
    "LOG_FILE = r'D:\\d\\sql\\Ddsqltranslate_bg.log'"
)

# 执行修改后的代码
exec(compile(code, 'translate_concepts.py', 'exec'))