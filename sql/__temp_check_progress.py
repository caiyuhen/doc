import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cursor = conn.cursor()

# 正确的查询：统计非空且非空字符串的翻译
cursor.execute("""
    SELECT 
        COUNT(*) AS total,
        SUM(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 ELSE 0 END) AS non_empty
    FROM omop_cdm_54.concept
""")
row = cursor.fetchone()
total = row[0]
non_empty = row[1]
percentage = (non_empty / total * 100) if total > 0 else 0

print(f"Total concepts: {total:,}")
print(f"Non-empty translations: {non_empty:,}")
print(f"Progress: {percentage:.2f}%")

# 检查翻译进度 (最近完成的)
cursor.execute("""
    SELECT MAX(updated_at) as last_updated
    FROM omop_cdm_54.concept
    WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''
""")
last_row = cursor.fetchone()
print(f"Last translation updated: {last_row[0]}")

cursor.close()
conn.close()