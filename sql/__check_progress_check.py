import psycopg2
from datetime import datetime

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cursor = conn.cursor()

# 正确的查询：只统计有实际翻译内容的
cursor.execute('SELECT COUNT(*) AS total, COUNT(*) AS with_translation FROM omop_cdm_54.concept')
total_result = cursor.fetchone()
total = total_result[0]

cursor.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != \'\'')
translated_result = cursor.fetchone()
translated = translated_result[0]

cursor.execute('SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL OR concept_name_cn = \'\'')
pending = total - translated

pct = (translated / total * 100) if total > 0 else 0

print('=' * 60)
print(f'总量：{total:,}')
print(f'已翻译：{translated:,} (有效翻译)')
print(f'待翻译：{pending:,}')
print(f'进度：{pct:.2f}%')
print('=' * 60)

conn.close()