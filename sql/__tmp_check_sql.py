import sqlite3
conn = sqlite3.connect('D:/d/sql/omop_cdm_54.sqlite')
cursor = conn.cursor()
cursor.execute('SELECT COUNT(*) as total FROM concept')
total = cursor.fetchone()[0]
cursor.execute('SELECT COUNT(*) FROM concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != \'\'')
translated = cursor.fetchone()[0]
print(f'Total: {total}')
print(f'Translated: {translated}')
print(f'Percentage: {translated/total*100:.2f}%')
cursor.close()
conn.close()