import psycopg2

conn = psycopg2.connect(
    host='localhost',
    database='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != \'\''\'')
count = cur.fetchone()[0]
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cur.fetchone()[0]
cur.close()
conn.close()

print(f"Total concepts: {total}")
print(f"Translated (non-empty): {count}")
print(f"Progress: {count}/{total} = {(count/total*100):.2f}%")