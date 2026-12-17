#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""快速检查数据库翻译进度"""

import subprocess
import sys

# 使用 subprocess 调用正确的 python 路径和安装 psycopg2
print("正在安装 psycopg2...")
subprocess.run([
    "C:\\Users\\Administrator\\.workbuddy\\binaries\\python\\versions\\3.13.14\\python.exe",
    "-m", "pip", "install", "psycopg2-binary"
])

# 导入 psycopg2 并查询
import psycopg2

print("\n连接数据库...")
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    dbname="omop_cdm_54",
    user="postgres",
    password="postgres"
)
cursor = conn.cursor()
print("查询翻译进度...")
cursor.execute("SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept")
total, translated = cursor.fetchone()
percentage = (translated / total) * 100 if total > 0 else 0

print("\n" + "="*60)
print(f"总量：{total:,}")
print(f"已翻译：{translated:,}")
print(f"进度：{percentage:.2f}%")
print(f"剩余：{total - translated:,}")
print("="*60)

cursor.close()
conn.close()