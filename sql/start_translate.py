import subprocess
import sys

# 启动翻译脚本
python_exe = r"C:\Users\Administrator\AppData\Local\Programs\Python\Python314\python.exe"

subprocess.Popen([python_exe, "D:\d\sql\translate_concepts.py"], 
                 cwd="D:\d\sql", 
                 creationflags=subprocess.DETACHED_PROCESS,
                 stdout=subprocess.DEVNULL,
                 stderr=subprocess.DEVNULL)

print(f"✓ 翻译脚本已启动 (Python: {python_exe})")
