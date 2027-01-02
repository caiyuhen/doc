import psycopg2

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()

cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cur.fetchone()[0]

cur.execute("""SELECT COUNT(*) FROM omop_cdm_54.concept 
               WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''""")
translated = cur.fetchone()[0]

print(f'总量：{total:,}')
print(f'已翻译：{translated:,}')
if total > 0:
    print(f'进度：{translated/total*100:.2f}%')

cur.close()
conn.close()