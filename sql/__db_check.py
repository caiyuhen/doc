import sqlite3

conn = sqlite3.connect(r'D:\d\sql\omop_cdm_54.db')
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM concept")
total = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
translated = cursor.fetchone()[0]

print(f"总量：{total:,}")
print(f"已翻译：{translated:,}")
if total > 0:
    print(f"进度：{translated/total*100:.2f}%")

cursor.close()
conn.close()