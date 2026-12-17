import psycopg2

def check_progress():
    conn = psycopg2.connect(host='localhost', port=5432, dbname='omop_cdm_54', user='postgres', password='postgres')
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total, COUNT(CASE WHEN concept_name_cn IS NOT NULL AND concept_name_cn != '' THEN 1 END) AS translated FROM omop_cdm_54.concept")
    total, translated = cur.fetchone()
    progress = (translated / total * 100) if total > 0 else 0
    print(f'Total: {total}, Translated: {translated}, Progress: {round(progress, 2)}%')
    cur.close()
    conn.close()

if __name__ == '__main__':
    check_progress()