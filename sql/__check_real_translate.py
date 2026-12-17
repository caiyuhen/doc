import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()

# 正确的查询：排除 NULL 和空字符串
cur.execute("""
    SELECT 
        COUNT(*) AS total,
        COUNT(concept_name_cn) AS not_null_count,
        SUM(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 ELSE 0 END) AS truly_translated
    FROM omop_cdm_54.concept
""")

row = cur.fetchone()
total = row[0]
not_null = row[1]
truly = row[2]

true_percent = (truly / total * 100) if total > 0 else 0

print(f"总数 (Total): {total:,}")
print(f"非 NULL 数 (NOT NULL): {not_null:,}")
print(f"真正有翻译 (Truly translated): {truly:,}")
print(f"实际进度 (Actual Progress): {true_percent:.2f}%")

cur.close()
conn.close()