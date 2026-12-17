import psycopg2
import sys

try:
    conn = psycopg2.connect(host="localhost", port=5432, dbname="omop_cdm_54", user="postgres", password="postgres")
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept")
    row = cur.fetchone()
    print(f"总量：{row[0]}")
    print(f"已翻译：{row[1]}")
    print(f"进度：{row[1]/row[0]*100:.2f}%" if row[0] > 0 else "无数据")
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    actual = cur.fetchone()[0]
    print(f"实际已翻译 (非 NULL 且非空): {actual}")
    print(f"实际进度：{actual/row[0]*100:.4f}%" if row[0] > 0 else "无数据")
    conn.close()
except Exception as e:
    print(f"数据库连接失败：{e}")
    sys.exit(1)
