import psycopg2
import sys
from datetime import datetime

try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='omop_cdm_54',
        user='postgres',
        password='postgres'
    )
    cur = conn.cursor()
    
    # Correct query - exclude empty strings
    cur.execute("""
        SELECT COUNT(*) AS total, 
               COUNT(*) FILTER (WHERE concept_name_cn IS NOT NULL AND concept_name_cn != '') AS translated
        FROM omop_cdm_54.concept;
    """)
    
    result = cur.fetchone()
    total, translated = result
    progress_pct = (translated / total * 100) if total > 0 else 0
    
    print(f"Total concepts: {total:,}")
    print(f"Translated: {translated:,}")
    print(f"Progress: {progress_pct:.2f}%")
    print(f"Remaining: {total - translated:,}")
    
    # Try to get rate from log if available
    print("\n=== Translation Status ===")
    print(f"Total: {total:,} concepts")
    print(f"Translated: {translated:,} ({progress_pct:.2f}%)")
    print(f"Remaining: {total - translated:,} concepts")
    
    cur.close()
    conn.close()
    
except Exception as e:
    print(f"Database error: {e}", file=sys.stderr)
    sys.exit(1)