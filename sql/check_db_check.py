import psycopg2
import sys

try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='omop_cdm_54',
        user='postgres',
        password='postgres'
    )
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total, COUNT(*) AS translated FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    result = cur.fetchone()
    total = result[0]
    translated = result[1]
    percentage = (translated / total * 100) if total > 0 else 0
    print(f"数据库翻译进度:")
    print(f"总量：{total:,}")
    print(f"已翻译：{translated:,}")
    print(f"进度：{percentage:.2f}%")
    cur.close()
    conn.close()
except Exception as e:
    print(f"查询失败：{e}")
    sys.exit(1)