import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)

cur = conn.cursor()
# 正确的查询：统计有实际翻译内容的记录
cur.execute("""
    SELECT 
        COUNT(*) as total,
        COUNT(*) FILTER (WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '') as translated
    FROM omop_cdm_54.concept
""")

row = cur.fetchone()
total = row[0]
translated = row[1]
percent = (translated / total * 100) if total > 0 else 0

print(f"Total: {total:,}")
print(f"Translated: {translated:,}")
print(f"Progress: {percent:.2f}%")

cur.close()
conn.close()