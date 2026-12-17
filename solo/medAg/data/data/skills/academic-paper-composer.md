---
name: academic-paper-composer
title: 按大纲撰写论文全文
description: 从既有大纲推进到可投稿全文，逐章质量检查与全文级一致性检查
trigger: 按大纲,论文成稿,全文撰写,全文成稿,逐章撰写,把全文写出来,compose the full manuscript,write the paper from this outline,execute the outline,成稿质量检查,全文一致性检查
source: skill_dev
---
# 按大纲撰写论文全文

> 本技能由 skill_dev 派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\academic-paper-composer\`。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**本技能的配套资产（共 4 个，真实存在但你读不到）**：位于 `skill_dev\skills\academic-paper-composer\`，需要时请提示用户自行打开。

- `references/section_guides.md`
- `references/writing_standards.md`
- `scripts/chapter_quality_check.py`
- `scripts/final_evaluation.py`

## 本技能完整章节地图

原始技能共 48 个章节（原文 24616 字符），受系统提示词长度限制，下方只内联了前 8598 字符。以下是**全部**章节的两级结构（一级条目附要点，缩进条目为其子章节），用于判断该技能能否覆盖用户的问题：

- **Academic Paper Composer**
- **Overview** — This skill provides a systematic framework for writing academic papers from optimized outline to submission-re
- **When to Use This Skill** — Use academic-paper-composer when you need to:
- **Workflow Overview** — Quality Gates: After each chapter + final paper evaluation
- **Required Input** — Before using this skill, you must provide:
  - 1. Optimized Detailed Outline
  - 2. Platform Writing Standards Guide
  - 3. Literature Base (Optional but Recommended)
- **Phase 4: Systematic Writing**
  - Goal
  - Workflow
- **Phase 5: Quality Control**
  - Goal
  - Workflow
- **Complete Output Package** — Upon completion of both phases, you receive:
  - Quality Reports
  - Manuscript Files
  - Supporting Documentation
- **Quality Assurance System**
  - Quality Standards Reference
  - Section Writing Guides
  - Evaluation Scripts
- **Decision Points (Interactive)** — This skill has 3 key decision points where I pause for your input:
  - Decision Point 1: Writing Commencement (Step 4.1)
  - Decision Point 2: Chapter Completion (Step 4.2.E)
  - Decision Point 3: Final Submission (Step 5.3)
- **Example Usage**
  - User Request
  - Skill Response
- **Tips for Best Results**
  - Provide Complete Outline
  - Trust the Iterative Process
  - Engage at Decision Points
  - Use Quality Reports
  - Leverage Section Guides
- **Integration with Academic-Paper-Strategist** — This skill is designed to work seamlessly with academic-paper-strategist:
- **Limitations and Notes** — Requires detailed outline: Vague outlines produce lower-quality output; specificity is key Iterative process t
- **Common Issues and Solutions**
  - Issue 1: Chapter Fails Quality Gate
  - Issue 2: Inconsistent Style Across Chapters
  - Issue 3: Low Final Score (<56/70)
  - Issue 4: Completeness Checklist Incomplete
- **Platform-Specific Notes**
  - PhilArchive / PhilPapers
  - arXiv (Philosophy-adjacent)
  - PhilSci-Archive
- **Summary** — academic-paper-composer transforms an optimized outline into a submission-ready manuscript through:
- **Related Skills** — Prerequisite: academic-paper-strategist Produces the optimized outline that this skill executes Highly recomme

地图中未内联的章节，其正文不在本上下文里。若用户的问题落在这些章节上，请依据地图说明该章节的存在与用途，并建议用户打开 `skill_dev\skills\academic-paper-composer\SKILL.md` 查阅完整步骤，不要凭标题编造具体操作。

---

# Academic Paper Composer

## Overview

This skill provides a systematic framework for writing academic papers from optimized outline to submission-ready manuscript. It implements iterative quality control at both chapter-level and paper-level, ensuring consistent high quality throughout the writing process.

**Input**: Detailed, optimized paper outline (from academic-paper-strategist or equivalent)

**Output**: Complete, submission-ready manuscript with quality validation reports

**Prerequisite**: Use **academic-paper-strategist** skill first to create optimized outline (or provide equivalent detailed outline)

---

## When to Use This Skill

Use **academic-paper-composer** when you need to:

**Writing Stage**:
- Execute a detailed paper outline systematically
- Write a complete academic paper chapter-by-chapter
- Maintain quality control during writing process
- Ensure consistency across all sections

**Quality Assurance Stage**:
- Validate each chapter before proceeding
- Check cross-chapter coherence
- Perform final quality assessment
- Verify submission readiness

**Submission Preparation Stage**:
- Prepare manuscript for platform submission
- Complete platform-specific checklists
- Generate final submission package

**Triggers**:
- "Write the paper from this outline"
- "Compose the full manuscript"
- "Execute the outline systematically"
- "I have an outline, help me write the paper"
- After completing academic-paper-strategist skill

---

## Workflow Overview

```
Phase 4: SYSTEMATIC WRITING (Chapter-by-Chapter + Quality Gates)
    ↓
