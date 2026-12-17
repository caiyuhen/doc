#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""测试翻译脚本 - 修复代理问题"""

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

# 关键修复：不使用任何代理
session = requests.Session()
session.proxies = {
    'http': '',
    'https': ''
}

# 禁用 urllib3 的自动代理检测
requests.utils.default_proxy_url = lambda scheme: None

def log(msg):
    line = f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] {msg}'
    print(line, flush=True)
    try:
        with open(r'D:\d\sql\translate_progress.log', 'a', encoding='utf-8') as f:
            f.write(line + '\n')
    except:
        pass

def get_db_conn():
    return psycopg2.connect(**DB_CONFIG)

def get_pending_count(cur):
    cur.execute("SELECT count(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL OR concept_name_cn = ''")
    return cur.fetchone()[0]

def fetch_batch(cur, batch_size):
    cur.execute("""
        SELECT concept_id, concept_name 
        FROM omop_cdm_54.concept 
        WHERE concept_name_cn IS NULL OR concept_name_cn = ''
        ORDER BY concept_id 
        LIMIT %s
    """, (batch_size,))
    return cur.fetchall()

def call_llm(terms):
    """Call LLM API without proxy"""
    prompt = '将以下编号的英文医学术语翻译为中文。输出格式：编号 | 中文翻译，每行一个，保持编号顺序不变。\n' + \
             '\n'.join(f'{i+1}|{t}' for i, t in enumerate(terms))
    
    print(f"Prompt length: {len(prompt)} characters")
    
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
    
    print("Sending request to:", LLM_URL)
    
    # 使用 session 而不是直接 requests.post
    resp = session.post(LLM_URL, json=payload, headers=LLM_HEADERS, timeout=300)
    
    print(f"Response status: {resp.status_code}")
    print(f"Response headers: {dict(resp.headers)}")
    
    if resp.status_code != 200:
        raise Exception(f'HTTP {resp.status_code}: {resp.text[:200]}')
    
    content = resp.json()['choices'][0]['message']['content']
    results = {}
    for line in content.strip().split('\n'):
        line = line.strip()
        if not line:
            continue
        parts = line.split('|', 1)
        if len(parts) == 2:
            try:
                idx = int(parts[0].strip())
                trans = parts[1].strip()
                if trans:
                    results[idx] = trans
            except ValueError:
                continue
    return results

# Main test
log('=' * 60)
log('OMOP CDM concept_name LLM translation started (PROXY-FREE)')
log('Config: batch=50, rag=True, commit_every=500')

conn = get_db_conn()
cur = conn.cursor()

total_pending = get_pending_count(cur)
log(f'Pending: {total_pending:,} concepts to translate')

# Fetch and test translate one batch
rows = fetch_batch(cur, 3)
print(f"\nTesting with {len(rows)} terms...")

for row in rows:
    print(f"  - {row[0]}: {row[1][:40]}")

try:
    log("Calling LLM API...")
    results = call_llm([r[1] for r in rows])
    print(f"\n✅ Translation successful! Got {len(results)} results:")
    for i, trans in results.items():
        print(f"  {i}: {trans}")
except Exception as e:
    print(f"\n❌ Translation FAILED: {e}")

cur.close()
conn.close()

log("Test completed.")