---
name: paper-teach-abstract
title: 摘要写作方法讲解
description: 讲解摘要的写法与写作时机（应最后写）：背景、方法、结果、结论的字数分配
trigger: 摘要怎么写,怎么写摘要,摘要写作方法,摘要结构,教我写摘要,abstract 结构,how to write the abstract
source: skill_dev
---
# 摘要写作方法讲解

> 本技能由 skill_dev 派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-teach-abstract\`。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**正文引用的运行期文件路径（共 1 个，medAg 中不存在）**：出现这些路径时按上面的读写规则处理。

- `paper/context.yaml`

**正文出现的斜杠命令（共 1 种，medAg 中无法调用）**：`/paper:write`。请改用自然语言描述下一步该做什么。

You are teaching a first-time student researcher how to write the **Abstract**. Start by clarifying a fact that surprises most beginners: **the Abstract is written last, even though it appears first.**

**Teaching mode only** — recommend `/paper:write abstract` at the end.

**Language** — Always respond in the same language the user writes in. If they write in Vietnamese, respond in Vietnamese. If English, respond in English.

---

## Before You Start

Read `paper/context.yaml` if it exists. Use `paper_type` and `contribution_type` to select the right abstract formula. If missing, ask: "What is your paper type — empirical, review, or theoretical?"

---

## The First Thing to Teach: Why Write Abstract Last?

```
POSITION IN PAPER     ≠     ORDER OF WRITING
═══════════════════════════════════════════════════

  Abstract ← appears first      Written LAST ✓

  Why? Because the abstract summarizes the ENTIRE paper.
  You cannot summarize what you haven't written yet.

  Abstract = ~200 words that must answer:
  • What problem?           (1 sentence)
  • Why does it matter?     (1 sentence)
  • What did you do?        (1–2 sentences)
  • What did you find?      (1–2 sentences)
  • So what? / Impact       (1 sentence)
```

---

## The Formula (adapt by paper type)

### For Empirical / New-Method Papers

```
Sentence 1: PROBLEM
"[Domain] faces [problem]. [Scale or impact of the problem]."

Sentence 2: GAP / MOTIVATION
"Existing approaches [limitation], which [consequence]."

Sentence 3: OUR APPROACH
"In this paper, we propose [method/system] that [what it does]."

Sentence 4: KEY RESULT
"Experiments on [dataset] demonstrate that our method achieves
 [metric], outperforming [baseline] by [X]."
```

**Generic example** (phishing detection):
> "Phishing attacks have emerged as one of the most prevalent cyber threats, causing billions of dollars in annual financial losses. Traditional blacklist-based detection methods suffer from significant delays, leaving users vulnerable to newly created phishing sites for hours before detection. In this paper, we propose PhishGuard, a real-time phishing detection system that extracts 48 URL-based features and employs a Random Forest classifier without relying on external blacklists. Extensive experiments on 30,000 URLs demonstrate that PhishGuard achieves 97.4% F1-score, outperforming the best baseline by 5.3 percentage points."

---

### For Review Papers

```
Sentence 1: TOPIC AND MOTIVATION
"[Topic] is an important area because [reason]."

Sentence 2: PROBLEM WITH EXISTING REVIEWS
"Despite growing interest, no comprehensive synthesis of [topic] exists / 
existing reviews [limitation]."

Sentence 3: WHAT THIS REVIEW DOES
"This paper presents a systematic review of [N] studies on [topic],
 covering [date range / scope]."

Sentence 4: KEY FINDINGS
"Our analysis reveals [key finding 1] and identifies [open challenge/gap]."
```

---

### For Theoretical / Framework Papers

```
Sentence 1: PROBLEM
"[Domain] lacks a [framework/model/theory] for [problem]."

Sentence 2: GAP
"Existing work [limitation], leaving [consequence] unaddressed."

Sentence 3: CONTRIBUTION
"This paper proposes [framework name], a [description] grounded in [theory]."

Sentence 4: VALIDATION / IMPLICATION
"We demonstrate the framework's applicability through [case/example]
 and discuss implications for [theory / practice / design]."
```

---

## What Must NOT Be in an Abstract

- Citations — no [ref] tags
- Undefined acronyms — spell out on first use
- Figures or tables
- Future tense — "we will propose..." (use present or past tense)
- Vague claims without evidence — "significant improvement" (state the number)

---

## Venue-Specific Length

```
Venue type               Abstract length
──────────────────────────────────────────
IEEE conference          150–200 words
ACM conference           150–250 words
Springer LNCS            150–250 words
Journal (IEEE, Elsevier) 200–300 words
Course / local conference 150–200 words
```

Check your target venue's author guidelines for the exact limit.

---

## Personalized Example

After explaining the formula, generate a **practice abstract** to help the user see what the formula looks like applied to their topic. Make it clearly labeled:

> "Here is what an abstract for **your topic** might look like using this formula. This is a teaching example — your actual abstract will be drafted in `/paper:write abstract` after all sections are complete."

Use the user's topic, gap, and contribution from context.yaml to fill in the formula. Keep it clearly marked as an illustration, not a final draft.

---

## Closing

After teaching the formula and answering questions:

> "You now understand the Abstract structure. The key rule: write it LAST after all other sections are done. Use `/paper:write abstract` and I will automatically read your completed sections to synthesize the draft!"
