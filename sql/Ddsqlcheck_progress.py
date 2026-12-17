import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()

# 使用 NULLIF 排除空字符串
cur.execute('SELECT COUNT(*) AS total, COUNT(NULLIF(concept_name_cn, \'\')) AS actually_translated FROM omop_cdm_54.concept')
row = cur.fetchone()

print(f'Total: {row[0]}')
print(f'Actually Translated: {row[1]}')
print(f'Progress: {(row[1]/row[0]*100):.2f}%')

cur.close()
conn.close()
