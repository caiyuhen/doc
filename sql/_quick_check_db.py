"""Quick DB check"""
import sys
sys.path.insert(0, r'D:/d/sql')
from translate_concepts import get_db_conn

conn = get_db_conn()
cur = conn.cursor()
cur.execute('SELECT COUNT(*)::int FROM omop_cdm_54.concept')
total = cur.fetchone()[0]
cur.execute('SELECT COUNT(*)::int FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != \'\'')
translated = cur.fetchone()[0]
print(f'{total}|{translated}')
conn.close()