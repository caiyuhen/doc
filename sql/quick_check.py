# 使用 Python 的 psql 命令行查询数据库
import subprocess
import re
from datetime import datetime

# 检查日志最后更新时间
log_file = r'D:\d\sql\translate_progress.log'
with open(log_file, 'r', encoding='utf-8') as f:
    lines = f.readlines()
    last_line = lines[-1].strip() if lines else ''

# 提取最后日志时间
match = re.search(r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]', last_line)
if match:
    last_time_str = match.group(1)
    last_time = datetime.strptime(last_time_str, '%Y-%m-%d %H:%M:%S')
    now = datetime.now()
    diff_minutes = (now - last_time).total_seconds() / 60
    
    print(f"📅 最后日志时间：{last_time_str}")
    print(f"⏰ 当前时间：{now.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"⏱️  超时：{int(diff_minutes)} 分钟")
    
    if diff_minutes > 15:
        print(f"⚠️  脚本已卡死 {int(diff_minutes)} 分钟！需要重启")
    else:
        print(f"✓ 脚本运行正常")
else:
    print("无法解析日志时间")
    
print("\n" + "="*50)
# 使用 psql 查询数据库试试
try:
    # 尝试找到 psql
    result = subprocess.run(
        ['where', 'psql'],
        capture_output=True, text=True, timeout=10
    )
    print("PSQL 路径:", result.stdout)
except Exception as e:
    print(f"未找到 psql: {e}")