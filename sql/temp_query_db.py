import psycopg2

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cur.fetchone()[0]
cur.execute('SELECT COUNT(concept_name_cn) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != \'\' ')
translated = cur.fetchone()[0]
cur.execute('''
    SELECT COUNT(*) FROM omop_cdm_54.concept 
    WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '' 
    AND id > (
        SELECT MAX(id) FROM omop_cdm_54.concept WHERE concept_name_cn != ''
    ) - 102500
''')
# Use the latest progress from log
print(f'{total}|{translated}')