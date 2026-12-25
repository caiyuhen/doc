#!/usr/bin/env python
# -*- coding: utf-8 -*-
import psycopg2

conn = psycopg2.connect(
    host='localhost', port=5432,
    dbname='omop_cdm_54', user='postgres', password='postgres'
)
cur = conn.cursor()
# 正确查询：排除空字符串和 NULL
cur.execute('SELECT COUNT(*) AS total, SUM(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != \'\' THEN 1 ELSE 0 END) AS translated FROM omop_cdm_54.concept;')
total, translated = cur.fetchone()
pct = (translated / total) * 100
print(f'Total: {total:,}')
print(f'Translated: {translated:,}')
print(f'Progress: {pct:.2f}%')
cur.close()
conn.close()