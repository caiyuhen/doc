#!/usr/bin/env python3
"""快速查询 SQLite 数据库翻译进度"""
import sqlite3
import os

db_path = 'D:/d/sql/omop_cdm_54.db'
if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    
    # 查询总数
    cur.execute('SELECT COUNT(*) FROM concept')
    total = cur.fetchone()[0]
    
    # 查询已翻译数（排除 NULL 和空字符串）
    cur.execute(
        'SELECT COUNT(*) FROM concept '
        'WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ""'
    )
    translated = cur.fetchone()[0]
    
    percent = (translated / total * 100) if total else 0
    
    print(f"📊 翻译进度（SQLite）:")
    print(f"   总记录数：    {total:,}")
    print(f"   已翻译：      {translated:,}")
    print(f"   进度：        {percent:.4f}%")
    
    conn.close()
else:
    print(f"❌ 数据库文件不存在：{db_path}")