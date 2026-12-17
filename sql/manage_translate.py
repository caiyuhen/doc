# 翻译脚本启停管理脚本
# 用于管理 OMOP CDM 翻译任务的启停和进程清理

import subprocess
import psutil
import sys
from datetime import datetime

PYTHON_314_PATH = r'C:\Users\Administrator\AppData\Local\Programs\Python\Python314\python.exe'
TRANSLATE_SCRIPT = r'D:\d\sql\translate_concepts.py'

def get_python_processes():
    """获取所有包含 translate_conpects 的 Python 进程"""
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            cmdline = proc.info['cmdline']
            if cmdline and 'translate_concepts' in ' '.join(cmdline):
                processes.append(proc)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    return processes

def main():
    # 1. 检查并终止现有进程
    existing = get_python_processes()
    if existing:
        print(f"[{datetime.now()}] 发现 {len(existing)} 个翻译进程，正在终止...")
        for proc in existing:
            print(f"  - PID {proc.pid}: 终止中...")
            try:
                proc.terminate()
            except:
                pass
    
    # 等待进程终止
    for proc in existing:
        try:
            proc.wait(timeout=5)
        except:
            try:
                proc.kill()
            except:
                pass
    
    print("[+] 进程清理完成")
    
    # 2. 启动新进程
    print(f"[{datetime.now()}] 启动新翻译进程...")
    try:
        process = subprocess.Popen([
            PYTHON_314_PATH,
            TRANSLATE_SCRIPT
        ], cwd='D:\\d\\sql', creationflags=subprocess.DETACHED_PROCESS)
        print(f"[+] 新进程已启动，PID: {process.pid}")
        print("[+] 翻译日志：D:\\d\\sql\\translate_progress.log")
        print("[+] 使用 `python D:\\d\\sql\\__check_db_progress.py` 检查进度")
    except Exception as e:
        print(f"[-] 启动失败：{e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()