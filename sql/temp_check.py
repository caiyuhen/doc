import psycopg2

try:
    conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
    cur = conn.cursor()
    
    # 获取总量
    cur.execute('SELECT COUNT(*) FROM omop_cdm_54.concept')
    total = cur.fetchone()[0]
    
    # 获取真正有翻译的数量
    cur.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
    actual = cur.fetchone()[0]
    
    cur.close()
    conn.close()
    
    percent = actual * 100 / total if total > 0 else 0
    
    print("=" * 50)
    print(f"✅ 已翻译：{actual:,}/{total:,}")
    print(f"📊 进度：{percent:.2f}%")
    print("=" * 50)
    
    # 计算剩余
    remaining = total - actual
    secs = remaining / 1.2
    hours = secs / 3600
    days = hours / 24
    eta_str = f"{days:.0f}天 ({hours:.0f}小时)"
    
    print(f"⏱ 预计剩余：ETA ~{hours:.0f}小时 ({days:.0f}天) @ 1.2/s")
    
except Exception as e:
    print(f"❌ 数据库连接失败：{e}")
