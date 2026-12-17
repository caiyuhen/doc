import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()
cur.execute("SELECT count(*) FROM omop_cdm_54.concept")
total = cur.fetchone()[0]
cur.execute("SELECT count(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
done = cur.fetchone()[0]
cur.close()
conn.close()

print(f'Total: {total:,}')
print(f'Done: {done:,}')
print(f'Progress: {done/total*100:.2f}%')
print(f'Pending: {total - done:,}')

# Clean up this file
import os
os.remove(os.path.abspath(__file__))