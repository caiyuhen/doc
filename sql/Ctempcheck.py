import psycopg2

try:
    conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) as total FROM omop_cdm_54.concept')
    total = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    translated = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    pct = translated/total*100
    print(f'Total: {total:,}')
    print(f'Translated: {translated:,}')
    print(f'Progress: {pct:.2f}%')
except Exception as e:
    print(f'Error: {e}')
