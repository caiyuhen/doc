import psycopg2

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()
cur.execute("SELECT COUNT(*) AS total, COUNT(*) FILTER (WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '') AS translated FROM omop_cdm_54.concept")
row = cur.fetchone()
total, translated = row[0], row[1]
percentage = (translated / total * 100) if total > 0 else 0
print(f'Total: {total:,}')
print(f'Translated: {translated:,}')
print(f'Progress: {percentage:.2f}%')
cur.close()
conn.close()
