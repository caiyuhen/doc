import psycopg2
from datetime import datetime

try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='omop_cdm_54',
        user='postgres',
        password='postgres'
    )
    cur = conn.cursor()
    
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept")
    total = cur.fetchone()[0]
    
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    translated = cur.fetchone()[0]
    
    progress = (translated / total * 100) if total > 0 else 0
    
    print(f"\n翻译进度:")
    print(f"  总量：{total:,}")
    print(f"  已翻译：{translated:,}")
    print(f"  进度：{progress:.2f}%")
    print(f"  剩余待翻译：{total - translated:,}")
    
    cur.close()
    conn.close()
except Exception as e:
    print(f"错误：{e}")
