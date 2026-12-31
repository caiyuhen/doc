"""Quick check for translate_concepts.py status"""
import subprocess
import psutil
from datetime import datetime, timedelta
import os

print("=" * 70)
print("检查 translate_concepts.py 脚本运行状态")
print("=" * 70)

# 1. 检查是否有 Python 进程在运行
print("\n【1】检查 Python 进程")
translate_procs = []
try:
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            cmdline = proc.info['cmdline']
            if cmdline and any('translate_concepts' in str(c) for c in cmdline):
                translate_procs.append(proc)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
except Exception as e:
    pass

if translate_procs:
    print(f"✅ 发现 {len(translate_procs)} 个相关进程:")
    for p in translate_procs:
        print(f"   - PID: {p.pid}")
else:
    print("❌ 未发现正在运行的 translate_concepts.py 进程")

# 2. 检查日志文件
print("\n【2】检查日志文件")
log_file = r"D:\d\sql\translate_progress.log"
last_log_time = None
if os.path.exists(log_file):
    try:
        with open(log_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            if lines:
                # 取最后几行
                last_lines = lines[-3:] if len(lines) >= 3 else lines
                last_log_time = datetime.strptime(lines[-1].strip()[:19], "%Y-%m-%d %H:%M:%S")
                print(f"✅ 日志文件存在，最后更新时间：{last_log_time}")
                print(f"   最后几行内容:")
                for line in last_lines:
                    print(f"   > {line.strip()[:100]}")
            else:
                print("⚠️  日志文件为空")
    except Exception as e:
        print(f"❌ 读取日志失败：{e}")
else:
    print("❌ 日志文件不存在")

# 3. 检查数据库进度
print("\n【3】检查数据库翻译进度")
try:
    import psycopg2
    conn = psycopg2.connect(
        host='localhost', 
        port=5432, 
        dbname='omop_cdm_54', 
        user='postgres', 
        password='postgres'
    )
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
    total = cur.fetchone()[0]
    
    cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ""')
    translated = cur.fetchone()[0]
    
    cur.execute('SELECT updated_at FROM omop_cdm_54.concept LIMIT 1')
    try:
        last_update = cur.fetchone()[0]
    except:
        last_update = None
    
    cur.close()
    conn.close()
    
    percent = (translated / total * 100) if total else 0
    print(f"   总量：{total:,}")
    print(f"   已翻译：{translated:,}")
    print(f"   进度：{percent:.2f}%")
    
    if last_update:
        print(f"   最后数据库更新：{last_update}")
    
except Exception as e:
    print(f"❌ 查询数据库失败：{e}")

# 4. 判断是否需要重启
print("\n【4】运行状态判断")
now = datetime.now()
should_restart = False
reason = []

# 检查是否有进程
if not translate_procs:
    should_restart = True
    reason.append("没有运行中的进程")

# 检查日志是否超时
if last_log_time:
    time_diff = now - last_log_time
    if time_diff > timedelta(minutes=15):
        should_restart = True
        reason.append(f"日志超过 15 分钟未更新 ({time_diff.minutes}分钟)")
    
    # 简单估算速率
    print(f"\n   最近日志间隔：{time_diff}")

if should_restart:
    print(f"\n⚠️  检测到问题，需要重启：{', '.join(reason)}")
    print(f"\n   建议执行:")
    print(f'   "D:\\Users\\Administrator\\AppData\\Local\\Programs\\Python\\Python310\\python.exe" D:\\d\\sql\\translate_concepts.py')
else:
    print("\n✅ 脚本运行状态正常")

print("\n" + "=" * 70)