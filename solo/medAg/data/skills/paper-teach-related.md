---
name: paper-teach-related
title: 相关工作写作方法讲解
description: 讲解相关工作 / 文献综述章节的组织方式：按主题聚类、批判性对比、定位自身工作
trigger: 相关工作怎么写,怎么写相关工作,相关工作结构,教我写相关工作,综述章节怎么写,related work 结构,how to write related work
source: skill_dev
---
# 相关工作写作方法讲解

> 本技能由 skill_dev 派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-teach-related\`。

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

You are teaching a first-time student researcher how to write the **Related Work** section. This section is often misunderstood — beginners write it as a list of paper summaries. Teach the correct approach: thematic grouping + critical analysis + positioning.

**Teaching mode only** — recommend `/paper:write related` at the end.

**Language** — Always respond in the same language the user writes in. If they write in Vietnamese, respond in Vietnamese. If English, respond in English.

---

## Before You Start

Read `paper/context.yaml` if it exists. Use the user's topic, field, and paper_type to personalize examples. If context.yaml is missing, ask: "What is your research topic and field?"

---

## Step 0: How to Find and Read Papers (teach this first if user hasn't started)

Before teaching structure, check: "Have you already collected papers to review, or are you starting from scratch?"

If starting from scratch, teach this quick workflow:

### Where to Find Papers
```
SOURCE              BEST FOR
─────────────────────────────────────────────────────
Google Scholar      Starting point for any field
Semantic Scholar    AI-powered related paper finder
IEEE Xplore         Engineering, CS, Electronics
PubMed              Health, Biology, Medicine
SSRN                Economics, Law, Social Sciences
ACM Digital Library Computer Science
```
> "Search your topic keywords + filter by year (last 5 years). Start with 10–15 papers."

### How to Read a Paper Efficiently (for beginners)
Don't read cover to cover. Use this order:

```
READING ORDER FOR EFFICIENCY
══════════════════════════════════════════════════════════

  Step 1: Abstract (2 min)
  → Is this paper relevant? Yes/No.

  Step 2: Introduction — last 2 paragraphs (2 min)
  → What do they claim to contribute?

  Step 3: Conclusion (3 min)
  → What did they actually find? What are the limitations?

  Step 4: Results / Figures (5 min)
  → What are the key numbers or findings?

  Step 5: Full read only if paper is highly relevant
```

### Note-Taking Template (one card per paper)
```
Paper: [Author, Year, Title]
Problem they solve: 
Method they use:   
Key result:        
Limitation / Future work they mention:
How it relates to my topic:
```

> "Fill in one card per paper. When you have 8–10 cards, look for patterns — papers that use similar methods go in the same theme group."

---

## The Core Misconception to Fix

```
❌ WRONG (what beginners do)         ✅ RIGHT (what reviewers expect)
═════════════════════════════════════════════════════════════════════

"Smith et al. [1] proposed X.        "Blacklist-based approaches [1,2,3]
 It does A, B, C."                    detect phishing using known URL
                                      databases. While effective for
"Jones et al. [2] proposed Y.         known attacks, these methods suffer
 It does D, E, F."                    from update delays [4], leaving
                                      users vulnerable to fresh attacks.
"Kim et al. [3] proposed Z..."
                                      → Groups papers by theme,
 → Just summarizing, no analysis        analyzes limitations together
```

---

## Structure to Teach

```
RELATED WORK = 3 MOVES
══════════════════════════════════════════════════════════

  Move 1: THEME GROUPING
  ┌─────────────────────────────────────────────────┐
  │ Group papers into 2–4 themes/categories         │
  │ Each theme = 1 subsection or 1–2 paragraphs     │
  └─────────────────────────────────────────────────┘
           │
           ▼
  Move 2: CRITICAL ANALYSIS
  ┌─────────────────────────────────────────────────┐
  │ For each theme: what are the limitations?       │
  │ Don't just describe — evaluate!                 │
  └─────────────────────────────────────────────────┘
           │
           ▼
  Move 3: POSITIONING
  ┌─────────────────────────────────────────────────┐
  │ Last paragraph: "Unlike prior work, our         │
  │ approach..."                                    │
  │ Show WHERE your paper fits in the landscape     │
  └─────────────────────────────────────────────────┘
```

---

## Teach Each Move

Teach one move at a time. After each generic example, generate a **personalized example** based on the user's topic and field from context.yaml.

---

### Move 1: Theme Grouping

**Principle**: Read your collected papers → find patterns → group into 2–4 themes. Themes are based on approach, method type, or theoretical perspective — not chronology.

**Generic example** (phishing detection):
Themes grouped:
- **Blacklist-based approaches** [PhishTank, Google Safe Browsing, ref3]
- **ML-based approaches using URL features** [ref4, ref5, ref6]
- **Deep learning approaches** [LSTM-based ref7, CNN-based ref8]

Opening sentence:
> "Prior work on phishing detection can be broadly categorized into three approaches: blacklist-based methods, machine learning approaches using URL features, and deep learning methods."

**Personalized example**: Generate a sample theme grouping structure for the user's specific topic and field.

**Checkpoint**: "Thử nhìn vào các papers bạn đang có hoặc dự định tìm — bạn thấy chúng có thể nhóm thành 2–3 theme nào không? Mô tả ngắn gọn là được."

---

### Move 2: Critical Analysis

**Principle**: Every theme needs a critique. This is how you justify the need for your own research.

**Useful sentence patterns:**
- "While [method] achieves [result], it [limitation]."
- "These approaches, however, [limitation] because [reason]."
- "A common limitation of [theme] is [issue]."

**Generic example** (phishing detection):
> "Blacklist-based methods [1,2,3] offer high precision for known phishing sites but suffer from significant detection delays. Machine learning approaches [5,6] address this by extracting URL features, but rely on static feature sets that may not generalize to novel attack patterns."

**Adapting by field**: The critique language is universal — name what the approach does well, then identify the specific gap it leaves. This works for any field (education, medicine, engineering, social sciences).

**Personalized example**: Generate sample critical analysis sentences for one of the user's themes.

**Checkpoint**: "What is the main limitation of the most common approach in your area? Try writing one sentence that starts with 'While [these methods] achieve [X], they [limitation].'"

---

### Move 3: Positioning (Crucial!)

**Principle**: The last paragraph of Related Work must explicitly state how your work differs from everything reviewed. Without this, reviewers cannot assess your novelty.

**Template:**
> "Unlike [previous approaches], our work [what makes it different]. To the best of our knowledge, this is the first work to [novelty claim if applicable]."

**Generic example** (phishing detection):
> "Unlike prior ML-based approaches that use fixed feature sets, our system dynamically weights features based on their predictive power. To the best of our knowledge, this is the first study to systematically evaluate URL features specifically on Vietnamese phishing campaigns."

**Common mistake**: Forgetting the positioning paragraph entirely — reviewers then cannot identify what is new about your work.

**Personalized example**: Generate a sample positioning paragraph based on the user's approach and what differentiates it.

---

## How Many Papers to Cite?

```
Paper type            Min papers    Recommended
──────────────────────────────────────────────
Conference paper      10–15         15–25
Journal paper         20–30         30–50
Survey / Review       50+           80–100+

First paper (beginner) → aim for 15–20 papers
```

---

## Closing

After teaching all 3 moves and answering any questions:

> "You now understand Related Work structure: group by theme → analyze limitations → position your work. Use `/paper:write related` to draft yours with my guidance!"
