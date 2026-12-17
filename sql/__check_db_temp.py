import psycopg2
import sys
sys.path.insert(0, 'C:/Users/Administrator/.workbuddy/binaries/python/envs/default/lib/site-packages')

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) as total, COUNT(concept_name_cn) as translated FROM omop_cdm_54.concept')
row = cur.fetchone()
print(f'total={row[0]}, translated={row[1]}, progress={row[1]/row[0]*100:.2f}%')
cur.close()
conn.close()