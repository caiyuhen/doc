# 健康管理 AI-Agent 产品规划方案

> 本文基于既有院外管理系统（OOH）与《健康管理流程专利技术交底书》，规划在现有系统之上构建 AI-Agent（Harness / Hook / Loop），自动读取患者全量数据、生成 JSON 附件、提交大模型、产出健康管理计划的最小可用闭环。本文为产品规划草案，竞品与专利检索信息均标注"未经证实"，正式新颖性结论须由专利代理师基于官方库作出。

## 一、产品定位与背景

| 项 | 内容 |
|----|------|
| 现状系统 | 院外管理系统 OOH，对外开放 `/openapi`（RSA-SHA256 私钥签名鉴权，无 Token） |
| 已有能力 | 4 个患者数据查询接口 + 健康管理计划 新增 / 修改 / 查询 / 列表 / 最新 |
| 本期目标 | 在现有系统上构建 **AI Agent（Harness / Hook / Loop）**，自动读取患者全量数据 → 生成计划 |
| 专利映射 | 落地专利「AI-Agent 决策层 + 感知层（数据调取）+ 执行层（save）」，即"决策·确认"环节 |

本期诉求对应专利链路：**感知（调 API）→ 记忆（聚合成患者整体信息）→ 决策（LLM 生成计划）→ 执行（落库）→ 反思（评估迭代）**。

## 二、需求分析

**核心诉求拆解**：AI Agent 读取患者全量数据 → 生成一个 JSON 文件作为"附件" → Agent 组织内容 → 提交大模型 → 生成健康管理计划。

### 功能需求（MoSCoW）

- **Must（必须）**
  - FR1：用 AppId + RSA-SHA256 签名调用 4 个查询接口（设备数据 `bracelet/queryAllDeviceData`、量表 `individual/patientAllSurveyResult`、任务完成 `scheme/getPatientTaskCompletion`、诊次 `patient/getAllDiagnosisData`）
  - FR2：把 4 路数据聚合成 **patientContext（患者整体信息）** JSON
  - FR3：按健康管理计划接口的 `planContent` 结构（planMeta / basicHealthAssessment / goalSettingSMART / coreExecutionPlan / trackingAndAdjustment）构造计划草稿
  - FR4：将 patientContext + 计划骨架作为"附件 JSON"随 prompt 提交 LLM
  - FR5：规则校验层（字段完整性、医学安全阈值、可执行性）→ 不过则退回重生成 / 转人工
  - FR6：经 `healthPlan/save` 落库，初始 `status=DRAFT`、`confirmation=PENDING`（人机协同挂起）
  - FR7：处理 VIP 过期（`用户vip已过期`）、签名失败（401）等非业务阻断
- **Should（应当）**：FR8 闭环迭代（评估不佳 → 回灌 LLM 重生成）；失败重试与时钟同步监控
- **Could（可选）**：RAG 病种知识库注入（专利 5.18.1）；多模型路由（云端 / 私有化 / 微调）
- **Won't（本期不做）**：两级预警联动、服务包匹配——本期聚焦"生成计划"，它们是下游，但 `getPatientTaskCompletion` 数据可一并读入供 LLM 参考

**非功能**：签名安全（私钥不出网）、PIPL / HIPAA / GDPR 合规适配、时间戳 ±5min 同步、调用留痕审计。

## 三、用户研究

| 角色 | 与本期 Agent 的关系 | 痛点 / 诉求 |
|------|-------------------|------------|
| 个案管理师 | **核心用户 + HITL 审核人**：确认 / 驳回 Agent 生成的计划 | 手写计划慢、不一致；希望 Agent 出草稿、人只做确认 |
| 医护 | 计划最终确认方（确认链路） | 需可解释、可审查的计划内容 |
| 患者 | 受益方，非 Agent 直接用户 | 拿到个性化、可执行的管理任务 |
| 系统管理员 | 配置 AppId / 公钥提交 / studioId 映射 / 私钥保管 | 密钥安全、接入简单 |

**关键洞察**：医疗场景安全优先，所有"写操作"（生成 → 落库）必须 **人工审核挂起**，Agent 只出草稿不自动生效——与专利"标记为需人工审核的 skill 执行后处于待确认状态"一致。

