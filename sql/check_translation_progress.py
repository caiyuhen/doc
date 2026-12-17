#!/usr/bin/env python
"""检查数据库翻译进度"""
import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()

# 查询总量
cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
total = cur.fetchone()[0]

# 查询已翻译（概念名称不为空且不为纯空格）
cur.execute("""
    SELECT COUNT(*) 
    FROM omop_cdm_54.concept 
    WHERE concept_name_cn IS NOT NULL 
    AND TRIM(concept_name_cn) != ''
""")
translated = cur.fetchone()[0]

# 计算未翻译
remaining = total - translated
progress = translated / total * 100

print(f'总量：{total:,}')
print(f'已翻译：{translated:,}')
print(f'未翻译：{remaining:,}')
print(f'进度：{progress:.2f}%')

cur.close()
conn.close()