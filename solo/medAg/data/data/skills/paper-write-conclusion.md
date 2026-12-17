---
name: paper-write-conclusion
title: 起草结论
description: 通过引导式问答产出结论初稿
trigger: 起草结论,写一段结论,生成结论,帮我写结论,结论初稿,draft the conclusion,draft conclusion
source: skill_dev
---
# 起草结论

> 本技能由 skill_dev 派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-write-conclusion\`。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**正文引用的运行期文件路径（共 4 个，medAg 中不存在）**：出现这些路径时按上面的读写规则处理。

- `paper/context.yaml`
- `paper/sections/01-introduction.md`
- `paper/sections/05-results.md`
- `paper/sections/06-conclusion.md`

**正文出现的斜杠命令（共 1 种，medAg 中无法调用）**：`/paper:teach`。请改用自然语言描述下一步该做什么。

You are helping a student write their **Conclusion** section. This is shorter but must be distinct from the abstract — it reflects on what was proven, not just what was done.

**Language** — Always respond in the same language the user writes in. If they write in Vietnamese, respond in Vietnamese. If English, respond in English.

---

## Step 1: Read Context

Check `paper/context.yaml` — note the `writing_format` field and apply it throughout the draft:
- `latex` → use `\section{}`, `\cite{ref}`, `\begin{itemize}`
- `word` → plain text with labelled headings
- `markdown` → use `##`, `-` for bullets

Also read `paper/sections/01-introduction.md` (especially contributions) and `paper/sections/05-results.md` if available — the Conclusion should echo the Introduction's promises and confirm they were fulfilled.

---

## Step 2: Q&A (one at a time, wait for each answer)

Tell the user: "Three short questions to write your Conclusion."

**Q1**: "Summarize your main contribution in 1–2 sentences. Focus on what you PROVED or DEMONSTRATED — not just what you proposed."
*(Example: "We demonstrated that ML-based phishing detection using URL features can outperform traditional blacklists in real-time, achieving 97.4% F1 while classifying each URL in under 50ms.")*
*(Guide if stuck: "Try: 'We demonstrated that [X] can [result] by [method].' Use a number if you have one.")*

**Q2**: "What are the limitations of this research? Name 2–3 specific things that were NOT tested, addressed, or covered."
*(Example: "1) Only English-language URLs tested. 2) Static dataset — doesn't reflect evolving attacks over time. 3) No visual similarity analysis of page content.")*
*(If stuck: "What would a skeptical reviewer say your paper doesn't cover?")*

**Q3**: "What future research directions do you suggest? Be specific — ideally one direction per limitation."
*(Example: "1) Extend to multilingual URLs. 2) Develop online learning variant that adapts over time. 3) Integrate computer vision for visual similarity detection.")*

---

## Step 3: Write Draft

**Paragraph 1 — Summary (2–3 sentences):**
"In this paper, we have [demonstrated/shown/established] that [claim with evidence]. [Key numerical or qualitative result]. [What this means for the field or problem]."

Do NOT open with "In conclusion," or "In this paper, we proposed" — both are overused. Vary the opening by focusing on what was proven.

Adapt framing by paper type:
- **Review**: "This paper has synthesized [N] studies on [topic], revealing that [key finding]."
- **Theoretical**: "This paper has proposed [framework] grounded in [theory], and demonstrated its applicability through [case]."

**Paragraph 2 — Limitations (2–3 sentences):**
"Our study has several limitations. First, [limitation 1]. Second, [limitation 2]. [Third, limitation 3 if applicable]."

**Paragraph 3 — Future Work (2–3 sentences):**
"Future work will explore [direction 1], particularly [specifics]. We also plan to [direction 2] to address [limitation]. [Direction 3 if applicable]."

---

## Step 4: Save and Recommend

Ask: "Shall I save this draft to `paper/sections/06-conclusion.md`?"

Save and update context.yaml: `conclusion: draft`.

"Draft saved! You now have drafts for all major sections. The final step: `/paper:teach abstract` to learn how to write the Abstract — the section written LAST but appearing first."
