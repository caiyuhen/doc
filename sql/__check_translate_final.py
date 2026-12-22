import psycopg2

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()

cur.execute('SELECT COUNT(*) as total FROM omop_cdm_54.concept')
total = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
translated = cur.fetchone()[0]

print(f"Total concepts: {total:,}")
print(f"Actually translated: {translated:,}")
print(f"Progress: {translated/total*100:.4f}%")

cur.close()
conn.close()