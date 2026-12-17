import psycopg2
import sys

try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='omop_cdm_54',
        user='postgres',
        password='postgres'
    )
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
    row = cur.fetchone()
    total = row[0]
    translated = row[1]
    percentage = (translated / total * 100) if total > 0 else 0
    print(f'total={total}')
    print(f'translated={translated}')
    print(f'percentage={percentage:.2f}%')
    cur.close()
    conn.close()
    sys.exit(0)
except Exception as e:
    print(f'Error: {e}', file=sys.stderr)
    sys.exit(1)