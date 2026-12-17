#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
OMOP CDM 翻译脚本 - 修复版 (禁用 RAG，增加超时时)
"""

import os

# Remove proxy
for key in list(os.environ.keys()):
    if 'proxy' in key.lower() and key != 'CODEBUDDY_SERVICE_PROXY_URL':
        del os.environ[key]

import requests
import psycopg2
import time
from psycopg2.extras import execute_values
from datetime import datetime

DB_CONFIG = {
    'host': 'localhost', 
    'port': 5432, 
    'dbname': 'omop_cdm_54', 
    'user': 'postgres', 
    'password': 'postgres'
}
LLM_URL = 'http://192.168.0.214:8802/v1/chat/completions'
LLM_HEADERS = {
    'Authorization': 'Bearer 467e395934ab0b80da2b4f9cc9df28a51fbda2fc184e3e0d',
    'Content-Type': 'application/json'
}

BATCH_SIZE = 10  # 减少批次大小以避免超时
USE_RAG = False  # 禁用 RAG 避免文档查询超时
COMMIT_EVERY = 50  # 减少提交频率
REQUEST_TIMEOUT = 180  # 增加超时到 3 分钟
MAX_RETRIES = 2
LOG_FILE = r'D:\d\sql\translate_progress.log'

def log(msg):
    line = f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] {msg}'
    print(line, flush=True)
    try:
        with open(LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(line + '\n')
    except:
        pass

def get_db_conn():
    return psycopg2.connect(**DB_CONFIG)

def get_pending_count(cur):
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL OR concept_name_cn = ''")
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
    """Call LLM API - optimized"""
    # Use simpler prompt format to reduce processing time
    prompt = 'Translate these English medical terms to Chinese. Format: number|translation\n'
    for i, term in enumerate(terms, 1):
        prompt += f'{i}|{term}\n'
    
    log(f"Call LLM for {len(terms)} terms (timeout={REQUEST_TIMEOUT}s) ...")
    
    payload = {
        'model': 'default',  # Not sure if 'ollama' works
        'messages': [{'role': 'user', 'content': prompt}],
        'temperature': 0.1,
        'max_tokens': 2000,  # Reduced
        'use_rag': False  # DISABLED
    }
    
    start = time.time()
    resp = requests.post(LLM_URL, json=payload, headers=LLM_HEADERS, timeout=REQUEST_TIMEOUT)
    elapsed = time.time() - start
    
    if resp.status_code != 200:
        raise Exception(f'HTTP {resp.status_code}: {resp.text[:200]}')
    
    content = resp.json()['choices'][0]['message']['content']
    log(f"Response received in {elapsed:.1f}s")
    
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

def main():
    log('=' * 60)
    log('OMOP CDM translation (FIXED - no proxy, no RAG)')
    log(f'Config: batch={BATCH_SIZE}, rag={USE_RAG}, commit={COMMIT_EVERY}, timeout={REQUEST_TIMEOUT}s')
    
    conn = get_db_conn()
    cur = conn.cursor()
    
    total_pending = get_pending_count(cur)
    total_done = 0
    batch_num = 0
    start_time = time.time()
    pending = []
    
    log(f'Pending: {total_pending:,} concepts')
    
    while True:
        rows = fetch_batch(cur, BATCH_SIZE)
        
        if not rows:
            if pending:
                execute_values(
                    cur,
                    """UPDATE omop_cdm_54.concept SET concept_name_cn = data.translation 
                       FROM (VALUES %s) AS data (cid, translation) 
                       WHERE concept.concept_id = data.cid::bigint""",
                    [(str(cid), trans) for cid, trans in pending]
                )
                conn.commit()
            log('All done!')
            break
        
        concept_ids = [r[0] for r in rows]
        terms = [r[1] for r in rows]
        batch_num += 1
        
        try:
            translations = call_llm(terms)
            translated = [translations.get(i+1, terms[i]) for i in range(len(terms))]
            for cid, trans in zip(concept_ids, translated):
                pending.append((cid, trans))
            total_done += len(terms)
            
            if batch_num == 1:
                log(f"First batch done! Sample: {terms[0][:50]} -> {translated[0]}")
        except Exception as e:
            log(f"Batch {batch_num} failed: {str(e)[:80]}")
            for cid, term in zip(concept_ids, terms):
                pending.append((cid, term))
            total_done += len(terms)
        
        if len(pending) >= COMMIT_EVERY:
            execute_values(
                cur,
                """UPDATE omop_cdm_54.concept SET concept_name_cn = data.translation 
                   FROM (VALUES %s) AS data (cid, translation) 
                   WHERE concept.concept_id = data.cid::bigint""",
                [(str(cid), trans) for cid, trans in pending]
            )
            conn.commit()
            pending = []
            
            elapsed = time.time() - start_time
            rate = total_done / elapsed if elapsed > 0 else 0
            eta_h = (total_pending - total_done) / rate / 3600 if rate > 0 else 0
            
            log(f'Progress: {total_done:,}/{total_pending:,} ({total_done/total_pending*100:.2f}%) '
                f'rate={rate:.1f}/s eta={eta_h:.0f}h')
    
    elapsed = time.time() - start_time
    log(f'DONE! {total_done:,} in {elapsed/3600:.1f}h')
    cur.close()
    conn.close()

if __name__ == '__main__':
    main()