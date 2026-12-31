import psycopg2
import sys

try:
    conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
    row = cur.fetchone()
    total = row[0]
    translated = row[1]
    print(f'{total};{translated}')
    cur.close()
    conn.close()
except Exception as e:
    print(f'ERROR: {e}', file=sys.stderr)
    sys.exit(1)