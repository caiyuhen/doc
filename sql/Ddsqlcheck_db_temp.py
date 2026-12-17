import psycopg2
conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) as total, COUNT(CASE WHEN concept_name_cn IS NOT NULL and concept_name_cn != '' THEN 1 END) as translated FROM omop_cdm_54.concept")
row = cursor.fetchone()
if row[1]:
    progress = row[1]/row[0]*100
    print(f'Total: {row[0]}, Translated: {row[1]}, Progress: {progress:.2f}%')
else:
    print(f'Total: {row[0]}, Translated: 0, Progress: 0%')
conn.close()
