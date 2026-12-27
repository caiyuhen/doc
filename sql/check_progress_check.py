import psycopg2
conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) AS total FROM omop_cdm_54.concept')
total = cur.fetchone()[0]
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '"'"''"'"''"'"'')
translated = cur.fetchone()[0]
percentage = float(translated * 100) / float(total) if total > 0 else 0
print(f'Total: {total:,}')
print(f'Translated: {translated:,}')
print(f'Progress: {percentage:.2f}%')
conn.close()