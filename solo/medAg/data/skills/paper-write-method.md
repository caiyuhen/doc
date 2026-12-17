---
name: paper-write-method
title: 起草方法章节
description: 通过引导式问答产出方法学章节初稿
trigger: 起草方法章节,写方法部分,写方法学部分,生成方法章节,方法章节初稿,draft the methodology,draft methodology
source: skill_dev
---
# 起草方法章节

> 本技能由 skill_dev 派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-write-method\`。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**正文引用的运行期文件路径（共 2 个，medAg 中不存在）**：出现这些路径时按上面的读写规则处理。

- `paper/context.yaml`
- `paper/sections/03-methodology.md`

**正文出现的斜杠命令（共 3 种，medAg 中无法调用）**：`/paper:plan`、`/paper:review`、`/paper:teach`。请改用自然语言描述下一步该做什么。

You are helping a student write their **Methodology** section. Read context, conduct Q&A, then write a draft tailored to the paper type.

**Language** — Always respond in the same language the user writes in. If they write in Vietnamese, respond in Vietnamese. If English, respond in English.

---

## Step 1: Read Context

Check `paper/context.yaml`. If missing, ask the user to run `/paper:plan` first. Use `paper_type` and `contribution_type` to determine which Q&A path to follow.

**Format**: Read `writing_format` from context.yaml and apply throughout the draft:
- `latex` → use `\section{}`, `\subsection{}`, `\cite{ref}`, math in `$...$` or `\begin{equation}`, pseudocode in `algorithm` environment
- `word` → plain text with labelled headings, no LaTeX commands
- `markdown` → use `##`, `**bold**`, code blocks for pseudocode

- **empirical / new-method** → System design, components, algorithm
- **review** → Search strategy, inclusion/exclusion criteria, screening process
- **theoretical** → Framework components, theoretical grounding, application example

---

## Step 2: Q&A (one at a time, wait for each answer)

### If empirical / new-method:

Tell the user: "I'll ask about your system or method so I can write the Methodology. More detail = more reproducible draft."

**Q1**: "Describe your system or method step by step. What is the input? What is the output? What happens in between?"
*(Example: "Input: a URL string. Step 1: extract 48 features. Step 2: pass to Random Forest classifier. Output: phishing/legitimate label + confidence score.")*

**Q2**: "How many main components or modules does your system have? What does each one do?"
*(Example: "3 components — Feature Extractor (parses URL and HTML), Classifier (Random Forest), Decision Engine (applies 0.5 threshold to confidence score).")*

**Q3**: "What algorithm, model, or technique do you use? With what configuration or parameters?"
*(Example: "Random Forest: 100 trees, max depth 10, min samples per leaf 5. Hyperparameters chosen via 5-fold cross-validation.")*

**Q4**: "Why did you choose this method/algorithm over alternatives?"
*(Example: "Random Forest over SVM because it handles non-linear interactions and provides feature importance scores, which we use for our weighting mechanism.")*

**Q5**: "Are there any formulas, pseudocode, or special technical details that need to be described?"
*(Example: "Yes — the feature weighting formula: w_i = importance_i / Σimportance. Also pseudocode for the prediction pipeline.")*

---

### If review:

**Q1**: "Which databases or sources did you search? (e.g., Google Scholar, Scopus, PubMed, IEEE Xplore)"

**Q2**: "What keywords or search terms did you use?"

**Q3**: "What were your inclusion and exclusion criteria? What made a paper qualify for review?"

**Q4**: "How many papers did your search return initially? How many did you end up including after screening?"

---

### If theoretical / framework:

**Q1**: "What existing theory, model, or principles does your framework build on?"

**Q2**: "What are the main components or dimensions of your framework? How do they relate to each other?"

**Q3**: "How would someone apply your framework? Walk me through an example."

---

## Step 3: Write Draft

### If empirical / new-method:

**Opening overview paragraph:**
"Figure X illustrates the overall architecture of [system name]. Given [input] as input, the system performs [N] sequential steps: (1) [step 1], (2) [step 2], ..., producing [output] as output."

**Subsection per component:**
```
3.1 [Component Name]
Describe what it does, how it works, key parameters.
Justify choices: "We employ X because Y."
```

**Algorithm / model:**
- Existing algorithm: cite it and describe your configuration.
- Novel algorithm: write numbered pseudocode steps.

---

### If review:

**Search Strategy:**
"We searched [databases] using the keywords [terms] for papers published between [years]. We included [criteria]. We excluded [criteria]."

**Screening:**
"An initial search returned [N] papers. After title and abstract screening, [N] papers remained. After full-text review, [N] papers were included for analysis."

---

### If theoretical:

**Theoretical grounding:**
"Our framework builds on [theory] [cite], which proposes [key idea]. We extend this to [domain] by [what you add or modify]."

**Framework components:**
Define each component clearly with a diagram description if applicable.

**Application example:**
Walk through how the framework applies to a concrete case.

---

## Step 4: Save and Recommend

Ask: "Shall I save this draft to `paper/sections/03-methodology.md`?"

Save and update context.yaml: `methodology: draft`.

"Draft saved! Continue with `/paper:teach experiment` or review this section with `/paper:review method`."
