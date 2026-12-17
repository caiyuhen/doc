# 全病程管理 AI-Agent 改造 · 接口开发调用流程 / 接口概要 / 逻辑规则（开发文档）

> 版本：2026-10-16 ｜ 适用：后端研发 ｜ 约束：**前端零改动（契约冻结）**
>
> 本文档是工程落地说明。核心原则：原系统四功能的 **REST 路径、HTTP 方法、请求/响应字段与类型、状态码保持不变**；后端仅在 `service` 方法体内部替换为 Agent 编排（Skill + MCP），对外契约透明无感。

---

## 1. 原接口调用流程

### 1.1 统一调用骨架（时序）

```
[前端] ① 发起原契约请求 (POST/GET 原路径、原 DTO)
   │
[Express] ② routes / controller 命中原有路由（完全不变）
   │
[Service] ③ 适配器：原 service 方法内部改为调用 Skill 适配器
   │         - 仅替换方法体，方法签名与返回类型不变
   │
[Orchestrator] ④ 编排中枢：解析意图 → 选定 Skill + 调度 MCP 组
   │
[MCP Client] ⑤ 并行/串行调度：
   │         ├─ patient-data        拉取档案 / 历史指标 / 既往依从
   │         ├─ rag                 检索术后康复指南 / 临床路径 / OMOP 语义
   │         ├─ llm                 结构化生成或实体抽取
   │         ├─ assessment-engine   依从率 / 达成率计算
   │         ├─ task-scheduler      定时判定触发
   │         └─ notify              补录 / 预警消息
   │
[Adapter] ⑥ 将 Agent 输出映射回原 DTO（Zod 校验，字段逐一对齐旧版）
   │
[Repo] ⑦ 写库（草稿 / 待审 / 生效态）
   │
[Response] ⑧ 返回 JSON（与旧版逐字段一致；新增 confidence/evidence/auditId 可选附加）
   │
[HITL] ⑨ 需确认类操作：进入人工确认 → 生效 + 写 ai_agent_log
```

### 1.2 四功能调用差异

| 功能 | 触发 Skill | 主要 MCP 组合 | 是否需 HITL |
|------|-----------|--------------|------------|
| 健康管理计划生成 | plan-generate | patient-data + rag + llm | 是（计划确认生效） |
| 健康管理任务编排 | task-orchestrate | patient-data + rag + scheduler | 否（自动派发） |
| 计划评估 | plan-assess | patient-data + assessment-engine | 否（建议性） |
| 任务完成评估 | task-completion-assess | patient-data + assessment-engine + scheduler | 条件（低置信转人工） |

### 1.3 异常处理与降级

- **MCP 超时 / 失败**：捕获异常 → 回退到原 service 的"规则引擎旧实现"或返回明确错误码，保证接口不挂。
- **置信度不足**：Agent 输出 `confidence < 阈值` 时，不自动落库，转 HITL 或返回"待人工确认"。
- **Zod 映射失败**：映射回 DTO 失败即回滚事务，返回 422，前端按原错误流处理。
- **灰度开关**：feature flag 关闭时整条链路回退旧实现，新旧输出 diff 比对。

---

## 2. 接口概要说明

### 2.1 接口契约基线

| 功能 | 方法/路径(原契约) | 入参(不变) | 出参(不变) | Agent 落点 | 契约冻结说明 |
|------|------------------|-----------|-----------|------------|--------------|
| 健康管理计划 | POST /health-plans | {patientId, baseInfo, period} | HealthPlan DTO | plan-generate | 路径/字段/状态码全不变 |
| 健康管理任务 | GET /health-plans/{planId}/tasks | {planId} | HealthTask[] | task-orchestrate | 同上 |
| 计划评估 | POST /assessments/plan | {planId, cycle} | PlanAssessment | plan-assess | 同上 |
| 任务完成评估 | POST /assessments/task-completion | {planId, cycle} | TaskCompletionAssessment | task-completion-assess | 同上 |

> 入参/出参结构完全复用，新增 `confidence / evidence / auditId` 为可选附加列，旧前端忽略即不影响。

### 2.2 字段级说明（以"任务完成评估"为例）

- **入参**：`planId`(string)、`cycle`(string，如 `2026-W42`)——与旧版一致。
- **出参旧字段**：`taskId`、`status`(done / pending / overdue / missing)。
- **出参新增可选字段**：`confidence`(0–1)、`evidence`(命中来源列表)、`auditId`(审计主键)。
- **红线**：新增可选字段绝不进入旧前端必读路径，确保契约冻结。

### 2.3 错误码与状态码

| HTTP | 业务码 | 含义 | 前端处理 |
|------|--------|------|----------|
| 200 | 0 | 成功（Agent 或旧实现） | 正常 |
| 422 | E_VALIDATE | DTO / Zod 映射失败 | 原错误流 |
| 500 | E_MCP_TIMEOUT | MCP 超时，已回退 | 重试 / 提示 |
| 202 | E_HITL | 已转人工，待确认 | 显示"待审核" |

### 2.4 契约冻结红线

