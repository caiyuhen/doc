import psycopg2
import sys
sys.path.insert(0, "D:/d/sql")

try:
    conn = psycopg2.connect(host="localhost", port=5432, dbname="omop_cdm_54", user="postgres", password="postgres")
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept")
    total, translated = cur.fetchone()
    print(f"TOTAL:{total}")
    print(f"TRANSLATED:{translated}")
    print(f"PERCENTAGE:{(translated/total)*100:.2f}%" if total > 0 else "")
    cur.close()
    conn.close()
except Exception as e:
    print(f"ERROR:{e}")

