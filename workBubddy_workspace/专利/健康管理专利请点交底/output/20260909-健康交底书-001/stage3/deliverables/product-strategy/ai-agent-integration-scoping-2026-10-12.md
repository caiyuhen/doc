# AI-Agent 与现有系统链接：接口 / Skill / MCP 需求清单

**日期**：2026-10-12
**类型**：技术对接清单（聚焦型，基于交底书 §5.19）
**参与成员**：产品舵手（方向明）结合交底书 §5.19 与现有 CTMS+EDC v4.0 技术栈直接梳理
**前提假设**：LLM 推理内核、RAG 病种知识库检索增强 **已完成**；本清单聚焦"AI-Agent 编排层 + Skill 体系 + MCP 协议 + 对接接口"的**新增**工作量。

---

## 📌 TL;DR（执行摘要）

- **核心目标**：把交底书 §5.19 描述的全病程 AI-Agent（感知—记忆—决策—执行—监测—反思六层闭环）落地，并接入你现有的 CTMS+EDC v4.0 与六类外部数据源。
- **已完成**：LLM 推理、RAG 检索增强（对应 §5.18 输入构造与 §5.19.5 管理计划生成 skill 的内部调用）。
- **需新建**：① AI-Agent 编排中枢（含 MCP Client 适配层）；② 10 个 Skill 技能单元（§5.19.5）+ 3 个衔接型 Skill；③ 13 个 MCP Server（含 1 个"CTMS+EDC 适配 Server"专门对接现有系统）；④ 约 20 个接口（外部数据源 + 现有系统能力 + 人工协同/合规）。
- **下一步**：优先搭建 MCP 协议层与"CTMS+EDC 适配 Server"，因为它是 AI-Agent 与你现有 PostgreSQL / EDC / 企业微信 的"翻译官"，可让其余 Skill 与 Agent 复用既有数据。

---

## 🎯 核心结论卡片

| 项目 | 内容 |
|------|------|
| 推荐方案 | 以 MCP 为统一工具调用协议，将现有 CTMS+EDC + 六类外部源封装为 MCP Server；AI-Agent 经 MCP Client 调度；各原子能力封装为 Skill 注册到能力目录 |
| 优先级 | **P0**：MCP 协议层 + CTMS+EDC 适配 Server + 主数据/患者整体信息 resource；**P1**：10 个核心 Skill + 任务/预警/评估 Server；**P2**：审计/授权/人工审核增强 |
| 预期影响 | 实现"评估—干预—方案迭代"闭环与现有临床数据（EDC CRF、AE、项目患者）打通，满足交底书 §5.19 的"自动为主、人工协同兜底"约束 |
| 资源需求 | 后端（TS/Express/Prisma）承接 MCP Server 网关 + Agent 编排服务；前端（React）新增审核确认与预警处置工作流 |
| 风险等级 | 中（外部 HIS/LIS 接口多为非标，需适配；合规审计与人工审核 pending 分支必须落地以满足 §15） |

---

## 1. 接口清单（Interface）

> 方向：R=读（数据调取/资源读取），W=写（能力调用/推送），RW=读写。授权列对应 §15 的 RBAC 与最小必要原则。

### 1.1 数据调取类接口（感知层 / M1）

| # | 接口名称 | 对接对象 | 协议/方式 | 方向 | 授权要求 | 对应模块 |
|---|----------|----------|-----------|------|----------|----------|
| I-01 | HIS/EMR 诊疗记录接口 | 医院 HIS / EMR | HL7 FHIR / 视图 / REST | R | 患者授权同意 | M1（§5.19.3） |
| I-02 | LIS/PACS 检验影像接口 | 检验 / 影像系统 | HL7 / DICOM / REST | R | 患者授权 | M1 |
| I-03 | 区域健康 / 医保平台接口 | 区域卫生 / 医保平台 | 政务 / 医保开放 API | R | 授权 | M1 |
| I-04 | 可穿戴 / IoT 连续体征接口 | 设备云 / 物联网网关 | MQTT / 设备厂商 API | R（订阅） | 患者授权 | M1 / M6 |
| I-05 | 患者端主动上报接口 | 小程序 / App / H5 | REST / GraphQL | RW | 患者会话态 | M1 / M5 |
| I-06 | 在线测评量表接口 | 量表测评引擎 | REST | R | 患者授权 | M1 / M7 |
| I-07 | 患者整体信息（主数据）接口 | 现有主数据 / 画像服务 | resource/read（MCP） | R | 角色 RBAC | 全局 M1–M8 |
| I-08 | EDC CRF 数据接口（现有，复用） | CTMS+EDC：EdcTemplate / CrfForm / CrfFormField / CrfData | Prisma / REST | RW | 项目权限 | M1 / M7（复用为数据源与落地） |
| I-09 | CTMS 患者/项目/服务包接口（现有，复用） | CTMS：角色权限 / 项目收支 / 审批 | REST | RW | 角色 | M2 / M3 |
| I-10 | 不良事件 AE 接口（现有，复用） | CTMS+EDC：AdverseEvent | REST | RW | 权限 | M6 / M7 |

