---
name: paper-writer-ref
title: 论文参考资产清单
description: 技能包内参考文件与模板资产的分层清单、各自用途与取用位置说明
trigger: 论文模板清单
source: skill_dev
---
# 论文参考资产清单

> 本技能由 skill_dev 从 `paper-writer` 分片派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-writer\`。
> 本片覆盖：技能包内参考文件与模板资产的分层清单、各自用途与取用位置说明。
> 其余阶段见同系列 `paper-writer-*` 技能，跨阶段的问题请让用户改用对应阶段的说法重新提问。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**本技能的配套资产（共 59 个，真实存在但你读不到）**：位于 `skill_dev\skills\paper-writer\`，需要时请提示用户自行打开。

- `references/abstract-formats.md`
- `references/adversarial-review.md`
- `references/ai-disclosure.md`
- `references/ai-for-science-model.md`
- `references/citation-guide.md`
- `references/citation-verification.md`
- `references/clinical-trial-registration.md`
- `references/coi-detailed.md`
- `references/desk-rejection-prevention.md`
- `references/humanizer-academic.md`
- `references/imrad-guide.md`
- `references/journal-reformatting.md`
- （其余 47 个未逐条列出，需要时请让用户在上述目录中查找）

## Reference Files

### AI-for-Science layer (Phase −1 Discovery + Phase 6.5 Adversarial Review)

- `references/ai-for-science-model.md` - **Read first.** Operating model: the two human-sovereign inputs (💡 IDEA, 📊 DATA), the discovery loop, the three integrity guardrails, the autonomy dial
- `templates/research-question.md` - Phase −1 hypothesis forge (clinical observation → FINER-scored candidates → human selects)
- `references/novelty-check.md` - Live-literature novelty sweep via real APIs (PubMed MCP, OpenAlex, Europe PMC, Semantic Scholar); four-verdict gap classification
- `templates/study-design.md` - Design selection, PICO→variables, DAG/confounding, sample-size/power, pre-specified analysis plan
- `templates/preregistration.md` - Pre-registration lock (anti-HARKing): registry selection, fillable record, confirmatory/exploratory firewall, deviations log
- `references/adversarial-review.md` - Phase 6.5 red-team: four hostile reviewers + steelman-the-null; KILL/MAJOR/MINOR/PASS verdict
- `templates/human-loop-ledger.md` - Accountability ledger (💡/📊/🤖 decision tagging) → rolls up into AI-disclosure + CRediT
- agent `paper-red-team` (`~/.claude/agents/paper-red-team.md`, opus) - Adversarial reviewer for team mode

### Core writing layer

- `references/imrad-guide.md` - IMRAD structure and writing principles
- `references/section-checklist.md` - per-section quality checklist (Original Article + Case Report)
- `references/citation-guide.md` - citation formatting and management
- `references/reporting-guidelines.md` - CONSORT, STROBE, PRISMA, CARE summaries
- `references/humanizer-academic.md` - AI writing pattern detection (EN 18 + JP 13 patterns)
- `templates/project-init.md` - project README template (Original Article)
- `templates/project-init-case.md` - project README template (Case Report)
- `templates/literature-matrix.md` - literature comparison matrix
- `templates/methods.md` - Methods section writing guide (Original Article)
- `templates/results.md` - Results section writing guide (Original Article)
- `templates/case-report.md` - Case presentation writing guide (Case Report, CARE-compliant)
- `templates/case-introduction.md` - Case Report introduction guide
- `templates/case-abstract.md` - Case Report abstract guide (CARE format)
- `templates/introduction.md` - Introduction section writing guide (Original Article)
- `templates/discussion.md` - Discussion section writing guide
- `templates/conclusion.md` - Conclusion writing guide
- `templates/abstract.md` - Abstract writing guide (Original Article)
- `templates/cover-letter.md` - Cover letter template
- `templates/submission-ready.md` - Pre-submission checklist template
- `templates/sr-outline.md` - Systematic review outline (PRISMA 2020)
- `templates/sr-screening-pipeline.md` - SR screening execution (dedup → dual TA → dual FT → extraction → PRISMA counts); Phase 1.5
- `scripts/sr-dedup.py` - Deterministic de-duplication of RIS/NBIB/BibTeX/CSV exports + identification counts
- `scripts/sr-pdf-link.py` - Link full-text PDFs to records by DOI, rename to canonical names (originals untouched)
- `scripts/sr-prisma-count.py` - Compute PRISMA flow numbers + Cohen's κ + internal-consistency checks from stage CSVs
- `templates/declarations.md` - Declarations templates (Ethics, COI, Funding, AI, CRediT)
- `templates/graphical-abstract.md` - Graphical abstract design guide
- `references/ai-disclosure.md` - AI tool disclosure guide (ICMJE 2023)
- `references/tables-figures-guide.md` - Tables and figures creation guide
- `references/keywords-guide.md` - Keywords and MeSH term selection guide
- `references/supplementary-materials.md` - Supplementary materials strategy guide
- `references/citation-verification.md` - Citation authenticity verification guide
- `references/pubmed-query-builder.md` - PubMed search query construction guide
- `templates/title-page.md` - Title page template (running head, ORCID, affiliations)
- `templates/highlights.md` - Key Points / Highlights / Summary boxes (JAMA, BMJ, Elsevier, etc.)
- `templates/limitations-guide.md` - Limitations section writing guide with templates
- `templates/acknowledgments.md` - Acknowledgments template (AI tools, medical writing)
- `templates/proof-correction.md` - Post-acceptance proof correction guide
- `references/submission-portals.md` - Submission portal guide (ScholarOne, Editorial Manager, etc.)
- `references/open-access-guide.md` - Open Access models, APCs, preprints, funder mandates
- `references/clinical-trial-registration.md` - Clinical trial registration guide (ClinicalTrials.gov, UMIN-CTR, jRCT)
- `references/abstract-formats.md` - Journal-specific abstract formats (JAMA, NEJM, Lancet, BMJ, etc.)
- `references/word-count-limits.md` - Word count limits by journal and paper type
- `references/coi-detailed.md` - Detailed COI categories, CRediT taxonomy, ORCID guide
- `references/desk-rejection-prevention.md` - Desk rejection prevention and journal selection
- `references/journal-reformatting.md` - Quick reformatting guide after rejection
- `references/statistical-reporting-full.md` - Extended SAMPL statistical reporting guide
- `references/reporting-guidelines-full.md` - Comprehensive reporting guidelines (20+ guidelines with checklists)
- `references/master-reference-list.md` - Master reference list with URLs (all resources)
- `templates/data-management.md` - Data management template (raw/processed/analysis, data dictionary, de-identification)
- `templates/analysis-workflow.md` - Data analysis workflow guide (Table 1, regression, survival, figures)
- `scripts/table1.py` - Table 1 generator (auto-detect variable types, normality test, group comparison)
- `scripts/analysis-template.py` - Statistical analysis template (descriptive, t-test, logistic, survival)
