"""检查翻译进度"""
import subprocess
import re
from datetime import datetime

print("=" * 60)
print("OMOP CDM 翻译脚本状态检查报告")
print("=" * 60)

# 1. 检查进程
print("\n1. 检查运行中的进程...")
result = subprocess.run(['tasklist', '/NH', '/FO', 'CSV'], capture_output=True, text=True, encoding='gbk')
processes = []
if result.returncode == 0:
    for line in result.stdout.split('\n'):
        if 'python.exe' in line:
            parts = line.replace('"', '').split(',')
            if len(parts) >= 3:
                cmdline = parts[4] if len(parts) > 4 else ''
                if 'translate_concepts.py' in cmdline:
                    processes.append(parts[0])

if processes:
    print(f"   ✅ 发现 {len(processes)} 个 translate_concepts.py 进程:")
    for pid in processes:
        print(f"      - PID: {pid}")
else:
    print("   ⚠️  未发现运行中的 translate_concepts.py 进程")

# 2. 检查日志
print("\n2. 检查翻译日志...")
log_file = "D:/d/sql/translate_progress.log"
if importlib.sys.version_info >= (3, 9):
    with open(log_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
else:
    with open(log_file, 'r', encoding='utf-8-sig') as f:
        lines = f.readlines()

if lines:
    last_line = lines[-1].strip()
    print(f"   最后一条日志：{last_line}")
    
    # 提取时间戳
    time_match = re.search(r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]', last_line)
    if time_match:
        log_time_str = time_match.group(1)
        log_time = datetime.strptime(log_time_str, '%Y-%m-%d %H:%M:%S')
        now = datetime.now()
        time_diff = now - log_time
        minutes_elapsed = time_diff.total_seconds() / 60
        
        print(f"\n   日志最后更新时间：{log_time_str}")
        print(f"   距现在已过：{minutes_elapsed:.1f} 分钟")
        
        if minutes_elapsed > 15:
            print(f"   ⚠️  日志超过 15 分钟未更新，可能卡死!")
        else:
            print(f"   ✅ 日志正常")
    else:
        print("   无法解析日志时间")
else:
    print("   ⚠️  日志文件为空")

# 3. 查询数据库
print("\n3. 查询数据库翻译进度...")
try:
    # 检查 psycopg2 是否可用
    try:
        import psycopg2
        has_psycopg2 = True
    except ImportError:
        has_psycopg2 = False
    
    if has_psycopg2:
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            dbname='omop_cdm_54',
            user='postgres',
            password='postgres'
        )
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) AS total, COUNT(*) - COUNT(concept_name_cn) AS untranslated FROM omop_cdm_54.concept")
        result = cur.fetchone()
        cur.close()
        conn.close()
        
        total = result[0]
        untranslated = result[1]
        translated = total - untranslated
        percentage = (translated / total * 100) if total > 0 else 0
        
        print(f"   总量：{total:,}")
        print(f"   已翻译：{translated:,}")
        print(f"   未翻译：{untranslated:,}")
        print(f"   进度：{percentage:.2f}%")
    else:
        print("   ⚠️  psycopg2 未安装，无法查询数据库")
        print("   请运行：pip install psycopg2-binary")
        
except Exception as e:
    print(f"   ❌ 查询失败：{e}")

# 4. 建议
print("\n4. 建议操作...")
if not processes:
    print("   ⚠️  脚本未运行，需要重启")
if importlib.sys.version_info >= (3, 9):
    pass
else:
    if importlib.sys.version_info >= (3, 9):
        pass

print("\n" + "=" * 60)