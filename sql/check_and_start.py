import psycopg2
import subprocess
from datetime import datetime

DB_CONFIG = {
    'host': 'localhost', 
    'port': 5432,
    'dbname': 'omop_cdm_54', 
    'user': 'postgres', 
    'password': 'postgres'
}

# 检查翻译进度
try:
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    
    # 正确的查询（排除空字符串）
    cur.execute("SELECT COUNT(*) AS total, COUNT(*) - COUNT(CASE WHEN concept_name_cn IS NULL OR concept_name_cn = '' THEN 1 END) AS translated FROM omop_cdm_54.concept")
    result = cur.fetchone()
    
    total = result[0]
    translated = result[1]
    progress = (translated / total * 100) if total > 0 else 0
    
    print("=" * 60)
    print(f"查询时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"总数：{total:,}")
    print(f"已翻译 (含内容): {translated:,}")
    print(f"进度：{progress:.2f}%")
    print("=" * 60)
    
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"数据库查询错误：{e}")

# 启动翻译脚本
PYTHON_PATH = r'C:\Users\Administrator\AppData\Local\Programs\Python\Python314\python.exe'
SCRIPT_PATH = r'D:\d\sql\translate_concepts.py'

print(f"\n启动翻译脚本...")
print(f"Python: {PYTHON_PATH}")
print(f"Script: {SCRIPT_PATH}")

try:
    # 后台启动（使用 start /b）
    subprocess.Popen(
        f'start /b "{PYTHON_PATH}" "{SCRIPT_PATH}"',
        shell=True,
        creationflags=subprocess.CREATE_NEW_CONSOLE
    )
    print("✅ 翻译脚本已启动")
except Exception as e:
    print(f"❌ 启动失败：{e}")