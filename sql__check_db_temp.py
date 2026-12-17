import psycopg2
from datetime import datetime

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()

# 查询总数
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cur.fetchone()[0]

# 查询有翻译记录的数量（包含空字符串的总数）
cur.execute('SELECT COUNT(concept_name_cn) FROM omop_cdm_54.concept')
translated_count = cur.fetchone()[0]

# 查询实际有内容的数量（正确的方式）
cur.execute("""SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''""")
real_translated = cur.fetchone()[0]

cur.close()
conn.close()

print(f'总量：{total:,}')
print(f'有翻译记录（含空字符串）：{translated_count:,}')
print(f'实际已翻译：{real_translated:,}')
print(f'进度：{real_translated/total*100:.2f}%')