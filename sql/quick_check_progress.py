"""Quick DB check for translation progress."""
import sys
sys.path.insert(0, '/d/sql/venv/bin')

import psycopg2
import os

# Try to use venv psycopg2
os.environ['PATH'] = r'D:\d\sql\venv\Scripts;' + os.environ['PATH']

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        dbname="omop_cdm_54",
        user="postgres",
        password="postgres"
    )
    cur = conn.cursor()
    cur.execute("""
        SELECT COUNT(*) AS total, 
               COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 END) AS actually_translated
        FROM omop_cdm_54.concept
    """)
    row = cur.fetchone()
    total = row[0]
    translated_nonempty = row[1]
    percentage = (translated_nonempty / total * 100) if total > 0 else 0
    
    print(f"=== Translation Progress Check ===")
    print(f"Total concepts: {total:,}")
    print(f"Actually translated (non-empty): {translated_nonempty:,} ({percentage:.2f}%)")
    print(f"Remaining: {total - translated_nonempty:,} ({100-percentage:.2f}%)")
    
    conn.close()
except Exception as e:
    print(f"Database connection error: {e}")
    print("Fallback: Using log file estimation...")
    
    # Fallback: estimate from log file
    try:
        with open(r"D:\d\sql\translate_progress.log", "r", encoding="utf-8") as f:
            lines = f.readlines()
            if lines:
                last_line = lines[-1].strip()
                print(f"Last log entry: {last_line}")
                
                # Extract count from log: "Progress: 57,500/5,398,685 (1.07%)"
                if "Progress:" in last_line:
                    parts = last_line.split("Progress:")
                    if len(parts) > 1:
                        count_part = parts[1].split()[0]
                        translated_from_log = int(count_part.replace(",", ""))
                        total_log = int(lines[-1].split("/")[1].split()[0].replace(",", ""))
                        print(f"Estimated from log - Translated: {translated_from_log:,}/{total_log:,} ({translated_from_log/total_log*100:.2f}%)")
    except Exception as log_err:
        print(f"Could not read log file either: {log_err}")