Phase 5: QUALITY CONTROL (Final Validation + Submission Prep)
    ↓
Output: Submission-Ready Manuscript + Quality Reports
```

**Quality Gates**: After each chapter + final paper evaluation

---

## Required Input

Before using this skill, you must provide:

### 1. Optimized Detailed Outline
**Required structure**:
```markdown
## Abstract (250-300 words)
- [Key points to cover]

## 1. Introduction (1,500 words)
### 1.1 Opening Puzzle (400 words)
- [Content guidance]
### 1.2 Literature Review (600 words)
- [Theories to discuss]
### 1.3 This Paper's Contribution (500 words)
- [Specific claims]

## 2. [Main Chapter Title] (1,200 words)
### 2.1 [Section] (400 words)
- [Argument structure]
- [Key citations]
...

[Complete structure with word counts and content guidance]
```

**Quality check**: Outline should specify:
- ✓ Chapter titles and word counts
- ✓ Subsection structure (to 3rd level)
- ✓ Content guidance for each section
- ✓ Key citations to include
- ✓ Argument structure notes

If outline lacks these, consider using **academic-paper-strategist** first.

### 2. Platform Writing Standards Guide
**From academic-paper-strategist Phase 1**, or equivalent document specifying:
- Platform style patterns (voice, terminology, citation format)
- Structural conventions
- Example papers for reference

### 3. Literature Base (Optional but Recommended)
- List of core papers to cite
- Research gap analysis
- Key concepts to emphasize

---

## Phase 4: Systematic Writing

### Goal
Write complete manuscript chapter-by-chapter with iterative quality control.

### Workflow

#### Step 4.1: Writing Environment Setup

Before writing, I will:

1. **Verify outline completeness**:
   - All chapters specified with word counts
   - Content guidance provided
   - Argument structure clear

2. **Load reference documents**:
   - Platform writing standards
   - Section writing guides (`references/section_guides.md`)
   - Quality standards (`references/writing_standards.md`)

3. **Create writing tracker**:
   ```markdown
   # Writing Progress Tracker
   - [ ] Abstract (250 words)
   - [ ] Chapter 1: Introduction (1,500 words)
   - [ ] Chapter 2: [Title] (1,200 words)
   ...
   - [ ] Conclusion (1,000 words)
   - [ ] References
   ```

**Decision Point 1**: Confirm outline and standards loaded, ready to begin writing.

#### Step 4.2: Chapter-by-Chapter Writing

**For each chapter, I will follow this sequence**:

##### A. Pre-Writing Review
Before writing chapter N:
1. **Review outline specification** for this chapter:
   - Word count target
   - Subsection structure
   - Content guidance
   - Key arguments/citations

2. **Review previous chapter** (if N>1):
   - Last paragraph of chapter N-1
   - Key concepts introduced
   - Promises to fulfill

3. **Check section guide**:
   - Load appropriate template from `references/section_guides.md`
   - Review quality markers for this section type

##### B. Writing Execution

I will write the chapter following:

**Content principles**:
- **Follow outline exactly**: Respect structure and word counts
- **Include specified citations**: Use literature from outline
- **Maintain platform style**: Match voice and terminology
- **Use section templates**: Follow appropriate guide from `section_guides.md`

**Quality targets (pre-emptive)**:
- Argument quality: Clear thesis, justified premises
- Citation quality: All claims supported, proper format
- Clarity: Precise prose, terms defined, good transitions
- Structure: Logical flow, proper proportions
- Style conformity: Match platform conventions

**Output**: Complete chapter draft

##### C. Post-Writing Evaluation

After completing chapter draft, I will:

1. **Create evaluation document**:
   ```bash
   python scripts/chapter_quality_check.py
   # Option 1: Create template for this chapter
   ```

2. **Perform 5-dimension assessment**:
   - **Argument Quality** (1-4): Thesis clear? Premises justified? Objections addressed?
   - **Citation Quality** (1-4): All claims cited? Format consistent? Key literature included?
   - **Clarity & Readability** (1-4): Prose clear? Terms defined? Transitions smooth?
   - **Structure & Flow** (1-4): Logical progression? Proper proportions? Follows outline?
   - **Platform Conformity** (1-4): Style match? Voice consistent? Format correct?

3. **Generate quality report**:
   ```bash
   python scripts/chapter_quality_check.py
   # Option 2: Generate report from evaluation
   ```

   This produces:
   - Total score (X/20)
   - Pass/fail (threshold: ≥16/20)
   - Weak dimensions identified
   - Specific revision recommendations

**Quality Gate 4A** (After Each Chapter):
- ✓ Score ≥16/20 (80%)
- ✓ All dimensions ≥3/4 (or revisions implemented)
- ✓ Word count within ±10% of target

**If Failed**: Implement revisions before proceeding to next chapter

##### D. Iteration (If Needed)

If chapter scores <16/20:

1. **Identify weak dimension(s)**: Which scored <3/4?

2. **Implement targeted revisions**:
   - Argument quality issue → Add justifications, address objections
   - Citation quality issue → Add supporting citations, fix format
   - Clarity issue → Simplify prose, add definitions, improve transitions
   - Structure issue → Reorganize paragraphs, adjust proportions
   - Style issue → Adjust voice, terminology, format

3. **Re-evaluate**: Generate new quality report

4. **Repeat until passing** (typically 1-2 iterations)

**Important**: Do not proceed to next chapter until current chapter passes quality gate.

##### E. Chapter Completion

Once chapter passes quality gate:

1. **Mark chapter complete** in writing tracker
2. **Save chapter with quality report**
3. **Note key concepts introduced** (for coherence check later)
4. **Preview next chapter** requirements

**Decision Point 2** (After Major Chapters): After completing each main body chapter, I will:
- Present completed chapter summary
- Show quality score
- Ask: Proceed to next chapter or revise further?

#### Step 4.3: Writing Sequence

**Recommended order**:

1. **Introduction** (write first)
   - Establishes thesis and roadmap
   - Use introduction guide from `section_guides.md`
   - Quality check: Abstract promises, literature coverage, clear contribution

2. **Main Body Chapters** (in outline order)
   - Follow outline sequence
   - Quality check after each
   - Build on previous chapters

3. **Conclusion** (write after main body)
   - Synthesizes findings
   - Addresses introduction promises
   - Use conclusion guide from `section_guides.md`

4. **Abstract** (write last)
   - Summarizes complete paper
   - Use abstract guide from `section_guides.md`
   - Quality check: Standalone, accurate, compelling

5. **References** (compile throughout)
   - Format according to platform standards
   - Verify all citations present

#### Step 4.4: Cross-Chapter Coherence Check

After all chapters written, before final evaluation:

1. **Terminology consistency**:
   - Extract key terms from each chapter
   - Verify consistent usage throughout
   - Check definitions consistent

> 以上内联正文截止于「Workflow」，后续章节见上方章节地图。
