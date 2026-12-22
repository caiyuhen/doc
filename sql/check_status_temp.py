#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Quick status check for translate_concepts.py"""

import subprocess
import re
import time
from datetime import datetime, timedelta

print("=" * 60)
print("OMOP CDM 翻译脚本状态检查")
print("=" * 60)

# 1. Check if process is running
print("\n1. 进程状态:")
proc_check = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe', '/V'], 
                           capture_output=True, text=True, encoding='gbk', errors='ignore')
translate_procs = [line for line in proc_check.stdout.split('\n') if 'translate_concepts.py' in line.lower()]

if translate_procs:
    print(f"   ✅ 找到 {len(translate_procs)} 个 translate_concepts.py 进程")
    for p in translate_procs[:3]:
        print(f"      {p.strip()[:100]}")
else:
    print("   ❌ 没有找到正在运行的 translate_concepts.py 进程")

# 2. Check log timestamp
print("\n2. 日志状态:")
try:
    with open(r'D:\d\sql\translate_progress.log', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        if lines:
            last_line = lines[-1].strip()
            match = re.search(r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]', last_line)
            if match:
                last_time = datetime.strptime(match.group(1), '%Y-%m-%d %H:%M:%S')
                now = datetime.now()
                time_diff = now - last_time
                print(f"   最后更新：{match.group(1)}")
                print(f"   距当前：已过去 {time_diff.seconds//3600} 小时 {time_diff.seconds%3600//60} 分钟")
                if time_diff > timedelta(minutes=15):
                    print(f"   ⚠️  日志已超过 15 分钟未更新")
                else:
                    print(f"   ✅ 日志正常更新")
            print(f"   最后内容：{last_line[:80]}")
except Exception as e:
    print(f"   ❌ 读取日志失败：{e}")

# 3. Query database progress
print("\n3. 数据库进度:")
try:
    import psycopg2
    conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', 
                           user='postgres', password='postgres')
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
    total = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    translated = cursor.fetchone()[0]
    percent = (translated / total * 100) if total else 0
    
    print(f"   总量：{total:,} 个概念")
    print(f"   已翻译：{translated:,} 个")
    print(f"   进度：{percent:.4f}%")
    
    cursor.close()
    conn.close()
except Exception as e:
    print(f"   ⚠️  {e}")

print("\n" + "=" * 60)