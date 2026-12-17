import psycopg2

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()

cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
translated = cur.fetchone()[0]

percent = (translated / total) * 100 if total > 0 else 0

print(f"总数：{total:,}")
print(f"实际翻译数：{translated:,}")
print(f"进度：{percent:.2f}%")

cur.close()
conn.close()