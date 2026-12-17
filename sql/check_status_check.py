import subprocess
import psycopg2
from datetime import datetime

# 1. 检查 Python 进程
print("1. 检查 Python 进程...")
result = subprocess.run(['wmic', 'process', 'where', "Name='python.exe'", 'get', 'ProcessId,CommandLine'], 
                       capture_output=True, text=True)
print(result.stdout)

# 2. 查询数据库进度
print("\n2. 查询数据库翻译进度...")
conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
row = cur.fetchone()
total = row[0]
translated = row[1]
progress = (translated / total * 100) if total > 0 else 0
print(f"总量：{total:,}")
print(f"已翻译：{translated:,}")
print(f"进度：{progress:.2f}%")
cur.close()
conn.close()