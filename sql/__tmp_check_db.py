import psycopg2
try:
    conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) total, COUNT(concept_name_cn) translated FROM omop_cdm_54.concept')
    result = cursor.fetchone()
    print(f'{result[0]}|{result[1]}')
    conn.close()
except Exception as e:
    print(f'ERROR: {e}')