---
name: paper-writer-polish
title: 去 ai 痕迹与投稿准备
description: ai 痕迹扫描与改写、参考文献整理、质量评审与对抗性评审、投稿前材料准备与选刊
trigger: 投稿准备,投稿流程,期刊选择,选刊,cover letter,投稿信,去ai味
source: skill_dev
---
# 去 ai 痕迹与投稿准备

> 本技能由 skill_dev 从 `paper-writer` 分片派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-writer\`。
> 本片覆盖：ai 痕迹扫描与改写、参考文献整理、质量评审与对抗性评审、投稿前材料准备与选刊。
> 其余阶段见同系列 `paper-writer-*` 技能，跨阶段的问题请让用户改用对应阶段的说法重新提问。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**本技能的配套资产（共 16 个，真实存在但你读不到）**：位于 `skill_dev\skills\paper-writer\`，需要时请提示用户自行打开。

- `references/adversarial-review.md`
- `references/citation-guide.md`
- `references/citation-verification.md`
- `references/coi-detailed.md`
- `references/humanizer-academic.md`
- `references/novelty-check.md`
- `references/section-checklist.md`
- `templates/acknowledgments.md`
- `templates/case-report.md`
- `templates/cover-letter.md`
- `templates/declarations.md`
- `templates/highlights.md`
- （其余 4 个未逐条列出，需要时请让用户在上述目录中查找）

**正文引用的运行期文件路径（共 4 个，medAg 中不存在）**：出现这些路径时按上面的读写规则处理。

- `checklists/section-quality.md`
- `log/timeline.md`
- `references/07_references.md`
- `references/09_references.md`

### Phase 4: Humanize

Read `references/humanizer-academic.md` with the `Read` tool.

After drafting, run a humanization pass on every section to remove AI-generated writing patterns.

#### Step 4.1: Scan for AI Patterns

Read each section file and identify:

**English papers** — check for these 18 patterns:
1. Significance inflation ("pivotal", "evolving landscape", "underscores")
2. Notability claims ("landmark", "renowned", "groundbreaking")
3. Superficial -ing analyses ("highlighting", "underscoring", "showcasing")
4. Promotional language ("profound impact", "remarkable", "dramatic")
5. Vague attributions ("Studies have shown", "Experts argue")
6. Formulaic challenges ("Despite challenges... future outlook")
7. AI vocabulary ("Additionally", "crucial", "delve", "landscape", "pivotal")
8. Copula avoidance ("serves as" instead of "is")
9. Negative parallelisms ("Not only... but also")
10. Rule of three overuse (forcing ideas into groups of three)
11. Synonym cycling ("Patients... Participants... Subjects")
12. False ranges ("from X to Y" on unrelated scales)
13. Em dash overuse
14. Title Case in headings
15. Curly quotation marks
16. Filler phrases ("In order to", "It is important to note", "comprehensive investigation")
17. Excessive hedging ("may suggest... have the potential to")
18. Generic positive conclusions ("The future looks bright")

**Japanese papers (日本語)** — 13パターン（A〜C）+ AIボキャブラリー一覧（D）をチェック:

A. 記号と表記（3パターン）:
- emダッシュ、カギ括弧多用、丸括弧補足しすぎ

B. 文のリズム（3パターン）:
- 同じ語尾の連続（である。である。である。）
- 接続詞過多（さらに、また、加えて）
- 段落の終わりが毎回きれいに閉じる

C. 学術文特有の問題（7パターン）:
- C-1 保険が多い（逃げ道の常設）
- C-2 根拠なき評価語（非常に有効、大きなメリット）
- C-3 抽象語だけで押し切る
- C-4 AIボキャブラリー（包括的、革新的、シームレス、示唆に富む）
- C-5 同義語の言い換え連打
- C-6 受動態の過剰使用（検討が行われた → 検討した）
- C-7 非学術的な文体の混入（「参考になれば幸いである」「ポイントは以下の通り」→ 削除）

D. AIボキャブラリー一覧: `references/humanizer-academic.md` の日本語セクションDを参照。C-4のパターン判定に使う語彙リスト。

#### Step 4.2: Rewrite

Consult `references/humanizer-academic.md` for specific before/after examples. For each identified pattern:
1. Replace with precise, specific academic language
2. Preserve all data, statistics, and citations exactly
3. Use simple constructions ("is" over "serves as")
4. Remove filler and reduce hedging to match evidence strength
5. Ensure consistent terminology throughout
6. If 3+ AI patterns appear in one sentence, rewrite the entire sentence rather than fixing patterns individually

#### Step 4.3: Section-Specific Focus

**English:**

| Section | Priority Patterns |
|---------|------------------|
| Introduction | #1 Significance inflation, #5 Vague attributions, #7 AI vocabulary, #3 -ing analyses |
| Methods | #16 Filler phrases, #8 Copula avoidance |
| Results | #3 -ing analyses, #4 Promotional language |
| Discussion | #17 Excessive hedging, #6 Formulaic challenges |
| Conclusion | #18 Generic conclusions, #1 Significance inflation |
| Abstract | ALL patterns (most visible section) |

**日本語:**

| セクション | 重点パターン |
|-----------|-------------|
| 緒言 | C-2 根拠なき評価語, B-2 接続詞過多 |
| 方法 | C-6 受動態の過剰使用, C-3 抽象語 |
| 結果 | B-1 同じ語尾, A-3 丸括弧多用 |
| 考察 | C-1 保険が多い, C-4 AIボキャブラリー |
| 結論 | C-2 根拠なき評価語, C-7 非学術的文体 |
| 抄録 | 全パターン |

#### Step 4.4: Verify

After humanization:

**English:**
- [ ] Scientific content unchanged (no data or citations lost)
- [ ] No "Additionally" / "Furthermore" at sentence start (max 1 per section)
- [ ] No "pivotal" / "crucial" / "landscape" / "delve"
- [ ] No "-ing" phrases tacked on for fake depth
- [ ] No "serves as" / "stands as" (use "is")
- [ ] Em dashes used sparingly (< 2 per page)
- [ ] Consistent terminology (no synonym cycling)
- [ ] Sentence rhythm varies (short and long sentences mixed)
- [ ] No generic conclusions remaining
- [ ] Hedging proportionate to evidence strength

**日本語:**
- [ ] 「さらに」「また」「加えて」の連発がない（各セクション最大1回）
- [ ] 同じ語尾が3回以上続いていない
- [ ] 根拠なき「非常に」「大きな」がない
- [ ] 受動態の過剰使用がない（能動態に直す）
- [ ] 定型的な締めの句がない（「参考になれば幸いである」等）
- [ ] 抽象語だけで押し切っていない
- [ ] カギ括弧を多用していない

### Phase 5: References

Read `references/citation-guide.md` with the `Read` tool.

Build `references/09_references.md` (or `references/07_references.md` for Case Reports):

1. Collect all cited papers from all sections
2. Format according to target journal style captured in Phase 0 (Vancouver, APA, etc.)
3. Number sequentially as cited
4. Verify completeness: every reference is cited in text, every citation has a reference entry
5. **Verify authenticity**: For EVERY AI-suggested reference, confirm the paper exists against a structured record — `mcp__claude_ai_PubMed__lookup_article_by_citation` or `mcp__claude_ai_PubMed__get_article_metadata` (by PMID/DOI), falling back to CrossRef (`https://api.crossref.org/works/{DOI}`) and `WebSearch` on the exact title for non-PubMed sources. AI frequently fabricates plausible-sounding citations; a citation that does not resolve to a real PMID/DOI is removed or replaced. See `references/citation-verification.md`.

