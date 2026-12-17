"""
检查翻译脚本状态
"""
import subprocess
import psycopg2
from datetime import datetime, timedelta

print("=" * 60)
print("OMOP CDM 翻译脚本状态检查")
print("=" * 60)

# 1. 检查进程
print("\n1. 检查运行进程...")
result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe'], capture_output=True, text=True)
has_translate = False
for line in result.stdout.split('\n'):
    if 'translate_concepts' in line.lower():
        has_translate = True
        print(f"   ✓ 发现 translate_concepts.py 进程：{line.strip()}")
        
if not has_translate:
    print("   ✗ 未发现 translate_concepts.py 进程")

# 2. 检查日志
print("\n2. 检查日志文件...")
try:
    with open(r'D:\d\sql\translate_progress.log', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        if lines:
            last_log = lines[-1].strip()
            print(f"   日志总行数：{len(lines)} 行")
            print(f"   最新日志：{last_log[:100]}..." if len(last_log) > 100 else f"   最新日志：{last_log}")
            
            # 解析时间
            try:
                time_str = last_log.split(']')[0][1:]
                log_time = datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S')
                now = datetime.now()
                diff = now - log_time
                print(f"   日志最后更新：{diff.total_seconds()/60:.1f} 分钟前")
                
                if diff.total_seconds()/60 > 15:
                    print(f"   ⚠️ 警告：日志已超过 {diff.total_seconds()/60:.1f} 分钟未更新，可能已卡死！")
            except:
                pass
        else:
            print("   ⚠️ 日志文件为空")
except FileNotFoundError:
    print("   ✗ 日志文件不存在")

# 3. 查询数据库
print("\n3. 查询数据库翻译进度...")
try:
    conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
    cur = conn.cursor()
    cur.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
    result = cur.fetchone()
    total, translated = result[0], result[1]
    progress = (translated / total * 100) if total > 0 else 0
    
    print(f"   总量：{total:,}")
    print(f"   已翻译：{translated:,}")
    print(f"   进度：{progress:.2f}%")
    status = '✅ 已完成' if progress >= 100 else '⏳ 进行中'
    print(f"   状态：{status}")
    
    cur.close()
    conn.close()
except Exception as e:
    print(f"   ✗ 数据库查询失败：{e}")

print("\n" + "=" * 60)
print("状态检查完成")
print("=" * 60)