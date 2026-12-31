"""
检查 OMOP 翻译数据库进度
"""
import os
import sys

try:
    # 尝试加载可用的 postgres 客户端
    # 查找 PSQL 路径
    psql_paths = [
        r"C:\Program Files\PostgreSQL\14\bin\psql.exe",
        r"C:\Program Files\PostgreSQL\15\bin\psql.exe",
        r"C:\Program Files\PostgreSQL\16\bin\psql.exe",
    ]
    
    psql_exe = None
    for path in psql_paths:
        if os.path.exists(path):
            psql_exe = path
            break
    
    if psql_exe:
        cmd = f'"{psql_exe}" -h localhost -p 5432 -U postgres -d omop_cdm_54 -c "SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept;"'
        result = os.popen(cmd).read()
        print(result)
    else:
        print("未找到 psql 可执行文件")
        
except Exception as e:
    print(f"错误：{e}")