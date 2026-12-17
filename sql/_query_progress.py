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
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) as total, COUNT(concept_name_cn) as translated FROM omop_cdm_54.concept')
    result = cur.fetchone()
    total = result[0]
    translated = result[1]
    percent = (translated/total)*100 if total > 0 else 0
    
    print('=' * 70)
    print(f'查询时间：{datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
    print('=' * 70)
    print(f'总量：          {total:,}')
    print(f'已翻译：{translated:,} (COUNT 统计，包含空字符串)')
    print(f'进度：{percent:.4f}%')
    print('=' * 70)
    
    # 正确查询
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    real_translated = cur.fetchone()[0]
    real_percent = (real_translated/total)*100 if total > 0 else 0
    
    print(f'\n✓ 真正有内容的翻译：{real_translated:,} ({real_percent:.4f}%)')
    
    conn.close()
except Exception as e:
    print(f'错误：{e}')