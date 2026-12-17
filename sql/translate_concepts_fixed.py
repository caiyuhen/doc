#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
OMOP CDM concept_name -> concept_name_cn LLM translation script.
Single-threaded for maximum reliability on single-GPU LLM server.
Numbered format (ID|translation) for robust parsing.
"""

import psycopg2
import requests
import time
import sys
from psycopg2.extras import execute_values
from datetime import datetime

# ========== CONFIG ==========
DB_CONFIG = {
    'host': 'localhost', 'port': 5432,
    'dbname': 'omop_cdm_54', 'user': 'postgres', 'password': 'postgres'
}

LLM_ENDPOINT = "http://192.168.0.214:8802/v1/chat/completions"
MODEL_NAME = "default"

# Batch settings
BATCH_SIZE = 50
COMMIT_EVERY = 500

# RAG settings
USE_RAG = True
RAG_TOP_K = 5

# ========== LOGGING ==========
def log(msg):
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    line = f"{timestamp} {msg}"
    print(line, flush=True)
    try:
        with open("translate_progress.log", "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except:
        pass

# ========== DATABASE FUNCTIONS ==========
def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)

def get_pending_concepts(conn, batch_size):
    """获取待翻译的概念，跳已经翻译的"""
    cur = conn.cursor()
    cur.execute("""
        SELECT c.concept_id, c.concept_name
        FROM omop_cdm_54.concept c
        WHERE c.concept_name_cn IS NULL
        ORDER BY c.concept_id
        LIMIT %s
    """, (batch_size,))
    results = cur.fetchall()
    cur.close()
    return results

def update_translations(conn, translations):
    """批量更新翻译结果"""
    cur = conn.cursor()
    sql = """
        UPDATE omop_cdm_54.concept
        SET concept_name_cn = v.cn
        FROM (VALUES %s) AS v(concept_id, cn)
        WHERE concept.concept_id = v.concept_id
    """
    execute_values(cur, sql, translations)
    conn.commit()
    cur.close()

def count_pending(conn):
    """统计待翻译数量"""
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL")
    count = cur.fetchone()[0]
    cur.close()
    return count

# ========== LLM FUNCTIONS ==========
def translate_with_llm(concept_name):
    """使用 LLM 翻译概念名称"""
    try:
        response = requests.post(
            LLM_ENDPOINT,
            json={
                "model": MODEL_NAME,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are an expert medical terminology translator. Translate English medical terms to accurate Chinese terms used in Chinese medical practice. Be professional and precise."
                    },
                    {
                        "role": "user",
                        "content": f"Translate this medical concept name to Chinese: {concept_name}"
                    }
                ],
                "temperature": 0.3
            },
            timeout=60
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"].strip()
    except Exception as e:
        log(f"LLM 请求失败：{e}")
        return None

def get_rag_context(conn, concept_name, top_k=5):
    """获取相关概念作为 RAG 上下文"""
    if not USE_RAG:
        return None
    
    cur = conn.cursor()
    cur.execute("""
        SELECT concept_name, concept_name_cn
        FROM omop_cdm_54.concept
        WHERE concept_name_cn IS NOT NULL
        ORDER BY concept_name LCASE LIKE %s
        LIMIT %s
    """, (f"%{concept_name[:20]}%", top_k))
    results = cur.fetchall()
    cur.close()
    return [f"{r[0]} -> {r[1]}" for r in results]

# ========== MAIN PROCESS ==========
def main():
    log("=" * 70)
    log("OMOP CDM concept_name LLM translation started")
    log(f"Config: batch={BATCH_SIZE}, rag={USE_RAG}, commit_every={COMMIT_EVERY}")
    
    try:
        conn = get_db_connection()
        
        pending = count_pending(conn)
        total = 5710355  # Known total
        translated_count = total - pending
        progress = (translated_count / total * 100) if total > 0 else 0
        
        log(f"Pending: {pending:,} concepts to translate")
        log(f"Already translated: {translated_count:,} ({progress:.2f}%)")
        log(f"Estimated: ~{pending/1.2/3600:.0f}h ({pending/1.2/3600/30:.0f}d) at 1.2 terms/sec")
        log("=" * 70)
        
        batch = []
        commit_counter = 0
        
        while True:
            batch = get_pending_concepts(conn, BATCH_SIZE)
            
            if not batch:
                log("No more concepts to translate. Complete!")
                break
            
            log(f"Processing batch: {len(batch)} concepts (IDs: {batch[0][0]}-{batch[-1][0]})")
            
            translations = []
            for concept_id, concept_name in batch:
                # Get RAG context
                rag_context = get_rag_context(conn, concept_name)
                
                # Translate
                if rag_context:
                    translated = translate_with_llm(f"Context: {';\n'.join(rag_context)}\nConcept: {concept_name}")
                else:
                    translated = translate_with_llm(concept_name)
                
                if translated:
                    translations.append((concept_id, translated))
                    log(f"  {concept_id}: {concept_name} -> {translated}")
                else:
                    log(f"  {concept_id}: {concept_name} -> [FAILED]")
            
            # Update database
            if translations:
                update_translations(conn, translations)
                commit_counter += len(translations)
                
                if commit_counter >= COMMIT_EVERY:
                    log(f"Committed {commit_counter} translations")
                    commit_counter = 0
            
            # Sleep to avoid rate limiting
            time.sleep(0.5)
        
        conn.close()
        log("Translation complete!")
        
    except KeyboardInterrupt:
        log("Interrupted by user")
    except Exception as e:
        log(f"Error: {e}")
        import traceback
        log(traceback.format_exc())

if __name__ == "__main__":
    main()