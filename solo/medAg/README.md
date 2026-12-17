# 科研全流程 AI-Agent 桌面应用

> 面向临床科研医生的智能化辅助工具，覆盖从文献检索到论文发表的全流程科研活动，内置 Loop 交付物质量检查引擎

## 产品概述

科研全流程 AI-Agent 是一款 C/S 架构的桌面应用，通过 AI 技术覆盖从文献检索到论文发表的全流程科研活动，帮助医生将原本需要数十小时的科研任务缩短至数小时内完成。

界面采用白 + 蓝浅色主题、侧边栏导航 + 聊天交互模式。所有功能通过对话触发，无需切换功能页面。

## 核心功能 (22 个模块)

### 基础科研模块 (13 个)

| 模块 | 编号 | 目录 | 功能说明 |
|------|------|------|---------|
| 文献检索与智能去重 | R004 | `literature_search` | PICO 提取、多库并行检索、向量去重、PRISMA 流程图 |
| 论文阅读理解 | R005 | `paper_reading` | PDF/DOI 解析、RAG 检索、结构化摘要生成 |
| 多论文对比分析 | R006 | `paper_comparison` | 标准化字段提取、对比表格、综合结论 |
| 研究方案设计 | R007 | `protocol_generation` | 按研究类型分流（观察性 9 章 / RCT 15 章统一大纲）、学科模板、文献引用 |
| 样本量计算 | R008 | `sample_size` | 5 种设计类型 (均值/率/生存/相关/ANOVA)，与 G*Power 一致 |
| 课题标书撰写 | R009 | `proposal_writing` | 国自然/省部级/校级模板，格式自动检查 |
| eCRF 设计工具 | R013 | `ecrf_design` | 自动生成、JSON Schema、CDISC CDASH 合规导出 |
| 临床数据管理 | R014 | `data_management` | 数据录入、质控规则、审计追踪、数据锁定 |
| SAP 统计计划生成 | R015 | `sap_generation` | ICH E9 标准、CDISC 模板、统计方法选择 |
| CSR 报告生成 | R016 | `csr_generation` | ICH E3 标准、图表生成、真实世界研究报告变体 |
| 数据管理/治理计划 | — | `data_plan` | 干预性研究出 DMP、真实世界研究出 DCP，独立知识库支撑 |
| 数据源适用性评估 | — | `data_suitability` | 回顾性 RWE 数据源相关性与可靠性评估 (依 CDE 指导原则) |
| 研究数据上传解析 | — | `study_data` | CSV/Excel 上传、结构探查、变量映射、供统计分析取用 |

### 高级分析模块 (3 个)

| 模块 | 目录 | 功能说明 |
|------|------|---------|
| GRADE 证据评价 | `grade_assessment` | 5 大降级因素 (偏倚风险/不一致性/间接性/不精确性/发表偏倚) + 3 大升级因素，生成证据概要表 |
| Meta 分析 | `meta_analysis` | 支持 OR/RR/SMD 效应量、异质性检验 (I-squared/Q统计)、发表偏倚评估 (Egger/Begg)、森林图 + 漏斗图 SVG 可视化 |
| 统计分析引擎 | `statistical_analysis` | 13 个统计方法族，按 SAP 声明的方法对上传数据实算并出图 |

### 系统管理模块 (6 个)

| 模块 | 目录 | 功能说明 |
|------|------|---------|
| 项目管理 | `project_management` | 创建/切换/归档科研项目，项目上下文自动注入 LLM 提示词，支持一键自动完成 |
| 研究仪表盘 | `dashboard` | 项目进度可视化、资源统计、工作流阶段追踪、最近活动时间线 |
| 扩展管理 | `extensions` | Skill 安装/卸载、MCP Server 配置/启停/测试，通过对话管理扩展 |
| 认证与会员 | `auth` | 注册/登录/会话、三类用户（系统/医院/个人）数据隔离、医院与科室管理、三档会员订单与支付、管理员后台 |
| 大模型管理 | — | 内置维塔大模型（全员默认可用、免 Key、不可删改）+ 用户私有模型配置，按账号严格隔离 |
| 附件与知识库 | `attachments` | 文件/截图/网页附件入库、笔记、知识库文档检索与引用 |

## 统计分析引擎 (13 个方法族)

上传研究数据后，系统按 SAP 中声明的统计方法实算，输出统计量、置信区间与图表：

| 方法 | 实现要点 |
|------|---------|
| 二分类终点 | 卡方 / Fisher 精确检验 |
| 连续终点 | 两独立样本 t 检验 (方差齐性检验决定是否用 Welch) |
| 生存终点 | Log-rank 检验 + Cox 模型估计 HR |
| 计数终点 | 泊松率比 (IRR)，过散布时改用负二项近似 |
| 相关分析 | Pearson / Spearman 相关系数及 95% CI，未预先写定时按正态性检验选择并记录切换依据 |
| 多组比较 | 单因素 ANOVA / Kruskal-Wallis (≥3 臂连续终点) |
| Logistic 回归 | 校正 OR 及 95% CI (Wald) |
| 线性回归 | OLS，组别 β 即校正后均差 |
| ANCOVA | 组别固定效应 + 基线协变量；无可用协变量时不伪装成 ANCOVA |
| CMH 分层卡方 | MH 合并 OR，方差用 Robins-Breslow-Greenland，仅依赖 numpy/scipy |
| MMRM | 混合效应模型，固定效应含组别×访视，随机效应为受试者截距，报末次访视校正均差 |
| PSM | 1:1 最近邻卡钳匹配 (卡钳 = 0.2×logit(PS) 标准差)，配对 t / McNemar |
| IPTW | 稳定化权重，1%/99% 截尾，加权边际结构模型 |

### 常驻回归测试集 (422 个用例)

测试分两类：统计/写作链路为同步纯结构/纯函数断言，不依赖外部服务；用户与模型类用例使用内存 SQLite（StaticPool 单连接）+ httpx 替身，同样不联网、不触达真实 LLM，可在无外部配置的环境直接运行。

#### 统计分析引擎 (166)

