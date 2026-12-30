import psycopg2
try:
    conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total, SUM(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 ELSE 0 END) AS translated FROM omop_cdm_54.concept")
    result = cur.fetchone()
    print(f"Total: {result[0]}, Translated: {result[1]}")
    print(f"Progress: {result[1]/result[0]*100:.2f}%")
    conn.close()
except Exception as e:
    print(f"Error: {e}")
