import psycopg2
from datetime import datetime

try:
    import psycopg2
except:
    import sys
    sys.path.append('/cygdrive/c/Users/Administrator/AppData/Local/Programs/Python/Python314/Lib/site-packages')
    import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432, 
    dbname='omop_cdm_54', 
    user='postgres', 
    password='postgres'
)
cur = conn.cursor()

# 先查看 schema
cur.execute("SELECT schema_name FROM information_schema.schemata WHERE schema_name NOT IN ('information_schema', 'pg_catalog');")
schemas = cur.fetchall()
print("Schemas:", [s[0] for s in schemas])

# 查看 schema.concept 表
schema_name = schemas[0][0] if schemas else 'omop_cdm_54'
query = f"""
    SELECT COUNT(*) AS total, 
           COUNT(concept_name_cn) AS translated,
           COUNT(CASE WHEN concept_name_cn = '' AND concept_name IS NOT NULL THEN 1 END) AS empty_cn
    FROM {schema_name}.concept
"""
cur.execute(query)
result = cur.fetchone()
conn.close()

total = result[0] if result[0] else 0
translated = result[1] if result[1] else 0
empty = result[2] if result[2] else 0
progress = (translated / total * 100) if total > 0 else 0

print("=" * 70)
print("数据库翻译进度")
print(f"查询时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 70)
print(f"总量：{total:,} terms")
print(f"已翻译：{translated:,} terms")
print(f"空翻译：{empty:,} terms")
print(f"进度：{progress:.2f}%")
print("=" * 70)