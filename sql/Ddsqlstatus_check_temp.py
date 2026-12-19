import datetime
import subprocess
import re

# 检查 Python 进程
result = subprocess.run(['tasklist'], capture_output=True, text=True)
procs = [l for l in result.stdout.split('\n') if 'translate_concepts' in l.lower() and 'python.exe' in l.lower()]
print('Python 进程:', len(procs))

# 检查日志
try:
    with open('D:/d/sql/translate_progress.log', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    if lines:
        last = lines[-1].strip()
        print('最后日志:', last[:80])
except Exception as e:
    print('日志错误:', e)

