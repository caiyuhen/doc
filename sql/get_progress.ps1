import subprocess

cmd = r'D:\d\sql\psql\psql.exe -h localhost -U postgres -d omop_cdm_54 -t -c "SELECT COUNT(*),SUM(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != \'\' THEN 1 ELSE 0 END) FROM omop_cdm_54.concept"'

result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print(result.stdout.strip())
if result.stderr:
    print("STDERR:", result.stderr)