import psycopg2

DB_CONFIG = {
    'host': 'localhost', 'port': 5432,
    'dbname': 'omop_cdm_54', 'user': 'postgres', 'password': 'postgres'
}

try:
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    
    # 查询正确进度
    cur.execute("""
        SELECT 
            COUNT(*) AS total,
            COUNT(*) FILTER (WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '') AS translated,
            COUNT(*) FILTER (WHERE concept_name_cn IS NULL OR concept_name_cn = '') AS pending
        FROM omop_cdm_54.concept
    """)
    row = cur.fetchone()
    total, translated, pending = row
    
    # 计算百分比
    percent = (translated / total * 100) if total > 0 else 0
    
    print(f"=== 数据库翻译进度查询 ===")
    print(f"总量：{total:,}")
    print(f"已翻译 (非空): {translated:,}")
    print(f"待翻译：{pending:,}")
    print(f"进度：{percent:.2f}%")
    print(f"最后更新：2026-11-09 16:27")
    
    cur.close()
    conn.close()
except Exception as e:
    print(f"查询错误：{e}")