import psycopg2
import time

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres', connect_timeout=30)
cursor = conn.cursor()

# 查询总数
cursor.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cursor.fetchone()[0]

# 查询翻译数（排除 NULL 和空字符串）
cursor.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
translated = cursor.fetchone()[0]

# 查询待翻译数
cursor.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL OR concept_name_cn = ''")
pending = cursor.fetchone()[0]

# 计算百分比
percent = (translated / total) * 100 if total > 0 else 0

print(f"Total concepts: {total:,}")
print(f"Translated: {translated:,} ({percent:.2f}%)")
print(f"Pending: {pending:,} ({100-percent:.2f}%)")

# 查看几个样例
cursor.execute("SELECT concept_id, concept_name, concept_name_cn FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL LIMIT 3")
print("\nSample NULL records:")
for row in cursor.fetchall():
    print(f"  {row[0]}: {row[1][:60]}... -> NULL")

cursor.execute("SELECT concept_id, concept_name, concept_name_cn FROM omop_cdm_54.concept WHERE concept_name_cn = '' LIMIT 3")
print("\nSample empty string records:")
for row in cursor.fetchall():
    print(f"  {row[0]}: {row[1][:60]}... -> ''")

conn.close()