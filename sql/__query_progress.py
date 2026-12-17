import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()
cur.execute("SELECT COUNT(*) AS total, SUM(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn <> '' THEN 1 ELSE 0 END) AS translated FROM omop_cdm_54.concept")
result = cur.fetchone()
cur.close()
conn.close()

total = result[0]
translated = result[1]
percentage = (translated / total * 100) if total > 0 else 0

print(f"Total: {total:,}")
print(f"Translated: {translated:,}")
print(f"Percentage: {percentage:.2f}%")