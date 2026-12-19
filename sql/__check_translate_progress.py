import sqlite3

conn = sqlite3.connect('D:/d/sql/omop_cdm_54.db')
cur = conn.cursor()
cur.execute("SELECT COUNT(*) AS total FROM omop_cdm_54.concept")
total_row = cur.fetchone()
total = total_row[0]
cur.execute("SELECT COUNT(*) AS translated FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
translated_row = cur.fetchone()
translated = translated_row[0]
progress = (translated / total * 100) if total > 0 else 0
print(f'Total: {total}')
print(f'Translated: {translated}')
print(f'Progress: {round(progress, 2)}%')
cur.close()
conn.close()