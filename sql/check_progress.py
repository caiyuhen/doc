import sys
sys.path.insert(0, 'D:/d/sql/venv/Lib/site-packages')
import psycopg2
conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cur.fetchone()[0]
cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
tran = cur.fetchone()[0]
print(f'Total: {total}')
print(f'Actually Translated: {tran}')
print(f'Progress: {tran/total*100:.2f}%')
