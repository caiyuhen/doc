import psycopg2
from datetime import datetime
import sys
import time

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        dbname="omop_cdm_54",
        user="postgres",
        password="postgres"
    )
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total FROM omop_cdm_54.concept")
    total = cur.fetchone()[0]
    
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    translated = cur.fetchone()[0]
    
    pending = total - translated
    percentage = (translated / total * 100) if total > 0 else 0

    print("=" * 60)
    print(f"状态时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    print(f"总条目数：{total:,}")
    print(f"已翻译：  {translated:,}")
    print(f"待翻译：  {pending:,}")
    print(f"进度：    {percentage:.4f}%")
    print("=" * 60)
    
    if percentage == 100:
        print("✅ 翻译任务已完成！")
    else:
        print("⚠️  翻译任务尚未完成")
    
    cur.close()
    conn.close()
except Exception as e:
    print(f'错误：{e}')
    sys.exit(1)