### 1.2 系统能力调用类接口（决策/执行/监测层 M4–M8）

| # | 接口名称 | 对接对象 | 协议/方式 | 方向 | 授权要求 | 对应模块 |
|---|----------|----------|-----------|------|----------|----------|
| I-11 | 任务编排与推送接口 | 任务调度服务 | tools/call（MCP） | W | 患者授权 | M4 / M5 |
| I-12 | 执行状态回流接口 | 任务/设备/人工执行端 | tools/call | W | — | M5 |
| I-13 | 动态监测预警接口 | 预警网关 | tools/call | W | 角色 | M6 |
| I-14 | 评估计算接口 | 评估引擎 | tools/call | W | 角色 | M7 |
| I-15 | 方案迭代下发接口 | 计划引擎 / LLM | tools/call | W（需人工审核） | 个案管理师 | M7 / M8 |
| I-16 | 企业微信 / 消息触达接口（现有，复用） | 企业微信 API | REST | W | 角色 | M6 / M8 / 通知 |
| I-17 | 服务包 / 订阅 / 有效期接口（现有，复用） | 计费 / 订阅中心 | REST | RW | 角色 | M2 / M3 |

### 1.3 人工协同与合规类接口（§15）

| # | 接口名称 | 对接对象 | 协议/方式 | 方向 | 授权要求 | 对应模块 |
|---|----------|----------|-----------|------|----------|----------|
| I-18 | 人工审核确认接口 | 审核工作流（管理师工作台） | tools/call（pending） | W | 个案管理师 | 全局（计划/预警/干预） |
| I-19 | 审计留痕接口 | 审计服务 | tools/call / 异步事件 | W | 系统 | 全局（§15.3） |
| I-20 | 授权同意 / 撤回接口 | 授权中心（PIPL） | REST | RW | 患者本人 | 全局（§15.1） |

---

## 2. Skill 清单（技能单元，§5.19.5）

> 每个 Skill 对外暴露统一契约：名称 / 功能说明 / 输入 schema / 输出 schema / 授权范围 / 是否需人工审核。下表"新增"为衔接现有系统与安全合规所补。

| # | Skill 名称 | 封装模块 | 输入 schema（摘要） | 输出 schema（摘要） | 授权范围 | 需人工审核 | 对接 MCP |
|---|-----------|----------|----------------------|----------------------|----------|-----------|----------|
| S-01 | 患者数据采集 skill | M1 | patientId, 授权token, 通道列表[] | 患者整体信息快照 | 六类通道 | 否（只读） | 主数据 / HIS / LIS / IoT / 患者端 / 测评 Server |
| S-02 | 管理有效期校验 skill | M2 | patientId, 当前时间 | 有效/到期, 剩余天数 | 服务包范围 | 否 | CTMS 适配 Server |
| S-03 | 服务包匹配 skill | M3 | 病种, 机构, 订阅记录 | 服务边界绑定结果 | 订阅范围 | 否 | CTMS 适配 Server |
| S-04 | 管理计划生成 skill | M4（内部调 LLM+RAG+规则校验） | 患者整体信息, RAG上下文 | 结构化计划 JSON（节点序列） | 规则校验 | **是** | RAG Server / LLM Server |
| S-05 | 任务编排与推送 skill | M5 | 管理路径节点[] | 任务实例 + 推送状态 | 患者范围 | **是（写）** | 任务调度 Server |
| S-06 | 执行结果回流 skill | M5 | taskId, 产出数据 | 状态更新（完成/逾期/转人工/关闭） | — | 否 | 任务调度 Server |
| S-07 | 动态监测预警 skill | M6 | 监测序列, 规则集 | 预警事件{级别, 对象} | 角色 | 部分（危重需确认触达） | 预警通知 Server / 企微 Server |
| S-08 | 七维综合评估 skill | M7 | 患者整体信息, 评估周期 | 评估结果 + 原因分析 + 疾病推测（仅管理师） | 仅个案管理师可见推测 | 否 | 评估引擎 Server |
| S-09 | 方案迭代 skill | M8 | 评估结果, 干预记录 | 新计划生成意图 | 个案管理师 | **是** | → 回到 S-04 |
| S-10 | 患者服务应答 skill | §5.17 服务细则 | 患者咨询, 服务包 | 应答 / SLA 路由 | 患者 | 否 | 企微 Server / CTMS 适配 |
| S-11（新增） | 人工审核协同 skill | 全局 | pending任务, 审核人 | 确认 / 驳回 | 个案管理师 | **是（本身即审核）** | 审核确认接口 I-18 |
| S-12（新增） | 审计留痕 skill | 全局（§15） | 调用事件{who,what,when,scope} | 留痕 ID | 系统 | 否 | 审计接口 I-19 |
| S-13（新增） | RAG 病种知识库检索 skill | §5.18（内部） | 病种, 查询意图 | 指南/路径/禁忌规则 chunks | 知识库 | 否（被 S-04 内部调用） | RAG Server |

