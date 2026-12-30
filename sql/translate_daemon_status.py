#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
翻译脚本守护进程 - 监控翻译完成状态并持续报告
"""

import psycopg2
import time
from datetime import datetime

DB_CONFIG = {
    'host': 'localhost', 'port': 5432,
    'dbname': 'omop_cdm_54', 'user': 'postgres', 'password': 'postgres'
}

LOG_FILE = r'D:\d\sql\translate_daemon_status.log'

def log(msg):
    line = f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] {msg}'
    print(line, flush=True)
    try:
        with open(LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(line + '\n')
    except:
        pass

def get_progress():
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
    total = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn <> ''")
    translated = cur.fetchone()[0]
    cur.close()
    conn.close()
    return total, translated

def main():
    log("Translation Status Monitor Started")
    log("=" * 60)
    
    while True:
        try:
            total, translated = get_progress()
            progress = translated / total * 100
            
            if progress >= 100:
                log(f"✅ 翻译已完成！")
                log(f"总量：{total:,} terms")
                log(f"已翻译：{translated:,} terms (100.00%)")
                log(f"状态：任务已完成，无需继续翻译")
                log("=" * 60)
                log("守护进程将每分钟报告一次状态")
            
            log(f"进度：{translated:,}/{total:,} ({progress:.2f}%)")
            log("-" * 60)
            
            time.sleep(60)  # 每分钟检查一次
        except Exception as e:
            log(f"错误：{e}")
            time.sleep(60)

if __name__ == '__main__':
    main()