import psycopg2

try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='omop_cdm_54',
        user='postgres',
        password='postgres'
    )
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
    result = cur.fetchone()
    total = result[0]
    translated = result[1]
    progress = (translated / total * 100) if total > 0 else 0
    print(f"Total: {total:,}")
    print(f"Translated: {translated:,}")
    print(f"Progress: {progress:.2f}%")
    cur.close()
    conn.close()
except Exception as e:
    print(f"Error: {e}")