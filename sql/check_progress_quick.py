#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Quick database progress check"""

import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cur = conn.cursor()
cur.execute("""
    SELECT COUNT(*) AS total,
           (SELECT COUNT(*) FROM omop_cdm_54.concept
            WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '') AS translated
    FROM omop_cdm_54.concept LIMIT 1
""")
result = cur.fetchone()
total = result[0]
translated = result[1]
percentage = (translated / total * 100) if total > 0 else 0
print(f'Total concepts: {total:,}')
print(f'Translated (valid): {translated:,}')
print(f'Progress: {percentage:.4f}%')
cur.close()
conn.close()