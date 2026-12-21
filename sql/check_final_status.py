import psycopg2
import subprocess
import os

# Check current date for log filename
log_file = r'D:\d\sql\translate_progress.log'

# Check log file
if os.path.exists(log_file):
    with open(log_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        if lines:
            last_log = lines[-1].strip()
            print(f"Last log entry: {last_log}")
        else:
            print("⚠️ Log file is empty")
else:
    print("⚠️ Log file not found")

# Check process status
result = subprocess.run(['wmic', 'process', 'where', 'Name="python.exe"'], capture_output=True, text=True, encoding='gbk')
python_procs = []
for line in result.stdout.split('\n'):
    if 'translate_concepts.py' in line:
        python_procs.append(line.strip())

if python_procs:
    print(f"\n✅ Found {len(python_procs)} Python process(es) running translate_concepts.py:")
    for proc in python_procs:
        print(f"  - {proc}")
else:
    print("\n❌ No translate_concepts.py process found")

# Query database
try:
    conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
    cur = conn.cursor()
    
    # Get total count
    cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
    total = cur.fetchone()[0]
    
    # Get really translated count (not null AND not empty string)
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    translated = cur.fetchone()[0]
    
    conn.close()
    
    pct = (translated / total) * 100 if total > 0 else 0
    
    print(f"\n=== 翻译进度统计 ===")
    print(f"📊 总量：{total:,} 个概念")
    print(f"✅ 已翻译：{translated:,} 个概念")
    print(f"📈 进度：{pct:.2f}%")
    print(f"⏳ 待翻译：{total - translated:,} 个概念 ({100-pct:.2f}%)")
    
except Exception as e:
    print(f"\n❌ 数据库查询错误：{e}")