13 个 `analyze_*` 函数全部为同步纯函数，测试只构造 DataFrame 直接调用 `backend.modules.statistical_analysis.service`。

| 测试文件 | 覆盖函数 | 用例数 |
|---------|---------|-------|
| `tests/test_analyze_basic.py` | `analyze_binary` / `analyze_continuous` / `analyze_count` / `analyze_correlation` | 25 |
| `tests/test_analyze_survival.py` | `analyze_survival` | 9 |
| `tests/test_analyze_multi_group.py` | `analyze_multi_group` | 14 |
| `tests/test_analyze_regression.py` | `analyze_logistic` / `analyze_linreg` / `analyze_ancova` / `analyze_cmh` | 34 |
| `tests/test_analyze_mmrm.py` | `analyze_mmrm` | 28 |
| `tests/test_analyze_psm_iptw.py` | `analyze_psm` / `analyze_iptw` | 56 |

覆盖三类契约：**返回结构与数值**（统计量、置信区间、效应量及其别名键、键集合完整性）、**依数据切换行为**（方差齐性、正态性、过散布、多组降二组、协变量剔除，均校验 `data_driven_switch` 披露串原文）、**前置守卫与错误契约**（样本不足、单一取值、依赖缺失等统一返回 `{"error": "<中文原因>"}`，禁止静默降级冒充有效结果）。

#### 交付物写作与质控链路 (174)

| 测试文件 | 覆盖对象 | 用例数 |
|---------|---------|-------|
| `tests/test_sample_size_brief.py` | 样本量结论串清洗（提示词上下文 vs 正文内联双用途），及其在方案/SAP/CSR/自动完成四处注入点的洁净性 | 52 |
| `tests/test_chapter_writer_clean.py` | `chapter_writer` 正文净化：围栏代码块配对、回吐上下文块「有界吞噬」剥离、`normalize_sections_levels` 层级归一 | 47 |
| `tests/test_loop_checker_relevance.py` | LoopChecker 项目相关性/专科匹配/研究类型一致性评分与拒判 | 34 |
| `tests/test_paper_diagnosis_service.py` | 论文诊断服务及无 LLM 时的降级契约 | 23 |
| `tests/test_template_outlines_guard.py` | 统一大纲漂移守卫：字数闸门表键 vs 大纲章节、SUITABILITY 富结构完整性、死常量防复活、注册表结构合法 | 10 |
| `tests/test_deliverable_qc_marker.py` | 交付物质检标记追加逻辑 | 5 |
| `tests/test_deliverable_header_spacing.py` | 交付物标题间距规范 | 3 |

#### 认证、三类用户与模型隔离 (82)

| 测试文件 | 覆盖对象 | 用例数 |
|---------|---------|-------|
| `tests/test_user_llm_isolation.py` | 内置维塔、用户间模型隔离、越权写入、ContextVar 身份穿透、维塔 HTTP 适配与故障转移、旧全局配置迁移 | 43 |
| `tests/test_hospital_admin_routes.py` | 医院管理员路由权限（建科室/本科成员管理，越院越权拒绝） | 13 |
| `tests/test_auth_guards_payment.py` | 登录门禁、权限守卫、会员支付链路 | 11 |
| `tests/test_auth_user_kinds.py` | 系统/医院/个人三类用户注册、角色与数据归属 | 10 |
| `tests/test_admin_hospital_routes.py` | 系统管理员的医院与科室管理路由 | 5 |

所有随机夹具使用固定种子，数值断言取自实际运行取证而非理论推算，因此结果可复现。

```bash
pip install -r requirements-dev.txt  # 测试依赖单列于此，已含全部运行时依赖
python -m pytest -q                  # 全量 422 项
python -m pytest -m guard -q         # 只跑守卫与错误契约用例
```

## 大模型配置：内置维塔 + 用户级隔离

系统的大模型配置由 `backend/core/user_models.py` 统一管理，分两层：

| 层级 | 模型 | 归属 | 可见/可改性 |
|------|------|------|------------|
| 系统内置 | **维塔大模型** (`builtin-vita`) | 系统常量，不落用户表 | 全员可见可用、免 Key、置顶展示，**不可编辑/删除** |
| 用户私有 | OpenAI 兼容自定义模型 | `user_llm_models` 表，按 `user_id` 归属 | 仅属主可见可用，可增删改、激活，Key 列表脱敏 |

**隔离规则**：每个用户只能查看、增删改、激活自己的模型配置；跨用户查询返回空，跨用户改/删/激活一律拒绝；客户端传入他人 `config_uid` 会被属主校验拦截并回退到本人活跃模型。每人至多一个活跃模型，未配置任何个人模型时**默认使用维塔**。故障转移候选严格限定为「本人启用且有 Key 的模型 + 维塔」，不会借用他人配置。

**身份穿透**：`backend/core/request_context.py` 基于 ContextVar 保存当前用户 ID，HTTP 中间件与 WebSocket 进入时绑定、退出时重置；业务服务内无参 `LLMService()` 即自动解析本人活跃模型，无需逐函数传参。

**维塔接口协议**（非 OpenAI 标准，专用 httpx 通道）：

```bash
curl -X POST http://192.168.0.214:8802/clinical_trial \
  -H "Content-Type: application/json" \
  -d '{"prompt": "XXX", "use_rag": true, "retrieval_methods": ["clinicaltrials", "pubmed"]}'
```

多轮对话压缩为单条 `prompt`（多角色用「系统：/用户：/助手：」拼接）；响应依次按 `response → reply → markdown_report → analysis → recommendation → text` 提取答案；该接口非流式，流式场景退化为整段返回；主模型失败时维塔作为兜底候选自动接管。

**旧版升级迁移**：多用户隔离改造前模型为全局共享（存于 `data/settings.json` 的 `llm_models`）。应用启动时 `init_db` 执行一次幂等迁移 `_migrate_legacy_llm_models`，把旧全局模型（沿用原 UUID、保留 Key/启用态/活跃态）归属到首个管理员，迁移后写入 `llm_models_migrated` 标记；管理员名下已有模型或标记存在时跳过，异常仅告警不阻断启动。

## 认证、会员与后台

