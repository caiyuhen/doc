"""检查翻译脚本状态和数据库进度"""
import subprocess
import os
import re
from datetime import datetime

print("=" * 60)
print("翻译脚本状态检查报告")
print("=" * 60)

# 1. 检查进程（使用 subprocess 的 tasklist）
print("\n1. 检查运行中的进程...")
try:
    result = subprocess.run(['tasklist', '/FO', 'CSV'], capture_output=True, text=True)
    processes = []
    if result.returncode == 0:
        for line in result.stdout.split('\n'):
            if 'translate_concepts.py' in line:
                # CSV 格式："python.exe","1234","console","1","..."
                parts = line.replace('"', '').split(',')
                if len(parts) >= 2:
                    processes.append(parts[1])
    
    if processes:
        print(f"   ✅ 发现 {len(processes)} 个相关进程:")
        for p in processes:
            print(f"      - PID: {p}")
    else:
        print("   ⚠️  未发现运行中的 translate_concepts.py 进程")
except Exception as e:
    print(f"   ⚠️  无法检查进程：{e}")

# 2. 检查日志
print("\n2. 检查翻译日志 (translate_progress.log)...")
log_file = "D:/d/sql/translate_progress.log"
if os.path.exists(log_file):
    with open(log_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        if lines:
            last_line = lines[-1].strip()
            last_time_match = None
            # 尝试提取时间戳
            if last_line:
                print(f"   最后一条日志：{last_line[:200]}")
                # 检查是否超过 15 分钟
                try:
                    # 日志格式通常为 "2026-12-02 17:56:30"
                    time_parts = last_line.split()
                    if len(time_parts) >= 1:
                        log_time_str = time_parts[0] + ' ' + time_parts[1]
                        log_time = datetime.strptime(log_time_str, '%Y-%m-%d %H:%M:%S')
                        now = datetime.now()
                        time_diff = now - log_time
                        minutes_elapsed = time_diff.total_seconds() / 60
                        print(f"\n   日志最后更新时间：{log_time_str}")
                        print(f"   距现在已过：{minutes_elapsed:.1f} 分钟")
                        
                        if minutes_elapsed > 15:
                            print(f"   ⚠️  日志超过 15 分钟未更新，可能卡死!")
                        else:
                            print(f"   ✅ 日志正常，最近 {minutes_elapsed:.1f} 分钟内有更新")
                except Exception as e:
                    print(f"   无法解析日志时间：{e}")
        else:
            print("   日志文件为空")
else:
    print("   ⚠️  日志文件不存在")

# 3. 查询数据库
print("\n3. 查询数据库翻译进度...")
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
    cur.execute("SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept")
    result = cur.fetchone()
    cur.close()
    conn.close()
    
    total = result[0]
    translated = result[1]
    percentage = (translated / total * 100) if total > 0 else 0
    
    print(f"   总量：{total:,}")
    print(f"   已翻译：{translated:,}")
    print(f"   进度：{percentage:.2f}%")
    
except Exception as e:
    print(f"   ❌ 无法连接数据库：{e}")

print("\n" + "=" * 60)