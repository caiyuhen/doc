import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)

cur = conn.cursor()
cur.execute('''
    SELECT 
        COUNT(*) AS total,
        COUNT(concept_name_cn) AS not_null,
        SUM(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 ELSE 0 END) AS actual
    FROM omop_cdm_54.concept
''')
row = cur.fetchone()
total = row[0]
not_null = row[1]
actual = row[2]
pct = (actual/total * 100) if total > 0 else 0

print(f"\n{'='*70}")
print(f"翻译进度报告")
print(f"{'='*70}")
print(f"总量：{total:,}")
print(f"非 NULL 数量：{not_null:,}")
print(f"实际有翻译（非 NULL 且非空）: {actual:,}")
print(f"进度：{pct:.2f}%")
print(f"{'='*70}")

cur.close()
conn.close()