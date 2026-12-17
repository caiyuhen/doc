import psycopg2

conn = psycopg2.connect(host="localhost", port=5432, dbname="omop_cdm_54", user="postgres", password="postgres")
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated_with_value FROM omop_cdm_54.concept")
result = cursor.fetchone()
total = result[0]
translated_with_value = result[1]

cursor.execute("SELECT COUNT(*) FROM omop_cdm_54.concept WHERE concept_name_cn IS NOT NULL AND concept_name_cn != ''")
actually_translated = cursor.fetchone()[0]

progress = round(100.0 * actually_translated / total, 2)

print(f"Total concepts: {total}")
print(f"Translated (not NULL): {actually_translated}")
print(f"Progress: {progress}%")
print(f"Translated with value (includes empty): {round(100.0 * translated_with_value / total, 2)}%")

conn.close()