import time
import subprocess
import sys

time.sleep(3)  # 等待 3 秒确保启动

# 启动脚本
subprocess.Popen([
    r"C:\Users\Administrator\AppData\Local\Programs\Python\Python314\python.exe",
    r"D:\d\sql\translate_concepts.py"
], cwd=r"D:\d\sql", start_new_session=True)

print("Translate script restarted successfully")