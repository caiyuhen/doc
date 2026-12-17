import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cursor = conn.cursor()

cursor.execute("""
    SELECT 
        COUNT(*) as total,
        COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 END) as translated
    FROM omop_cdm_54.concept
""")
result = cursor.fetchone()
total, translated = result

print(f"总量：{total}")
print(f"已翻译：{translated}")
if total > 0:
    print(f"进度：{translated/total*100:.2f}%")

cursor.close()
conn.close()