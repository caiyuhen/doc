import psycopg2
import subprocess
import sys
from datetime import datetime

# 检查正在运行的翻译进程
try:
    result = subprocess.run(['wmic', 'process', 'where', 'Name=\'python.exe\'', 'get', 'ProcessId,CommandLine'], 
                          capture_output=True, text=True)
    lines = result.stdout.strip().split('\n')
    print("=== Python 进程状态 ===")
    for line in lines[2:]:  # 跳过标题行
        if line and 'translate_concepts' in line:
            print(f"找到翻译进程：{line[:200]}")
            has_process = True
        elif line.strip():
            print(f"其他进程：{line[:200]}")
except Exception as e:
    print(f"检查进程失败：{e}")

# 查询数据库进度
try:
    conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) as total, COUNT(concept_name_cn) as translated FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    row = cur.fetchone()
    total = row[0]
    translated = row[1]
    pct = (translated / total * 100) if total > 0 else 0
    print(f"\n=== 数据库翻译进度 ===")
    print(f"总量：{total:,}")
    print(f"已翻译：{translated:,}")
    print(f"进度：{pct:.2f}%")
    cur.close()
    conn.close()
except Exception as e:
    print(f"查询数据库失败：{e}")