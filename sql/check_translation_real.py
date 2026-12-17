#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""验证 OMOP concept_name_cn 翻译数据的真实性"""

import psycopg2

DB_CONFIG = {
    'host': 'localhost', 
    'port': 5432,
    'dbname': 'omop_cdm_54', 
    'user': 'postgres', 
    'password': 'postgres'
}

def verify_translation():
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    
    print("=" * 80)
    print("OMOP CDM 翻译数据真实性验证")
    print("=" * 80)
    
    # 1. 统计总数
    cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
    total = cur.fetchone()[0]
    print(f"\n1. 总概念数量：{total:,}")
    
    # 2. 统计 concept_name_cn 为 NULL 或空的数量
    cur.execute("""
        SELECT COUNT(*) 
        FROM omop_cdm_54.concept 
        WHERE concept_name_cn IS NULL OR concept_name_cn = ''
    """)
    null_count = cur.fetchone()[0]
    print(f"2. concept_name_cn 为 NULL 或空的数量：{null_count:,}")
    
    # 3. 统计有翻译的数量
    cur.execute("""
        SELECT COUNT(*) 
        FROM omop_cdm_54.concept 
        WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''
    """)
    has_translation = cur.fetchone()[0]
    print(f"3. 有翻译的数量：{has_translation:,}")
    
    # 4. 计算百分比
    percentage = has_translation * 100.0 / total if total > 0 else 0
    print(f"4. 翻译完成比例：{percentage:.2f}%")
    
    # 5. 检查前 10 个概念
    print("\n5. 检查前 10 个概念的翻译情况:")
    cur.execute("""
        SELECT concept_id, concept_name, concept_name_cn 
        FROM omop_cdm_54.concept 
        ORDER BY concept_id 
        LIMIT 10
    """)
    rows = cur.fetchall()
    for row in rows:
        status = "✅" if row[2] else "❌"
        print(f"   {status} ID {row[0]}: {row[1]:40s} -> {row[2]}")
    
    # 6. 检查随机采样的 20 个概念
    print("\n6. 随机采样检查 (20 个概念):")
    cur.execute("""
        SELECT concept_id, concept_name, concept_name_cn 
        FROM omop_cdm_54.concept 
       WHERE concept_id >= 1000000 
        ORDER BY random() 
        LIMIT 20
    """)
    rows = cur.fetchall()
    for row in rows:
        status = "✅" if row[2] else "❌"
        display_name = row[1][:35] + "..." if len(row[1]) > 35 else row[1]
        display_cn = row[2][:35] + "..." if row[2] and len(row[2]) > 35 else (row[2] or "")
        print(f"   {row[0]}: {display_name:40s} -> {display_cn}")
    
    # 7. 检查 ID=1 的详细信息
    print("\n7. ID=1 的详细信息:")
    cur.execute("""
        SELECT concept_id, concept_code, concept_name, concept_class_id, 
               standard_concept, concept_name_cn 
        FROM omop_cdm_54.concept 
        WHERE concept_id = 1
    """)
    row = cur.fetchone()
    if row:
        print(f"   concept_id:       {row[0]}")
        print(f"   concept_code:     {row[1]}")
        print(f"   concept_name:     {row[2]}")
        print(f"   concept_class_id: {row[3]}")
        print(f"   standard_concept: {row[4]}")
        print(f"   concept_name_cn:  {row[5]}")
    
    # 8. 统计有翻译的概念的样本
    print("\n8. 随机检查 10 个已翻译的概念:")
    cur.execute("""
        SELECT concept_id, concept_name, concept_name_cn 
        FROM omop_cdm_54.concept 
        WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''
        ORDER BY random() 
        LIMIT 10
    """)
    rows = cur.fetchall()
    for row in rows:
        print(f"   ID {row[0]}: {row[1]:50s} -> {row[2]}")
    
    # 9. 总结
    print("\n" + "=" * 80)
    if has_translation == 0:
        print("⚠️  警告：数据库中没有翻译数据！")
    elif has_translation < total * 0.1:
        print("⚠️  警告：翻译数据严重不足！")
    else:
        print(f"✅ 翻译数据存在：{has_translation:,} 条 ({percentage:.2f}%)")
    
    print("=" * 80)
    
    cur.close()
    conn.close()

if __name__ == "__main__":
    verify_translation()