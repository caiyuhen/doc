import psycopg2
import datetime

try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='omop_cdm_54',
        user='postgres',
        password='postgres'
    )
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    
    now = datetime.datetime.now()
    total, translated = row[0], row[1]
    progress = (translated / total * 100) if total > 0 else 0
    
    print(f"{now.strftime('%Y-%m-%d %H:%M:%S')} - 查询结果:")
    print(f"  总量：{total:,}")
    print(f"  已翻译：{translated:,}")
    print(f"  进度：{progress:.2f}%")
    
except Exception as e:
    print(f"错误：{e}")