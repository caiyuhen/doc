import psycopg2
from datetime import datetime

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    dbname="omop_cdm_54",
    user="postgres",
    password="postgres"
)
cursor = conn.cursor()

# 正确的查询 - 统计有实际翻译内容的
cursor.execute("""
    SELECT COUNT(*) AS total, 
           COUNT(*) - COUNT(concept_name_cn) AS untranslated,
           COUNT(concept_name_cn) AS has_name_cn_field,
           COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 END) AS actually_translated
    FROM omop_cdm_54.concept
""")
result = cursor.fetchone()
total, has_field, actually_translated, untranslated = result

# 获取总量
cursor.execute("SELECT COUNT(*) FROM omop_cdm_54.concept")
total_count = cursor.fetchone()[0]

cursor.close()
conn.close()

print("=" * 60)
print(f"数据库查询结果:")
print(f"  总量：{total_count}")
print(f"  concept_name_cn 字段非 NULL: {has_field}")
print(f"  真正有翻译内容 (非 NULL 且非空): {actually_translated}")
print(f"  未翻译：{untranslated}")
print(f"  进度：{actually_translated / total_count * 100:.2f}%")
print("=" * 60)