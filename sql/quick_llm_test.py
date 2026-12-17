#!/usr/bin/env python
import os, time

for key in list(os.environ.keys()):
    if 'proxy' in key.lower() and key != 'CODEBUDDY_SERVICE_PROXY_URL':
        del os.environ[key]

import requests

print("Testing LLM server...")
print("URL: http://192.168.0.214:8802/v1/chat/completions")
print("Timeout: 120 seconds")
print()

# Test 1: Simple GET
print("1. Simple GET / :")
try:
    resp = requests.get('http://192.168.0.214:8802/', timeout=5)
    print(f"   Status: {resp.status_code}")
except Exception as e:
    print(f"   FAILED: {e}")

# Test 2: Post with minimal payload
print("\n2. POST with minimal payload:")
LLM_HEADERS = {
    'Authorization': 'Bearer 467e395934ab0b80da2b4f9cc9df28a51fbda2fc184e3e0d',
    'Content-Type': 'application/json'
}
payload = {
    'model': 'default',
    'messages': [{'role': 'user', 'content': 'A'}],
    'temperature': 0.1,
    'max_tokens': 50,
}

start = time.time()
try:
    resp = requests.post('http://192.168.0.214:8802/v1/chat/completions', json=payload, headers=LLM_HEADERS, timeout=60)
    print(f"   Time: {time.time()-start:.1f}s, Status: {resp.status_code}")
    if resp.status_code == 200:
        content = resp.json()['choices'][0]['message']['content']
        print(f"   ✅ Response: {content[:50]}")
except Exception as e:
    print(f"   FAILED after {time.time()-start:.1f}s: {e}")