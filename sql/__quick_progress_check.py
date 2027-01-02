import sqlite3
import sys

db_path = r"D:\d\sql\omop_cdm_54.db"
try:
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total FROM concept")
    total = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) AS translated FROM concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    translated = cur.fetchone()[0]
    percentage = (translated / total * 100) if total > 0 else 0
    print(f"Total: {total:,}")
    print(f"Translated: {translated:,}")
    print(f"Progress: {percentage:.2f}%")
    conn.close()
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)