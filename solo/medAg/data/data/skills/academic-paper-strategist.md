---
name: academic-paper-strategist
title: 论文选题策划与原创性评估
description: 面向哲学与跨学科预印本（PhilArchive、arXiv）的选题策划：研究空白识别、原创性评估、论证结构大纲设计
trigger: 选题策划,论文选题,研究空白,研究缺口,原创性评估,是否原创,plan a paper on,identify research gaps,is this idea original,预印本策划,philarchive,论证结构大纲
source: skill_dev
---
# 论文选题策划与原创性评估

> 本技能由 skill_dev 派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\academic-paper-strategist\`。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**本技能的配套资产（共 4 个，真实存在但你读不到）**：位于 `skill_dev\skills\academic-paper-strategist\`，需要时请提示用户自行打开。

- `references/quality_standards.md`
- `references/search_strategy.md`
- `scripts/evaluate_samples.py`
- `scripts/gap_analysis.py`

**正文引用的运行期文件路径（共 7 个，medAg 中不存在）**：出现这些路径时按上面的读写规则处理。

- `Initial_Outline_Draft.md`
- `Literature_Review_Report.md`
- `Optimized_Detailed_Outline.md`
- `Originality_Assessment_Report.md`
- `Research_Gap_Analysis.md`
- `Reviewer_Assessment_Report.md`
- `Sample_Papers_Evaluation_Report.md`

## 本技能完整章节地图

原始技能共 38 个章节（原文 20679 字符），受系统提示词长度限制，下方只内联了前 8961 字符。以下是**全部**章节的两级结构（一级条目附要点，缩进条目为其子章节），用于判断该技能能否覆盖用户的问题：

- **Academic Paper Strategist**
- **Overview** — This skill provides a systematic framework for strategic planning of academic papers in philosophy and interdi
- **When to Use This Skill** — Use academic-paper-strategist when you need to:
- **Workflow Overview** — Quality Gates: 3 validation checkpoints ensure each phase meets standards before proceeding.
- **Phase 1: Platform Analysis**
  - Goal
  - Input Required from User
  - Workflow
- **Phase 2: Theoretical Framework**
  - Goal
  - Input Required from User
  - Workflow
- **Phase 3: Outline Optimization**
  - Goal
  - Input
  - Workflow
- **Complete Output Package** — Upon completion of all 3 phases, you receive:
  - Documentation
  - Ready for Next Step
- **Quality Assurance System**
  - Quality Standards Reference
  - Evaluation Scripts
- **Decision Points (Interactive)** — This skill has 3 key decision points where I pause for your input:
  - Decision Point 1: Platform Selection (Step 1.1)
  - Decision Point 2: Core Concepts (Step 2.4)
  - Decision Point 3: Optimization Acceptance (Step 3.3)
- **Example Usage**
  - User Request
  - Skill Response
- **Tips for Best Results**
  - Provide Clear Research Ideas
  - Trust the AI-Driven Search
  - Engage at Decision Points
  - Use Quality Validation
  - Iterate if Needed
- **Limitations and Notes** — Calibrated for philosophy and interdisciplinary papers: May need adjustment for pure empirical sciences or for
- **Related Skills** — Next Step: academic-paper-composer Takes the optimized outline from this skill Executes systematic writing wit
- **Summary** — academic-paper-strategist transforms a research idea into a publication-ready outline through:

地图中未内联的章节，其正文不在本上下文里。若用户的问题落在这些章节上，请依据地图说明该章节的存在与用途，并建议用户打开 `skill_dev\skills\academic-paper-strategist\SKILL.md` 查阅完整步骤，不要凭标题编造具体操作。

---

# Academic Paper Strategist

## Overview

This skill provides a systematic framework for strategic planning of academic papers in philosophy and interdisciplinary research. It guides you through three phases—from platform selection to optimized outline—with AI-driven literature search, research gap identification, originality assessment, and quality-controlled outline design.

**Output**: A detailed, review-ready paper outline with supporting documentation (platform style guide, literature review, gap analysis, reviewer assessment).

**Companion Skill**: Use **academic-paper-composer** to execute the outline and write the full paper.

---

## When to Use This Skill

Use **academic-paper-strategist** when you need to:

**Planning Stage**:
- Design a research paper from initial idea to structured outline
- Identify a suitable publication platform (PhilArchive, arXiv, etc.)
- Understand writing standards for a specific preprint platform

**Research Stage**:
- Conduct systematic literature search
- Identify research gaps with evidence
- Assess originality of your research idea
- Predict potential impact

**Design Stage**:
- Structure paper chapters and arguments
- Optimize outline from reviewer perspective
- Prepare submission-ready strategy

**Triggers**:
- "Plan a paper on [topic]"
- "Help me design a paper about [subject]"
- "Identify research gaps in [field]"
- "Is this idea original?"
- "What platform should I submit to?"

---

## Workflow Overview

```
Phase 1: PLATFORM ANALYSIS (Target Selection + Style Learning)
    ↓
