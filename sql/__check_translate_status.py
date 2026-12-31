import psycopg2
from datetime import datetime

try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='omop_cdm_54',
        user='postgres',
        password='postgres'
    )
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total, COUNT(*) - COUNT(CASE WHEN concept_name_cn IS NULL OR concept_name_cn = '' THEN 1 END) AS translated FROM omop_cdm_54.concept")
    result = cur.fetchone()
    total = result[0]
    translated = result[1]
    rate = (translated / total * 100) if total > 0 else 0
    
    print(f"总量：{total:,}")
    print(f"已翻译：{translated:,}")
    print(f"进度：{rate:.2f}%")
    
    cur.close()
    conn.close()
except Exception as e:
    print(f"错误：{e}")