| 能力 | 说明 |
|------|------|
| 三类用户 | `system`（系统管理员）、`hospital`（医院用户，含医院管理员/成员）、`personal`（个人用户）；注册、登录、会话、改密、资料更新 |
| 数据隔离 | 项目、会话、交付物、附件、大模型配置均按用户/医院归属隔离；医院成员只能访问本院数据 |
| 医院与科室 | 系统管理员维护医院；医院管理员管理本院科室与成员（含 CSV 批量导入），越院操作 403 |
| 会员套餐 | 月度会员 168 元/30 天；连续包月 158 元/30 天 (自动续费)；包年会员 1280 元/365 天 |
| 订单与支付 | 套餐查询、下单、支付回执、订单列表 |
| 管理员后台 | 用户/医院增删改查、订单查询、平台统计、全局项目查询 |

> 默认管理员账号由环境变量 `MEDAG_ADMIN_USER` / `MEDAG_ADMIN_PASSWORD` 指定，未设置时为 `admin` / `admin123`，部署后请立即修改。

### 密钥与令牌管理

登录令牌为 `base64url(payload).base64url(HMAC-SHA256)` 结构，签名密钥即 `SECRET_KEY`；用户密码用 PBKDF2-HMAC-SHA256、130000 次迭代加盐哈希存储。密钥生命周期如下：

| 环节 | 行为 |
|------|------|
| 来源优先级 | 环境变量 `MEDAG_SECRET_KEY` 优先；未设置时进入自动生成 |
| 首次启动生成 | 由 `secrets.token_urlsafe(48)` 生成，落盘至 `data/settings.json` 的 `secret_key` 字段 |
| 后续启动 | 从 `data/settings.json` 读取复用，保证进程重启后已签发令牌依旧有效 |
| 令牌有效期 | 7 天（`TOKEN_EXPIRE_HOURS = 24 * 7`） |
| 轮换方式 | 清空 `data/settings.json` 的 `secret_key`（或改写 `MEDAG_SECRET_KEY`）后重启服务 |

> **轮换代价**：密钥一旦更换，此前签发的所有令牌立即失效，全部在线用户需重新登录，请安排在低峰期执行。
>
> **生产部署要求**：`data/settings.json` 含密钥明文，须限制文件权限并排除在版本库与备份共享之外；生产环境建议直接由 `MEDAG_SECRET_KEY` 注入，不依赖落盘文件。`security.py` 中 `medag-dev` 兜底值仅在配置完全缺失的开发场景生效，切勿带入生产。

## Loop 交付物质量检查引擎

系统内置 LoopChecker 引擎，对 Agent 生成的每个交付物自动执行 7 维度质量检查：

| 检查维度 | 权重 | 检查内容 |
|----------|------|----------|
| 格式检查 | 15% | Markdown 标题层级、表格分隔行、代码块闭合、列表格式 |
| 显示形式 | 10% | 未转义 HTML 标签、零宽字符、数学公式闭合、中英文引号混用 |
| 交付逻辑 | 20% | 项目名称相关性、专科匹配、研究类型一致性、无训练截止日期引用 |
| 交付数量 | 20% | 内容长度达标、必需章节完整、表格/列表结构合理 |
| 方法+结果 | 15% | 方法描述后必须有具体数值结果 (p值/效应量/置信区间) |
| 无 mock 数据 | 15% | 不含模拟回复标记、编造数据标记、占位符内容 |
| LLM 补充检查 | 5% | 专业性/逻辑连贯性/数据准确性/可操作性 (LLM 可用时执行) |

**通过阈值**: 总分 >= 60 分且无 mock 数据检查通过即为总体通过。未通过时自动在回复末尾追加质量检查报告。

## 科研项目自动完成

支持通过对话一键生成全流程交付物，每个交付物自动执行 Loop 质量检查：

**触发方式**: 在对话中输入「自动完成项目」「一键完成」「全流程生成」等关键词

**8 个交付物生成阶段**（按实际执行顺序）:

| 顺序 | 阶段 | 模块 | 必需 | 说明 |
|------|------|------|------|------|
| 1 | 文献检索 | `literature_search` | 是 | 检索项目相关文献 |
| 2 | 样本量计算 | `sample_size` | 是 | α=0.05、把握度 0.8、失访率 0.15 估算 |
| 3 | 研究方案 | `protocol_generation` | 是 | 生成完整研究方案 |
| 4 | eCRF 设计 | `ecrf_design` | 是 | 自动生成 eCRF 表单（可动态替换） |
| 5 | 数据管理计划 | `data_plan` | 是 | 生成 DMP（可动态替换为 DCP） |
| 6 | SAP 统计计划 | `sap_generation` | 是 | 生成统计分析计划 |
| 7 | CSR 研究报告 | `csr_generation` | 否 | 生成临床研究报告（可动态替换） |
| 8 | 课题标书 | `proposal_writing` | 否 | 撰写国自然标书 |

> **顺序说明**: 样本量计算必须在研究方案之前执行，因为研究方案的「样本量和效能计算」章节需引用样本量结果，以保证两份交付物中的样本量数字一致。

### 默认截断点：跑到第 6 步 SAP 为止

一键自动完成**默认执行到第 6 步「SAP 统计计划」即停止**，第 7、8 步记为 `skipped` 而非失败。该行为由 `backend/modules/project_management/auto_complete.py` 的 `DEFAULT_STOP_AFTER_MODULE = "sap_generation"` 定义，干预性研究与真实世界研究两条路径均适用（截断点取 module 名而非阶段名，因第 4/5/7 步阶段名随研究类型变化，module 名才恒定）。

两步被排除在默认流程外的原因：

| 阶段 | 排除原因 |
|------|---------|
| 第 7 步 CSR 研究报告 / 真实世界研究报告 | 需真实入组数据与统计结果支撑（由 `_csr_data_gate` 数据闸校验），无数据时产出的只是空壳文档 |
| 第 8 步 课题标书 | 属基金申报环节的交付物，不属于研究实施流程 |

**如何执行第 7、8 步**：两步并未被删除，可在数据齐备后单独触发，共两种方式：