---

## 3. MCP 清单（§5.19.6）

> 协议角色：**MCP Client**（内嵌于 AI-Agent 侧，负责握手、能力发现缓存 tools/list·resources/list、调用转发 tools/call、资源读取 resources/read、异步事件通知）；**MCP Server**（部署于各功能模块 / 外部系统侧的工具网关，将能力封装为具名 tool 与只读 resource，暴露参数模式）。安全围栏：调用前按 Skill 授权声明做权限校验；写操作触发人工审核标记时返回 `pending`；全部调用留痕审计。

| # | MCP Server | 暴露 tool(s) | 暴露 resource(s) | 对接系统 | 安全围栏要点 |
|---|-----------|--------------|------------------|----------|--------------|
| M-01 | 主数据 MCP Server | upsert_profile | patient_profile（患者整体信息，时序） | 现有主数据/画像 | 角色 RBAC；去标识化读取 |
| M-02 | HIS/EMR MCP Server | get_emr_records | emr/{patientId} | 医院 HIS/EMR | 患者授权；最小必要 |
| M-03 | LIS/PACS MCP Server | get_lab_imaging | labs/{id}, imaging/{id} | 检验/影像系统 | 患者授权 |
| M-04 | 区域平台 MCP Server | get_regional_health, get_insurance | regional/{patientId} | 区域健康/医保 | 授权 |
| M-05 | 可穿戴/IoT MCP Server | subscribe_vitals, get_vitals_stream | vitals/{patientId}/stream | 设备云/网关 | 患者授权；订阅限范围 |
| M-06 | 患者端 / 测评 MCP Server | get_self_report, get_assessment | assessment/{id} | 小程序/App/测评引擎 | 患者会话态 |
| M-07 | 任务调度 MCP Server | schedule_task, push_task, update_task_status | task/{id} | M4/M5 任务服务 | 写操作→pending（S-05） |
| M-08 | 预警通知 MCP Server | send_alert(级别, 对象[]) | alert/{id} | M6 + 企微 | 危重级三方并发；需确认触达 |
| M-09 | 评估引擎 MCP Server | run_assessment | assessment_result/{patientId} | M7 评估引擎 | 推测结果仅管理师可见 |
| M-10 | RAG 知识库 MCP Server | search_knowledge | guideline/{disease}, knowledge_chunk | RAG（**已完成**） | 只读；被 S-04 调用 |
| M-11 | LLM 计划生成 MCP Server | generate_plan | — | LLM（**已完成**） | 输出经规则校验；非诊断 |
| M-12 | **CTMS+EDC 适配 MCP Server（关键新增）** | get_crf_data, get_ae, get_project_patient, bind_service_package | edc/{projectId}/{patientId}, ae/{id}, project/{id} | **现有 CTMS+EDC（PostgreSQL/Prisma）** | 项目权限；复用既有角色模型 |
| M-13 | 企业微信 MCP Server | send_wecom_msg, notify_family, push_workbench | — | 企业微信 API（**现有**） | 角色；三方通知合规 |

> **MCP Client（AI-Agent 侧）** 需实现：协议握手、能力发现缓存、调用转发、异步事件订阅（任务状态回流、预警触发）、`pending` 状态挂起与人工确认续跑。

---

## 4. 与现有 CTMS+EDC 系统的对接映射（重点：你已有的资产如何复用）

