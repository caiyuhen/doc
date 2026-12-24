import sqlite3
import os

db_path = r"D:\d\sql\omop_cdm_54.db"
if not os.path.exists(db_path):
    print(f"ERROR: Database not found: {db_path}")
    exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("""
    SELECT 
        COUNT(*) as total,
        COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 END) as translated
    FROM concept
""")
result = cursor.fetchone()
total, translated = result

print(f"总量 (Total): {total:,}")
print(f"已翻译 (Translated): {translated:,}")
if total > 0:
    print(f"进度 (Progress): {translated/total*100:.2f}%")
    print(f"剩余 (Remaining): {total-translated:,}")

cursor.close()
conn.close()