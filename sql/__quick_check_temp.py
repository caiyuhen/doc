#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Quick database progress check"""

import subprocess
from datetime import datetime
import re
import os

# 1. Check processes
print("=" * 60)
result = subprocess.run(
    'wmic process where "Name=\'python.exe\' and CommandLine like \'%translate_concepts%\'" get CommandLine,ProcessId',
    shell=True, capture_output=True, text=True
)
lines = result.stdout.strip().split('\n')
procs = [l for l in lines if l.strip() and 'CommandLine' not in l and 'ProcessId' not in l and l.strip()]
print(f"Found {len(procs)} Python process(es) running translate_concepts.py:")
for p in procs:
    print(f"  PID: {p.split()[-1] if p.split() else 'unknown'}")

# 2. Check log file
log_file = r'D:\d\sql\translate_progress.log'
if os.path.exists(log_file):
    with open(log_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    last_line = lines[-1].strip() if lines else ""
    # Extract timestamp from last log line
    match = re.search(r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]', last_line)
    if match:
        last_time = datetime.strptime(match.group(1), '%Y-%m-%d %H:%M:%S')
        now = datetime.now()
        diff = (now - last_time).total_seconds()
        print(f"\nLog file last updated: {match.group(1)}")
        print(f"Time since last update: {diff/60:.1f} minutes")
        if diff > 900:  # 15 minutes
            print("⚠️ Log has NOT updated in 15+ minutes - script may be STUCK")
        else:
            print("✅ Log is being updated")
            
        # Show last progress line
        for line in reversed(lines):
            if 'Progress:' in line:
                print(f"\nLast progress log: {line.strip()}")
                break
else:
    print(f"Log file not found: {log_file}")