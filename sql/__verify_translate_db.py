import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    dbname="omop_cdm_54",
    user="postgres",
    password="postgres"
)
cur = conn.cursor()

# 查询 1: 总数和简单计数
cur.execute("SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept")
result = cur.fetchone()
print(f"=== Simple Count ===")
print(f"Total concepts: {result[0]}")
print(f"COUNT(concept_name_cn): {result[1]}")
print(f"Percentage: {result[1]/result[0]*100:.2f}%")

# 查询 2: 真正有翻译的内容 (排除 NULL 和空字符串)
cur.execute("""
    SELECT 
        COUNT(*) AS total,
        COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 END) AS truly_translated
    FROM omop_cdm_54.concept
""")
result = cur.fetchone()
print(f"\n=== Truly Translated (NOT NULL AND NOT EMPTY) ===")
print(f"Total: {result[0]}")
print(f"Truly translated: {result[1]}")
print(f"Percentage: {result[1]/result[0]*100:.2f}%")

# 查询 3: 统计各种状态
cur.execute("""
    SELECT 
        COUNT(*) FILTER (WHERE concept_name_cn IS NULL) AS null_count,
        COUNT(*) FILTER (WHERE concept_name_cn = '') AS empty_count,
        COUNT(*) FILTER (WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '') AS filled_count
    FROM omop_cdm_54.concept
""")
result = cur.fetchone()
print(f"\n=== Detailed Breakdown ===")
print(f"NULL values: {result[0]}")
print(f"Empty strings: {result[1]}")
print(f"Filled (translated): {result[2]}")

cur.close()
conn.close()