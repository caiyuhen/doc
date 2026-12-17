#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Quick status check script"""

import subprocess
import psycopg2
from datetime import datetime, timedelta

# Check process
print("=" * 80)
print("PROCESS CHECK")
print("=" * 80)
result = subprocess.run(
    ['tasklist', '/FI', 'IMGNAME eq python.exe'],
    capture_output=True, text=True
)
has_process = 'translate_concepts.py' in result.stdout
print(f"translate_concepts.py running: {has_process}")

# Check log
print("\n" + "=" * 80)
print("LOG CHECK")
print("=" * 80)
try:
    with open(r'D:\d\sql\translate_progress.log', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        if lines:
            last_line = lines[-1].strip()
            print(f"Last log: {last_line}")
            # Extract timestamp
            if '[' in last_line and ']' in last_line:
                timestamp_str = last_line.split('[')[1].split(']')[0]
                try:
                    last_time = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
                    diff = datetime.now() - last_time
                    print(f"Time since last log: {diff.total_seconds()/60:.1f} minutes")
                    if diff.total_seconds() > 900:  # 15 minutes
                        print("⚠️  SCRIPT LIKELY STUCK (no log update for >15 min)")
                except:
                    pass
except Exception as e:
    print(f"Error reading log: {e}")

# Check database
print("\n" + "=" * 80)
print("DATABASE CHECK")
print("=" * 80)
try:
    conn = psycopg2.connect(
        host='localhost', port=5432,
        dbname='omop_cdm_54', user='postgres', password='postgres'
    )
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
    total = cursor.fetchone()[0]
    cursor.execute(
        'SELECT COUNT(*) FROM omop_cdm_54.concept '
        'WHERE concept_name_cn IS NOT NULL AND concept_name_cn != \'\''
    )
    translated = cursor.fetchone()[0]
    progress = translated / total * 100 if total > 0 else 0
    
    print(f"Total concepts: {total:,}")
    print(f"Translated: {translated:,}")
    print(f"Progress: {progress:.2f}%")
    cursor.close()
    conn.close()
except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 80)
print("RECOMMENDATION")
print("=" * 80)
if not has_process:
    print("❌ Script NOT running - RESTART NEEDED")
elif datetime.now() - last_time > timedelta(minutes=15):
    print("❌ Script LIKELY STUCK - RESTART NEEDED")
else:
    print("✅ Script running normally")