# -*- coding: utf-8 -*-
"""13 份文档的元数据配置：TMF 管理 SOP 1 份 + 角色交付物模板 12 份。"""

ROOT = r"D:\d\workBubddy_workspace\CRO\output\20261130-tmf-management-sop"

DOCS = [
    dict(
        slug="tmf-sop", folder="01-TMF-SOP",
        title="临床试验主文件（TMF）管理标准操作规程",
        kicker="CLINICAL OPERATIONS · TMF MANAGEMENT SOP",
        subtitle="规划 → 结构 → 权限 → 生成收集 → 归档 → QC → 缺失跟进 → 更正 → 审阅 → 完整性确认 → 归档移交",
        notes=[
            "本文件为临床试验主文件（Trial Master File, TMF）管理的标准操作规程，规定从 TMF 规划到试验结束归档移交全流程的角色、动作、交付物与质量门槛。",
            "TMF 须能证明试验按 GCP 与方案实施，文件须真实、完整、及时归档、可检索、可溯源；电子系统须符合 21 CFR Part 11 与现行 GCP 数据治理要求。",
            "本规程依据 ICH E6(R3) 第 5 节与现行《药物临床试验质量管理规范》；不构成法规解释或监管申报承诺。",
        ],
        theme="business-modern / clinical-tmf-management-sop", genre="tmf-sop",
    ),
    dict(
        slug="tmf-01-plan", folder="02-TMF-交付物/tmf-01-plan",
        title="TMF 管理与归档计划表",
        kicker="TMF DELIVERABLE · SPONSOR / PM / TMF MANAGER",
        subtitle="范围 · 参考模型 · 目录结构 · 归档时限 · 保存期限",
        notes=[
            "本表由 PM/TMF 管理员编制、申办方批准，作为 TMF 管理的顶层计划要点，口径引用不复制 TMF 计划全文。",
            "目录结构、归档时限、保存期限须与申办方 SOP 与法规一致；计划变更须登记版本与批准记录。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
    dict(
        slug="tmf-02-inventory", folder="02-TMF-交付物/tmf-02-inventory",
        title="TMF 文件清单与目录主表",
        kicker="TMF DELIVERABLE · TMF MANAGER",
        subtitle="区域 · 文件类型 · 期望文件 · 命名规则 · 状态",
        notes=[
            "本表由 TMF 管理员维护，逐项登记 TMF 应归档文件与期望状态，是对照检查与缺失识别的基准。",
            "清单须基于 TMF Reference Model 与项目实际；新增/停用文件类型须登记变更与生效日期。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
    dict(
        slug="tmf-03-access", folder="02-TMF-交付物/tmf-03-access",
        title="eTMF 系统权限与培训记录",
        kicker="TMF DELIVERABLE · TMF MANAGER / SYSTEM ADMIN",
        subtitle="账号 · 角色权限 · 最小授权 · 培训 · 定期复核 · 撤权",
        notes=[
            "本表由 TMF 管理员或系统管理员维护，登记 eTMF 账号、角色权限、培训与撤权情况。",
            "按最小必要授权，权限与职责匹配；离岗及时撤权，权限定期复核；不得共用账号。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
    dict(
        slug="tmf-04-generation", folder="02-TMF-交付物/tmf-04-generation",
        title="文件生成与移交登记表",
        kicker="TMF DELIVERABLE · CRC / CRA / 各职能",
        subtitle="文件来源 · 生成日期 · 责任人 · 移交对象 · 接收确认",
        notes=[
            "本表由文件产生角色登记，记录试验文件的生成与向 TMF 移交的过程，确保责任清晰、交接可追溯。",
            "文件生成即登记，移交须有接收确认；不得事后集中补录或倒签。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
    dict(
        slug="tmf-05-archive", folder="02-TMF-交付物/tmf-05-archive",
        title="文件归档登记与命名核对表",
        kicker="TMF DELIVERABLE · 文档管理员 / CRC",
        subtitle="文件名 · 版本 · 元数据 · 命名合规 · 归档位置 · 及时性",
        notes=[
            "本表由文档管理员/CRC 填写，逐份核对文件命名、版本、元数据与归档位置是否符合计划。",
            "归档须使用受控命名规则；元数据缺失或命名不合规不得判为已归档。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
    dict(
        slug="tmf-06-timeliness", folder="02-TMF-交付物/tmf-06-timeliness",
        title="文件归档及时性台账",
        kicker="TMF DELIVERABLE · TMF MANAGER",
        subtitle="应归 · 实归 · 及时率 · 超期 · 分层 · 升级",
        notes=[
            "本台账由 TMF 管理员维护，逐期登记文件归档及时性指标，支持审阅与 RBQM 决策。",
            "及时性须按文件类别与归档时限分层统计；口径引用 TMF 计划，本台账不自行改写。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
    dict(
        slug="tmf-07-qc", folder="02-TMF-交付物/tmf-07-qc",
        title="TMF 文件质量核查（QC）记录",
        kicker="TMF DELIVERABLE · QC / QA",
        subtitle="完整性 · 可读性 · 签署 · 元数据 · 版本 · 发现闭环",
        notes=[
            "本记录由独立 QC/QA 执行，逐项核查已归档文件是否满足质量要求并记录发现。",
            "QC 发现须登记责任人、时限与关闭证据；关键文件缺陷未关闭不得判为可放行。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
    dict(
        slug="tmf-08-missing", folder="02-TMF-交付物/tmf-08-missing",
        title="缺失文件跟进与关闭台账",
        kicker="TMF DELIVERABLE · TMF MANAGER / CRA",
        subtitle="期望文件 · 缺失原因 · 责任人 · 期限 · 状态 · 升级",
        notes=[
            "本台账由 TMF 管理员维护，逐条跟进缺失文件的补齐与关闭，CRA 督促中心提交。",
            "缺失文件须标注原因与预计补齐日期；长期缺失须升级并记录影响评估。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
    dict(
        slug="tmf-09-version", folder="02-TMF-交付物/tmf-09-version",
        title="文件更正与版本控制审批表",
        kicker="TMF DELIVERABLE · TMF MANAGER / 文档管理员",
        subtitle="原文件 · 更正原因 · 新旧版本 · 审批 · 旧版留存 · 留痕",
        notes=[
            "本表由 TMF 管理员填写，用于已归档文件的更正、替换与版本变更的受控审批。",
            "不得覆盖或删除原文件；更正须说明原因、保留旧版本与审批记录，审计轨迹不可删除。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
    dict(
        slug="tmf-10-review", folder="02-TMF-交付物/tmf-10-review",
        title="TMF 定期审阅报告",
        kicker="TMF DELIVERABLE · PM / QA / 申办方",
        subtitle="完整性 · 及时性 · 质量发现 · 缺失趋势 · 整改闭环",
        notes=[
            "本报告由 PM/QA 定期编制，汇总 TMF 完整性、及时性与质量发现，供申办方决策。",
            "审阅结论须有数据与证据支撑；整改项须入台账闭环，口径引用 TMF 计划与指标母版。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
    dict(
        slug="tmf-11-integrity", folder="02-TMF-交付物/tmf-11-integrity",
        title="试验结束 TMF 完整性确认表",
        kicker="TMF DELIVERABLE · 申办方 / PM / QA / TMF MANAGER",
        subtitle="缺件清零 · 签署齐全 · 版本受控 · 电子轨迹 · 放行判定",
        notes=[
            "本表由申办方、PM、QA、TMF 管理员共同确认，作为试验结束 TMF 完整性的受控放行记录。",
            "缺失文件未补齐、关键签署缺失、版本未受控不得判为完整；确认后进入归档移交。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
    dict(
        slug="tmf-12-handover", folder="02-TMF-交付物/tmf-12-handover",
        title="TMF 归档移交与保存登记单",
        kicker="TMF DELIVERABLE · 申办方 / TMF MANAGER",
        subtitle="移交范围 · 介质 · 校验 · 保存期限 · 存取控制 · 销毁审批",
        notes=[
            "本单由申办方/TMF 管理员填写，记录 TMF 向长期归档的移交、保存与销毁审批。",
            "保存期限按 GCP 与申办方要求；电子归档须保留可读性与校验信息，销毁须经审批并留痕。",
        ],
        theme="business-modern / clinical-tmf", genre="tmf-deliverable",
    ),
]
