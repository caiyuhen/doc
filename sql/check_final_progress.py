#!/usr/bin/env python
import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()

# 总数量
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cur.fetchone()[0]

# 真正有翻译的数量（排除 NULL 和空字符串）
cur.execute("""
    SELECT COUNT(*) 
    FROM omop_cdm_54.concept 
    WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''
""")
translated = cur.fetchone()[0]

# 无翻译的数量
cur.execute("""
    SELECT COUNT(*) 
    FROM omop_cdm_54.concept 
    WHERE concept_name_cn IS NULL OR concept_name_cn = ''
""")
pending = cur.fetchone()[0]

percent = (translated / total) * 100 if total > 0 else 0

print(f"✅ 翻译进度检查报告")
print(f"=" * 60)
print(f"总数量 (Total):        {total:,}")
print(f"已翻译 (Translated):   {translated:,}")
print(f"待翻译 (Pending):      {pending:,}")
print(f"进度 (Progress):      {percent:.2f}%")
print(f"=" * 60)

if percent >= 99.99:
    print(f"✅ 翻译任务已基本完成！")
    print(f"📊 状态：无需重启，任务已完成")
elif percent >= 90:
    print(f"✅ 翻译进度良好，继续运行中...")
else:
    print(f"⚠️  翻译进行中，可能尚未完成")

cur.close()
conn.close()