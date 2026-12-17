import psycopg2

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cursor = conn.cursor()
cursor.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
result = cursor.fetchone()
total = result[0]
translated = result[1]
percentage = (translated / total * 100) if total > 0 else 0
print(f'Total: {total:,}')
print(f'Translated: {translated:,}')
print(f'Progress: {percentage:.2f}%')
conn.close()