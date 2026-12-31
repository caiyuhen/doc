#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""检查翻译脚本状态"""

import subprocess
import time
from datetime import datetime

# 1. 检查进程
print("=" * 60)
print("1. 检查 Python 进程...")
result = subprocess.run(['ps', 'aux'], capture_output=True, text=True)
has_process = False
for line in result.stdout.split('\n'):
    if 'translate_concepts.py' in line and 'grep' not in line:
        has_process = True
        print(f"   发现进程：{line.strip()}")

if not has_process:
    print("   ❌ 未发现 translate_concepts.py 进程")

# 2. 检查日志
print("\n" + "=" * 60)
print("2. 检查日志最后更新...")
try:
    with open('translate_progress.log', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        last_lines = lines[-5:] if len(lines) >= 5 else lines
        print("   最后 5 条日志:")
        for line in last_lines:
            print(f"   {line.strip()}")
        
        # 检查最后一条时间
        if last_lines:
            last_line = last_lines[-1].strip()
            # 解析时间戳 [YYYY-MM-DD HH:MM:SS]
            import re
            match = re.search(r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]', last_line)
            if match:
                last_time_str = match.group(1)
                last_time = datetime.strptime(last_time_str, '%Y-%m-%d %H:%M:%S')
                now = datetime.now()
                diff = (now - last_time).total_seconds()
                print(f"\n   最后更新时间：{last_time_str}")
                print(f"   距现在：{diff/60:.1f} 分钟")
                if diff > 900:  # 15 分钟
                    print("   ⚠️  日志超过 15 分钟未更新，脚本可能卡死")
                else:
                    print("   ✅ 日志正常更新")
except Exception as e:
    print(f"   无法读取日志：{e}")

# 3. 尝试查询数据库
print("\n" + "=" * 60)
print("3. 查询数据库进度...")
print("   注意：当前环境缺少 psycopg2 模块")
print("   建议使用以下命令之一：")
print("   - 安装依赖：/c/Users/Administrator/.workbuddy/binaries/python/versions/3.13.12/python3 -m pip install psycopg2-binary")
print("   - 或使用虚拟环境：dsqltemp_venv/Scripts/python.exe")
print("   - 或使用现有脚本：D:/d/sql/__check_translate.py")

print("\n" + "=" * 60)
print("总结:")
print(f"   - 进程状态：{'✅ 运行中' if has_process else '❌ 未运行'}")
print(f"   - 日志状态：待检查")
print(f"   - 建议操作：{'重启脚本' if not has_process else '监控运行'}")