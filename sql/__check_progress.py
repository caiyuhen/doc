#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Check translation progress - with time info"""
import psycopg2
from datetime import datetime

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()

# 总行数
cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept")
total = cur.fetchone()[0]

# 有翻译内容的（非空字符串）
cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
translated = cur.fetchone()[0]

# 只有 NULL 的
cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL")
null_count = cur.fetchone()[0]

# 空字符串的
cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn = ''")
empty_count = cur.fetchone()[0]

print(f"总概念数：{total:,}")
print(f"实际翻译（非空）: {translated:,} ({translated/total*100:.2f}%)")
print(f"NULL 值：{null_count:,}")
print(f"空字符串：{empty_count:,}")

conn.close()