import psycopg2
conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
row = cur.fetchone()
total = row[0]
translated = row[1]
cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
actual = cur.fetchone()[0]
print(f'Total: {total:,}')
print(f'With concept_name_cn (COUNT field): {translated:,}')
print(f'Actual translated (NOT NULL and != ""): {actual:,}')
cur.close()
conn.close()