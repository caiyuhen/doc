#!/usr/bin/env python3
try:
    import psycopg2
except ImportError:
    import subprocess
    subprocess.run([r'D:\Users\Administrator\AppData\Local\Programs\Python\Python310\python.exe', '-m', 'pip', 'install', 'psycopg2-binary'])
    import psycopg2

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) AS total, COUNT(*) FILTER (WHERE concept_name_cn IS NOT NULL AND concept_name_cn != \'\') AS translated FROM omop_cdm_54.concept')
result = cur.fetchone()
total = result[0]
translated = result[1]
percentage = (translated / total * 100) if total > 0 else 0

print(f"Total concepts: {total:,}")
print(f"Translated (non-empty): {translated:,}")
print(f"Progress: {percentage:.2f}%")

conn.close()
