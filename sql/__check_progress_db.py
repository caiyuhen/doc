import psycopg2

DB_CONFIG = {
    'host': 'localhost', 'port': 5432,
    'dbname': 'omop_cdm_54', 'user': 'postgres', 'password': 'postgres'
}

conn = psycopg2.connect(**DB_CONFIG)
cur = conn.cursor()
cur.execute("SELECT COUNT(*), SUM(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 ELSE 0 END) FROM omop_cdm_54.concept")
row = cur.fetchone()
total = row[0]
translated = row[1] if row[1] else 0
percentage = (translated / total) * 100 if total > 0 else 0
print(f'Total: {total}, Translated: {translated}, Percentage: {percentage:.2f}%')
cur.close()
conn.close()