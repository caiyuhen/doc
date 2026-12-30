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
result = cur.fetchone()
print(f"Total: {result[0]}, Translated: {result[1]}")
cur.close()
conn.close()