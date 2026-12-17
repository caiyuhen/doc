import sys
import sqlite3
try:
    conn = sqlite3.connect(r'D:\d\sql\omop_cdm_54.sqlite')
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM concept")
    row = cur.fetchone()
    total = row[0]
    translated = row[1]
    progress = (translated / total * 100) if total > 0 else 0
    
    print(f"总概念数：{total:,}")
    print(f"已翻译：{translated:,}")
    print(f"进度：{progress:.2f}%")
    
    conn.close()
except sqlite3.Error as e:
    print(f"数据库错误：{e}")
except Exception as e:
    print(f"错误：{e}")