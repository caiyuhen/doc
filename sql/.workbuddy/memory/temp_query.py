import psycopg2
from psycopg2 import sql

conn = psycopg2.connect('host='localhost';port=5432;database='omop_cdm_54';user='postgres';password='postgres'')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
result = cur.fetchone()
print(f'Total: {result[0]}, Translated: {result[1]}')
if result[0] > 0:
    progress = (result[1] / result[0]) * 100
    print(f'Progress: {progress:.2f}%')
cur.close()
conn.close()

