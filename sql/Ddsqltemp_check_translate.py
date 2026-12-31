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
    
    cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
    total = cur.fetchone()[0]
    
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    translated = cur.fetchone()[0]
    
    conn.close()
    
    pct = (translated / total * 100) if total else 0
    
    print(f'Total concepts: {total:,}')
    print(f'真正有翻译的：{translated:,}')
    print(f'实际进度：{pct:.2f}%')
    print(f'剩余待翻译：{total - translated:,}')
    
except Exception as e:
    print(f'Error: {e}')
