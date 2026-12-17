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
    row = cur.fetchone()
    
    total = row[0]
    translated = row[1]
    progress = round(translated / total * 100, 2) if total else 0
    
    print('=' * 60)
    print('OMOP CDM Translation Database Check')
    print('=' * 60)
    print(f'Total concepts: {total:,}')
    print(f'Translated: {translated:,}')
    print(f'Progress: {progress}%')
    print('=' * 60)
    
    cur.close()
    conn.close()
except Exception as e:
    print(f'Error: {e}')