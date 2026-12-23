import sqlite3
from datetime import datetime

# Database paths
db_paths = [
    r'D:\d\sql\omop_cdm_54.db',
    r'D:\d\sql\dsqlomop_cdm_54.db',
    r'D:\d\sql\omop_cdm.db'
]

for db_path in db_paths:
    try:
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute('SELECT COUNT(*) FROM concept')
        total = cur.fetchone()[0]
        cur.execute('SELECT COUNT(*) FROM concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ""')
        translated = cur.fetchone()[0]
        percentage = (translated / total * 100) if total > 0 else 0
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Database Check ({db_path}):")
        print(f"Total: {total:,}")
        print(f"Translated: {translated:,}")
        print(f"Percentage: {percentage:.2f}%")
        cur.close()
        conn.close()
        break
    except Exception as e:
        print(f"Error with {db_path}: {e}")
        continue