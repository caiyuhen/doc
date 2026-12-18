from datetime import datetime
import os
import subprocess

def check_python_processes():
    """检查正在运行的 translate_concepts.py 进程"""
    try:
        result = subprocess.run(['tasklist', '/FO', 'CSV'], capture_output=True, text=True)
        processes = []
        for line in result.stdout.split('\n'):
            if 'translate_concepts.py' in line:
                processes.append(line)
        return processes
    except Exception as e:
        return [f"检查失败：{e}"]

def check_log_file():
    """检查日志文件最后更新时间"""
    log_file = r"D:\d\sql\translate_progress.log"
    if not os.path.exists(log_file):
        return None, "日志文件不存在"
    
    try:
        with open(log_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            if not lines:
                return None, "日志文件为空"
            last_line = lines[-1].strip()
            mtime = datetime.fromtimestamp(os.path.getmtime(log_file))
            return mtime, last_line
    except Exception as e:
        return None, f"读取失败：{e}"

def check_db_progress():
    """检查数据库翻译进度"""
    db_file = r"D:\d\sql\omop_cdm_54.db"
    if not os.path.exists(db_file):
        return None, None, "数据库文件不存在"
    
    try:
        conn = __import__('sqlite3').connect(db_file)
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept")
        total = cur.fetchone()[0]
        
        cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
        translated = cur.fetchone()[0]
        
        conn.close()
        progress = (translated / total * 100) if total > 0 else 0
        return total, translated, f"{progress:.2f}%"
    except Exception as e:
        return None, None, f"查询失败：{e}"

def main():
    now = datetime.now()
    
    print("\n" + "="*70)
    print("OMOP CDM 翻译脚本状态检查 - " + now.strftime('%Y-%m-%d %H:%M:%S'))
    print("="*70)
    
    # 检查 Python 进程
    print("\n1. Python 进程检查:")
    procs = check_python_processes()
    if procs:
        for p in procs:
            print(f"   ✅ 进程运行中 - {p[:80]}")
        process_status = "running"
    else:
        print(f"   ❌ 未找到 translate_concepts.py 进程 - 需要启动")
        process_status = "stopped"
    
    # 检查日志
    print("\n2. 日志文件检查:")
    last_update, last_line = check_log_file()
    if last_update and last_line:
        time_diff = (now - last_update).total_seconds()
        print(f"   最后更新时间：{last_update.strftime('%H:%M:%S')}")
        print(f"   距离现在：{int(time_diff/60)}分钟前")
        print(f"   最后内容：{last_line[:100]}")
        
        if time_diff > 900:  # 15 分钟 = 900 秒
            print(f"   ❌ 日志超过 15 分钟未更新 - 脚本可能卡死")
            log_status = "stale"
        else:
            print(f"   ✅ 日志正常更新")
            log_status = "active"
    else:
        print(f"   ❌ 无法读取日志：{last_line}")
        log_status = "error"
    
    # 检查数据库
    print("\n3. 数据库翻译进度:")
    total, translated, progress = check_db_progress()
    if total is not None:
        print(f"   总量：{total:,}")
        print(f"   已翻译：{translated:,}")
        print(f"   完成度：{progress}")
        print(f"   待翻译：{total - translated:,} ({100-float(progress.strip('%')):.2f}%)")
    else:
        print(f"   ❌ 无法查询数据库：" + progress)
    
    # 总结和建议
    print("\n4. 状态汇总:")
    print(f"   - 进程状态：{process_status}")
    print(f"   - 日志状态：{log_status}")
    
    if process_status == "stopped" or log_status == "stale":
        print(f"   ⚠️  建议：立即重启翻译脚本")
    else:
        print(f"   ✅ 脚本运行正常")
    
    print("="*70 + "\n")

if __name__ == "__main__":
    main()