import psycopg2

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()

# 查询真正的翻译进度（排除 NULL 和空字符串）
cur.execute('''
    SELECT 
        COUNT(*) AS total,
        COUNT(concept_name_cn) AS counted,
        SUM(CASE WHEN concept_name_cn IS NULL OR concept_name_cn = '' THEN 0 ELSE 1 END) AS translated
    FROM omop_cdm_54.concept
''')

total, counted, translated = cur.fetchone()
pct = (translated/total*100) if total > 0 else 0

print(f'Total concepts: {total:,}')
print(f'COUNT() result: {counted:,}')
print(f'Translated (non-empty): {translated:,}')
print(f'NULL/Empty: {total-translated:,}')
print(f'Percentage: {pct:.4f}%')

cur.close()
conn.close()