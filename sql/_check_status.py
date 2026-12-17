import subprocess
import datetime
import time

# 检查日志最后更新时间
with open('D:/d/sql/translate_progress.log', 'r', encoding='utf-8') as f:
    lines = f.readlines()
    last_log = lines[-1].strip()
    # 提取时间戳
    time_str = last_log.split(']')[0][1:]
    last_time = datetime.datetime.strptime(time_str, '%Y-%m-%d %H:%M:%S')
    now = datetime.datetime.now()
    diff = (now - last_time).total_seconds()
    
    print(f"最后日志时间：{last_time}")
    print(f"当前时间：{now}")
    print(f"超时：{diff/60:.1f} 分钟")
    
    # 检查是否有进程在运行
    result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe'], 
                          capture_output=True, text=True)
    python_processes = [line for line in result.stdout.split('\n') if 'python.exe' in line.lower()]
    
    print(f"\n当前 Python 进程数：{len(python_processes) - 1}")  # 减去头一行
    
    # 如果超时超过 15 分钟，需要重启
    if diff > 900:  # 15 分钟
        print("\n⚠️  日志超过 15 分钟未更新，需要重启脚本！")
    else:
        print("\n✅ 脚本运行正常")