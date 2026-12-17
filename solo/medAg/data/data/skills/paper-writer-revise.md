---
name: paper-writer-revise
title: 审稿回复与拒稿改投
description: 审稿意见整理、回复信撰写、修订落地核对、录用后校样流程与拒稿改投策略
trigger: 回复审稿,response to reviewers,拒稿改投
source: skill_dev
---
# 审稿回复与拒稿改投

> 本技能由 skill_dev 从 `paper-writer` 分片派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-writer\`。
> 本片覆盖：审稿意见整理、回复信撰写、修订落地核对、录用后校样流程与拒稿改投策略。
> 其余阶段见同系列 `paper-writer-*` 技能，跨阶段的问题请让用户改用对应阶段的说法重新提问。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**本技能的配套资产（共 7 个，真实存在但你读不到）**：位于 `skill_dev\skills\paper-writer\`，需要时请提示用户自行打开。

- `references/abstract-formats.md`
- `references/clinical-trial-registration.md`
- `references/desk-rejection-prevention.md`
- `references/journal-reformatting.md`
- `references/open-access-guide.md`
- `references/word-count-limits.md`
- `templates/proof-correction.md`

**正文引用的运行期文件路径（共 2 个，medAg 中不存在）**：出现这些路径时按上面的读写规则处理。

- `revisions/r1/response-letter.md`
- `revisions/r1/reviewer-comments.md`

### Phase 8: Revision (Post-Review)

When the user receives reviewer comments (peer review, editorial decision letter):

#### Step 8.1: Organize Reviewer Comments

Create `revisions/r1/reviewer-comments.md`:

1. Parse the decision letter and reviewer comments
2. Number each comment sequentially (R1-1, R1-2, R2-1, R2-2, etc.)
3. Categorize each comment:
   - **Must fix**: Factual errors, missing data, methodological concerns
   - **Should fix**: Reasonable suggestions that improve the paper
   - **Consider**: Optional suggestions, stylistic preferences
   - **Rebut**: Comments based on misunderstanding (requires polite explanation)

#### Step 8.2: Create Response Letter

Create `revisions/r1/response-letter.md`:

For each comment, use this format:

```
**Comment R1-1:** [Quote the reviewer's comment]

**Response:** [Your response]

**Changes made:** [Specific changes with page/line numbers, or explanation if no change]
```

**Rules for response letters:**
- Thank the reviewer for constructive feedback (once at the beginning, not per comment)
- Be specific about what was changed and where
- For rebuttals, acknowledge the reviewer's perspective, then explain with evidence
- Never be defensive or dismissive
- If a change was not made, explain why with references or data

#### Step 8.3: Implement Revisions

1. Track which sections need modification based on reviewer comments
2. Make changes in the relevant section files
3. Mark changed text (many journals require highlighted changes or a diff)
4. Roll back affected phases: re-run Humanize (Phase 4) and Quality Review (Phase 6) on modified sections
5. Update word counts and verify journal limits are still met

#### Step 8.4: Verify Revision Completeness

- [ ] Every reviewer comment has a response
- [ ] Every "Must fix" and "Should fix" item has been addressed
- [ ] Rebuttals are supported by evidence
- [ ] Changed text is marked/highlighted
- [ ] References updated if new citations added
- [ ] Abstract updated if results or conclusions changed
- [ ] Cover letter for resubmission drafted

### Phase 9: Post-Acceptance

Read `templates/proof-correction.md` with the `Read` tool.

After acceptance, the corresponding author receives galley proofs. This is the LAST opportunity to correct errors.

#### Step 9.1: Proof Review

When proofs arrive (typically 2-8 weeks after acceptance, turnaround: 24-72 hours):

**Critical checks:**
- [ ] Author names, affiliations, and ORCID — correct?
- [ ] Abstract numbers match main text?
- [ ] All tables — data values correct, no transposition errors?
- [ ] All figures — correct images, acceptable quality?
- [ ] Reference list — complete, correct numbering?
- [ ] Corresponding author email — correct?
- [ ] Funding and COI statements — accurate?
- [ ] Clinical trial registration number — present?

**NOT allowed at proof stage:**
- Rewriting sentences or paragraphs
- Adding new data, references, or authors
- Changing conclusions

#### Step 9.2: Submit Corrections

Use the journal's proofing system (Proof Central, CATS, eProofing, or direct PDF return). For each correction: state page, column, line, and exact change.

#### Step 9.3: Post-Publication

After publication:
- Verify the final published version matches the accepted manuscript
- Share via institutional repository (Green OA) if applicable — see `references/open-access-guide.md`
- Update clinical trial registry with results (if applicable) — see `references/clinical-trial-registration.md`
- Share with co-authors and collaborators

### Phase 10: Rejection & Resubmission

Read `references/desk-rejection-prevention.md` and `references/journal-reformatting.md` with the `Read` tool.

#### Step 10.1: Assess the Rejection

| Decision | Action |
|----------|--------|
| **Desk rejection (scope)** | Reformat and submit to next journal immediately |
| **Desk rejection (quality)** | Revise manuscript, then reformat and submit |
| **Peer review rejection** | Read reviews carefully; major revision before next journal |
| **Reject with encouragement to resubmit** | Treat as major revision; address all comments |

#### Step 10.2: Quick Reformat

Use `references/journal-reformatting.md` checklist:
1. Change reference format (use reference manager)
2. Restructure abstract with new headings — see `references/abstract-formats.md`
3. Adjust word count — see `references/word-count-limits.md`
4. Add/remove special sections (Key Points, Highlights)
5. Reformat title page
6. Write new cover letter (address new editor by name)
7. Verify no mention of previous journal name in manuscript

#### Step 10.3: Cascading Submission Strategy

Track submissions:

| Journal | Submitted | Decision | Turnaround | Next Action |
|---------|-----------|----------|-----------|-------------|
| [Journal 1] | YYYY-MM-DD | — | — | — |

Plan cascade: Reach journal → Target journal → Safety journal → Backup journal.
