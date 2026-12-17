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
    
    # 查询 1：总数量
    cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
    total = cur.fetchone()[0]
    
    # 查询 2：concept_name_cn IS NOT NULL AND 非空字符串
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    real_translated = cur.fetchone()[0]
    
    # 查询 3: COUNT(concept_name_cn) - 会统计空字符串
    cur.execute('SELECT COUNT(concept_name_cn) FROM omop_cdm_54.concept')
    false_translated = cur.fetchone()[0]
    
    print(f'Total concepts: {total:,}')
    print(f'NULL 或空字符串：{total - real_translated:,}')
    print(f'真正有翻译的：{real_translated:,}')
    print(f'COUNT(concept_name_cn)（包括空字符串）: {false_translated:,}')
    print(f'实际进度：{(real_translated/total)*100:.2f}%')
    
    cur.close()
    conn.close()
except Exception as e:
    print(f"Error: {e}")