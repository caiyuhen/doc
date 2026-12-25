import psycopg2

conn = psycopg2.connect(
    host='localhost', 
    port=5432, 
    dbname='omop_cdm_54', 
    user='postgres', 
    password='postgres'
)
cur = conn.cursor()

# Check proper count: non-null AND non-empty
cur.execute("""
    SELECT 
        COUNT(*)::int AS total,
        COUNT(*) FILTER (WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '')::int AS properly_translated,
        COUNT(*) FILTER (WHERE concept_name_cn IS NULL)::int AS null_count,
        COUNT(*) FILTER (WHERE concept_name_cn = '')::int AS empty_count
    FROM omop_cdm_54.concept
""")
row = cur.fetchone()

print("=== OMOP CDM Translation Progress ===")
print(f"Total concepts: {row[0]}")
print(f"Properly translated (is not null and not empty): {row[1]}")
print(f"NULL count: {row[2]}")
print(f"Empty string count: {row[3]}")
print(f"Progress: {row[1]/row[0]*100:.2f}%")
print(f"Pending: {row[0]-row[1]}")

conn.close()