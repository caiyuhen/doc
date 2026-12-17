const { PrismaClient } = require('@prisma/client');
const prisma = new PrismaClient();

async function checkProgress() {
  try {
    const [result] = await prisma.$queryRaw`
      SELECT COUNT(*) AS total, 
             COUNT(*) - COUNT(CASE WHEN concept_name_cn IS NULL OR concept_name_cn = '' THEN 1 END) AS translated 
      FROM "omop_cdm_54"."concept"
    `;
    console.log(`Total: ${result.total}, Translated: ${result.translated}`);
    const pct = ((result.translated / result.total) * 100).toFixed(4);
    console.log(`Progress: ${pct}%`);
  } catch (e) {
    console.error(e);
  } finally {
    await prisma.$disconnect();
  }
}

checkProgress();