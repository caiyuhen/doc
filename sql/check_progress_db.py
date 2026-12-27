import psycopg2
conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()
cur.execute(
    """SELECT COUNT(*), 
              COUNT(CASE WHEN concept_name_cn != '' AND concept_name_cn IS NOT NULL THEN 1 END) 
       FROM omop_cdm_54.concept"""
)
result = cur.fetchone()
total, truly_translated = result
percent = (truly_translated / total * 100) if total > 0 else 0
cur.close()
conn.close()
print(f"总量：{total:,}")
print(f"真正翻译：{truly_translated:,}")
print(f"进度：{percent:.2f}%")