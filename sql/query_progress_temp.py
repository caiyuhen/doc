import psycopg2
import sys

try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='omop_cdm_54',
        user='postgres',
        password='postgres'
    )
    cur = conn.cursor()
    cur.execute('''
        SELECT COUNT(*) AS total, COUNT(*) AS translated 
        FROM omop_cdm_54.concept 
        WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''
    ''')
    result = cur.fetchone()
    
    total = result[0]
    translated = result[1]
    percent = (translated / total * 100) if total > 0 else 0
    
    print(f"总计：{total:,}")
    print(f"已翻译：{translated:,}")
    print(f"进度：{percent:.2f}%")
    print(f"\n进度信息：{translated:,}/{total:,} ({percent:.2f}%)")
    
    sys.exit(0)
    cur.close()
    conn.close()
except Exception as e:
    print(f"错误：{e}")
    sys.exit(1)