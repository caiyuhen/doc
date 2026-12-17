#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""快速检查数据库翻译进度"""

import sys
import subprocess

# 下载 psycopg2
subprocess.run([sys.executable, '-m', 'pip', 'install', 'psycopg2-binary', '-q'])

import psycopg2

try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='omop_cdm_54',
        user='postgres',
        password='postgres'
    )
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept")
    row = cur.fetchone()
    total = row[0]
    translated = row[1]
    progress = (translated / total * 100) if total > 0 else 0
    
    print(f"总概念数：{total:,}")
    print(f"已翻译：{translated:,}")
    print(f"进度：{progress:.2f}%")
    
    conn.close()
except Exception as e:
    print(f"数据库查询错误：{e}")