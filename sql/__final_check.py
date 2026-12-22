import psycopg2

conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
cur = conn.cursor()

# 检查 NULL
cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NULL")
null_count = cur.fetchone()[0]

# 检查空字符串
cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn = ''")
empty_count = cur.fetchone()[0]

# 真正有翻译内容
cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
real_count = cur.fetchone()[0]

# 总量
cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept")
total_count = cur.fetchone()[0]

print(f'总量：{total_count:,}')
print(f'NULL: {null_count:,}')
print(f'空字符串：{empty_count:,}')
print(f'真正有翻译内容的：{real_count:,}')
print(f'进度：{(real_count/total_count*100):.2f}%')

conn.close()