import pyperclip
import psycopg2
from datetime import datetime

# 连接数据库
conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()

# 查询翻译进度
cur.execute("SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept")
total, translated = cur.fetchone()

cur.close()
conn.close()

# 计算进度
percentage = (translated / total * 100) if total else 0

print(f"=== OMOP CDM 翻译进度 ===")
print(f"已翻译：{translated:,} / {total:,}")
print(f"进度：{percentage:.2f}%")