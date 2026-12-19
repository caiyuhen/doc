#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Quick database progress checker with updated path"""
import sys
# Add venv to path
sys.path.insert(0, r'C:\Users\Administrator\AppData\Local\Programs\Python\Python314\Lib\site-packages')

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
    
    # Get total count
    cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
    total = cur.fetchone()[0]
    
    # Get translated count (excluding NULL and empty strings)
    cur.execute("""
        SELECT COUNT(*) FROM omop_cdm_54.concept 
        WHERE concept_name_cn IS NOT NULL 
        AND concept_name_cn != ''
    """)
    done = cur.fetchone()[0]
    
    percentage = (done / total) * 100 if total > 0 else 0
    
    print(f'已翻译：{done:,} / {total:,}')
    print(f'进度：{percentage:.2f}%')
    
    # Calculate ETA (1.2 terms/sec as per log)
    remaining = total - done
    estimated_seconds = remaining / 1.2
    hours = estimated_seconds / 3600
    days = hours / 24
    print(f'预计剩余时间：{hours:.1f}h ({days:.1f}天)')
    
    cur.close()
    conn.close()
except Exception as e:
    print(f'Error: {e}')
    sys.exit(1)