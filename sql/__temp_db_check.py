import psycopg2
import time
from datetime import datetime

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()

cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept")
total = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
translated = cur.fetchone()[0]
progress = (translated / total * 100) if total > 0 else 0

print(f"总计：{total:,}")
print(f"已翻译：{translated:,}")
print(f"进度：{progress:.2f}%")

cur.close()
conn.close()