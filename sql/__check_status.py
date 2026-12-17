import subprocess
import time
from datetime import datetime

# 检查进程
result = subprocess.run(
    ['tasklist', '/FI', 'IMAGENAME eq python.exe', '/NH'],
    capture_output=True,
    text=True,
    encoding='gbk'
)
process_list = result.stdout

print("=" * 70)
print("翻译脚本状态检查")
print("=" * 70)

# 检查是否有 translate_concepts.py 进程
has_script = any('translate_concepts.py' in line for line in process_list.split('\n'))

if has_script:
    print("✓ 发现 translate_concepts.py 进程运行中")
else:
    print("✗ 未发现 translate_concepts.py 进程")

# 查看日志最后更新时间
try:
    with open('D:\\d\\sql\\translate_progress.log', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        last_log_line = lines[-1].strip() if lines else "无日志"
        print(f"\n最后日志更新：{last_log_line}")
        
        # 解析时间
        if '[2026-' in last_log_line:
            log_time_str = last_log_line.split(']')[0][1:]
            log_time = datetime.strptime(log_time_str, '%Y-%m-%d %H:%M:%S')
            now = datetime.now()
            diff_minutes = (now - log_time).total_seconds() / 60
            print(f"日志最后更新时间：{log_time_str}")
            print(f"距离上次更新：{diff_minutes:.1f}分钟")
            
            if diff_minutes > 15:
                print("⚠️ 警告：日志超过 15 分钟未更新，脚本可能卡死")
            else:
                print("✓ 日志更新正常")
except Exception as e:
    print(f"读取日志失败：{e}")

# 查询数据库进度
try:
    import pyodbc
    conn = pyodbc.connect(
        'DRIVER={PostgreSQL Unicode};SERVER=localhost;PORT=5432;DATABASE=omop_cdm_54;UID=postgres;PWD=postgres'
    )
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) as total, COUNT(concept_name_cn) as translated FROM concept')
    r = cur.fetchone()
    total = int(r[0])
    translated = int(r[1])
    progress = float(translated) / float(total) * 100 if total > 0 else 0
    
    print(f"\n📊 数据库翻译进度：")
    print(f"   总概念数：{total:,}")
    print(f"   已翻译：{translated:,}")
    print(f"   进度：{progress:.2f}%")
    
    conn.close()
except Exception as e:
    print(f"\n❌ 查询数据库失败：{e}")
    print("提示：需要安装 pyodbc 和 PostgreSQL ODBC Driver")

print("\n" + "=" * 70)