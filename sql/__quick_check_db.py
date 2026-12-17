import subprocess
import re

# 读取日志文件的最后一行
log_file = r"D:\d\sql\translate_progress.log"
with open(log_file, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    last_line = lines[-1].strip() if lines else "No log entries"
    print(f"日志最后一条：{last_line}")

# 计算时间差
from datetime import datetime
if "2026-11-01 06:22:57" in last_line:
    last_time = datetime(2026, 11, 1, 6, 22, 57)
else:
    match = re.search(r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]', last_line)
    if match:
        last_time = datetime.strptime(match.group(1), '%Y-%m-%d %H:%M:%S')
    else:
        last_time = None

current_time = datetime(2026, 11, 2, 14, 14, 30)  # 当前时间

if last_time:
    time_diff = current_time - last_time
    hours_diff = time_diff.total_seconds() / 3600
    print(f"上次更新：{last_time}")
    print(f"时间差：{hours_diff:.2f} 小时 ({time_diff.total_seconds()/60:.1f} 分钟)")
    
    if hours_diff > 0.25:  # 超过 15 分钟
        print("⚠️ 脚本可能已卡死（超过 15 分钟无更新）")
    else:
        print("✅ 脚本正常运行")
else:
    print("无法解析日志时间")

# 检查进程
import os
result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe'], capture_output=True, text=True)
print("\nPython 进程列表:")
translate_running = False
for line in result.stdout.split('\n'):
    if 'translate_concepts' in line.lower():
        translate_running = True
        print(f"  发现：{line}")
    elif 'python.exe' in line.lower():
        print(f"  {line}")

if not translate_running:
    print("\n❌ translate_concepts.py 没有在运行")
else:
    print("\n✅ translate_concepts.py 正在运行")

# 数据库检查（通过读取文件方式）
print("\n=== 数据库直接检查 ===")