import subprocess
import os

psql_path = r"C:\Program Files\PostgreSQL\16\bin\psql.exe"

if os.path.exists(psql_path):
    print(f"Found: {psql_path}")
else:
    # Find psql
    for path in [
        r"C:\Program Files\PostgreSQL\16\bin\psql.exe",
        r"C:\Program Files\PostgreSQL\15\bin\psql.exe",
        r"C:\Program Files\PostgreSQL\14\bin\psql.exe"
    ]:
        if os.path.exists(path):
            psql_path = path
            break
    
    if os.path.exists(psql_path):
        print(f"Found: {psql_path}")
    else:
        print("PostgreSQL not found, trying to locate...")
        result = subprocess.run(['where', 'psql.exe'], capture_output=True, text=True)
        print(result.stdout or result.stderr)