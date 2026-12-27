import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cur.fetchone()[0]
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != \'\''')
actual = cur.fetchone()[0]
cur.execute('SELECT COUNT(concept_name_cn) FROM omop_cdm_54.concept')
counted = cur.fetchone()[0]
print('Total:', total)
print('COUNT(concept_name_cn):', counted)
print('Actual translated:', actual)
print(f'Progress: {actual:,}/{total:,} ({100*actual/total:.2f}%)')
cur.close()
conn.close()