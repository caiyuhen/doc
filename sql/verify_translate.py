import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cursor = conn.cursor()

# 正确的方式：只统计有实际翻译内容的数据
cursor.execute("""
    SELECT 
        COUNT(*) AS total,
        COUNT(concept_name_cn) AS counted_in_column,
        COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 END) AS has_content
    FROM omop_cdm_54.concept
""")
result = cursor.fetchone()
total, counted, has_content = result

print(f"总量：{total}")
print(f"COUNT(concept_name_cn): {counted}")
print(f"真正有内容的：{has_content}")
print(f"正确进度：{has_content/total*100:.2f}%" if total > 0 else None)

# 检查空字符串和 NULL 的数量
cursor.execute("""
    SELECT 
        COUNT(CASE WHEN concept_name_cn IS NULL THEN 1 END) AS null_count,
        COUNT(CASE WHEN concept_name_cn = '' THEN 1 END) AS empty_count
    FROM omop_cdm_54.concept
""")
result = cursor.fetchone()
null_count, empty_count = result
print(f"\nNULL 数量：{null_count}")
print(f"空字符串数量：{empty_count}")

cursor.close()
conn.close()