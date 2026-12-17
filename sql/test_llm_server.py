#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""测试 LLM 服务器"""

import os

# Remove proxy
for key in list(os.environ.keys()):
    if 'proxy' in key.lower() and key != 'CODEBUDDY_SERVICE_PROXY_URL':
        del os.environ[key]

import requests
import json

LLM_URL = 'http://192.168.0.214:8802/v1/chat/completions'
LLM_HEADERS = {
    'Authorization': 'Bearer 467e395934ab0b80da2b4f9cc9df28a51fbda2fc184e3e0d',
    'Content-Type': 'application/json'
}

# Simple test
test_cases = [
    ("Simple", "Translate to Chinese: 1|Test", 30),
    ("No RAG", "将 1|Test 翻译为中文", 60),
    ("With RAG", "将 1|Test 翻译为中文", 60),
]

for name, prompt, timeout in test_cases:
    print(f"\n{name} (timeout={timeout}s):")
    payload = {
        'model': 'default',
        'messages': [{'role': 'user', 'content': prompt}],
        'temperature': 0.1,
        'max_tokens': 4000,
        'use_rag': ('RAG' in name)
    }
    
    try:
        start = __import__('time').time()
        resp = requests.post(LLM_URL, json=payload, headers=LLM_HEADERS, timeout=timeout)
        elapsed = __import__('time').time() - start
        print(f"  ⏱️  {elapsed:.1f}s, Status: {resp.status_code}")
        if resp.status_code == 200:
            content = resp.json()['choices'][0]['message']['content']
            print(f"  ✅ {content[:80]}")
        else:
            print(f"  ❌ {resp.text[:200]}")
    except Exception as e:
        print(f"  ❌ FAILED: {e}")