| 现有资产（你的 v4.0） | 在 AI-Agent 体系中的角色 | 复用方式 |
|------------------------|--------------------------|----------|
| PostgreSQL + Prisma 数据层 | 患者整体信息 / 主数据的持久化底座 | 经 M-12 CTMS+EDC 适配 Server 暴露为 resource/tool |
| EDC：EdcTemplate / CrfForm / CrfFormField / CrfData | 结构化采集与落地（M1 数据、M7 评估输入） | 复用为数据源与 CRF 数据回写通道 |
| EDC：AdverseEvent | 不良事件 → 预警/评估输入（M6/M7） | get_ae tool |
| CTMS：角色权限 / 项目 / 审批 | 服务包匹配、RBAC、人工审核确认（S-11） | 复用角色模型与审批流 |
| 企业微信集成 | 预警触达、患者/家属/管理师通知（M6/M8） | M-13 企微 Server，三方并发通知 |
| 6 类 CSV/JSON 导出 | 评估/依从性报表、审计导出 | 评估引擎输出可经既有导出 |
| OMOP CDM 5.4（concept 中英映射） | 术语标准化、病种知识映射 | 支撑 RAG 检索与七维评估口径统一 |

> 这样设计后，**LLM/RAG 已完成的成果（M-10/M-11）与现有 EDC 数据（M-12）通过同一 MCP 总线被 AI-Agent 统一调度**，无需为 Agent 新建独立数据底座。

---

## ✅ 行动清单

| # | 行动 | 负责方 | 时间窗 | 优先级 |
|---|------|--------|--------|--------|
| 1 | 定义 MCP 协议层与 MCP Client 适配层（握手/发现/转发/异步） | 后端 | 第 1–2 周 | P0 |
| 2 | 搭建 M-12 CTMS+EDC 适配 Server（暴露 EDC/CTMS 既有能力） | 后端 | 第 1–3 周 | P0 |
| 3 | 落地 M-01 主数据 Server（患者整体信息 resource + 时序） | 后端 | 第 2–3 周 | P0 |
| 4 | 实现 S-01~S-10 十个核心 Skill 及统一契约注册 | Agent/后端 | 第 3–6 周 | P1 |
| 5 | 搭建 M-07/M-08/M-09 任务/预警/评估 Server | 后端 | 第 4–6 周 | P1 |
| 6 | 前端新增审核确认（pending）与预警处置工作流 | 前端 | 第 5–7 周 | P1 |
| 7 | 打通 M-02~M-06 外部数据源（HIS/LIS/区域/IoT/患者端） | 集成 | 第 6–9 周 | P2 |
| 8 | 落地 S-11/S-12 审核协同 + 审计留痕，满足 §15 合规 | 后端/安全 | 第 6–8 周 | P2 |
| 9 | 企微 M-13 三方并发通知与 SLA 时效（≤2h / ≤15min） | 集成 | 第 7–8 周 | P2 |

---

## ⚠️ 待确认 / 假设 / Non-goals

- **假设**：LLM 与 RAG 已具备可调用端点（M-10/M-11），本清单不再展开其实现；外部 HIS/LIS 接口以 FHIR/REST 为基准，实际需按合作医院非标适配。
- **假设**：现有 CTMS+EDC 的 RBAC 与审批流可直接复用为 AI-Agent 的人工审核与权限底座。
- **Non-goals**：本清单不覆盖 LLM 微调/训练、RAG 向量库构建（已完成）；不覆盖具体预警规则阈值与病种路径规则库的医学内容（属业务配置）。
- **需发明人/架构确认**：CTMS+EDC 适配 Server 是否以"只读复用 + 受控写回"模式接入，避免 Agent 绕过既有审批直接改 EDC 数据（安全边界）。

---

## 📚 数据来源 & 成员产出索引

- 交底书 §5.19（AI-Agent 管理流程、§5.19.5 Skill 体系、§5.19.6 MCP 协议、§5.19.3 六类外部数据源）
- 交底书 §5.1 系统总体架构（M1–M8 模块表）、§5.17 服务细则/SLA、§15 数据安全与隐私合规
- 现有系统上下文（来自用户档案）：CTMS+EDC v4.0（Express+TS+Prisma / React+Vite+AntD+Zustand / PostgreSQL / 企业微信 / EDC 五表 / OMOP CDM 5.4）
- 本报告为聚焦型技术对接清单，由产品舵手结合上述材料直接梳理，未另行启动竞品/用户研究子流程。

---

> 本报告由产品战略团队 AI 协作生成，重要架构决策请由技术负责人审定。
