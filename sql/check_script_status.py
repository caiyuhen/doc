#!/usr/bin/env python
"""检查 OMOP CDM 翻译脚本状态并重启"""

import subprocess
import os
from datetime import datetime, timedelta

# 配置
LOG_FILE = r"D:\d\sql\translate_progress.log"
SCRIPT_PATH = r"D:\d\sql\translate_concepts.py"
PYTHON_PATH = r"C:\Users\Administrator\AppData\Local\Programs\Python\Python314\python.exe"

# 数据库配置
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'dbname': 'omop_cdm_54',
    'user': 'postgres',
    'password': 'postgres'
}

def check_python_processes():
    """检查是否有 translate_concepts.py 在运行"""
    try:
        # 使用 PowerShell 命令
        result = subprocess.run(
            'wmic process where "Name=\'python.exe\'" get ProcessId,CommandLine /value',
            shell=True, capture_output=True, text=True
        )
        output = result.stdout + result.stderr
        
        if 'translate_concepts.py' in output:
            return True, output
        return False, output
    except Exception as e:
        return False, str(e)

def get_last_log_time():
    """获取日志最后一条的时间"""
    try:
        if not os.path.exists(LOG_FILE):
            return None
        
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            if not lines:
                return None
            
            last_line = lines[-1].strip()
            # 解析日期 [2026-10-11 13:45:50]
            try:
                date_str = last_line[1:20]
                return datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S')
            except:
                return None
    except Exception as e:
        print(f"读取日志失败：{e}")
        return None

def get_last_log_content():
    """获取日志最后几行"""
    try:
        if not os.path.exists(LOG_FILE):
            return []
        
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            return [line.rstrip() for line in lines[-5:]]
    except Exception as e:
        return []

def check_database():
    """查询数据库翻译进度"""
    try:
        import psycopg2
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
        result = cur.fetchone()
        cur.close()
        conn.close()
        
        total = result[0] if result[0] else 0
        translated = result[1] if result[1] else 0
        progress = (translated / total * 100) if total > 0 else 0
        
        return {
            'total': total,
            'translated': translated,
            'progress': progress
        }
    except Exception as e:
        return {'error': str(e)}

def start_script():
    """启动翻译脚本"""
    try:
        print(f"启动脚本：{SCRIPT_PATH}")
        # 使用 nohup 或后台运行
        import sys
        if sys.platform == 'win32':
            # Windows 后台运行
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            process = subprocess.Popen(
                [PYTHON_PATH, SCRIPT_PATH],
                startupinfo=startupinfo,
                stdout=open(r'D:\d\sql\translate_progress.log', 'a', encoding='utf-8'),
                stderr=subprocess.STDOUT
            )
        else:
            # Linux/Mac
            process = subprocess.Popen(
                [PYTHON_PATH, SCRIPT_PATH],
                stdout=open(r'D:\d\sql\translate_progress.log', 'a', encoding='utf-8'),
                stderr=subprocess.STDOUT
            )
        
        print(f"脚本已启动，PID: {process.pid}")
        return True, process.pid
    except Exception as e:
        return False, str(e)

def main():
    print("=" * 70)
    print("OMOP CDM 翻译脚本状态检查")
    print("=" * 70)
    
    # 1. 检查 Python 进程
    is_running, process_info = check_python_processes()
    print(f"\nPython 进程状态：{'运行中' if is_running else '未运行'}")
    if not is_running:
        print("未找到正在运行的 translate_concepts.py 进程")
    
    # 2. 检查日志
    last_log_time = get_last_log_time()
    if last_log_time:
        now = datetime.now()
        time_diff = now - last_log_time
        hours_diff = time_diff.total_seconds() / 3600
        
        print(f"\n日志最后更新：{last_log_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"距现在：{hours_diff:.1f} 小时前")
        
        if hours_diff > 0.25:  # 超过 15 分钟
            print("⚠️ 日志超过 15 分钟未更新，脚本可能卡住了")
    else:
        print("\n⚠️ 无法读取日志文件")
    
    # 3. 查询数据库
    print("\n获取数据库进度...")
    db_stats = check_database()
    
    if 'error' in db_stats:
        print(f"❌ 查询数据库失败：{db_stats['error']}")
    else:
        print(f"  总量：{db_stats['total']:,} terms")
        print(f"  已翻译：{db_stats['translated']:,} terms")
        print(f"  进度：{db_stats['progress']:.2f}%")
        
        if db_stats['progress'] > 0 and db_stats['progress'] < 100:
            remaining = db_stats['total'] - db_stats['translated']
            # 假设速率 1.2 terms/sec
            rate = 1.2
            remaining_hours = remaining / rate / 3600
            print(f"  预计剩余时间：{remaining_hours:.1f} 小时 (~{remaining_hours/24:.1f} 天)")
    
    # 4. 检查是否需要重启
    needs_restart = not is_running or (last_log_time and (datetime.now() - last_log_time).total_seconds() > 900)
    
    print(f"\n{'=' * 70}")
    if needs_restart:
        print("⚠️ 检测到需要重启:")
        if not is_running:
            print("  - 脚本未运行")
        if last_log_time and (datetime.now() - last_log_time).total_seconds() > 900:
            print("  - 日志超过 15 分钟未更新")
        
        # 自动重启
        print("\n正在重启翻译脚本...")
        success, result = start_script()
        
        if success:
            print(f"✅ 脚本已成功重启，PID: {result}")
        else:
            print(f"❌ 重启失败：{result}")
    else:
        print("✓ 脚本运行正常")
    
    print("=" * 70)

if __name__ == "__main__":
    main()