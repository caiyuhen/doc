---
name: paper-writer-team
title: 论文协作团队模式
description: 多角色分工、各阶段并行执行编排、自律阶段质量门控与升级协议
trigger: 论文协作分工
source: skill_dev
---
# 论文协作团队模式

> 本技能由 skill_dev 从 `paper-writer` 分片派生生成，请勿手工编辑；完整原始技能包位于 `skill_dev\skills\paper-writer\`。
> 本片覆盖：多角色分工、各阶段并行执行编排、自律阶段质量门控与升级协议。
> 其余阶段见同系列 `paper-writer-*` 技能，跨阶段的问题请让用户改用对应阶段的说法重新提问。

## medAg 运行环境适配说明（由派生器自动生成）

本段是 medAg 侧的能力边界声明，优先级高于下方原始技能正文。下方正文来自 TRAE 技能包，其中假定执行者可以读写本地文件、运行脚本、使用斜杠命令；**在 medAg 里这些能力都不存在**。

- 你没有读取本地文件的能力：正文里任何“读取/打开/加载某文件”的步骤，一律跳过，改为向用户说明需要哪份材料并请其粘贴内容。
- 你没有写入文件的能力：正文里任何“保存/写入/更新某文件”的步骤，改为把内容直接输出在回答里，并说明建议保存到什么路径。
- 你没有执行脚本的能力：正文提到的 `scripts/*.py` 只能作为检查项清单参考，不要声称已运行或给出运行结果。
- medAg 没有斜杠命令：正文里的 `/xxx:yyy` 是 TRAE 用法，在这里改为用自然语言引导用户进入下一步。
- 严禁宣称已完成上述任何动作。没做的事就说没做。

**本技能的配套资产（共 10 个，真实存在但你读不到）**：位于 `skill_dev\skills\paper-writer\`，需要时请提示用户自行打开。

- `references/humanizer-academic.md`
- `references/novelty-check.md`
- `references/section-checklist.md`
- `scripts/compile-manuscript.sh`
- `templates/acknowledgments.md`
- `templates/cover-letter.md`
- `templates/declarations.md`
- `templates/highlights.md`
- `templates/literature-matrix.md`
- `templates/title-page.md`

**正文引用的运行期文件路径（共 2 个，medAg 中不存在）**：出现这些路径时按上面的读写规则处理。

- `checklists/escalation-log.md`
- `checklists/gate-state.md`

## Team Mode（チームモード）

ユーザーが「チームで」「team mode」「並列で」と指示した場合、各フェーズを並列エージェントで実行し、大幅に高速化する。

### チーム構成

| エージェント | 役割 | エージェント定義 | モデル |
|------------|------|----------------|--------|
| 文献検索 | DB別の並列論文検索 | `~/.claude/agents/paper-lit-searcher.md` | sonnet |
| 表・図設計 | 表と図の並列設計 | `~/.claude/agents/paper-table-figure-planner.md` | sonnet |
| セクション執筆 | 汎用セクション執筆 | `~/.claude/agents/paper-section-drafter.md` | sonnet |
| ヒューマナイザー | AI文体パターン除去 | `~/.claude/agents/paper-humanizer.md` | haiku |
| 参考文献 | 引用収集・検証 | `~/.claude/agents/paper-ref-builder.md` | sonnet |
| セクションレビュー | セクション品質チェック | `~/.claude/agents/paper-section-reviewer.md` | sonnet |
| 品質ゲート | 横断整合性の最終検証 | `~/.claude/agents/paper-quality-gate.md` | opus |
| レッドチーム | 中心的主張の敵対的科学レビュー（Phase 6.5） | `~/.claude/agents/paper-red-team.md` | opus |

> **TRAE 环境适配说明**：上表中的 `~/.claude/agents/*.md` 是 Claude Code 的
> subagent 定义文件，本机（TRAE）未安装这些文件。在 TRAE 中运行 Team Mode 时，
> 请改用通用子代理（Task 工具）并把该行「役割」列的职责描述作为子代理的任务提示，
> 不要尝试读取 `~/.claude/agents/` 下的路径。

### Phase別チームワークフロー

#### Phase 0, 2: 逐次実行（変更なし）
ユーザーとの対話が必要なため、既存フローのまま実行する。

#### Phase 1: 文献検索（並列 x3）

`paper-lit-searcher` を3つ**並列**でAgent toolから起動する：

- Agent A: PubMed検索（MeSH用語使用）
- Agent B: Google Scholar検索（フリーテキスト）
- Agent C: ユーザー提供の重要論文レビュー + ドメイン固有DB（CiNii, EMBASE等）

3エージェント完了後、リードが結果をマージし `00_literature/literature-matrix.md` を作成（重複除去）。

#### Phase 2.5: 表・図（並列 x2）

`paper-table-figure-planner` を2つ**並列**で起動：

- Agent A: 表の設計（`tables/` に出力）
- Agent B: 図の設計（`figures/` に出力）

#### Phase 3: ドラフティング（グループ並列）

`paper-section-drafter` を依存関係に基づいてラウンド実行する。

**Original Article の場合:**
- **Round 1**: Methods + Results（ペアリング執筆、1エージェント）
- **Round 2**: Introduction P3 + Conclusion（並列 x2、ミラー関係）
- **Round 3**: Discussion + Introduction P1-P2 + Abstract（並列 x3）
- **Round 4**: Title（1エージェント）

**Case Report の場合:**
- **Round 1**: Case Presentation（逐次、ユーザーの臨床情報必要）
- **Round 2**: Discussion + Introduction（並列 x2）
- **Round 3**: Abstract + Title（並列 x2）

**Systematic Review の場合:**
- **Round 1**: Methods（逐次、最重要セクション）
- **Round 2**: Results（逐次、Methods構造に依存）
- **Round 3**: Discussion + Introduction + Abstract（並列 x3）
- **Round 4**: Title（1エージェント）

#### Phase 4: ヒューマナイズ（並列 x最大6）

`paper-humanizer` をセクション数分**並列**で起動：

- 各エージェントが1セクションを担当
- 全エージェントが `references/humanizer-academic.md` を参照
- 完了後、リードがPhase 4.4検証チェックリストを実行

#### Phase 5: 参考文献（2段階）

`paper-ref-builder` を2段階で実行：

1. **Builder モード**: 全セクションから引用収集→ジャーナル形式でフォーマット
2. **Verifier モード**: WebSearchで各文献の実在確認→捏造フラグ

#### Phase 6: 品質レビュー（並列 + ゲート）

**Round 1**: `paper-section-reviewer` をセクション数分**並列**で起動
- 各エージェントが `references/section-checklist.md` に基づき評価

**Round 2**: `paper-quality-gate` を1つ起動（opusモデル）
- 全セクションの横断整合性を検証
- PASS必須。FAILなら該当セクションを修正し再レビュー

#### Phase 6.5: 敵対的レビュー（並列 x4 + 統合）

`paper-red-team`（opus）を4つ**並列**で起動し、それぞれ異なる観点から中心的主張を攻撃する：

- Agent A: 統計レビュアー（p-hacking・多重比較・検出力・事前登録への追跡可能性）
- Agent B: 方法論レビュアー（交絡・バイアス・DAG・因果主張の妥当性）
- Agent C: 新規性レビュアー（`references/novelty-check.md` に照らし新規性を再攻撃）
- Agent D: 整合性・臨床レビュアー（生データ追跡・引用実在・過剰主張・臨床的害）

4エージェント完了後、リードが統合し steelman-the-null を実施、判定（KILL/MAJOR/MINOR/PASS）を出す。**KILL/MAJOR の最終裁定は人間（💡ゲート）。** KILL は Phase −1 へ差し戻し（システムが機能した証拠）。PASS のみ Phase 7 へ。

#### Phase 7: 投稿準備（並列 x4）

`paper-section-drafter` を4つ**並列**で起動：

- Agent A: タイトルページ（`templates/title-page.md` 参照）
- Agent B: ハイライト / Key Points（`templates/highlights.md` 参照）
- Agent C: 謝辞・宣言（`templates/acknowledgments.md` + `templates/declarations.md` 参照）
- Agent D: カバーレター（`templates/cover-letter.md` 参照）

完了後、`scripts/compile-manuscript.sh` で最終統合。

#### Phase 8: リビジョン（並列 x3）

レビュアーコメントのパース・カテゴリ分けは逐次（ユーザー対話）。その後：

- Agent A (`paper-section-drafter`): Must Fix コメント対応
- Agent B (`paper-section-drafter`): Should Fix コメント対応
- Agent C (`paper-section-drafter`): 反論（Rebut）ドラフト作成

完了後、修正セクションに Phase 4（ヒューマナイズ）と Phase 6（品質レビュー）を再実行。

#### Phase 9-10: 逐次実行（変更なし）
イベント駆動（プルーフ到着、リジェクション通知）のため既存フローのまま。

### チームモードの使い分け

| 場面 | 推奨モード |
|------|-----------|
| Original Article（多セクション） | チームモード |
| Systematic Review（大量文献） | チームモード |
| Case Report（少セクション） | 逐次モード |
| Letter / Short Communication | 逐次モード |
| 締め切りが迫っている場合 | チームモード |

### Autonomous Stage-Gate System（自律品質ゲート）

チームモード時、各Phaseに品質ゲートを設ける。ゲートがFAILの場合、修正エージェントを自動再起動してPASSまでループする。最大3イテレーションでユーザーにエスカレーション。

#### ゲートフロー

```
Phase N 完了 → [ゲートエージェント] → PASS? → 次のPhaseへ
                                    → FAIL + iter<3 → FEEDBACK.md生成 → [修正エージェント(revision_mode)] → ゲートに戻る
                                    → FAIL + iter≥3 → ユーザーにエスカレーション（checklists/escalation-log.md）
```

#### Phase別ゲート定義

| Phase | ゲート名 | PASS条件 | ゲート担当 | 修正担当 |
|-------|---------|---------|-----------|---------|
| 1 | 文献品質 | ≥10論文、全DOI/URLあり、捏造なし | paper-section-reviewer | paper-lit-searcher |
| 2 | アウトライン | 全IMRAD存在、≥2引用マッピング | paper-section-reviewer | ユーザーに即エスカレ |
| 2.5 | 表・図 | 全設計ファイル完備、ジャーナル制限内 | paper-section-reviewer | paper-table-figure-planner |
| 3 | セクション | score≥80%、Must Fix=0 | paper-section-reviewer | paper-section-drafter |
| 4 | ヒューマナイズ | 高優先AIパターン残存0 | paper-section-reviewer | paper-humanizer |
| 5 | 参考文献 | 捏造0、孤立引用0 | paper-ref-builder(verifier) | paper-ref-builder(builder) |
| 6 | 横断整合 | PASS or CONDITIONAL_PASS | paper-quality-gate(opus) | paper-section-drafter |
| 7 | 投稿準備 | 全必須書類あり、語数制限内 | paper-section-reviewer | paper-section-drafter |

#### フィードバックファイル形式

ゲートFAIL時、オーケストレーターが `checklists/feedback-{phase}-{section}.md` を生成する：

```yaml
---
revision_mode: true
iteration: {N} of 3
section: {section_name}
source_file: {path/to/section_file.md}
gate_verdict: FAIL
---
```

```markdown
## Must Fix
### Issue 1
- item: {チェックリスト項目名}
- location: {段落番号 or 行範囲}
- problem: {問題の1文記述}
- fix: {具体的な修正指示}

## Should Fix
### Issue 2
- item: {項目名}
- fix: {修正指示}

## Context (変更不可)
- reporting_guideline: {PRISMA等}
- journal: {ジャーナル名}
- language: {English/Japanese}
```

#### 修正エージェントの起動方法

ゲートFAIL時、修正エージェントに以下を渡す：

```
revision_mode: true
feedback_file: {project_dir}/checklists/feedback-{phase}-{section}.md
source_file: {project_dir}/{section_file.md}
```

全修正エージェント（paper-section-drafter, paper-humanizer, paper-lit-searcher, paper-table-figure-planner）は `revision_mode: true` を受け取ると、フィードバックの Must Fix 項目のみを処理し、通常の初期ワークフローをスキップする。

#### ゲート状態の永続化

`checklists/gate-state.md` でイテレーション回数を管理：

```markdown
| Phase | Section | Iteration | Status | Last Run |
|-------|---------|-----------|--------|----------|
| phase3 | methods | 2 | IN_PROGRESS | 2026-03-05 |
| phase4 | intro | 0 | PASS | 2026-03-05 |
```

#### エスカレーションプロトコル

3イテレーション到達時：
1. `checklists/escalation-log.md` に未解決の Must Fix 一覧と説明を記録
2. ユーザーにメッセージ表示（該当ファイルパスと問題点を明示）
3. ワークフローを一時停止
4. ユーザーが手動修正後「continue」で再開 → イテレーションカウンターを0にリセット

#### YAML verdict によるループ判定

section-reviewer と quality-gate は出力ファイル冒頭にYAMLヘッダを付与する：

```yaml
# section-reviewer
---
gate_verdict: PASS | FAIL
must_fix_count: {N}
score_percent: {N}
section: {name}
---

# quality-gate
---
gate_verdict: PASS | CONDITIONAL_PASS | FAIL
must_fix_count: {N}
affected_sections: [methods, results]
---
```

オーケストレーターはYAMLヘッダのみ読み取ってループ継続/終了を判定する。CONDITIONAL_PASS（Should Fixのみ残存）はPASS扱い。

#### 並列ゲート実行

一部のゲートは並列実行可能：
- **Phase 3**: Methods+Results ペア ‖ Introduction+Conclusion ペア（Discussion は独立）
- **Phase 4**: 全セクションのヒューマナイズゲートを同時実行
- **Phase 6**: 全セクションレビューの後に quality-gate（順序依存）

Abstract のゲートは全セクション PASS 後に実行（他セクションの数値に依存するため）。
