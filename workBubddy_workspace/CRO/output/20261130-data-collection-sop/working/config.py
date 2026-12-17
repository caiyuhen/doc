# -*- coding: utf-8 -*-
"""13 份文档的元数据配置：数据采集 SOP 1 份 + 角色交付物模板 12 份。"""

ROOT = r"D:\d\workBubddy_workspace\CRO\output\20261130-data-collection-sop"

DOCS = [
    dict(
        slug="dc-sop", folder="01-DataCollection-SOP",
        title="临床试验数据采集标准操作规程",
        kicker="CLINICAL OPERATIONS · DATA COLLECTION SOP",
        subtitle="DMP → CRF/数据库 → 授权培训 → 源数据 → 录入 → 核查 → 质疑 → 编码 → SDV → 审核锁库",
        notes=[
            "本文件为临床试验数据采集（Data Collection）阶段的标准操作规程，规定从数据采集计划到数据库锁库全流程的角色、动作、交付物与质量门槛。",
            "每步交付物均有唯一名称与独立模板；角色只在授权范围内作业，数据须可溯源至源文件，交付物签署后进入 TMF。",
            "数据采集遵循 ALCOA+ 与现行 GCP 数据治理要求；本 SOP 不构成法规解释或监管申报承诺。",
        ],
        theme="business-modern / clinical-data-collection-sop", genre="dc-sop",
    ),
    dict(
        slug="dc-01-dmp", folder="02-DataCollection-交付物/dc-01-dmp",
        title="数据采集计划要点表",
        kicker="DATA COLLECTION DELIVERABLE · DM / SPONSOR",
        subtitle="采集范围 · 变量定义 · 核查规则 · 数据标准 · 职责",
        notes=[
            "本表由 DM 编制、申办方批准，作为数据采集阶段的顶层计划要点，口径引用不复制 DMP 全文。",
            "变量定义、核查规则、数据标准须与 eCRF 和数据库一致；计划变更须登记版本与批准记录。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
    dict(
        slug="dc-02-crf-design", folder="02-DataCollection-交付物/dc-02-crf-design",
        title="CRF/eCRF 设计审核表",
        kicker="DATA COLLECTION DELIVERABLE · DM / SPONSOR / PI",
        subtitle="字段 · 逻辑 · 释义 · 格式 · 版本受控",
        notes=[
            "本表由 DM 填写，用于 CRF/eCRF 设计与上线前的逐字段审核，确保字段、逻辑与释义与方案一致。",
            "上线后非方案变更不得修改 CRF；任何改版须经变更控制并保留旧版本。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
    dict(
        slug="dc-03-uat", folder="02-DataCollection-交付物/dc-03-uat",
        title="数据库 UAT 测试记录",
        kicker="DATA COLLECTION DELIVERABLE · DM / QC",
        subtitle="测试用例 · 逻辑核查 · 权限 · 导出 · 结果",
        notes=[
            "本记录由 DM 执行、独立 QC 复核，逐条记录数据库用户验收测试（UAT）用例与结果。",
            "数据库未经 UAT 通过不得启用；关键逻辑与权限测试失败须关闭后方可上线。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
    dict(
        slug="dc-04-authorization", folder="02-DataCollection-交付物/dc-04-authorization",
        title="系统用户授权与培训记录",
        kicker="DATA COLLECTION DELIVERABLE · DM / PM",
        subtitle="账号 · 角色权限 · 培训 · 最小授权 · 撤权",
        notes=[
            "本表由 DM 或 PM 维护，登记 EDC/IWRS 等系统用户授权、角色权限与培训完成情况。",
            "按最小必要授权，权限与角色匹配；人员离岗须及时撤权，权限定期复核。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
    dict(
        slug="dc-05-source-data", folder="02-DataCollection-交付物/dc-05-source-data",
        title="源数据采集与记录核查表",
        kicker="DATA COLLECTION DELIVERABLE · CRC / PI",
        subtitle="源文件 · 及时性 · 完整性 · 修改留痕 · 溯源",
        notes=[
            "本表由 CRC 自检、PI 复核，逐项核查源数据采集与记录是否满足 ALCOA+ 要求。",
            "源数据修改须留痕（修改人/时间/原因），不得覆盖或涂改；缺失不按「无」记录。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
    dict(
        slug="dc-06-entry", folder="02-DataCollection-交付物/dc-06-entry",
        title="eCRF 数据录入完成确认表",
        kicker="DATA COLLECTION DELIVERABLE · CRC / DM",
        subtitle="访视 · 录入时限 · 双人核对 · 关键变量 · 完成确认",
        notes=[
            "本表由 CRC 填写、DM 复核，确认各访视 eCRF 录入按时完成且与源文件一致。",
            "数据录入周期以方案/DMP 约定为准；关键变量须双人核对，录入错误须更正并留痕。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
    dict(
        slug="dc-07-cleaning", folder="02-DataCollection-交付物/dc-07-cleaning",
        title="数据核查执行记录",
        kicker="DATA COLLECTION DELIVERABLE · DM",
        subtitle="自动核查 · 人工核查 · 逻辑 · 缺失 · 趋势",
        notes=[
            "本记录由 DM 填写，逐项记录自动逻辑核查与人工核查的执行情况、发现与处理。",
            "核查规则须与 DMP 一致；核查发现须形成质疑或记录，不得静默改数。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
    dict(
        slug="dc-08-query", folder="02-DataCollection-交付物/dc-08-query",
        title="数据质疑管理与回复台账",
        kicker="DATA COLLECTION DELIVERABLE · DM / CRC / PI",
        subtitle="质疑编号 · 发出 · 回复 · 关闭 · 超期 · 升级",
        notes=[
            "本台账由 DM 维护，逐条登记质疑的发出、回复、关闭与超期升级，CRC/PI 按分工回复。",
            "质疑关闭须有明确依据；超期质疑须升级；不得为降低质疑率而关闭未解决质疑。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
    dict(
        slug="dc-09-coding", folder="02-DataCollection-交付物/dc-09-coding",
        title="医学编码核对表",
        kicker="DATA COLLECTION DELIVERABLE · CODER / DM",
        subtitle="术语 · 词典版本 · 编码 · 一致性 · 待定项",
        notes=[
            "本表由编码员填写、DM 复核，逐条记录不良事件、合并用药、疾病等医学术语的编码。",
            "须注明词典与版本；关键数据编码错误即判红；待定术语不得随意编码或留空。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
    dict(
        slug="dc-10-sdv", folder="02-DataCollection-交付物/dc-10-sdv",
        title="源数据核查（SDV）记录表",
        kicker="DATA COLLECTION DELIVERABLE · CRA",
        subtitle="关键变量 · 源文件比对 · 覆盖率 · 发现 · 关闭",
        notes=[
            "本表由 CRA 在监查访视时填写，记录源数据与 eCRF 的核查结果与发现。",
            "SDV 覆盖率按 RBQM 与 DMP 约定；关键数据 100% 核查；发现须登记并追踪关闭。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
    dict(
        slug="dc-11-lock", folder="02-DataCollection-交付物/dc-11-lock",
        title="数据审核与锁库确认表",
        kicker="DATA COLLECTION DELIVERABLE · SPONSOR / DM / STAT",
        subtitle="质疑清零 · 编码完成 · SDV 完成 · 签章 · 解锁控制",
        notes=[
            "本表由申办方、DM、统计师共同确认，作为数据库锁库放行的受控记录。",
            "质疑未清零、编码未完成、关键 SDV 未关闭不得锁库；锁库后解锁须审批并留痕。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
    dict(
        slug="dc-12-ledger", folder="02-DataCollection-交付物/dc-12-ledger",
        title="数据采集进度与质量台账",
        kicker="DATA COLLECTION DELIVERABLE · DM",
        subtitle="录入率 · 质疑 · 编码 · SDV · KRI · 分层",
        notes=[
            "本台账由 DM 维护，逐期登记数据采集进度与质量指标，支持月会与 RBQM 决策。",
            "指标口径引用《DM数据质量指标与月会分层报告清单》，本台账不自行改写口径。",
        ],
        theme="business-modern / clinical-data-collection", genre="dc-deliverable",
    ),
]
