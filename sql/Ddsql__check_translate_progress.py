import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()
cur.execute('SELECT COUNT(*) AS total, COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != \'\' THEN 1 END) AS translated FROM omop_cdm_54.concept')
row = cur.fetchone()
print(f'Total: {row[0]}, Translated: {row[1]}')
cur.close()
conn.close()
