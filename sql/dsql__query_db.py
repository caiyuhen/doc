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
    cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated, COUNT(*) - COUNT(concept_name_cn) AS empty FROM omop_cdm_54.concept')
    result = cur.fetchone()
    if result:
        total, translated, empty = result
        percentage = (translated / total * 100) if total > 0 else 0
        print(f"Total: {total:,}")
        print(f"Translated (non-empty): {translated:,}")
        print(f"Empty/NULL: {empty:,}")
        print(f"Progress: {percentage:.2f}%")
    else:
        print("No results")
    conn.close()
except Exception as e:
    print(f"Error: {e}")