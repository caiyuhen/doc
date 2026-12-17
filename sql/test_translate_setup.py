#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""测试翻译脚本的初始部分"""

import psycopg2
import requests
from datetime import datetime

DB_CONFIG = {
    'host': 'localhost', 
    'port': 5432, 
    'dbname': 'omop_cdm_54', 
    'user': 'postgres', 
    'password': 'postgres'
}
LLM_URL = 'http://192.168.0.214:8802/v1/chat/completions'

def log(msg):
    line = f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] {msg}'
    print(line, flush=True)

# Test 1: 获取待翻译数量
print("=" * 80)
print("Test 1: Database connection and pending count")
conn = psycopg2.connect(**DB_CONFIG)
cur = conn.cursor()
cur.execute("SELECT count(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL OR concept_name_cn = ''")
pending = cur.fetchone()[0]
print(f"Pending: {pending:,}")
cur.close()
conn.close()
print("✅ Database OK\n")

# Test 2: 获取第一批次数据
print("=" * 80)
print("Test 2: Fetch first batch")
conn = psycopg2.connect(**DB_CONFIG)
cur = conn.cursor()
cur.execute("""
    SELECT concept_id, concept_name 
    FROM omop_cdm_54.concept 
    WHERE concept_name_cn IS NULL OR concept_name_cn = ''
    ORDER BY concept_id 
    LIMIT 3
""")
rows = cur.fetchall()
print(f"Fetched {len(rows)} rows:")
for row in rows:
    print(f"  {row[0]}: {row[1][:50]}")
cur.close()
conn.close()
print("✅ Fetch OK\n")

# Test 3: 测试 LLM API 调用
print("=" * 80)
print("Test 3: LLM API connection test")
if rows:
    terms = [row[1] for row in rows]
    prompt = '将以下编号的英文医学术语翻译为中文。输出格式：编号 | 中文翻译，每行一个，保持编号顺序不变。\n' + \
             '\n'.join(f'{i+1}|{t}' for i, t in enumerate(terms))
    
    print(f"Prompt preview:\n{prompt[:200]}...\n")
    
    LLM_HEADERS = {
        'Authorization': 'Bearer 467e395934ab0b80da2b4f9cc9df28a51fbda2fc184e3e0d',
        'Content-Type': 'application/json'
    }
    
    payload = {
        'model': 'default',
        'messages': [{'role': 'user', 'content': prompt}],
        'temperature': 0.1,
        'max_tokens': 4000,
        'use_rag': True
    }
    
    try:
        print("Sending request to LLM...")
        resp = requests.post(LLM_URL, json=payload, headers=LLM_HEADERS, timeout=60)
        print(f"HTTP Status: {resp.status_code}")
        data = resp.json()
        print(f"Response preview: {str(data)[:300]}")
        print("✅ LLM API OK\n")
    except Exception as e:
        print(f"❌ LLM API FAILED: {e}\n")

print("=" * 80)
print("All tests completed!")