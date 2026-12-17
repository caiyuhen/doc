"""检查 psycopg2 安装"""
try:
    import psycopg2
    print('✅ psycopg2 已安装')
except ImportError as e:
    print(f'❌ psycopg2 未安装：{e}')
    import subprocess
    import sys
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'psycopg2-binary'])
    print('✅ 安装完成')
    import psycopg2
    print('✅ 导入成功')