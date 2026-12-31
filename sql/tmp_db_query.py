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
    
    cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
    result = cur.fetchone()
    if result:
        total, translated = result
        translated = translated or 0
        percentage = (translated / total * 100) if total > 0 else 0
        print(f"总数：{total:,}")
        print(f"已翻译：{translated:,}")
        print(f"进度：{percentage:.2f}%")
    else:
        print("No results")
    conn.close()
except Exception as e:
    print(f"Error: {e}")