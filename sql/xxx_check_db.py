import sqlite3
import datetime

conn = sqlite3.connect('D:/d/sql/dsqlomop_cdm_54.db')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) as total FROM omop_cdm_54.concept')
total = cur.fetchone()[0]
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ""')
translated = cur.fetchone()[0]
conn.close()

print(f'Total: {total}')
print(f'Translated: {translated}')
print(f'Percentage: {(translated/total*100):.2f}%')
print(f'Pending: {total - translated}')