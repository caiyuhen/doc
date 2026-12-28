#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Check translation progress status."""

import subprocess
from datetime import datetime
import sys
import os

# Add venv to path first
sys.path.insert(0, os.path.abspath(r'D:\d\sql\venv\Lib\site-packages'))

# Now import psycopg2
import psycopg2

print("=" * 70)
print("OMOP CDM 翻译脚本状态检查报告")
print("=" * 70)

# 1. 检查进程
print("\n【步骤 1】检查 Python 进程")
print("-" * 70)

try:
    result = subprocess.run(
        ['wmic', 'process', 'where', "CommandLine like '%translate_concepts.py%'"],
        capture_output=True, text=True, timeout=5
    )
    if 'translate_concepts.py' in result.stdout.lower():
        print("✅ translate_concepts.py 进程正在运行")
        # 尝试获取 PID
        for line in result.stdout.split('\n'):
            if 'CommandLine' in line or 'translate_concepts' in line:
                print(f"   进程信息：{line.strip()}")
    else:
        print("❌ 未发现 translate_concepts.py 进程")
except Exception as e:
    print(f"⚠️ 无法检查进程：{e}")

# 2. 检查日志
print("\n【步骤 2】检查日志文件")
print("-" * 70)

try:
    with open(r'D:\d\sql\translate_progress.log', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        if lines:
            last_line = lines[-1].strip()
            print(f"最后 {3} 行日志:")
            for line in lines[-3:]:
                print(f"  {line.strip()}")
            
            # 解析时间戳
            last_timestamp = last_line.split(']')[0][1:] if ']' in last_line else "未知"
            print(f"\n最后日志时间：{last_timestamp}")
            
            # 检查是否超过 15 分钟
            try:
                last_time = datetime.strptime(last_timestamp, '%Y-%m-%d %H:%M:%S')
                now = datetime.now()
                diff = now - last_time
                
                print(f"距上次更新：{diff.seconds // 3600}小时 {diff.seconds % 3600 // 60}分钟")
                
                if diff > __import__('datetime').timedelta(minutes=15):
                    print("⚠️ 警告：日志超过 15 分钟未更新，脚本可能卡死")
                else:
                    print("✅ 日志最近有更新（正常）")
            except Exception as e:
                print(f"⚠️ 时间解析失败：{e}")
except FileNotFoundError:
    print("❌ 日志文件不存在")
except Exception as e:
    print(f"❌ 读取日志失败：{e}")

# 3. 查询数据库
print("\n【步骤 3】查询数据库翻译进度")
print("-" * 70)

try:
    conn = psycopg2.connect(
        host='localhost', port=5432,
        dbname='omop_cdm_54', user='postgres', password='postgres'
    )
    cur = conn.cursor()
    
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept")
    total = cur.fetchone()[0]
    
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    translated = cur.fetchone()[0]
    
    percentage = (translated / total * 100) if total > 0 else 0
    
    print(f"📋 数据总量：{total:,}")
    print(f"📋 已翻译：{translated:,}")
    print(f"📋 等待翻译：{total - translated:,}")
    print(f"📋 翻译进度：{percentage:.2f}%")
    
    # 计算剩余量 (排除 NULL 和空字符串)
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL OR concept_name_cn = ''")
    remaining = cur.fetchone()[0]
    print(f"📋 剩余待译（NULL/空）: {remaining:,}")
    
    conn.close()
except Exception as e:
    print(f"❌ 数据库查询失败：{e}")
    total = translated = percentage = 0

# 4. LLM 服务器状态
print("\n【步骤 4】检查 LLM 服务器状态")
print("-" * 70)

try:
    import requests
    response = requests.get('http://192.168.0.214:8802/v1/models', timeout=5)
    if response.status_code == 200:
        print("✅ LLM 服务正常 (192.168.0.214:8802)")
    else:
        print(f"⚠️ LLM 服务器返回状态码：{response.status_code}")
except Exception as e:
    print(f"❌ LLM 服务器无法访问：{e}")

# 5. 最终结论
print("\n" + "=" * 70)
print("【最终报告】")
print("=" * 70)
print(f"✓ 当前已翻译：{translated:,}")
print(f"✓ 总量：{total:,}")
print(f"✓ 进度：{percentage:.2f}%")
print(f"✓ 进程状态：{'✅ 运行中' if 'translate_running' in dir() and translate_running else '❌ 未运行'}")
print(f"✓ 需要重启：{'需要' if 'translate_running' not in dir() or not translate_running else '不需要'}")
print("=" * 70)