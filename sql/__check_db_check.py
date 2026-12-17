import psycopg2

try:
    conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) as total FROM omop_cdm_54.concept')
    row1 = cur.fetchone()
    total = row1[0]
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    row2 = cur.fetchone()
    translated_count = row2[0]
    
    # 详细的分类统计
    cur.execute("SELECT COUNT(CASE WHEN concept_name_cn IS NULL THEN 1 END) FROM omop_cdm_54.concept")
    null_count = cur.fetchone()[0]
    cur.execute("SELECT COUNT(CASE WHEN concept_name_cn = '' THEN 1 END) FROM omop_cdm_54.concept")
    empty_count = cur.fetchone()[0]
    
    pct = (translated_count / total * 100) if total > 0 else 0
    remaining = total - translated_count
    
    print('=' * 50)
    print('OMOP CDM 翻译进度报告')
    print('=' * 50)
    print(f'总量：{total:,}')
    print(f'真正翻译：{translated_count:,} ({pct:.2f}%)')
    print(f'空字符串：{empty_count:,}')
    print(f'NULL 值：{null_count:,}')
    print(f'待翻译：{remaining:,}')
    
    # 根据工作记忆估算速率
    print('=' * 50)
    print('预计：~1286 小时 (54 天) at 1.2 terms/sec')
    print('=' * 50)
    
    conn.close()
except Exception as e:
    print(f"错误：{e}")