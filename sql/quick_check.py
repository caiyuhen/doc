# 使用 Python 的 psql 命令行查询数据库
import subprocess
import psycopg2
from datetime import datetime

print("=" * 60)
print(f"[2026-12-24 06:00:35 GMT+8] 翻译脚本状态检查")
print("=" * 60)

# ========== 1. 检查日志 ==========
log_file = r'D:\d\sql\translate_progress.log'
with open(log_file, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    last_line = lines[-1].strip() if lines else ''

# 提取最后日志时间
import re
match = re.search(r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]', last_line)
if match:
    last_time_str = match.group(1)
    last_time = datetime.strptime(last_time_str, '%Y-%m-%d %H:%M:%S')
    now = datetime.now()
    diff_minutes = (now - last_time).total_seconds() / 60
    
    print(f"📅 最后日志时间：{last_time_str}")
    print(f"⏰ 当前时间：{now.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"⏱️  超时：{int(diff_minutes)} 分钟")
    
    if diff_minutes > 15:
        print(f"⚠️ 脚本已停止 {int(diff_minutes)} 分钟！需要重启")
        script_stopped = True
    else:
        print(f"✓ 脚本运行中")
        script_stopped = False
else:
    print("无法解析日志时间，假设脚本已停止")
    script_stopped = True

print()

# ========== 2. 查询数据库进度 ==========
try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        dbname="omop_cdm_54",
        user="postgres",
        password="postgres"
    )
    cur = conn.cursor()
    
    # Get total count
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept")
    total = cur.fetchone()[0]
    
    # Get translated count (excluding NULL and empty strings)
    cur.execute("""
        SELECT COUNT(*) 
        FROM omop_cdm_54.concept 
        WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''
    """)
    translated = cur.fetchone()[0]
    
    # Get pending count
    cur.execute("""
        SELECT COUNT(*) 
        FROM omop_cdm_54.concept 
        WHERE concept_name_cn IS NULL OR concept_name_cn = ''
    """)
    pending = cur.fetchone()[0]
    
    conn.close()
    
    print(f"总量 (Total):        {total:,}")
    print(f"✅ 已翻译 (Translated): {translated:,}")
    print(f"⏳ 待翻译 (Pending):    {pending:,}")
    print()
    if total > 0:
        progress = (translated / total) * 100
        print(f"进度 (Progress):      {progress:.2f}%")
        
        # Estimate remaining time based on typical rate
        if translated > 0:
            print(f"ℹ️  注意：无法计算当前速率（需要连续监控）")
            print(f"ℹ️  预计剩余时间：~{int(pending / 1.2 / 3600)} 小时 ({int(pending / 1.2 / 3600 / 24)} 天)")
    
except Exception as e:
    print(f"❌ 数据库连接失败：{e}")
    total = pending = translated = None

print("=" * 60)

# ========== 3. 决定是否需要重启 ==========
if script_stopped or total is None:
    print("\n🔴 需要立即重启脚本！")
    print("\n执行启动命令：")
    print('"' + r'C:\Users\Administrator\AppData\Local\Programs\Python\Python314\python.exe' + r'" D:\d\sql\translate_concepts.py')
else:
    print("\n✓ 脚本运行中，无需重启")