### Phase 6: Quality Review

Read `references/section-checklist.md` with the `Read` tool. For Case Reports, also check the CARE-specific items in `templates/case-report.md`.

Run the quality checklist against each section. Update `checklists/section-quality.md` with results.

**Verification checklist:**
- [ ] Methods ↔ Results correspondence (Original Article only)
- [ ] Introduction objective ↔ Conclusion answer
- [ ] All Tables/Figures mentioned in text
- [ ] No interpretation in Results (Original Article only)
- [ ] No new results in Discussion
- [ ] Abstract numbers match full text
- [ ] All references cited and formatted
- [ ] Word count within target journal limits (check Phase 0 requirements)
- [ ] Reporting guideline followed (check Phase 0 selected guideline)
- [ ] AI writing patterns removed (Phase 4 verification passed)
- [ ] Consistent terminology throughout all sections
- [ ] Ethics approval and informed consent documented

### Phase 6.5: Adversarial Review (red-team the claim)

**Before any journal's red team sees the paper, run your own.** Quality Review
(Phase 6) checks that the manuscript is internally consistent and well-formatted.
This phase checks something different and harder: **is the central claim actually
true and supported?** It is the corrective to the Sakana v2 failure mode (nothing in
that loop tried to make the paper fail, so hallucinations and novelty inflation
shipped).

