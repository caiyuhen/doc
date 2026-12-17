---
name: paper-writer-guardrails
title: 科研诚信边界与项目状态管理
description: 人类主权闸与数据不可编造红线、ai 可做与不可做清单、稿件类型总览、进度状态跟踪、中断恢复与中英日语言支持
trigger: 科研诚信边界,ai 使用边界,论文进度状态,中断续做,英日双语稿件
source: skill_dev
---
# 科研诚信边界与项目状态管理

> 本技能由 skill_dev 从 `paper-writer` 分片派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-writer\`。
> 本片覆盖：人类主权闸与数据不可编造红线、ai 可做与不可做清单、稿件类型总览、进度状态跟踪、中断恢复与中英日语言支持。
> 其余阶段见同系列 `paper-writer-*` 技能，跨阶段的问题请让用户改用对应阶段的说法重新提问。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**本技能的配套资产（共 2 个，真实存在但你读不到）**：位于 `skill_dev\skills\paper-writer\`，需要时请提示用户自行打开。

- `README.md`
- `references/ai-for-science-model.md`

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

## Section-Specific AI Guidelines

### What AI Should Do

| Section | AI Role |
|---------|---------|
| Literature search | Search, organize, summarize — user validates relevance |
| Methods | Draft based on user's data description — user verifies accuracy |
| Results | Structure and format — user provides the actual data |
| Case (Case Report) | Structure chronologically — user provides clinical details |
| Introduction | Draft background from literature — user refines narrative |
| Discussion | Suggest comparisons with literature — user controls interpretation |
| Abstract | Generate from full text — user ensures accuracy |
| References | Format and organize — user verifies completeness and authenticity |

### What AI Should NOT Do

- Fabricate data or statistics
- Invent citations (always verify with `WebSearch`)
- Write Results without user-provided data
- Write Case Presentation without user-provided clinical details
- Make clinical recommendations beyond the data
- Skip the user approval step at outline and title phases

## Status Tracking

Update `README.md` status after each phase. Use these status values:
- **Not Started**: Phase not begun
- **In Progress**: Phase actively being worked on (add details in Notes)
- **Draft Complete**: First draft finished, pending review
- **Done**: Phase completed and reviewed

Use the appropriate status tracker based on paper type:

**Original Article:**

| Phase | Status | Last Updated |
|-------|--------|-------------|
| Literature Search | Not Started | - |
| Outline | Not Started | - |
| Tables & Figures | Not Started | - |
| Methods & Results | Not Started | - |
| Introduction & Conclusion | Not Started | - |
| Discussion | Not Started | - |
| Abstract | Not Started | - |
| Title & Keywords | Not Started | - |
| Humanize | Not Started | - |
| References | Not Started | - |
| Declarations | Not Started | - |
| Quality Review | Not Started | - |
| Pre-Submission | Not Started | - |

**Case Report:**

| Phase | Status | Last Updated |
|-------|--------|-------------|
| Literature Search | Not Started | - |
| Outline | Not Started | - |
| Tables & Figures | Not Started | - |
| Case Presentation | Not Started | - |
| Discussion | Not Started | - |
| Introduction | Not Started | - |
| Abstract | Not Started | - |
| Title & Keywords | Not Started | - |
| Humanize | Not Started | - |
| References | Not Started | - |
| Declarations | Not Started | - |
| Quality Review | Not Started | - |
| Pre-Submission | Not Started | - |

**Review Article:**

| Phase | Status | Last Updated |
|-------|--------|-------------|
| Literature Search | Not Started | - |
| Outline | Not Started | - |
| Tables & Figures | Not Started | - |
| Thematic Sections | Not Started | - |
| Introduction | Not Started | - |
| Conclusion & Future Directions | Not Started | - |
| Abstract | Not Started | - |
| Title & Keywords | Not Started | - |
| Humanize | Not Started | - |
| References | Not Started | - |
| Declarations | Not Started | - |
| Quality Review | Not Started | - |
| Pre-Submission | Not Started | - |

**Systematic Review:**

| Phase | Status | Last Updated |
|-------|--------|-------------|
| Literature Search | Not Started | - |
| Outline | Not Started | - |
| Tables & Figures | Not Started | - |
| Methods (PRISMA) | Not Started | - |
| Results (PRISMA) | Not Started | - |
| Discussion | Not Started | - |
| Introduction | Not Started | - |
| Abstract | Not Started | - |
| Title & Keywords | Not Started | - |
| Humanize | Not Started | - |
| References | Not Started | - |
| Declarations | Not Started | - |
| Quality Review | Not Started | - |
| Pre-Submission | Not Started | - |

**Letter / Short Communication:**

| Phase | Status | Last Updated |
|-------|--------|-------------|
| Literature Search | Not Started | - |
| Outline | Not Started | - |
| Tables & Figures | Not Started | - |
| Condensed Draft | Not Started | - |
| Abstract | Not Started | - |
| Title & Keywords | Not Started | - |
| Humanize | Not Started | - |
| References | Not Started | - |
| Quality Review | Not Started | - |
| Pre-Submission | Not Started | - |

## Resuming a Project

When the user invokes this skill on an existing project directory:

1. **Read `README.md`** to understand current status, paper type, target journal, and research question
2. **Scan section files** to assess actual content state:
   - Read each section file that shows "In Progress" or "Draft Complete"
   - Check word count and completeness (empty sections, TODO markers, partial drafts)
   - Compare actual file state with the status tracker — the files are the source of truth
3. **Present a summary to the user**: "Here is where we left off: [status]. The next step is [phase]. Shall I continue?"
4. **Check for workflow updates**: Compare the README status table against the canonical phase list above. If phases are missing (e.g., old project created before "Humanize" was added), add them with "Not Started" status and inform the user
5. **Resume from the next incomplete phase**
6. **Update status tracker**

### Handling Mid-Project Changes

**Changing target journal**: If the user wants to change the target journal:
1. Update README.md Paper Info and Journal Requirements
2. Re-check: citation style, word limits, abstract format, reporting guideline
3. Reformat references if citation style changed
4. Check word counts against new limits
5. Update cover letter

**Adding data or revisions**: If the user has new data or reviewer feedback:
1. Identify which sections are affected
2. Roll back affected phases to "In Progress"
3. Re-run from that phase forward (including Humanize and Quality Review)

## Language Support

### English Papers
- Use standard academic English
- Follow target journal's style guide
- Flag awkward phrasing for user review

### Japanese Papers
- IMRAD形式は英語論文と同じ（Case Reportは例外: CARE形式）
- 「です・ます」ではなく「である」調
- 専門用語は原則として日本語（初出時に英語併記）
- 症例報告では「症例提示」「臨床経過」等の標準的な見出しを使用
- 論文の書き方ガイドが別途ある場合は参照のこと
