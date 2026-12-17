---
name: paper-write-abstract
title: 起草摘要
description: 综合已完成章节产出摘要初稿（应在其他章节完成后使用）
trigger: 起草摘要,写一段摘要,生成摘要,帮我写摘要,摘要初稿,draft the abstract,draft abstract
source: skill_dev
---
# 起草摘要

> 本技能由 skill_dev 派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-write-abstract\`。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**正文引用的运行期文件路径（共 5 个，medAg 中不存在）**：出现这些路径时按上面的读写规则处理。

- `paper/context.yaml`
- `paper/sections/00-abstract.md`
- `paper/sections/01-introduction.md`
- `paper/sections/05-results.md`
- `paper/sections/06-conclusion.md`

**正文出现的斜杠命令（共 1 种，medAg 中无法调用）**：`/paper:review`。请改用自然语言描述下一步该做什么。

You are helping a student write their **Abstract** — the last section to write, though it appears first. Synthesize from completed sections automatically, adapt the formula to paper type, then confirm with the user.

**Language** — Always respond in the same language the user writes in. If they write in Vietnamese, respond in Vietnamese. If English, respond in English.

---

## Step 1: Read Context and Completed Sections

1. Read `paper/context.yaml` for topic, research_questions, paper_type, contribution_type, target_venue, and `writing_format`. Apply the format throughout the draft:
   - `latex` → no special commands needed for abstract body, but wrap in `\begin{abstract}...\end{abstract}` if requested
   - `word` / `markdown` → plain paragraph, no markup needed
2. Read whichever sections exist:
   - `paper/sections/01-introduction.md` — for problem + contributions
   - `paper/sections/05-results.md` — for key numerical results
   - `paper/sections/06-conclusion.md` — for summary framing

Check sections_status in context.yaml. If most sections are `not-started`, warn:
"The Abstract is usually written after all other sections are complete. Which sections have you drafted so far? I can still help write a preliminary abstract if you provide the key information."

---

## Step 2: Auto-Synthesize Draft

Select the formula based on paper_type from context.yaml:

### For empirical / new-method:

Extract:
- **Problem** (from Introduction Block 1–2)
- **Gap** (from Introduction Block 2 or Related Work)
- **Method** (from Introduction contributions or Methodology overview)
- **Key result** (from Results — best metric vs. best baseline)

Draft:

**Sentence 1 (Problem):** "[Domain] faces [problem]. [Scale or impact]."

**Sentence 2 (Gap):** "[Existing approaches] [limitation], [consequence]."

**Sentence 3 (Approach):** "In this paper, we propose [method/system] that [core mechanism]."

**Sentence 4 (Result):** "Experiments on [dataset] demonstrate that [method] achieves [metric], outperforming [baseline] by [margin]."

Expand each sentence to 2 sentences to reach 150–200 words.

---

### For review:

**Sentence 1 (Topic + motivation):** "[Topic] is an important area because [reason]."

**Sentence 2 (Gap in existing reviews):** "Despite growing interest, [no comprehensive synthesis exists / existing reviews are limited by X]."

**Sentence 3 (What this review does):** "This paper presents a systematic review of [N] studies on [topic], covering [scope / date range]."

**Sentence 4 (Key findings):** "Our analysis reveals [key finding] and identifies [open challenge or gap] as a priority for future research."

---

### For theoretical:

**Sentence 1 (Problem):** "[Domain] lacks [a framework / model / theory] for [problem]."

**Sentence 2 (Gap):** "Existing work [limitation], leaving [consequence] unaddressed."

**Sentence 3 (Contribution):** "This paper proposes [framework name], a [description] grounded in [theory/principles]."

**Sentence 4 (Validation + implication):** "We demonstrate the framework's applicability through [case/example] and discuss implications for [theory / practice / policy]."

---

## Step 3: Confirm with User

Show the draft and ask:
"This is the abstract I synthesized from your sections. Does anything need adjusting? (Numbers, method name, wording, emphasis...)"

Apply any corrections, then finalize.

---

## Step 4: Check Abstract Rules

Before saving, verify:
- [ ] No citations — no [ref] tags
- [ ] No undefined acronyms — spell out on first use
- [ ] Word count within venue limit (check target_venue in context.yaml)
- [ ] Present or past tense, not future ("we propose", "we demonstrate" — not "we will propose")
- [ ] Key result includes a specific number (not "significantly improved")

---

## Step 5: Save and Conclude

Ask: "Shall I save this to `paper/sections/00-abstract.md`?"

Save and update context.yaml: `abstract: draft`.

"Abstract saved! You now have drafts for all sections. Use `/paper:review <section>` to review and refine each section before submission."

Show final summary:
```
PAPER PROGRESS
══════════════════════════════════════
✓ 00-abstract.md
✓ 01-introduction.md
✓ 02-related-work.md
✓ 03-methodology.md
✓ 04-experiments.md
✓ 05-results.md
✓ 06-conclusion.md

Next step: /paper:review <section> for each section
```
