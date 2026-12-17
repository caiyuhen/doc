#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Quick DB check for translation progress"""

import subprocess
import sys

# Use system Python
python_path = "D:/Users/Administrator/AppData/Local/Programs/Python/Python310/python.exe"

# Try to connect and query
try:
    # Check if psycopg2 exists in system Python
    result = subprocess.run(
        [python_path, "-c", 
         "import psycopg2; conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres'); cur = conn.cursor(); cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept'); row = cur.fetchone(); total = row[0]; translated = row[1]; pct = (translated / total * 100) if total > 0 else 0; print(f'Total: {total:,}'); print(f'Translated: {translated:,}'); print(f'Progress: {pct:.2f}%'); cur.close(); conn.close()"],
        capture_output=True, text=True, timeout=60
    )
    print("=== Database Query Result ===")
    print(result.stdout)
    if result.stderr:
        print("Stderr:", result.stderr)
except FileNotFoundError:
    print("❌ Python310 not found at expected path")
    print("Trying system Python...")
    try:
        result = subprocess.run(
            ["python", "-c", 
             "import psycopg2; conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres'); cur = conn.cursor(); cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept'); row = cur.fetchone(); total = row[0]; translated = row[1]; pct = (translated / total * 100) if total > 0 else 0; print(f'Total: {total:,}'); print(f'Translated: {translated:,}'); print(f'Progress: {pct:.2f}%'); cur.close(); conn.close()"],
            capture_output=True, text=True, timeout=60
        )
        print("=== Database Query Result ===")
        print(result.stdout)
        if result.stderr:
            print("Stderr:", result.stderr)
    except Exception as e:
        print(f"❌ Error: {e}")