```jsonc
// 方式一：显式点名阶段（前端「重新生成 CSR」走此路径）
POST /api/v1/projects/{project_id}/auto-complete
{ "stages": ["CSR研究报告"] }

// 方式二：显式传空串关闭截断，跑完整条 8 阶段流水线
POST /api/v1/projects/{project_id}/auto-complete
{ "stop_after_module": "" }
```

> 默认截断仅作用于「全流程」请求（即 `stages` 未指定时）。若调用方已显式点名阶段，接口不再叠加默认截断——否则两者取交集后执行清单会被清空，导致 CSR 永远无法生成。

**按研究类型动态分流**: 流水线在执行前依项目研究类型改写阶段，共三处：

| 阶段位 | 干预性研究 | 真实世界研究 (RWE) |
|--------|-----------|-------------------|
| 第 4 步 | eCRF 设计 (`ecrf_design`) | 回顾性 RWE 改为数据源适用性评估 (`data_suitability`) |
| 第 5 步 | 数据管理计划 (DMP) | 数据治理计划 (DCP) |
| 第 7 步 | CSR 临床研究报告 (ICH E3) | 真实世界研究报告 |

> 回顾性真实世界研究的数据来自 HIS/医保/登记库等既有数据源，不存在研究者按 CRF 前瞻录入的环节；依 CDE 指导原则，此时应先评估数据源的相关性与可靠性。

**质量保障**: 每个阶段生成后自动执行 LoopChecker 7 维度检查，未通过时自动重新生成一次 (需 LLM 可用)

## 技术架构

```
┌──────────────────────────────────────────────────────────┐
│                   桌面客户端 (PyWebView)                     │
│                  白 + 蓝浅色主题 SPA                        │
├──────────────────────────────────────────────────────────┤
│            FastAPI 后端服务 (127.0.0.1:8765)                 │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐             │
│  │ API 路由   │  │ Hook+Loop │  │ 22个功能   │             │
│  │  138 条   │  │ 核心引擎   │  │   模块    │             │
│  └───────────┘  └───────────┘  └───────────┘             │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐             │
│  │ LLM 服务   │  │LoopChecker│  │AutoComplete│             │
│  │维塔+多提供商│ │ (7维质控) │  │ (8阶段)   │             │
│  └───────────┘  └───────────┘  └───────────┘             │
│  ┌───────────┐  ┌───────────┐  ┌───────────┐             │
│  │ 认证会员   │  │ 统计引擎   │  │ 扩展管理   │             │
│  │三类用户隔离│  │ (13方法族) │  │(Skill+MCP)│             │
│  └───────────┘  └───────────┘  └───────────┘             │
│  ┌───────────┐                                            │
│  │ 用户级模型 │  ContextVar 身份穿透，按账号隔离配置         │
│  └───────────┘                                            │
│  ┌───────────┐                                            │
│  │ 数据库    │                                            │
│  │(SQLite)   │                                            │
│  └───────────┘                                            │
└──────────────────────────────────────────────────────────┘
```

### 技术栈

- **后端**: Python 3.10+, FastAPI, SQLAlchemy
- **统计与数据**: pandas 2.3.3, numpy 2.2.6, scipy 1.15.3, statsmodels 0.14.6, matplotlib 3.10.8, openpyxl 3.1.5
- **前端**: HTML5 + CSS3 + JavaScript (原生 SPA，KaTeX 数学公式渲染)
- **桌面**: PyWebView (C/S 架构，自动回退到浏览器)
- **数据库**: SQLite (开发) / PostgreSQL 15+ (生产)
- **LLM**: 内置维塔大模型（专用 httpx 协议，免 Key 全员可用）+ 用户级 OpenAI 兼容模型（OpenAI / DeepSeek / Qwen 等，按账号隔离）
- **扩展**: SkillHub CLI (技能管理) + MCP Server (工具协议)

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

若需运行 `tests/` 下的回归测试集，改用开发依赖清单（它已包含全部运行时依赖）：

```bash
pip install -r requirements-dev.txt
```

### 2. 配置 LLM (可选)

系统已内置维塔大模型，开箱即用、无需任何 Key；如需使用自己的模型，在应用内「模型管理」中添加 OpenAI 兼容配置即可（配置按账号私有隔离），也可复制 `.env.example` 为 `.env` 填入 API Key:

```bash
copy .env.example .env
# 编辑 .env 文件
```

> 升级前存在 `data/settings.json` 全局模型配置的，首次启动会自动迁移到管理员账号下，原 UUID、Key 与活跃态均保留。

### 3. 启动应用

**桌面模式** (推荐):
```bash
python run.py
```
或双击 `start.bat`

**Web 模式** (浏览器):
```bash
python run.py web
```

**仅后端** (开发调试):
```bash
python run.py server
# API 文档: http://127.0.0.1:8765/docs
```

## 使用指南

### 对话触发所有功能

所有功能通过对话触发，无需切换功能页面：

| 对话示例 | 触发模块 |
|----------|----------|
| 「帮我检索司美格鲁肽的文献」 | 文献检索 |
| 「帮我计算样本量，两组均值比较」 | 样本量计算 |
| 「帮我生成研究方案」 | 研究方案设计 |
| 「帮我设计 eCRF」 | eCRF 设计 |
| 「帮我生成数据管理计划」 | 数据管理/治理计划 |
| 「帮我生成 SAP」 | SAP 统计计划 |
| 「上传研究数据」「解析这个 Excel」 | 研究数据上传解析 |
| 「按 SAP 的方法统计这批数据」 | 统计分析引擎 |
| 「帮我生成 CSR 报告」 | CSR 报告生成 |
| 「帮我做GRADE证据评价」 | GRADE 证据评价 |
| 「帮我做meta分析，效应量用OR」 | Meta 分析 |
| 「创建项目，名称 xxx，专科 内分泌」 | 项目管理 |
| 「自动完成项目」 | 项目自动完成 |
| 「查看研究仪表盘」 | 研究仪表盘 |
| 「安装技能 xxx」 | 扩展管理 |

> 认证登录、会员购买与管理员后台通过界面操作（登录页 / 会员中心 / 管理后台），不走对话触发，对应接口见「API 接口」章节。

