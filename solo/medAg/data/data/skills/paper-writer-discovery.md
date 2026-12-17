---
name: paper-writer-discovery
title: 医学论文选题与研究设计
description: 论文项目启动：研究选题发现、预注册锁定、期刊要求采集、报告规范选择
trigger: 研究选题,预注册,报告规范
source: skill_dev
---
# 医学论文选题与研究设计

> 本技能由 skill_dev 从 `paper-writer` 分片派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-writer\`。
> 本片覆盖：论文项目启动：研究选题发现、预注册锁定、期刊要求采集、报告规范选择。
> 其余阶段见同系列 `paper-writer-*` 技能，跨阶段的问题请让用户改用对应阶段的说法重新提问。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**本技能的配套资产（共 12 个，真实存在但你读不到）**：位于 `skill_dev\skills\paper-writer\`，需要时请提示用户自行打开。

- `references/adversarial-review.md`
- `references/ai-disclosure.md`
- `references/ai-for-science-model.md`
- `references/keywords-guide.md`
- `references/novelty-check.md`
- `references/reporting-guidelines-full.md`
- `references/reporting-guidelines.md`
- `templates/graphical-abstract.md`
- `templates/human-loop-ledger.md`
- `templates/preregistration.md`
- `templates/research-question.md`
- `templates/study-design.md`

### Phase −1: Discovery (the research engine)

**This phase is what separates a research engine from a manuscript factory.** The
rest of the skill assumes the research question and the data already exist. Phase −1
produces them — a novelty-checked, powered, pre-registered study plan — *before*
Project Init. Read `references/ai-for-science-model.md`
first for the operating model.

**Phase −1 is re-enterable — enter at the first guardrail not yet passed.** It is
not all-or-nothing: a study that already has a sharpened question (but no novelty
check, power, or pre-registration) enters *mid-chain*, not at the forge. Route by
the **Phase −1 entry matrix**:

| What the user arrives with | Enter at | How |
|---|---|---|
| **(a)** A raw clinical observation | **−1.1 Forge** | Run `templates/research-question.md` in **Mode A** (forge a question from the spark), then continue −1.2 → −1.3 → −1.4 in order. |
| **(b)** An existing question / advanced protocol, **pre-data** | **−1.2 Novelty** | Run `templates/research-question.md` in **Mode B** (resume/refine — back-fill PECO, single Attack pass, FINER) first, then **−1.2 novelty**, then **−1.3 design as an AUDIT of the existing protocol** (not a fresh draft — check it against `templates/study-design.md`, fix gaps), then **−1.4 prereg**, then **run `references/adversarial-review.md` in design-stage mode (§0, pre-data) BEFORE the pre-registration lock** so cheap design fixes land before freezing. |
| **(c)** Question + design + data all locked | **Skip to Phase 0** | Pure writing-up. Still confirm the 💡 IDEA and 📊 DATA gates are human-owned and that a pre-registration exists or is consciously waived (and disclosed as such). |

**−1.2 novelty is the mandatory minimum entry for any unpublished study** — novelty
cannot be assumed from the fact that a protocol is already being written. Only path
(c) (already locked + data in hand) may skip it.

Start the project's accountability ledger now: create
`log/human-loop-ledger.md` from `templates/human-loop-ledger.md`
and declare the autonomy mode (Manual / Co-pilot / Autopilot). Record every gate
decision in it from here on.

#### Step −1.1: Forge the research question (💡 IDEA gate)

Read `templates/research-question.md`. From the user's
clinical observation, generate 5–15 candidate questions, debate and rank them by
FINER, evolve the top 2–3 — then **stop and have the human select**. AI never
auto-selects the question. Output: one sharpened research question with its PICO.

#### Step −1.2: Novelty check (guardrail: anti-reinvention)

Read `references/novelty-check.md`. Run a live-literature
sweep on the selected question using the **real literature tools** (PubMed MCP,
OpenAlex, Europe PMC, Semantic Scholar — see Phase 1 plumbing). Classify the gap:
genuinely novel / incremental / already-answered / contested. An already-answered
question is killed here at near-zero cost. Do not inflate novelty — that is the
Sakana v2 failure mode.

#### Step −1.3: Design the study & power it

Read `templates/study-design.md`. Choose the design,
operationalize every PICO element into a measured variable, define the single
primary outcome, map confounders with a DAG, and run a sample-size/power
calculation (justify the effect size from the novelty-check literature, not from
hope). Check feasibility against the clinic's real volume. This design becomes both
the pre-registration and, later, the Methods section.

#### Step −1.4: Pre-register & lock (guardrail: anti-HARKing)

Read `templates/preregistration.md`. Freeze the
hypotheses and the primary analysis plan (OSF / UMIN-CTR / jRCT / PROSPERO) **before
the 📊 DATA gate**. After the lock: pre-registered analyses are confirmatory;
everything else is exploratory and labeled as such. This is the integrity backbone
for publishing under your own name. For retrospective data, register before
examining outcome data and disclose the data's pre-existence honestly.

**The 📊 DATA gate:** only after the plan is locked does the human supply real,
IRB-approved data. AI never originates data. Proceed to Phase 0.

---

### Phase 0: Project Initialization

When the user invokes this skill, ask for:

1. **Working title** (can change later)
2. **Paper type** (Original Article / Case Report / Review / Letter / Systematic Review)
3. **Target journal** (optional but recommended)
4. **Language** (English / Japanese / Both)
5. **Research question** in one sentence
6. **Key data** available (what Tables/Figures already exist?)

#### Step 0.1: Capture Journal Requirements

If a target journal is specified, look up and document:
- **Word limits**: total manuscript, abstract, each section (if specified)
- **Citation style**: Vancouver, APA, NLM, or other
- **Required sections**: some journals require separate Conclusion, others don't
- **Abstract format**: structured or unstructured, word limit
- **Figure/Table limits**: maximum number allowed
- **Reporting guideline**: which checklist the journal requires
- **Special requirements**: cover page format, line numbering, etc.
- **AI disclosure**: whether the journal requires AI usage disclosure, and where (Methods, Acknowledgments, or dedicated section). See `references/ai-disclosure.md`.
- **Keywords**: number required, MeSH preferred or free-text. See `references/keywords-guide.md`.
- **Graphical abstract**: required or optional. See `templates/graphical-abstract.md`.

Use `WebSearch` to look up the journal's "Instructions for Authors" page.

Record all requirements in the README.md under a "Journal Requirements" section.

#### Step 0.2: Select Reporting Guideline

Based on paper type and study design, select the appropriate reporting guideline:

| Study Type | Guideline | Reference |
|-----------|-----------|-----------|
| Randomized Controlled Trial | CONSORT 2025 | `references/reporting-guidelines-full.md` |
| Observational study (cohort, case-control, cross-sectional) | STROBE | `references/reporting-guidelines-full.md` |
| Systematic review / meta-analysis | PRISMA 2020 | `references/reporting-guidelines-full.md` |
| Case report | CARE | `references/reporting-guidelines-full.md` |
| Diagnostic accuracy study | STARD 2015 | `references/reporting-guidelines-full.md` |
| Quality improvement study | SQUIRE 2.0 | `references/reporting-guidelines-full.md` |
| Study protocol (clinical trial) | SPIRIT 2025 | `references/reporting-guidelines-full.md` |
| Prediction model (incl. AI/ML) | TRIPOD+AI 2024 | `references/reporting-guidelines-full.md` |
| Animal research | ARRIVE 2.0 | `references/reporting-guidelines-full.md` |
| Health economics | CHEERS 2022 | `references/reporting-guidelines-full.md` |

Read `references/reporting-guidelines.md` (summary) or `references/reporting-guidelines-full.md` (comprehensive) and note the key checklist items for the selected guideline. These items will be checked throughout the writing process.
