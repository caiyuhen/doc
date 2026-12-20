import sqlite3
from datetime import datetime

conn = sqlite3.connect(r'D:\d\sql\omop_cdm_54.db')
cur = conn.cursor()
cur.execute('SELECT COUNT(*) FROM concept')
total = cur.fetchone()[0]
cur.execute('SELECT COUNT(*) FROM concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ""')
translated = cur.fetchone()[0]
percentage = (translated / total * 100) if total > 0 else 0
print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Database Check:")
print(f"Total: {total:,}")
print(f"Translated: {translated:,}")
print(f"Percentage: {percentage:.2f}%")
cur.close()
conn.close()