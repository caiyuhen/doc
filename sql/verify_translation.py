import psycopg2
import sys

conn = None

try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='omop_cdm_54',
        user='postgres',
        password='postgres'
    )
    cur = conn.cursor()
    
    # Get total count
    cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
    total = cur.fetchone()[0]
    
    # Get translated count (not null and not empty)
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    translated = cur.fetchone()[0]
    
    # Get some sample empty/NULL values
    cur.execute("SELECT concept_id, concept_name, concept_name_cn FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL OR concept_name_cn = '' LIMIT 5")
    samples = cur.fetchall()
    
    # Get some sample translated values
    cur.execute("SELECT concept_id, concept_name, concept_name_cn FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '' LIMIT 5")
    translated_samples = cur.fetchall()
    
    pending = total - translated
    percentage = (translated / total * 100) if total else 0
    
    print("=" * 70)
    print("翻译进度检查报告")
    print("=" * 70)
    print(f"总条目数：{total:,}")
    print(f"已翻译 (有实际内容): {translated:,}")
    print(f"待翻译/空值：{pending:,}")
    print(f"实际进度：{percentage:.4f}%")
    print()
    
    print("样本 - 已翻译:")
    for row in translated_samples:
        print(f"  {row[0]}: {row[1][:30]:<30} -> {row[2][:30]}")
    print()
    
    print("样本 - 待翻译 (NULL 或空):")
    for row in samples:
        print(f"  {row[0]}: {row[1][:30]:<30} -> NULL/空")
    
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"错误：{e}")
    sys.exit(1)
finally:
    if conn:
        conn.close()