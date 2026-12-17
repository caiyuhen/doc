import psycopg2
from datetime import datetime
import sys

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        dbname="omop_cdm_54",
        user="postgres",
        password="postgres"
    )
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total, (SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '') AS translated FROM omop_cdm_54.concept LIMIT 1")
    result = cur.fetchone()
    total = result[0]
    translated = result[1]
    pending = total - translated
    percentage = (translated / total * 100) if total > 0 else 0

    print("=" * 50)
    print(f"状态时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    print(f"总条目数：{total:,}")
    print(f"已翻译：  {translated:,}")
    print(f"待翻译：  {pending:,}")
    print(f"进度：    {percentage:.4f}%")
    cur.close()
    conn.close()
except Exception as e:
    print(f'错误：{e}')
    sys.exit(1)