import subprocess
from datetime import datetime

# 检查翻译进程
print("=== Python 进程状态 ===")
result = subprocess.run(['wmic', 'process', 'where', 'Name=\'python.exe\'', 'get', 'ProcessId,CommandLine'], 
                      capture_output=True, text=True)
lines = result.stdout.strip().split('\n')
has_translate_process = False
for line in lines[2:]:
    if line and 'translate_concepts' in line:
        has_translate_process = True
        print(f"✅ 找到翻译进程：PID={line.split()[0]}")
    elif line.strip():
        pid = line.split()[0] if line.split() else ''
        print(f"   其他进程 PID: {pid}")

if not has_translate_process:
    print("⚠️  未找到翻译进程")

# 检查日志
print("\n=== 日志最后更新时间 ===")
with open('translate_progress.log', 'r', encoding='utf-8') as f:
    lines = f.readlines()[-20:]

last_log = ''.join(lines[-1:]).strip()
print(f"最后日志：{last_log[:100]}...")

import re
match = re.search(r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]', last_log)
if match:
    last_time_str = match.group(1)
    last_time = datetime.strptime(last_time_str, '%Y-%m-%d %H:%M:%S')
    now = datetime.now()
    diff = now - last_time
    print(f"距现在：{int(diff.total_seconds()/60)} 分钟前")
    
    if diff.total_seconds() > 900:
        print("⚠️  日志已超时 15 分钟!")
    else:
        print("✅ 日志正常更新")
else:
    print("无法解析日志时间")