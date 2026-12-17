---
name: paper-writer
title: 医学论文全流程写作与投稿
description: 医学与科学论文全流程：文献检索、IMRAD 结构撰写、报告规范核对、期刊选择与投稿材料准备
trigger: 医学论文写作,写医学论文,写论文,论文全流程,write paper,start manuscript,論文を書く,論文執筆,原稿作成
source: skill_dev
---
# 医学论文全流程写作与投稿

> 本技能由 skill_dev 派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-writer\`。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**本技能的配套资产（共 65 个，真实存在但你读不到）**：位于 `skill_dev\skills\paper-writer\`，需要时请提示用户自行打开。

- `README.md`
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
- （其余 53 个未逐条列出，需要时请让用户在上述目录中查找）

**正文引用的运行期文件路径（共 28 个，medAg 中不存在）**：出现这些路径时按上面的读写规则处理。

- `00_literature/protocol.md`
- `00_literature/search-strategy.md`
- `01_outline.md`
- `02_case.md`
- `03_introduction.md`
- `04_discussion.md`
- `05_abstract.md`
- `06_title.md`
- `checklists/escalation-log.md`
- `checklists/gate-state.md`
- `checklists/section-quality.md`
- `data/data-dictionary.md`
- （其余 16 个未逐条列出，需要时请让用户在上述目录中查找）

## 本技能完整章节地图

原始技能共 37 个章节（原文 71157 字符），受系统提示词长度限制，下方只内联了前 8286 字符。以下是**全部**章节的两级结构（一级条目附要点，缩进条目为其子章节），用于判断该技能能否覆盖用户的问题：

- **Paper Writer Skill** — Full-pipeline academic paper writing assistant. From literature search to submission-ready manuscript.
- **Overview** — This skill manages the entire paper writing workflow:
  - AI-for-Science Operating Model
  - Supported Paper Types
- **Workflow**
  - Phase −1: Discovery (the research engine)
  - Phase 0: Project Initialization
  - Phase 1: Literature Search & Organization
  - Phase 1.5: Screening Execution (Systematic Review only)
  - Phase 2: Outline
  - Phase 2.5: Tables & Figures
  - Phase 3: Drafting
  - Phase 4: Humanize
  - Phase 5: References
  - Phase 6: Quality Review
  - Phase 6.5: Adversarial Review (red-team the claim)
  - Phase 7: Pre-Submission
  - Phase 8: Revision (Post-Review)
  - Phase 9: Post-Acceptance
  - Phase 10: Rejection & Resubmission
- **Section-Specific AI Guidelines**
  - What AI Should Do
  - What AI Should NOT Do
- **Status Tracking** — Update README.md status after each phase. Use these status values: Not Started: Phase not begun In Progress: P
- **Resuming a Project** — When the user invokes this skill on an existing project directory:
  - Handling Mid-Project Changes
- **Language Support**
  - English Papers
  - Japanese Papers
- **Team Mode（チームモード）** — ユーザーが「チームで」「team mode」「並列で」と指示した場合、各フェーズを並列エージェントで実行し、大幅に高速化する。
  - チーム構成
  - Phase別チームワークフロー
  - チームモードの使い分け
  - Autonomous Stage-Gate System（自律品質ゲート）
- **Reference Files**
  - AI-for-Science layer (Phase −1 Discovery + Phase 6.5 Adversarial Review)
  - Core writing layer

地图中未内联的章节，其正文不在本上下文里。若用户的问题落在这些章节上，请依据地图说明该章节的存在与用途，并建议用户打开 `skill_dev\skills\paper-writer\SKILL.md` 查阅完整步骤，不要凭标题编造具体操作。

---

# Paper Writer Skill

Full-pipeline academic paper writing assistant. From literature search to submission-ready manuscript.

## Overview

This skill manages the entire paper writing workflow:

```
[Discovery] → Literature Search → Outline → Tables/Figures → Draft → Humanize → References → Quality Review → [Adversarial Review] → Pre-Submission → [Revision] → [Post-Acceptance] → [Rejection → Resubmission]
```

Each paper is a **project directory** containing structured Markdown files for every section, a literature matrix, and quality checklists.

### AI-for-Science Operating Model

This skill is not only a *manuscript factory* (write → format → submit). It is a
*research engine* that wraps the writing pipeline in a discovery loop and names the
two things only a human can supply. **Before doing anything else, read
`references/ai-for-science-model.md`** — it defines:

- **The two human-sovereign inputs.** 💡 **IDEA** (what is worth asking, what it
  means, what is ethical) and 📊 **DATA** (real, IRB-approved, never
  machine-originated). AI proposes and executes everything else at full power; the
  human owns exactly these two gates. AI must never originate a data point,
  participant, or result.
- **The loop.** Phase −1 Discovery (hypothesis → novelty → design → pre-registration
  lock) feeds the existing pipeline; Phase 6.5 Adversarial Review red-teams the
  central claim before any journal sees it. A red-team KILL sends the project back
  to Discovery — that is the system working.
- **The three integrity guardrails** that make AI-accelerated research *more*
  rigorous, not less: **pre-registration** (anti-HARKing), **novelty check**
  (anti-reinvention/inflation), **adversarial self-review** (anti-slop). Each
  prevents a documented frontier failure mode.
- **The autonomy dial** (Manual / Co-pilot / Autopilot). Hard rule for clinical
  work: the 💡 IDEA gate, the 📊 DATA gate, and the pre-registration lock are
  **never** autopilot.

The rest of this document is the execution detail. When a phase touches a sovereign
gate, stop and get the human; everywhere else, run at full power.

### Supported Paper Types

| Type | Structure | Reporting Guideline | Notes |
|------|-----------|-------------------|-------|
| **Original Article** | Full IMRAD | STROBE / CONSORT | Default |
| **Case Report** | Intro / Case / Discussion | CARE | Separate templates |
| **Review Article** | Thematic sections | - | Flexible structure |
| **Letter / Short Communication** | Condensed IMRAD | Same as original | Word limit focus |
| **Systematic Review** | PRISMA-compliant | PRISMA 2020 | With PRISMA checklist |
| **Study Protocol** | SPIRIT-compliant | SPIRIT 2025 | For trial registration papers |

## Workflow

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

> 以上内联正文截止于「Phase 0: Project Initialization」，后续章节见上方章节地图。
