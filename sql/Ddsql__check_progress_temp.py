import psycopg2
import time

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()

# 查询总数和翻译数
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cur.fetchone()[0]

cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ""')
actual_translated = cur.fetchone()[0]

pct = (actual_translated / total * 100) if total > 0 else 0

print(f"Total concepts: {total:,}")
print(f"Actual translated: {actual_translated:,}")
print(f"Progress: {pct:.6f}%")

cur.close()
conn.close()
