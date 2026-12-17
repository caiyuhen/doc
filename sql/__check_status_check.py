import subprocess
import sys
import os

# 检查 Python 进程
print("检查 Python 进程...")
result = subprocess.run(['wmic', 'process', 'where', 'Name="python.exe"', 'get', 'CommandLine,ProcessId'], capture_output=True, text=True)
lines = result.stdout.strip().split('\n')
translate_running = False
for line in lines:
    if 'translate_concepts' in line.lower():
        translate_running = True
        print(f"  ✅ 发现运行中的进程：{line.strip()}")

if not translate_running:
    print("  ❌ 没有发现运行中的 translate_concepts 进程")

# 获取当前时间（格式化简单显示）
from datetime import datetime
now = datetime.now()
# 假设当前日期，因为无法从日志解析具体时间
print(f"  检查时间：{now.strftime('%Y-%m-%d %H:%M')}")