Read `references/adversarial-review.md`. Run a hostile
internal panel that attacks the central claim from four angles, plus a
"steelman the null" pass:

1. **Statistical reviewer** — p-hacking, multiplicity, power, post-hoc subgroups; does every confirmatory claim trace to the pre-registered plan (`templates/preregistration.md`)?
2. **Methodological reviewer** — confounding, selection/information bias, the DAG; is each causal-sounding claim supported by the design?
3. **Novelty reviewer** — re-attack the novelty claim against `references/novelty-check.md`; has a larger/better study already shown this?
4. **Integrity / clinical reviewer** — every number traces to raw data (📊 gate), citations are real, no overclaiming, no clinical harm if a reader acts on the conclusion.
5. **Steelman the null** — argue as hard as possible that the finding is chance, confounding, or bias; does the paper already answer that argument?

**Verdict:** KILL (claim not supported → return to Phase −1 Discovery; this is the
system working, not a failure) / MAJOR / MINOR / PASS. **The human owns the final
KILL/PASS adjudication (💡 gate)** — the AI panel advises. Record the verdict in
`log/human-loop-ledger.md`. Only a PASS proceeds to Pre-Submission.

In team mode, run the four reviewers as four parallel `paper-red-team` agents (opus,
distinct lenses) and synthesize the verdict. A KILL or MAJOR loops back: fix the
affected sections, then re-run Phase 4 (Humanize) and Phase 6 (Quality) before
re-entering Phase 6.5.

### Phase 7: Pre-Submission

Read `templates/cover-letter.md` and `templates/submission-ready.md` with the `Read` tool.

Create:
1. **Title page** — read `templates/title-page.md` for the template (running head, all authors with ORCID, affiliations, word counts, corresponding author, clinical trial registration)
2. **Highlights / Key Points** — read `templates/highlights.md` and create the appropriate summary box for the target journal (JAMA Key Points, BMJ "What is known", Elsevier Highlights, Lay Summary, etc.)
3. **Acknowledgments** — read `templates/acknowledgments.md` and draft (non-author contributions, AI tool disclosure, patient acknowledgment)
4. **Declarations** — read `templates/declarations.md` and complete (Ethics, COI using `references/coi-detailed.md`, Funding, Data Availability, AI Disclosure, CRediT)
5. Cover letter using the template
6. `checklists/submission-ready.md` using the template — fill in journal-specific limits from Phase 0
7. Compile all sections into a single reading-order Markdown file → `submissions/v1_{journal}/compiled-manuscript.md`
8. Create `submissions/v1_{journal}/submission-log.md` with submission date, portal, manuscript ID
9. Log the submission in `log/timeline.md`

**Final compilation order (reading order):**

For Original Article:
```
Title → Abstract → Introduction → Methods → Results → Discussion → Conclusion → References
```

For Case Report:
```
Title → Abstract → Introduction → Case Presentation → Discussion → References
```

The compiled file should include all section content in sequence. Tables and Figures should be referenced but kept in their separate folders. All submission documents go into `submissions/v1_{journal}/`.
