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
    cur.execute("""
        SELECT 
            COUNT(*) AS total,
            COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 END) AS translated
        FROM omop_cdm_54.concept
    """)
    row = cur.fetchone()
    total, translated = row[0], row[1]
    
    print(f"\n{'='*70}")
    print(f"数据库翻译进度报告 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*70}")
    print(f"总量：{total:,}")
    print(f"已翻译：{translated:,}")
    print(f"进度：{progress:.2f}%")
    print(f"{'='*70}\n")
    
    cur.close()
    conn.close()
except Exception as e:
    print(f"查询失败：{e}")