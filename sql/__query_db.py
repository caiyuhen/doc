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
    
    # 查询总数和有翻译的数量
    cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
    total, translated = cur.fetchone()
    
    # 查询真实翻译数量（非空）
    cur.execute("""SELECT COUNT(*) FROM omop_cdm_54.concept 
                   WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''""")
    real_translated = cur.fetchone()[0]
    
    cur.close()
    conn.close()
    
    print(f"Total concepts: {total:,}")
    print(f"Have translation (not null): {translated:,}")
    print(f"Real translation (non-empty): {real_translated:,}")
    print(f"Progress: {(real_translated/total)*100:.2f}%")
    
except Exception as e:
    print(f"Error: {e}")