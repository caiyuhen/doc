---
name: paper-writer-draft
title: 各类稿件正文起草
description: 原著、病例报告、综述、系统评价、短篇来信五类稿件的分型起草流程
trigger: imrad,起草正文,病例报告写作
source: skill_dev
---
# 各类稿件正文起草

> 本技能由 skill_dev 从 `paper-writer` 分片派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-writer\`。
> 本片覆盖：原著、病例报告、综述、系统评价、短篇来信五类稿件的分型起草流程。
> 其余阶段见同系列 `paper-writer-*` 技能，跨阶段的问题请让用户改用对应阶段的说法重新提问。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**本技能的配套资产（共 12 个，真实存在但你读不到）**：位于 `skill_dev\skills\paper-writer\`，需要时请提示用户自行打开。

- `templates/abstract.md`
- `templates/case-abstract.md`
- `templates/case-introduction.md`
- `templates/case-report.md`
- `templates/conclusion.md`
- `templates/discussion.md`
- `templates/introduction.md`
- `templates/limitations-guide.md`
- `templates/literature-matrix.md`
- `templates/methods.md`
- `templates/results.md`
- `templates/sr-outline.md`

**正文引用的运行期文件路径（共 11 个，medAg 中不存在）**：出现这些路径时按上面的读写规则处理。

- `02_case.md`
- `03_introduction.md`
- `04_discussion.md`
- `05_abstract.md`
- `06_title.md`
- `sections/02_methods.md`
- `sections/03_results.md`
- `sections/04_introduction.md`
- `sections/06_conclusion.md`
- `sections/07_abstract.md`
- `sections/08_title.md`

### Phase 3: Drafting

**The writing order is intentional and produces better papers.** Follow it strictly.

---

#### 3-A: Original Article Workflow

##### Step 3.1: Methods & Results (Write as a pair)

Read `templates/methods.md` and `templates/results.md` with the `Read` tool.

**Methods rules:**
- Reproducibility is everything
- Include: study design, patients/subjects, data collection, statistical analysis, ethics
- Every method must have a corresponding result

**Results rules:**
- Facts only, no interpretation
- No references to other studies
- Every Table/Figure must be mentioned in text
- Methods ↔ Results must correspond 1:1

Write `sections/02_methods.md` and `sections/03_results.md` together, ensuring perfect correspondence. Cross-check: every subsection in Methods must map to a corresponding subsection in Results, and vice versa.

**Workflow**: Write Methods subsection 1 → Results subsection 1 → Methods subsection 2 → Results subsection 2 → ... This interleaving ensures 1:1 correspondence.

##### Step 3.2: Introduction (Paragraph 3) & Conclusion (Write as a pair)

Read `templates/introduction.md` and `templates/conclusion.md` with the `Read` tool.

**Why write Paragraph 3 first?** The study objective (Introduction P3) and the conclusion must mirror each other. Writing them together guarantees alignment. Paragraphs 1-2 provide background that funnels toward the objective — they are easier to write once the objective is locked.

**Introduction structure (3 paragraphs):**
1. General background (everyone agrees with this)
2. Clinical question / knowledge gap (but we don't know X)
3. Study objective (therefore, we investigated...)

**Conclusion rules:**
- Must directly answer the objective stated in Introduction paragraph 3
- One core message
- Brief and direct

Write the final paragraph of `sections/04_introduction.md` and `sections/06_conclusion.md` together to ensure they mirror each other.

##### Step 3.3: Discussion

Read `templates/discussion.md` with the `Read` tool.

**Discussion structure:**
1. Summary of main findings
2-N. Comparison with prior literature (use `00_literature/literature-matrix.md`)
N+1. Limitations — read `templates/limitations-guide.md` for categories, templates, and bilingual examples
N+2. Clinical implications / future directions

**Discussion rules:**
- No new results
- No excessive speculation
- Support every claim with a reference
- Keep it focused
- Limitations subsection is mandatory — be specific about direction of bias and mitigation

##### Step 3.4: Introduction (Paragraphs 1-2)

Now write paragraphs 1-2 of `sections/04_introduction.md`. The background should funnel toward the research question already written in paragraph 3.

##### Step 3.5: Abstract

Read `templates/abstract.md` with the `Read` tool.

Write `sections/07_abstract.md` as a structured abstract:
- Background/Objective (1-2 sentences)
- Methods (2-3 sentences)
- Results (3-4 sentences)
- Conclusions (1-2 sentences)

Check the journal-specific word limit captured in Phase 0. The Abstract must be consistent with the full text. Cross-check all numbers.

##### Step 3.6: Title

Write `sections/08_title.md` with 3-5 title candidates. Evaluate each against:
- Specific (what was studied?)
- Concise (< 15 words ideal)
- Contains keywords (searchable)
- No conclusion spoilers

**Get user approval on final title.**

---

#### 3-B: Case Report Workflow

##### Step 3.1-CR: Case Presentation

Read `templates/case-report.md` with the `Read` tool.

Write `02_case.md` following the CARE structure:
1. Patient information (demographics, history)
2. Clinical findings
3. Timeline (consider a timeline figure)
4. Diagnostic assessment
5. Therapeutic intervention
6. Follow-up and outcomes
7. Patient perspective (CARE item 10) — when possible, include the patient's own experience in their words

**Rules:**
- Chronological order
- Only clinically relevant details
- Document informed consent for publication
- Report both positive AND negative findings
- Patient perspective strengthens the report and is recommended by CARE guidelines

##### Step 3.2-CR: Discussion

Read `templates/discussion.md` with the `Read` tool.

Write `04_discussion.md`:
1. Why this case is significant (clinical lesson)
2. Comparison with published literature
3. Limitations of the case
4. Clinical implications

Keep it focused and shorter than in an Original Article.

##### Step 3.3-CR: Introduction

Read `templates/case-introduction.md` with the `Read` tool.

Write `03_introduction.md`:
1. Brief background on the condition
2. Why this case is reportable (rarity, novelty, instructive value)
3. Optional: "We report a case of... to highlight..."

Write the Introduction AFTER the Case section — you need to know the full case to justify its reporting.

##### Step 3.4-CR: Abstract

Read `templates/case-abstract.md` with the `Read` tool.

Write `05_abstract.md` using the CARE abstract structure:
- Background (1-2 sentences: why this case is worth reporting)
- Case Presentation (3-5 sentences: demographics, findings, diagnosis, treatment, outcome)
- Conclusions (1-2 sentences: clinical lesson)

Do NOT use Methods/Results structure for Case Report abstracts.

##### Step 3.5-CR: Title

Write `06_title.md` with 3-5 title candidates. For case reports:
- Title MUST contain "case report" (CARE requirement)
- Include the diagnosis or key finding
- Example: "Successful treatment of severe pediatric asthma with dupilumab: a case report"

**Get user approval on final title.**

---

#### 3-C: Review Article Workflow

Review articles synthesize existing literature on a topic. The structure is thematic rather than IMRAD.

##### Step 3.1-RA: Thematic Sections

Read `templates/discussion.md` for general writing guidance.

Organize the body into thematic sections based on the outline. Common structures:
1. **Chronological**: Evolution of understanding over time
2. **Thematic**: Grouped by subtopic (most common)
3. **Methodological**: Grouped by study approach

Each section should:
- Synthesize findings across studies (not just summarize one at a time)
- Identify areas of consensus and controversy
- Highlight gaps in the literature
- Use the literature matrix to ensure comprehensive coverage

##### Step 3.2-RA: Introduction

Write the introduction:
1. Scope and importance of the topic
2. Why a review is needed now (new evidence, controversy, emerging field)
3. Objectives and scope of this review

##### Step 3.3-RA: Conclusion & Future Directions

Write the conclusion:
1. Synthesize the key themes identified
2. Current state of knowledge
3. Gaps and future research directions
4. Clinical implications (if applicable)

##### Step 3.4-RA: Abstract

Write an unstructured abstract (unless journal requires structured format):
- Purpose of the review
- Methods (databases searched, date range, selection criteria)
- Key findings synthesized across themes
- Conclusions

##### Step 3.5-RA: Title

Write title candidates. For review articles:
- Include "review", "narrative review", or "scoping review" in the title
- Clearly state the topic
- Example: "Artificial intelligence in diagnostic radiology: a narrative review"

**Get user approval on final title.**

---

#### 3-D: Systematic Review Workflow

Read `templates/sr-outline.md` with the `Read` tool for the complete PRISMA 2020-compliant template.

Systematic reviews follow a strict, pre-registered protocol. The template provides the full structure with PRISMA 2020 checklist item numbers.

##### Step 3.1-SR: Methods

The Methods section is the most critical part. Write it following PRISMA items P-5 through P-18:
1. Protocol and registration (PROSPERO ID)
2. Eligibility criteria (PICO/PECO)
3. Information sources (databases, dates)
4. Search strategy (full strategy in supplementary)
5. Selection process (screening, inter-rater reliability)
6. Data collection process
7. Data items
8. Risk of bias assessment (tool selection)
9. Effect measures
10. Synthesis methods (narrative and/or meta-analysis)
11. Subgroup and sensitivity analyses
12. Reporting bias assessment
13. Certainty of evidence (GRADE)

##### Step 3.2-SR: Results

Write Results following PRISMA items P-19 through P-23:
1. PRISMA flow diagram (Figure 1 — mandatory)
2. Study characteristics table
3. Risk of bias summary
4. Results of individual studies
5. Results of syntheses (forest plots if meta-analysis)
6. Reporting biases (funnel plots if ≥10 studies)
7. Certainty of evidence (GRADE Summary of Findings table)

##### Step 3.3-SR: Discussion

Write Discussion following PRISMA items P-25 through P-27:
1. Summary of evidence with certainty levels
2. Comparison with previous reviews
3. Strengths and limitations (both evidence and review process)
4. Implications for practice and research

##### Step 3.4-SR: Introduction, Abstract, Title

Follow the same principles as Original Article but with SR-specific framing:
- Introduction: justify why this SR is needed (no existing SR, outdated SR, new evidence)
- Abstract: must include number of studies, total participants, key pooled estimates
- Title: must include "systematic review" (and "meta-analysis" if applicable)

**Get user approval on final title.**

---

#### 3-E: Letter / Short Communication Workflow

Letters and short communications follow a condensed IMRAD format. The key constraint is the **word limit** (typically 600-1500 words).

##### Step 3.1-LT: Condensed Draft

Write a single file covering all sections:
1. **Introduction** (1-2 sentences): State the purpose directly. No lengthy background.
2. **Methods** (1 paragraph): Essential details only. Reference a fuller description elsewhere if needed.
3. **Results** (1-2 paragraphs): Key findings only. Usually 1 table OR 1 figure (not both).
4. **Discussion** (1-2 paragraphs): Main interpretation, 1-2 comparisons with literature, key limitation.

**Rules:**
- Every word counts — eliminate all filler
- Typically limited to 1 table + 1 figure, or 2 of one type
- References usually limited to 10-15
- No separate Conclusion section (fold into last Discussion paragraph)

##### Step 3.2-LT: Abstract

Write a brief abstract (often 100-150 words, unstructured).

##### Step 3.3-LT: Title

Short, direct titles work best. No need for elaborate structure.

**Get user approval on final title.**