### 项目上下文自动注入

创建科研项目后，所有 LLM 生成的内容会自动注入项目上下文（项目名称、专科、研究类型、描述），确保输出内容针对当前项目定制。

## 项目结构

```
medAg/
├── run.py                      # 主入口 (桌面/Web/服务模式)
├── start.bat                   # Windows 启动脚本
├── requirements.txt            # Python 运行时依赖
├── requirements-dev.txt        # 开发/测试依赖 (含 requirements.txt + pytest)
├── .env.example                # 环境变量模板
├── 整改清单.md                 # 缺陷整改台账
│
├── backend/                    # FastAPI 后端
│   ├── main.py                 # 主应用 (108 条 HTTP 路由 + 1 条 WebSocket，另挂载 auth 30 条，合计 138)
│   ├── config.py               # 配置管理 (含会员套餐、默认管理员)
│   ├── core/                   # Hook+Loop 核心引擎
│   │   ├── engine.py           # 感知→推理→决策→执行→反馈
│   │   ├── llm_service.py      # LLM 服务 (维塔 httpx 通道 + OpenAI 兼容多提供商)
│   │   ├── user_models.py      # 用户级模型配置 (内置维塔 + user_llm_models 隔离)
│   │   ├── request_context.py  # ContextVar 当前用户身份穿透 (HTTP/WS 绑定)
│   │   ├── loop_checker.py     # Loop 交付物质量检查 (7维)
│   │   └── agents/             # Agent 实现
│   │       └── research_agent.py  # 科研 Agent (22模块路由)
│   ├── modules/                # 22 个功能模块
│   │   ├── literature_search/  # 文献检索
│   │   ├── paper_reading/      # 论文阅读
│   │   ├── paper_comparison/   # 多论文对比
│   │   ├── protocol_generation/# 研究方案
│   │   ├── sample_size/        # 样本量计算
│   │   ├── proposal_writing/   # 标书撰写
│   │   ├── ecrf_design/        # eCRF 设计
│   │   ├── data_management/    # 数据管理
│   │   ├── data_plan/          # 数据管理/治理计划 (DMP/DCP 知识库)
│   │   ├── data_suitability/   # 数据源适用性评估 (回顾性 RWE)
│   │   ├── study_data/         # 研究数据上传解析
│   │   ├── statistical_analysis/  # 统计分析引擎 (13 个方法族)
│   │   ├── sap_generation/     # SAP 生成 (含分段知识库)
│   │   ├── csr_generation/     # CSR 生成 (含 RWE 报告知识库)
│   │   ├── grade_assessment/   # GRADE 证据评价
│   │   ├── meta_analysis/      # Meta 分析
│   │   ├── project_management/ # 项目管理
│   │   │   ├── service.py      # 项目管理服务
│   │   │   └── auto_complete.py# 自动完成服务 (8阶段+Loop)
│   │   ├── dashboard/          # 研究仪表盘
│   │   ├── extensions/         # 扩展管理 (Skill+MCP)
│   │   ├── auth/               # 认证、三类用户、医院科室、会员、管理后台
│   │   │   ├── routes.py       # 30 条路由 (认证 7 + 会员 4 + 后台 7 + 医院 3 + 科室 4 + 医院成员 5)
│   │   │   ├── security.py     # 密码哈希与会话令牌
│   │   │   ├── deps.py         # 当前用户依赖注入
│   │   │   └── service.py      # 用户/订单/统计服务
│   │   ├── attachments/        # 附件、笔记、知识库
│   │   ├── chapter_writer.py   # 章节化长文写作
│   │   ├── consistency_check.py# 跨交付物一致性核查
│   │   ├── doc_ingest.py       # 文档解析入库
│   │   ├── fallback_render.py  # 无 LLM 时的降级渲染
│   │   ├── study_baseline.py   # 研究基线信息抽取
│   │   ├── sample_size_brief.py# 样本量结论串清洗（正文注入双用途）
│   │   └── template_outlines.py# 交付物大纲单一事实来源 + 章节对齐
│   └── database/               # 数据库
│       ├── models.py           # SQLAlchemy 模型
│       ├── connection.py       # 连接管理
│       └── schema.sql          # PostgreSQL Schema
│
├── frontend/                   # 前端 UI
│   ├── index.html              # 主页面 (SPA)
│   ├── assets/                 # 静态资源 (由后端 /assets 挂载)
│   │   └── logo-jiudujiade.png # 登录页品牌 Logo (九都佳德)
│   ├── css/style.css           # 白 + 蓝浅色主题
│   └── js/
│       ├── app.js              # 主应用逻辑
│       ├── api.js              # API 客户端
│       └── markdown.js         # Markdown 渲染器 (含 KaTeX)
│
├── database/
│   └── schema.sql              # PostgreSQL 生产 Schema
│
├── pytest.ini                  # 回归测试集配置 (testpaths/pythonpath/markers)
│
├── tests/                      # 常驻回归测试集 (18 个 test_*.py，422 用例)
│   ├── conftest.py             # 共享夹具与断言 helper (内存 SQLite/httpx 替身)
│   ├── test_analyze_basic.py       # binary/continuous/count/correlation (25)
│   ├── test_analyze_survival.py    # 生存分析 (9)
│   ├── test_analyze_multi_group.py # 多组比较 (14)
│   ├── test_analyze_regression.py  # logistic/linreg/ancova/cmh (34)
│   ├── test_analyze_mmrm.py        # 重复测量混合效应模型 (28)
│   ├── test_analyze_psm_iptw.py    # 倾向性评分匹配 / 逆概率加权 (56)
│   ├── test_sample_size_brief.py   # 样本量结论串清洗与正文注入 (52)
│   ├── test_chapter_writer_clean.py# 逐章写作正文净化与层级归一 (47)
│   ├── test_loop_checker_relevance.py # Loop 相关性/专科/研究类型评分 (34)
│   ├── test_paper_diagnosis_service.py # 论文诊断服务与降级契约 (23)
│   ├── test_template_outlines_guard.py # 统一大纲漂移守卫 (10)
│   ├── test_deliverable_qc_marker.py   # 交付物质检标记 (5)
│   ├── test_deliverable_header_spacing.py # 交付物标题间距 (3)
│   ├── test_user_llm_isolation.py # 维塔/用户级模型隔离/身份穿透/旧配置迁移 (43)
│   ├── test_hospital_admin_routes.py # 医院管理员路由权限 (13)
│   ├── test_auth_guards_payment.py   # 登录门禁/权限守卫/支付链路 (11)
│   ├── test_auth_user_kinds.py       # 三类用户注册与数据归属 (10)
│   ├── test_admin_hospital_routes.py # 系统管理员医院科室路由 (5)
│   ├── verify_h7_data_plan.py  # 数据管理/治理计划分流验证 (脚本)
│   ├── verify_h8_skills.py     # 技能装载验证 (脚本)
│   └── verify_h9_wiring.py     # 模块接线验证 (脚本)
│
├── skill_dev/                  # 技能开发工作区 (skills/tools/patches/upstream)
│
├── docs/                       # 项目文档 (含交付验收报告)
│
├── *.docx                      # 交付物参考模板 (方案/DMP/DCP/SAP/CSR)
│
└── data/                       # 运行时数据 (自动创建)
    ├── medag.db                # SQLite 数据库
    ├── settings.json           # 应用配置
    ├── mcp_servers.json        # MCP Server 配置
    ├── skills/                 # 已安装技能
    ├── uploads/                # 上传文件 (附件/研究数据/知识库文档)
    └── outputs/                # 生成文件
```

