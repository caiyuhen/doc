import sqlite3

conn = sqlite3.connect('D:/d/sql/omop_schema.sqlite')
cur = conn.cursor()

cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
translated = cur.fetchone()[0]

progress = round(translated / total * 100, 2)

print(f'Total: {total}')
print(f'Translated: {translated}')
print(f'Progress: {progress}%')

conn.close()