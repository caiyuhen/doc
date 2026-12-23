"""Quick database progress check"""
import psycopg2

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    dbname="omop_cdm_54",
    user="postgres",
    password="postgres"
)
cur = conn.cursor()

# Correct query: count non-null and non-empty translations
cur.execute("""
    SELECT 
        COUNT(*) AS total,
        COUNT(concept_name_cn) AS with_value,
        SUM(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 ELSE 0 END) AS truly_translated
    FROM omop_cdm_54.concept
""")

row = cur.fetchone()
total, with_value, truly_translated = row

print(f"\n=== Translation Progress Check ===")
print(f"Total concepts: {total:,}")
print(f"With concept_name_cn value (including empty): {with_value:,}")
print(f"Truly translated (non-null and non-empty): {truly_translated:,}")

if total > 0:
    pct = (truly_translated / total) * 100
    print(f"Progress: {pct:.2f}%")

cur.close()
conn.close()