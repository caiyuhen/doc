import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        dbname="omop_cdm_54",
        user="postgres",
        password="postgres"
    )
    cur = conn.cursor()
    
    # Get current counts
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept;")
    total = cur.fetchone()[0]
    
    cur.execute("SELECT COUNT(concept_name_cn) FROM omop_cdm_54.concept;")
    translated_count = cur.fetchone()[0]
    
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '';")
    actual_translated = cur.fetchone()[0]
    
    print(f"Total concepts: {total}")
    print(f"COUNT(concept_name_cn): {translated_count}")
    print(f"Actual translated (not NULL, not ''): {actual_translated}")
    
    # Check progress rate from logs if needed
    print(f"\nProgress: {actual_translated:,}/{total:,} ({100*actual_translated/total:.2f}%)")
    
    cur.close()
    conn.close()
except Exception as e:
    print(f"Database check failed: {e}")