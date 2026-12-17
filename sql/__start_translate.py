import subprocess
import sys

# 启动翻译脚本
subprocess.Popen([
    r'C:\Users\Administrator\AppData\Local\Programs\Python\Python314\python.exe',
    r'D:\d\sql\translate_concepts.py'
], cwd=r'D:\d\sql')

print("翻译脚本已启动")