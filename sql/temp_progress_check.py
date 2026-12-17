import psycopg2
import datetime

connection = psycopg2.connect(
    host='localhost',
    port=5432,
    dbname='omop_cdm_54',
    user='postgres',
    password='postgres'
)
cursor = connection.cursor()
cursor.execute('SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept')
total_count, translated_count = cursor.fetchone()
cursor.close()
connection.close()

now = datetime.datetime.now()
print(f"检查时间：{now.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"总概念数：{total_count}")
print(f"已翻译数：{translated_count}")
print(f"进度：{translated_count/total_count*100:.2f}%")