import psycopg2
conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()
cur.execute("SELECT COUNT(*) AS total, COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 END) AS translated FROM omop_cdm_54.concept")
row = cur.fetchone()
total, translated = row[0], row[1]
percent = (translated / total * 100) if total > 0 else 0
print('Total:', total)
print('Translated:', translated)
print('Percent:', round(percent, 2), '%')
cur.close()
conn.close()