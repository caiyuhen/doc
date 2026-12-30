import sqlite3
conn = sqlite3.connect('D:/d/sql/omop_cdm_54.db')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) FROM concept')
total = cur.fetchone()[0]
cur.execute("SELECT COUNT(*) FROM concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
translated = cur.fetchone()[0]
print(f'Total: {total}')
print(f'Translated: {translated}')
print(f'Progress: {translated/total*100:.2f}%')
conn.close()