#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Quick database check script"""
import sys
sys.path.insert(0, 'C:/Users/Administrator/.workbuddy/binaries/python/envs/default')

try:
    import pymysql
    conn = pymysql.connect(host='localhost', port=5432, database='omop_cdm_54', user='postgres', password='postgres')
    with conn.cursor() as cur:
        cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM concept')
        result = cur.fetchone()
        print(f"Total: {result[0]}, Translated: {result[1]}, Progress: {(result[1]/result[0]*100):.2f}%")
    conn.close()
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)