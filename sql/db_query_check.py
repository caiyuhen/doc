import subprocess
import sys

# Use Windows psql from PostgreSQL installation
psql_path = r"C:\Program Files\PostgreSQL\16\bin\psql.exe"

cmd = [
    psql_path,
    '-h', 'localhost',
    '-p', '5432',
    '-U', 'postgres',
    '-d', 'omop_cdm_54',
    '-c', 'SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated WITH NULLS FROM omop_cdm_54.concept;'
]

try:
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    print("Query 1 - COUNT(concept_name_cn):")
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    
    # Better query
    cmd2 = [
        psql_path,
        '-h', 'localhost',
        '-p', '5432',
        '-U', 'postgres',
        '-d', 'omop_cdm_54',
        '-t', '-A',
        '-c', 'SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != \"\";'
    ]
    result2 = subprocess.run(cmd2, capture_output=True, text=True, timeout=30)
    print("\nQuery 2 - NOT NULL AND NOT EMPTY:")
    print(result2.stdout)
    if result2.stderr:
        print("STDERR:", result2.stderr)
except Exception as e:
    print(f"Error: {e}")