## 四、竞品分析（信息标注：未经证实）

专利已列出在先公开线索（均为公开网络检索，非正式查新结论）：

- `CN119581063A` 大模型 + 慢病随访 + RAG
- `CN120126774A` LLM + 多源数据 + 提醒
- `CN120913870A` LLM 健康计划动态优化闭环
- `CN120299628A` 多源 + 知识图谱校验
- `IN202641091341A` / `US20260096729A1` 可穿戴多级预警

**差异化切入点**（本期聚焦"计划生成 Agent"）：① 直接对接已成熟的 OOH + 结构化 `planContent` 1 主表 8 子表 schema；② 规则校验 + HITL 双保险；③ 可复用专利已有的 MCP skill 体系与六层闭环。**结论需以正式 CNIPA / WIPO 查新为准，本表不构成新颖性判断。**

## 五、产品设计方案

### 5.1 Harness / Hook / Loop 与专利架构的映射

| 概念 | 在专利中的对应 | 在本方案的含义 |
|------|---------------|---------------|
| **Harness** | AI-Agent 编排中枢 + skill 能力目录 | Agent 运行容器：承载 LLM 推理内核、注册 MCP 工具、维护"记忆"（patientContext 时序留存）、驱动 Loop |
| **Hook** | 需人工审核标记 + 规则校验层 | 事件拦截点：数据完整性、规则校验、人工审核挂起、VIP 阻断、异常告警 |
| **Loop** | 六层闭环 感知 → 记忆 → 决策 → 执行 → 监测 → 反思 | 推理 - 执行迭代循环；评估不佳回到决策重生成 |

### 5.2 全角色泳道图

下图对齐专利图 11 / 5.19.8 的六层闭环角色分工：五条泳道（患者 / 个案管理师 / AI Agent / 系统·OpenAPI / 医护），串起"感知 → 记忆 → 决策 → 执行 → 监测 → 反思"链路，两个红色 Hook 节点突出规则校验与人工审核安全闸。

![图1 全角色泳道图 · AI-Agent 健康管理计划生成闭环](images/图1_全角色泳道图.png)

### 5.3 端到端数据流（Agent 一次生成的闭环）

```
[触发] 选定 patientId
  │
  ├─① Harness 建连：X-OpenApi-App-Id + Timestamp + Signature(RSA-SHA256)
  │     └─ Hook(VIP): 任一接口返回"用户vip已过期" → 阻断并告警
  │
  ├─② 感知(并行): 调 4 个 GET 接口
  │     queryAllDeviceData / patientAllSurveyResult
  │     getPatientTaskCompletion / getAllDiagnosisData
  │     (可选) healthPlan/latest 读历史计划作迭代上下文
  │
  ├─③ 记忆: 聚合成 patientContext JSON（含基线 / 症状 / 测评 / 设备 / 任务 / 诊次）
  │     ★ 此即"JSON 文件以附件形式"——作为 LLM 调用的附件
  │
  ├─④ 决策: 构造 planContent 骨架 + patientContext 附件 → 提交 LLM
  │     └─ Hook(规则校验): 字段完整性 / 安全阈值 / 可执行性
  │           不通过 → 退回重生成 或 转人工
  │
  ├─⑤ 执行: healthPlan/save（status=DRAFT, confirmation=PENDING）
  │     └─ Hook(人工审核): 计划挂起，等个案管理师确认
  │
  └─⑥ 反思(可选 / 后续): 七维评估 → 不佳则回灌 patientContext → 回④ 重生成
```

### 5.4 Agent 数据流时序图

下图展示 Harness 建连 → 感知调取 → 记忆聚合 → 决策生成 → Hook 校验 / 审核 → 执行落库的完整消息流（7 条生命线：个案管理师 · AI Agent · OpenAPI · LLM · 规则校验Hook · 人工审核Hook · 数据库）。

![图2 Agent 数据流时序图 · 生成健康管理计划](images/图2_Agent数据流时序图.png)

### 5.5 关键页面 / 组件（Harness 控制台）