## API 接口

共 **138 条 HTTP 接口**（主应用 108 条 + 认证/会员/后台/医院 30 条），另有 1 条 WebSocket。

### 基础与对话

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/health` | 健康检查 |
| GET | `/api/v1/modules` | 模块列表 |
| POST | `/api/v1/chat` | AI 对话 (自动模块识别) |
| WS | `/api/v1/ws` | WebSocket 流式对话 |

### 文献与论文

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/literature/search` | 文献检索 |
| POST | `/api/v1/literature/resolve` | 文献元数据解析补全 |
| POST | `/api/v1/literature/dedup` | 文献去重 |
| POST | `/api/v1/paper/read` | 论文阅读 |
| POST | `/api/v1/paper/upload` | PDF 上传解析 |
| POST | `/api/v1/paper/compare` | 多论文对比 |

### 研究设计与生成

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/protocol/generate` | 研究方案生成 |
| POST | `/api/v1/sample-size/calculate` | 样本量计算 |
| POST | `/api/v1/proposal/write` | 标书撰写 |
| POST | `/api/v1/ecrf/design` | eCRF 设计 |
| POST | `/api/v1/data/manage` | 数据管理 |
| POST | `/api/v1/sap/generate` | SAP 生成 |
| POST | `/api/v1/csr/generate` | CSR 生成 |

### 研究数据与统计分析

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/projects/{id}/study-data/upload` | 上传研究数据 (CSV/Excel) |
| GET | `/api/v1/projects/{id}/study-data/status` | 数据集状态与结构探查 |
| POST | `/api/v1/projects/{id}/study-data/analyze` | 按 SAP 方法执行统计分析并出图 |

### 高级分析

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/grade/definitions` | GRADE 因素定义 |
| GET | `/api/v1/grade/assessments` | 评价列表 |
| POST | `/api/v1/grade/assessments` | 创建评价 |
| GET | `/api/v1/grade/assessments/{id}` | 评价详情 |
| PUT | `/api/v1/grade/assessments/{id}` | 更新评价 |
| DELETE | `/api/v1/grade/assessments/{id}` | 删除评价 |
| GET | `/api/v1/grade/sof-table` | 证据概要表 (SoF) |
| POST | `/api/v1/grade/calculate` | GRADE 分级计算 |
| POST | `/api/v1/meta-analysis/calculate` | Meta 分析计算 |
| GET | `/api/v1/meta-analysis` | 分析列表 |
| POST | `/api/v1/meta-analysis` | 创建分析 |
| GET | `/api/v1/meta-analysis/{id}` | 分析详情 |
| DELETE | `/api/v1/meta-analysis/{id}` | 删除分析 |

### 项目管理与仪表盘

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/projects` | 项目列表 |
| POST | `/api/v1/projects` | 创建项目 |
| GET | `/api/v1/projects/active` | 当前活跃项目 |
| GET | `/api/v1/projects/{id}` | 项目详情 |
| PUT | `/api/v1/projects/{id}` | 更新项目 |
| DELETE | `/api/v1/projects/{id}` | 删除项目 |
| POST | `/api/v1/projects/{id}/activate` | 激活项目 |
| GET | `/api/v1/dashboard` | 研究仪表盘数据 |
| GET | `/api/v1/dashboard/project/{id}` | 单项目仪表盘 |

### Loop 质量检查与自动完成

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/loop-check` | 交付物质量检查 (7维) |
| POST | `/api/v1/projects/{id}/auto-complete` | 项目自动完成 (8阶段+Loop) |
| GET | `/api/v1/projects/{id}/auto-complete/progress` | 自动完成进度查询 |
| GET | `/api/v1/loop-check/stages` | 获取自动完成阶段列表 |

### 交付物与导出

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/deliverables/{project_id}` | 项目交付物列表 |
| GET | `/api/v1/deliverables/{project_id}/download/{filename}` | 交付物下载 |
| POST | `/api/v1/export/docx` | 导出 Word 文档 |

