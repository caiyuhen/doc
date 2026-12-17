#!/usr/bin/env python
# -*- coding: utf-8 -*-
import psycopg2

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()

# 正确查询：只统计有实际翻译内容的 (排除空字符串)
cur.execute("""
    SELECT 
        COUNT(*) AS total,
        COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 END) AS translated,
        COUNT(CASE WHEN concept_name_cn IS NULL THEN 1 END) AS null_count,
        COUNT(CASE WHEN concept_name_cn = '' THEN 1 END) AS empty_count,
        COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 END) * 100.0 / COUNT(*) AS pct
    FROM omop_cdm_54.concept
""")
result = cur.fetchone()

print(f"总计：{int(result[0]):,}")
print(f"真正翻译完成：{int(result[1]):,}")
print(f"NULL 值：{int(result[2]):,}")
print(f"空字符串：{int(result[3]):,}")
print(f"进度：{float(result[4]):.2f}%")

cur.close()
conn.close()