Phase 2: THEORETICAL FRAMEWORK (AI-Driven Gap Identification)
    ↓
Phase 3: OUTLINE OPTIMIZATION (Quality-Controlled Design)
    ↓
Output: Detailed Outline + Supporting Documentation
```

**Quality Gates**: 3 validation checkpoints ensure each phase meets standards before proceeding.

---

## Phase 1: Platform Analysis

### Goal
Identify the optimal submission platform and understand its writing standards through systematic sample paper analysis.

### Input Required from User
- **Core research idea or topic** (brief description)
- **Target platform** (optional - if unclear, I'll recommend)
- **Field/discipline** (philosophy, cognitive science, interdisciplinary, etc.)

### Workflow

#### Step 1.1: Platform Selection (If Needed)

If target platform unclear, I will:

1. **List candidate platforms** based on research content:
   - **PhilArchive/PhilPapers**: Philosophy papers, phenomenology, metaphysics
   - **arXiv (cs.AI, q-bio.NC)**: Computational, neuroscience, AI-related
   - **PhilSci-Archive**: Philosophy of science, formal methods
   - **PsyArXiv**: Psychology, cognitive science
   - **SocArXiv**: Social sciences, interdisciplinary

2. **Evaluate each platform**:
   - Subject area alignment (does your topic fit?)
   - Methodology match (philosophical/empirical/computational)
   - Acceptance criteria
   - Typical review timeline

3. **Provide recommendation** with reasoning

4. **Decision Point 1**: You confirm platform or suggest alternative

#### Step 1.2: Sample Paper Search (AI-Driven, Quality-Controlled)

I will conduct **multi-dimensional search** for 8-10 representative papers:

**Search Strategy** (load `references/search_strategy.md` for details):

**Time Dimension**:
- Recent (last 6 months): 3 papers - capture current trends
- Current (1-2 years): 3 papers - established standards
- Classic (highly cited): 2 papers - quality benchmarks

**Relevance Dimension**:
- Use keyword combinations from your topic
- Score each paper 0-10 for relevance
- Retain only papers scoring ≥7/10

**Diversity Dimension**:
- Multiple authors (≥5 unique)
- Different research perspectives
- Varied paper lengths

**Tools Used**:
- Exa MCP (semantic search)
- Tavily MCP (web search)
- Platform-specific search (PhilPapers, arXiv)

**Quality Validation**:
After search, I'll run `scripts/evaluate_samples.py` to generate evaluation report:
```bash
python scripts/evaluate_samples.py
```

This produces:
- Sample quality metrics
- Time distribution check
- Relevance statistics
- Diversity assessment
- Pass/Fail recommendation

**Quality Gate 1** (Must Pass):
- ✓ Sample papers ≥8
- ✓ Time distribution balanced
- ✓ Average relevance ≥8/10
- ✓ Unique authors ≥5

**If Failed**: Re-search with adjusted criteria

#### Step 1.3: Writing Standards Extraction

From the 8-10 sample papers, I will extract:

**Structural Patterns**:
- Abstract structure (Problem→Method→Results→Contribution?)
- Chapter organization (how many sections? typical flow?)
- Average proportions (Intro 15%, Main 70%, Conclusion 15%?)

**Style Patterns**:
- First-person vs passive voice usage
- How arguments are structured
- Citation density and format
- Use of technical terminology

**Format Specifications**:
- Typical word count range
- Reference count range
- Section heading conventions

**Output**: `[Platform]_Writing_Standards_Guide.md`

---

## Phase 2: Theoretical Framework

### Goal
AI-driven systematic literature search, research gap identification, and originality assessment.

### Input Required from User
- **Core research question/thesis** (your main argument)
- **Background context** (why you're interested in this)
- **Optional**: Any papers you already know about

### Workflow

#### Step 2.1: Literature Search (AI-Driven, Fully Automated)

**Important**: This phase is **AI-driven**. You provide your idea; I conduct comprehensive literature search and gap analysis.

**Multi-Round Search Strategy**:

**Round 1: Direct Search (Primary Literature)**
1. **Extract core concepts** from your idea (3-5 concepts)
2. **Generate keyword combinations** (10-15 combinations)
   - Concept + concept
   - Concept + method
   - Include synonyms and disciplinary variants
3. **Search each combination** using Exa/Tavily
4. **Collect 30-50 candidate papers**
5. **Quality filter**: Retain top 20 papers (relevance ≥7/10)

**Round 2: Expanded Search (Adjacent Fields)**
1. **Extract new keywords** from Round 1 papers
2. **Search adjacent disciplines**:
   - Philosophy → cognitive science
   - Neuroscience → philosophy of mind
   - AI → consciousness studies
3. **Collect 10-20 bridging papers**

**Round 3: Classic Literature (Foundational Works)**
1. **Identify highly-cited papers** (>100 citations)
2. **Track citations** from Round 1-2 papers
3. **Collect 5-10 foundational papers**

**Total Literature Base**: 35-50 papers

**Load Reference**: `references/search_strategy.md` for detailed methodology

#### Step 2.2: Research Gap Identification (AI Analysis)

Using collected literature, I will **automatically identify** 3-5 research gaps:

**Gap Identification Methods**:

1. **Concept Mapping**:
   - Plot papers on Concept × Method matrix
   - Identify white spaces (unexplored combinations)

2. **Problem-Solution Analysis**:
   - What problems does literature address?
   - What limitations do authors acknowledge?
   - What questions remain unanswered?

3. **Temporal Analysis**:
   - What was once studied but abandoned?
   - What emerged recently but unexplored?

**Gap Types**:
- **Complete gaps**: No existing research
- **Partial gaps**: Preliminary work only, needs development
- **Controversy gaps**: Competing theories, no resolution

**For Each Gap, I Document**:
- Clear definition (50-100 words)
- Evidence (3-5 citations showing gap exists)
- Significance assessment (High/Medium/Low)
- Feasibility assessment (Can you address it?)

**Validation**: Run `scripts/gap_analysis.py` to ensure quality:
```bash
python scripts/gap_analysis.py
```

This validates:
- Each gap has ≥3 pieces of evidence
- Definitions are specific and clear
- Significance is justified

**Quality Gate 2** (Must Pass):
- ✓ Literature base ≥20 papers
- ✓ Identified gaps ≥3
- ✓ Each gap has ≥3 evidence citations
- ✓ At least 1 high-significance gap

**If Failed**: Continue search or pivot research direction

**Output**: `Literature_Review_Report.md` + `Research_Gap_Analysis.md`

#### Step 2.3: Originality Assessment (AI Analysis)

I will **automatically assess** your idea's originality:

**Step 1: Similarity Analysis**
- Compare your idea with top 15 most similar papers
- Create similarity matrix (topic/method/conclusion overlap)
- Calculate overall similarity percentage

**Interpretation**:
- >80%: High similarity, needs repositioning
- 50-80%: Moderate, emphasize differences
- <50%: Good originality, proceed

**Step 2: Innovation Classification**

Identify which innovation types apply (need ≥2):
1. **Methodological**: New approach to known problem
2. **Theoretical**: New framework or model
3. **Application**: Existing theory to new domain
4. **Integrative**: Synthesizing separate literatures

**Step 3: Impact Prediction (1-10 scale)**

**Scoring Criteria**:
- **Gap Importance** (5 points): Core vs. peripheral problem?
- **Generalizability** (3 points): Widely applicable?
- **Explanatory Power** (2 points): Resolves existing puzzles?

**Target**: ≥7/10 for good impact potential

> 以上内联正文截止于「Workflow」，后续章节见上方章节地图。