- ❌ 不得修改 routes 路径、HTTP 方法、请求/响应字段名与类型。
- ❌ 不得要求前端新增请求头或参数。
- ✅ 仅允许在 service 方法体内部替换为 Skill 适配器调用。
- ✅ 仅允许在响应中追加可选字段（旧端忽略）。

---

## 3. 逻辑规则（开发需实现）

### 3.1 规则总表

| 规则ID | 域 | 触发条件 | 算法 / 判定 | 数据来源 | 边界 / 异常 |
|--------|----|---------|------------|----------|------------|
| R1 | 契约冻结 | 所有请求 | 仅改 service 内部，路由/DTO 不变 | — | 见 2.4 |
| R2 | 任务完成判定 | 定时 / 手动触发 | 见 3.2 | patient-data + 设备 / 表单 | 缺失→待补录，逾期→未完成 |
| R3 | 处方补入 | 用药任务回执缺失 | 提醒→宽限 24h→补入判完成 / 超期判未完成 | notify + 表单 | 见处方补入状态机 |
| R4 | 依从性权重 | 周期结算 | A7 = Σ(Ai×Wi)/ΣWi，缺失类型不进分母 | 任务表 + 权重配置 | 可配置 |
| R5 | 幻觉防控 | 任何生成 / 抽取 | 无 RAG 命中→拒答；实体 conf<0.90→转人工 | rag + llm | 阈值可配 |
| R6 | 健康看板 | 看板渲染 | 重点监控+化验分层；结论卡含完成度/达成率/归因/建议 | 指标表 + 任务表 | — |
| R7 | 审计 | 每次判定 | 写 ai_agent_log(input/output/conf/operator) | 审计表 | 21 CFR Part 11 |

### 3.2 关键规则算法

- **R2 任务完成判定（四类型口径）**
  - 用药：存在 App 用药回执 / 处方上传 → 完成；否则判定缺失。
  - 运动：手环步数 ≥ 3000 步 → 完成；否则未完成。
  - 监测：设备上传指标（如血糖仪）→ 完成；否则缺失。
  - 自报：表单提交 → 完成；否则缺失。
  - 时间窗到期后仍未判完成 → `overdue`（未完成）；缺失且在宽限内 → `missing`（待补录）。
- **R3 处方补入状态机**：`缺失 → App/短信提醒补入 → 24h 宽限 → 补入(判完成) / 超期(判未完成)`。
- **R4 依从性加权**：`A7 = (A1·0.25 + A2·0.20 + A3·0.15 + A4·0.15 + A5·0.10 + A6·0.15) / (已计入权重和)`；未到期任务不进分母。
- **R5 幻觉防控阈值**：知识库未命中 → 直接返回"无依据"；实体抽取 `confidence < 0.90` → 转人工复核不落库。

### 3.3 实现提示（伪代码）

```ts
// R2 任务完成判定（示意）
function assessTaskCompletion(task: HealthTask, evidence: Evidence): CompletionResult {
  switch (task.type) {
    case 'medication':
      return evidence.prescriptionUploaded || evidence.appReceipt
        ? done(1) : missing();          // 缺失→待补录（R3 接管）
    case 'exercise':
      return evidence.steps >= 3000 ? done(1) : notDone(0);
    case 'monitor':
      return evidence.deviceUploaded ? done(1) : missing();
    case 'self-report':
      return evidence.formSubmitted ? done(1) : missing();
  }
  // 时间窗到期仍未 done → overdue
  if (task.dueAt < now && result.status !== 'done') return overdue();
}

// R4 依从性加权（示意）
const WEIGHTS = { A1:0.25, A2:0.20, A3:0.15, A4:0.15, A5:0.10, A6:0.15 };
function compositeAdherence(scores: Partial<Record<Key, number>>): number {
  let num = 0, den = 0;
  for (const k in WEIGHTS) {
    if (scores[k] === undefined) continue;   // 缺失类型不进分母
    num += scores[k] * WEIGHTS[k]; den += WEIGHTS[k];
  }
  return den === 0 ? 0 : num / den;
}
```

---

## 4. 原数据表与 Agent 落点映射

| 原表 | 关键字段 | Agent 落点 |
|------|----------|------------|
| health_plan | id, patient_id, content, status | plan-generate 写草稿 / 待审 |
| health_task | id, plan_id, type, due_at, status | task-orchestrate / 完成判定 |
| health_metric | patient_id, type, value, ts | 监测类任务数据源 |
| ai_agent_log | req_id, skill, input, output, conf, operator | 全链路审计 |

---

## 5. 灰度与回滚

- feature flag `agent.health.enabled` 控制四功能是否走 Agent；关闭即回退旧实现。
- 新旧双跑 diff：抽样比对 Agent 与旧实现输出，采纳率 / 一致率达标后全量。
- 任一 MCP 异常自动降级旧实现并上报告警。

---

> 本文档与《ai-agent-health-mgmt-refactor-2026-10-13.md》第十章同源，可独立分发至研发团队作为编码基线。重要决策请由技术负责人审定。
