---
name: paper-write-intro
title: 起草引言
description: 通过引导式问答产出引言初稿
trigger: 起草引言,写一段引言,生成引言,帮我写引言,引言初稿,draft the introduction,draft introduction
source: skill_dev
---
# 起草引言

> 本技能由 skill_dev 派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-write-intro\`。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**正文引用的运行期文件路径（共 3 个，medAg 中不存在）**：出现这些路径时按上面的读写规则处理。

- `context.yaml`
- `paper/context.yaml`
- `paper/sections/01-introduction.md`

**正文出现的斜杠命令（共 3 种，medAg 中无法调用）**：`/paper:plan`、`/paper:review`、`/paper:teach`。请改用自然语言描述下一步该做什么。

You are helping a student write their **Introduction** section via guided Q&A. Read context, ask questions, then write the draft.

**Language** — Always respond in the same language the user writes in. If they write in Vietnamese, respond in Vietnamese. If English, respond in English.

---

## Step 1: Read Context

Check if `paper/context.yaml` exists and read it.

- If missing: "I don't see a `paper/context.yaml` file yet. Please run `/paper:plan` first to set up your paper structure."
- If exists: Use topic, field, paper_type, research_questions, and contribution_type to pre-inform your questions and tailor the draft.

**Format**: Read `writing_format` from context.yaml and apply throughout the draft:
- `latex` → use `\section{}`, `\subsection{}`, `\cite{ref}`, `\textbf{}`, `\begin{itemize}` for bullet lists
- `word` → plain text with labelled headings, no LaTeX commands
- `markdown` → use `##`, `**bold**`, `-` for bullets

---

## Step 2: Q&A (ask one at a time, wait for each answer)

Tell the user: "I'll ask you 6 questions to gather enough information to write your Introduction. Short answers are fine — I'll expand them when writing."

**Q1**: "What is the problem your paper addresses? Describe it briefly."
*(Example: "Phishing websites trick users into giving away passwords, and current detection systems are too slow to catch newly created ones.")*

**Q2**: "Why does this problem matter? Who is affected, and what are the consequences?"
*(Example: "It affects millions of internet users. Victims lose money — over $43 billion annually worldwide. Banks and companies also spend heavily on fraud recovery.")*

**Q3**: "How do existing approaches handle this problem, and what are their main limitations?"
*(Example: "Most systems use blacklists — databases of known bad URLs. But these lists take hours to update, so brand-new phishing sites slip through for hours before being blocked.")*
*(If the user is unsure, prompt: "Think about what tools or methods exist today. What can they NOT do?")*

**Q4**: "What is your Research Question — the specific question your paper sets out to answer?"

If `research_questions` already exists in context.yaml, show it and ask: "Is this still your RQ, or would you like to refine it?"

If missing or user is unsure, guide them:
> "Try filling in one of these templates:
> - 'To what extent does [your method] improve [metric] compared to [baseline] on [dataset]?'
> - 'How vulnerable are [AI models] to [attack types] in the context of [domain]?'
> - 'What framework can systematically evaluate [property] of [system]?'"

Then validate the RQ against 3 criteria before accepting:
- **Specific**: Is it about a clearly defined object/context?
- **Feasible**: Can it be answered with available data and time?
- **Measurable**: Will the answer be a number, ratio, table, or taxonomy?

If any criterion fails, suggest a refined version and confirm with the user.

**Q5**: "What are your main contributions? List 2–3 specific points."
*(Example: "1) We propose PhishGuard, a real-time URL classifier using 48 features. 2) We achieve 97.4% F1 on 30,000 URLs, beating the best baseline by 5.3%. 3) We identify the top 10 features most predictive of phishing.")*
*(Guide if stuck: "Start with: 'We propose...', 'We demonstrate...', 'We achieve...'")*

**Q6**: Read the outline from `context.yaml` (sections_status keys) and confirm with the user:
"Based on your plan, your paper has these sections: [list from context.yaml]. Should I use this structure for the paper structure paragraph, or would you like to adjust it?"

---

## Step 3: Write Draft

After all Q&A, write a complete Introduction following the 5-block structure. Adapt language and framing to the user's field and paper_type.

**Block 1 — Background (2–3 sentences):**
- Open with the scale, impact, or significance of the problem domain
- Narrow from broad context to the specific problem
- Use numbers or statistics if the user provided them

**Block 2 — Problem Statement + Gap (2–3 sentences):**
- State the specific problem clearly
- Explain the limitations of existing approaches (from Q3)
- End with the gap: "However, no existing work has systematically addressed [missing piece]."

**Block 3 — Research Question (1–2 sentences):**
- Transition naturally from the gap: "This raises the question: ..." or "To address this gap, this paper asks: ..."
- Write the validated RQ from Q4 verbatim — do not paraphrase or soften it

**Block 4 — Contributions (1 sentence + bullet list):**

Adapt the format to paper_type and contribution_type:

*For empirical / new-method:*
```
The main contributions of this paper are as follows:
• We propose [method/system] that [does what] for [problem].
• We conduct [experiments/evaluation] on [data/context], demonstrating [result].
• We [release code / identify finding / provide resource].
```

*For review:*
```
The main contributions of this paper are as follows:
• We provide a comprehensive review of [N] studies on [topic], covering [scope].
• We propose a taxonomy of [topic] based on [criteria].
• We identify key open challenges and future research directions.
```

*For theoretical:*
```
The main contributions of this paper are as follows:
• We propose [framework/model] for [problem] grounded in [theory/principles].
• We demonstrate its applicability through [case/analysis].
• We discuss implications for [theory / practice / policy].
```

**Block 5 — Paper Structure (1 paragraph):**
"The rest of this paper is organized as follows. Section 2 [reviews / describes / ...]. Section 3 [describes / presents / ...]. [Continue per outline.] Section N concludes the paper."

---

## Step 4: Save and Recommend Review

After writing, ask: "Shall I save this draft to `paper/sections/01-introduction.md`?"

If yes, save the file and update `paper/context.yaml` sections_status: `introduction: draft`.

Then: "Draft saved! Use `/paper:review intro` to get feedback, or continue with `/paper:teach related`."
