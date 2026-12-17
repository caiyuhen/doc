import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()
cur.execute("SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept")
total, translated = cur.fetchone()
cur.close()
conn.close()

print(f'Total: {total:,}')
print(f'Translated: {translated:,}')
print(f'Progress: {translated/total*100:.2f}%')