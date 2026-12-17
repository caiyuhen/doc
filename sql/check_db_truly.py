"""
检查 OMOP CDM 翻译进度
"""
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
    
    # 正确的查询：只统计有实际翻译内容的
    cur.execute("""
        SELECT 
            COUNT(*) AS total,
            COUNT(concept_name_cn) AS translated,
            SUM(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 ELSE 0 END) AS truly_translated
        FROM omop_cdm_54.concept
    """)
    row = cur.fetchone()
    total, translated, truly_translated = row[0], row[1], row[2]
    
    print(f"总量 (total): {total:,}")
    print(f"有翻译字段 (COUNT): {translated:,}")
    print(f"真正有内容的 (NOT NULL AND != ''): {truly_translated:,}")
    
    if total > 0:
        print(f"\n进度: {truly_translated/total*100:.2f}% ({truly_translated:,}/{total:,})")
    
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"数据库查询失败：{e}")