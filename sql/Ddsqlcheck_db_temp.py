
import psycopg2
conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()
cur.execute('SELECT COUNT(*)::int, COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '''' THEN 1 END)::int FROM omop_cdm_54.concept')
row = cur.fetchone()
total, translated = row
print(f'Total concepts: {total}')
print(f'Actually translated: {translated}')
print(f'Progress: {translated/total*100:.2f}%')
conn.close()

