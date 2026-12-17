#!/usr/bin/env python3
"""
OMOP 翻译脚本状态检查器
"""
import subprocess
import re
from datetime import datetime

# 读取日志文件
def get_last_log_time(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            if not lines:
                return None, "无日志"
            last_line = lines[-1].strip()
            
            # 尝试解析时间戳
            match = re.search(r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]', last_line)
            if match:
                return match.group(1), last_line
            return None, last_line
    except Exception as e:
        return None, f"读取失败：{e}"

# 检查进程
def check_processes():
    try:
        result = subprocess.run(
            ['wmic', 'process', 'get', 'ProcessId,CommandLine', '/value'],
            capture_output=True,
            text=True,
            encoding='gbk',
            errors='ignore'
        )
        
        # 查找 translate_concepts.py
        if 'translate_concepts.py' in result.stdout:
            lines = result.stdout.split('\n')
            for line in lines:
                if 'translate_concepts.py' in line:
                    # 提取进程 ID
                    pid_match = re.search(r'ProcessId=(\d+)', line)
                    cmd_match = re.search(r'CommandLine=(.+)', line)
                    if pid_match:
                        return True, int(pid_match.group(1)), line.strip()
        return False, None, None
    except Exception as e:
        return False, None, str(e)

# 连接数据库
def check_database():
    try:
        import psycopg2
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            database='omop_cdm_54',
            user='postgres',
            password='postgres'
        )
        cur = conn.cursor()
        cur.execute('SELECT COUNT(*) as total, COUNT(concept_name_cn) as translated FROM concept')
        r = cur.fetchone()
        total = int(r[0])
        translated = int(r[1])
        progress = float(translated) / float(total) * 100 if total > 0 else 0
        
        cur.close()
        conn.close()
        return total, translated, progress
    except Exception as e:
        return None, None, str(e)

# 主程序
print("=" * 80)
print("🔍 OMOP CDM 翻译脚本状态检查")
print("=" * 80)
print(f"检查时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print()

# 1. 检查进程
print("1. 检查进程状态...")
running, pid, cmd = check_processes()
if running:
    print(f"   ✓ 发现 translate_concepts.py 正在运行")
    print(f"   进程 ID: {pid}")
    # print(f"   命令行：{cmd}")
else:
    print(f"   ✗ 未发现 translate_concepts.py 进程")

print()

# 2. 检查日志
print("2. 检查日志更新...")
log_time, last_line = get_last_log_time('D:\\d\\sql\\translate_progress.log')
if log_time:
    last_log = datetime.strptime(log_time, '%Y-%m-%d %H:%M:%S')
    now = datetime.now()
    diff_minutes = (now - last_log).total_seconds() / 60
    print(f"   最后更新时间：{log_time}")
    print(f"   距上次更新：{diff_minutes:.1f}分钟")
    print(f"   最后日志：{last_line[:80]}..." if len(last_line) > 80 else f"   最后日志：{last_line}")
    
    if diff_minutes > 15:
        print(f"   ⚠️ 警告：日志超过 15 分钟未更新（当前{diff_minutes:.1f}分钟），脚本可能卡死")
    elif diff_minutes > 60:
        print(f"   ⚠️ 严重警告：日志超过 1 小时未更新，脚本已停止")
    else:
        print(f"   ✓ 日志更新正常")
else:
    print(f"   ✗ 无法解析日志时间戳")

print()

# 3. 查询数据库
print("3. 查询数据库进度...")
total, translated, result = check_database()
if isinstance(result, float):
    print(f"   ✓ 数据库查询成功")
    print(f"   总概念数：{total:,}")
    print(f"   已翻译：{translated:,}")
    print(f"   进度：{result:.2f}%")
else:
    print(f"   ✗ 数据库查询失败：{result}")

print()
print("=" * 80)