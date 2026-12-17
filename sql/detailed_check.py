import psycopg2

conn = psycopg2.connect(
    host='localhost', 
    port=5432, 
    dbname='omop_cdm_54', 
    user='postgres', 
    password='postgres'
)
cur = conn.cursor()

cur.execute('SELECT COUNT(*) AS total FROM omop_cdm_54.concept')
total = cur.fetchone()[0]

cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL')
null_count = cur.fetchone()[0]

cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn = \'\'')
empty_count = cur.fetchone()[0]

cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != \'\'')
translated_count = cur.fetchone()[0]

print(f'Total: {total:,}')
print(f'NULL: {null_count:,}')
print(f'Empty: {empty_count:,}')
print(f'Translated: {translated_count:,}')
print(f'Pending: {null_count + empty_count:,}')

cur.close()
conn.close()