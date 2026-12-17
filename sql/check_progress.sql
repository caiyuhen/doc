-- 检查 OMOP CDM 翻译进度
SELECT 
    COUNT(*) AS total,
    COUNT(concept_name_cn) AS translated,
    COUNT(concept_name_cn) * 100.0 / COUNT(*) AS percentage
FROM omop_cdm_54.concept;