### 附件、笔记与知识库

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/attachments/upload` | 上传附件 |
| POST | `/api/v1/attachments/screenshot` | 截图入库 |
| POST | `/api/v1/attachments/webpage` | 网页抓取入库 |
| GET | `/api/v1/attachments/workspace-files` | 工作区文件列表 |
| POST | `/api/v1/attachments/file-ref` | 文件引用入对话 |
| GET | `/api/v1/notes` | 笔记列表 |
| POST | `/api/v1/notes` | 创建笔记 |
| GET | `/api/v1/notes/{id}` | 笔记详情 |
| PUT | `/api/v1/notes/{id}` | 更新笔记 |
| DELETE | `/api/v1/notes/{id}` | 删除笔记 |
| POST | `/api/v1/notes/{id}/ref` | 笔记引用入对话 |
| GET | `/api/v1/knowledge-bases` | 知识库列表 |
| POST | `/api/v1/knowledge-bases` | 创建知识库 |
| DELETE | `/api/v1/knowledge-bases/{kb_id}` | 删除知识库 |
| GET | `/api/v1/knowledge-bases/{kb_id}/docs` | 文档列表 |
| POST | `/api/v1/knowledge-bases/{kb_id}/docs/upload` | 上传文档 |
| DELETE | `/api/v1/knowledge-bases/{kb_id}/docs/{doc_id}` | 删除文档 |
| POST | `/api/v1/knowledge-bases/{kb_id}/search` | 知识库检索 |
| POST | `/api/v1/knowledge-bases/{kb_id}/docs/{doc_id}/ref` | 文档引用入对话 |

### 模型与设置

> 下列 `/models*` 接口全部按当前登录用户隔离：列表含全员可用的内置维塔（置顶、不可改删）+ 本人私有模型；增删改/激活只作用于本人配置，传入他人 `config_uid` 会被拦截。

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/models` | 模型列表（维塔 + 本人模型，Key 脱敏） |
| POST | `/api/v1/models` | 添加本人模型 |
| PUT | `/api/v1/models/{id}` | 更新本人模型 |
| DELETE | `/api/v1/models/{id}` | 删除本人模型（维塔禁删） |
| POST | `/api/v1/models/{id}/activate` | 激活本人模型 |
| GET | `/api/v1/models/active` | 当前生效模型（无个人配置时为维塔） |
| GET | `/api/v1/settings` | 获取设置 |
| PUT | `/api/v1/settings` | 更新设置 |
| POST | `/api/v1/settings/test-llm` | 测试 LLM 连接 |

### 扩展管理

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/extensions/status` | 扩展总体状态 |
| GET | `/api/v1/extensions/skillhub/status` | SkillHub CLI 状态 |
| POST | `/api/v1/extensions/skillhub/install-cli` | 安装 SkillHub CLI |
| GET | `/api/v1/extensions/skills` | 技能列表 |
| POST | `/api/v1/extensions/skills/search` | 搜索技能 |
| POST | `/api/v1/extensions/skills/install` | 安装技能 |
| DELETE | `/api/v1/extensions/skills/{name}` | 卸载技能 |
| POST | `/api/v1/extensions/skills/reload` | 重新装载技能 |
| GET | `/api/v1/extensions/mcp` | MCP Server 列表 |
| POST | `/api/v1/extensions/mcp` | 添加 MCP Server |
| DELETE | `/api/v1/extensions/mcp/{name}` | 删除 MCP Server |
| POST | `/api/v1/extensions/mcp/{name}/toggle` | 启停 MCP Server |
| POST | `/api/v1/extensions/mcp/{name}/test` | 测试 MCP Server |
| POST | `/api/v1/extensions/mcp/{name}/start` | 启动 MCP Server |
| POST | `/api/v1/extensions/mcp/{name}/stop` | 停止 MCP Server |
| POST | `/api/v1/extensions/mcp/start-all` | 启动全部 MCP Server |
| GET | `/api/v1/extensions/mcp/status` | MCP 运行状态 |
| GET | `/api/v1/extensions/mcp/tools` | MCP 工具列表 |
| POST | `/api/v1/extensions/mcp/tools/call` | 调用 MCP 工具 |

### 会话管理

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/conversations` | 会话列表 |
| POST | `/api/v1/conversations` | 创建会话 |
| GET | `/api/v1/conversations/{id}/messages` | 会话消息 |
| PUT | `/api/v1/conversations/{id}` | 重命名会话 |
| DELETE | `/api/v1/conversations/{id}` | 删除会话 |
| POST | `/api/v1/conversations/{id}/ref` | 会话内容引用 |

### 认证与用户

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/auth/register` | 注册 |
| POST | `/api/v1/auth/login` | 登录 |
| POST | `/api/v1/auth/logout` | 登出 |
| GET | `/api/v1/auth/me` | 当前用户信息 |
| GET | `/api/v1/auth/session` | 会话校验 |
| POST | `/api/v1/auth/change-password` | 修改密码 |
| PUT | `/api/v1/auth/profile` | 更新资料 |

### 会员与订单

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/membership/plans` | 套餐列表 (月度/连续包月/包年) |
| POST | `/api/v1/membership/orders` | 创建订单 |
| POST | `/api/v1/membership/orders/pay` | 订单支付 |
| GET | `/api/v1/membership/orders` | 我的订单列表 |

### 管理员后台

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/admin/users` | 用户列表 |
| POST | `/api/v1/admin/users` | 创建用户 |
| PUT | `/api/v1/admin/users/{user_id}` | 更新用户 |
| DELETE | `/api/v1/admin/users/{user_id}` | 删除用户 |
| GET | `/api/v1/admin/hospitals` | 医院列表 |
| POST | `/api/v1/admin/hospitals` | 创建医院 |
| PUT | `/api/v1/admin/hospitals/{hospital_id}` | 更新医院 |
| GET | `/api/v1/admin/orders` | 全部订单 |
| GET | `/api/v1/admin/stats` | 平台统计 |
| GET | `/api/v1/admin/projects` | 全局项目查询 |

### 医院与科室管理

> 前 4 条科室与 5 条成员接口由本院医院管理员调用，仅限本院数据，越院操作返回 403；系统管理员通过上方 `/admin/hospitals` 维护医院。

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/hospital/departments` | 本院科室列表 |
| POST | `/api/v1/hospital/departments` | 新建科室 |
| PUT | `/api/v1/hospital/departments/{department_id}` | 更新科室 |
| DELETE | `/api/v1/hospital/departments/{department_id}` | 删除科室 |
| GET | `/api/v1/hospital/users` | 本院成员列表 |
| POST | `/api/v1/hospital/users` | 添加本院成员 |
| POST | `/api/v1/hospital/users/import-csv` | CSV 批量导入成员 |
| PUT | `/api/v1/hospital/users/{user_id}` | 更新本院成员 |
| DELETE | `/api/v1/hospital/users/{user_id}` | 移除本院成员 |