1. **生成控制台**：患者选择 → 一键生成 → 实时状态（建连 / 调取 / 生成 / 校验 / 待审）→ 计划预览
2. **审核队列**：计划 diff（AI 草稿 vs 历史）、确认 / 驳回（对应 `confirmation=PENDING→CONFIRMED/REJECTED`）、驳回理由回写
3. **接入配置**：AppId、公钥提交、私钥托管（加密）、studioId 映射、时钟同步监控
4. **运行看板**：生成成功率、规则校验通过率、人工驳回率、VIP 拦截率

## 六、数据方案

### 6.1 patientContext（Agent"附件 JSON"）结构草案

```json
{
  "patientId": 123,
  "studioId": 5,
  "baseline": { "deviceData": [], "diagnosis": [] },
  "survey": { "classId": [ { "questionnaireName": "PSQI", "classScore": "8" } ] },
  "schemeCompletion": [ { "schemeName": "高血压管理方案", "tasks": [] } ],
  "recentPlan": { "recentTrend": "近30天血压晨峰值偏高", "riskIdentification": [] }
}
```

### 6.2 核心埋点 / 指标

- 生成链路：接口调用成功率、各 API 耗时、LLM 调用耗时、规则校验通过率
- 质量：人工驳回率、计划采纳率（CONFIRMED 占比）、VIP 拦截率、签名失败率（401）
- 闭环：重生成次数、评估触发次数

## 七、项目计划

> ⚠️ 以下工期为**示例估算**，需结合团队实际产能与排期确认，不拍脑袋定死。

| 阶段 | 内容 | 示例工期 |
|------|------|---------|
| P0 接入准备 | 密钥对生成、公钥提交、签名 SDK、studioId 映射、联调 401 / 200 | 1 周 |
| P1 感知层 | 4 接口封装 + patientContext 聚合 + VIP / 401 处理 | 1.5 周 |
| P2 决策层 | planContent 骨架 + LLM 提交 + 规则校验层 | 2 周 |
| P3 执行层 | healthPlan/save + HITL 审核队列 | 1 周 |
| P4 闭环迭代 | 评估回灌 + 重生成 Loop | 1.5 周 |
| P5 合规上线 | 脱敏 / 留痕 / 审计 + 灰度 | 1 周 |

**主要风险**：

- LLM 幻觉 / 输出不合规 → 规则校验 + 人工审核双重拦截
- 签名 / 时钟不同步 → 401 频发 → 重试机制 + 时钟监控告警
- VIP 过期 → 业务无数据 → 明确阻断提示与续期引导
- 单接口数据缺失 → 计划质量下降 → 完整性 Hook 兜底，缺失项标注
- 敏感数据合规 → 脱敏、最小必要、调用留痕

## 八、产品规划全案整合结论

本方案将现有 OOH + OpenAPI 与专利 AI-Agent 架构对齐：**Harness** = 编排中枢（LLM + skill + MCP），**Hook** = 数据完整性 / 规则校验 / 人工审核 / VIP 阻断四类拦截点，**Loop** = 六层闭环（本期实现感知 → 记忆 → 决策 → 执行，监测 → 反思作为后续闭环）。一期交付"读数据 → 出 JSON 附件 → LLM 生成 → HITL 审核落库"的最小可用闭环，预警与服务包匹配留待二期。

## 九、假设清单（待确认）

1. 【假设】已完成 AppId 申请与 RSA 2048 密钥对生成流程（OpenAPI 接入清单）
2. 【假设】`healthPlan/save` 服务端自动从 `ooh_ic_patient_studio` 取 studioId，Agent 无需显式传
3. 【假设】LLM 端点可用（本地 LLM `192.168.0.214:8802`），本期直接对接该端点
4. 【假设】RAG 病种知识库为可选增强，一期可先不接
5. 【假设】一期仅做"生成计划"，不联动预警与服务包匹配

## 十、免责声明

本方案为产品规划草案，竞品与专利检索信息均标注"未经证实 / 降级模板"，正式新颖性结论须由专利代理师基于官方库作出；未承诺任何上线时间与商业效果指标。
