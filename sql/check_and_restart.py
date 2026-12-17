#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Quick check and restart script for translate_concepts.py"""
import subprocess
import sys
import os

# Check if script is running
def check_process():
    result = subprocess.run(['ps', 'aux'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    for line in result.stdout.split('\n'):
        if 'translate_concepts.py' in line and 'grep' not in line:
            return True
    return False

# Check log file age
def check_log_age(log_file):
    if not os.path.exists(log_file):
        return None
    mtime = os.path.getmtime(log_file)
    from datetime import datetime
    age = (datetime.now() - datetime.fromtimestamp(mtime)).total_seconds()
    return age

log_file = r'D:\d\sql\translate_progress.log'
if not check_process():
    print("No translation process running. Starting new process...")
else:
    log_age = check_log_age(log_file)
    if log_age and log_age > 900:  # 15 minutes
        print(f"Log not updated for {log_age/60:.1f} minutes. Process seems stuck.")
        print("Restarting...")
        subprocess.run(['taskkill', '/F', '/IM', 'python.exe'], stdout=subprocess.DEVNULL)

# Start new process
print("Starting translate_concepts.py...")
cmd = [
    r'C:\Users\Administrator\AppData\Local\Programs\Python\Python314\python.exe',
    r'D:\d\sql\translate_concepts.py'
]
subprocess.Popen(cmd, stdout=open(log_file, 'a', encoding='utf-8'),
                 stderr=subprocess.STDOUT, cwd='D:\\d\\sql')
print("New process started.")