完整 API 文档: 启动后访问 `http://127.0.0.1:8765/docs`

## 设计特点

### 白 + 蓝浅色主题 UI
- 浅色主题 (主背景 `#f4f7fc`，面板/侧边栏 `#ffffff`，正文 `#16233a`)
- 蓝色系交互态 (悬停 `#eef4fe`，选中 `#e2ecfd`，描边 `#e3e9f4`)
- 左侧导航栏 (260px，图标+文字)
- 聊天交互界面 (AI 头像 + 消息气泡)，留白充分、层次分明
- 现代化动画 (模块切换、消息出现、loading)
- KaTeX 数学公式渲染 ($...$ 行内, $$...$$ 块级)
- SVG 可视化卡片 (森林图、漏斗图、仪表盘、Loop 报告、统计图表)

### Hook+Loop 核心引擎
- **Hook**: 事件驱动的任务感知，关键词匹配智能路由
- **Loop**: 感知 → 推理 → 决策 → 执行 → 反馈
- **LoopChecker**: 交付物生成后自动执行 7 维度质量检查
- **AutoComplete**: 项目级全流程自动生成 (8 阶段)，每阶段附带 Loop 检查
- 多 Agent 协作 (22 个专业模块)
- 智能模块路由 (根据用户问题自动识别)
- 项目上下文自动注入 LLM 提示词

### 章节化长文生成与统一大纲
- `template_outlines.py` 是全部交付物章节结构的**单一事实来源**：方案（观察性/RCT 两套）、SAP、CSR/RWE 报告、DMP/DCP、标书、数据源适用性评估等大纲集中注册于 `MODULE_OUTLINE` / `MODULE_OUTLINE_BY_TYPE`，按研究类型自动分流
- 长文走 `chapter_writer.generate_by_chapter` 逐章生成，生成后经 `align_section_ids`（章节 id 对齐标题章号白名单）、`fill_missing_subsections`（缺章补齐）、正文净化（剥离弱模型回吐的提示词上下文块、层级归一）收口
- 无 LLM 时由 `fallback_render` + 各模块分段知识库（`fallback_kb*.py`）按同一大纲降级渲染，两条链路章节结构一致
- 历史上各 service 私有维护的硬编码章节常量（累计约 130 条，已与大纲漂移）已全部删除；存活的字数闸门表（SAP/DMP/DCP）由 `test_template_outlines_guard.py` 强制与大纲保持一致，防止双轨维护复发

### 优雅降级
- 未配置个人模型 → 默认使用内置维塔大模型；维塔亦不可达时交付物走 fallback 知识库渲染
- 无 PostgreSQL → SQLite 自动创建
- 无 PyWebView → 浏览器自动打开
- 无 statsmodels → scipy 手动计算
- LLM 不可用时 LoopChecker 跳过 LLM 补充检查
- 无外部知识库时使用内置 fallback 知识库生成交付物

## 版本

- v1.3.0 (当前, 2026-09-17): 大模型体系升级为「内置维塔 + 用户级隔离」——内置维塔大模型（`builtin-vita`，专用 httpx 协议对接 `/clinical_trial`，免 Key、全员可用、不可删改，未配置个人模型时默认启用，主模型故障时兜底）；用户私有模型改存 `user_llm_models` 表按账号严格隔离，基于 ContextVar 的请求身份穿透（HTTP 中间件/WebSocket 绑定），跨用户查询与改删激活一律拒绝，故障转移候选仅限本人模型与维塔；启动时自动把旧版 `settings.json` 全局模型幂等迁移至管理员（沿用原 UUID/Key/活跃态）。用户体系扩展为系统/医院/个人三类，新增系统管理员医院管理（3 条）与医院管理员科室（4 条）、成员管理（5 条，含 CSV 批量导入、越院 403）接口，HTTP 接口增至 138 条。登录页品牌区替换为「九都佳德」Logo（`/assets` 静态挂载）。测试扩至 18 个文件 422 项全绿（新增模型隔离与迁移 43、医院管理员路由 13、登录门禁与支付 11、三类用户 10、系统管理员医院路由 5、Loop 相关性 34、论文诊断 23、交付物质控 8）
- v1.2.1: 修复模块编号 Agent 解析缺陷 —— R004~R016 十个编号此前因注册时写入大写键、查找时统一转小写而全部回退至 general 通用 Agent，现经 `register_agent` 统一入口注册，编号可正确绑定各自模块 Agent；同步前端侧边栏版本号显示。同期完成交付物写作链路加固：样本量结论串在方案/SAP/CSR 正文注入前统一清洗，杜绝提示词元指令与列表标记泄漏进交付物；`chapter_writer` 增加回吐上下文块剥离与章节层级归一；统一大纲收敛为 `template_outlines.py` 单一事实来源，删除 protocol/SAP/CSR/数据源评估中约 130 条零引用的私有硬编码章节常量，并以 109 项写作链路常驻测试（样本量注入 52、正文净化 47、大纲漂移守卫 10）锁定回归，全量测试 275 项全绿
- v1.2.0 (2026-09-03): 模块扩充至 21 个，HTTP 接口 119 条；新增统计分析引擎 (13 个方法族，覆盖 CMH/MMRM/PSM/IPTW)；新增研究数据上传解析与 CSR 数据实算出图；新增认证、注册、会员订单支付 (月度 168 / 连续包月 158 / 包年 1280) 与管理员后台，用户间数据隔离；自动完成流水线扩至 8 阶段并按研究类型动态分流 (eCRF↔数据源适用性评估、DMP↔DCP、CSR↔真实世界研究报告)；新增数据管理/治理计划与数据源适用性评估模块；UI 改版为白 + 蓝浅色主题
- v1.1.0 (2026-08-04): 新增多会话管理、多模型管理、项目管理、研究仪表盘；集成 KaTeX 数学公式渲染
- v1.0.0 (2026-08-03): 初始版本，10 个科研模块，Hook+Loop 核心引擎
