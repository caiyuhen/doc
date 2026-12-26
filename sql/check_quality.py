import sqlite3

conn = sqlite3.connect('omop_cdm_54.db')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ""')
valid = cur.fetchone()[0]
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL OR concept_name_cn = ""')
invalid = cur.fetchone()[0]
total = valid + invalid
print(f"Valid translations: {valid} ({valid/total*100:.2f}%)")
print(f"Invalid/NULL: {invalid} ({invalid/total*100:.2f}%)")
print(f"Total: {total}")
cur.close()
conn.close()