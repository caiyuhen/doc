import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()
cur.execute('SELECT COUNT(*) as total, COUNT(concept_name_cn) as translated FROM omop_cdm_54.concept')
row = cur.fetchone()
total = row[0]
translated = row[1]
pct = (translated/total*100) if total > 0 else 0
print(f'{total};{translated};{pct:.2f}')
conn.close()