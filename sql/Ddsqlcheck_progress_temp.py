import psycopg2
conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cursor = conn.cursor()
cursor.execute('SELECT COUNT(*)::int FROM omop_cdm_54.concept')
total = cursor.fetchone()[0]
cursor.execute('SELECT COUNT(*)::int FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != \'\''')
translated = cursor.fetchone()[0]
conn.close()
print(f'Total: {total:,}')
print(f'Translated: {translated:,}')
print(f'Progress: {translated/total*100:.2f}%')
print(f'Pending: {total-translated:,}')
