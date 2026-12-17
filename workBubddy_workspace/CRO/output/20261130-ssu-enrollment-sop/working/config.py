# -*- coding: utf-8 -*-
"""18 份文档的元数据配置：SSU SOP + 入组 SOP 各 1 份，角色交付物模板各 8 份。"""

ROOT = r"D:\d\workBubddy_workspace\CRO\output\20261130-ssu-enrollment-sop"

DOCS = [
    # ============ SSU SOP ============
    dict(
        slug="ssu-sop", folder="01-SSU-SOP",
        title="SSU中心启动标准操作规程",
        kicker="CLINICAL OPERATIONS · STUDY START-UP SOP",
        subtitle="立项 → 伦理 → 合同 → 遗传办 → 启动前准备 → SIV → 启动确认",
        notes=[
            "本文件为 SSU（Study Start-Up）阶段的标准操作规程，规定中心启动全流程的角色、动作、交付物与质量门槛。",
            "每步交付物均有唯一名称与独立模板；角色只在授权范围内作业，交付物须签署后进入 TMF。",
            "未获伦理批件与合同签署，不得开展任何试验相关活动；本 SOP 不构成法规或申报承诺。",
        ],
        theme="business-modern / clinical-ssu-sop", genre="ssu-sop",
    ),
    dict(
        slug="ssu-01-feasibility", folder="02-SSU-交付物/ssu-01-feasibility",
        title="中心可行性调研表",
        kicker="SSU DELIVERABLE · CRA / SSU SPECIALIST",
        subtitle="中心筛选 · 病源评估 · 竞争试验 · 承接意向",
        notes=[
            "本表由 CRA 或 SSU 专员在中心筛选阶段填写，作为是否启动该中心的决策依据。",
            "所有估算须注明数据来源与统计区间；未经核实的口头信息标注「待核实」，不得写为事实。",
        ],
        theme="business-modern / clinical-ssu", genre="ssu-deliverable",
    ),
    dict(
        slug="ssu-02-institution-submission", folder="02-SSU-交付物/ssu-02-institution-submission",
        title="机构立项资料递交清单",
        kicker="SSU DELIVERABLE · SSU SPECIALIST",
        subtitle="逐件核对 · 版本一致 · 签章齐备 · 递交留痕",
        notes=[
            "本清单由 SSU 专员填写，逐件核对递交机构的立项资料，确保版本一致、签章齐备。",
            "每次递交须登记递交日期、接收人与回执编号；退回补正须记录补正内容与重新递交时间。",
        ],
        theme="business-modern / clinical-ssu", genre="ssu-deliverable",
    ),
    dict(
        slug="ssu-03-ethics-checklist", folder="02-SSU-交付物/ssu-03-ethics-checklist",
        title="伦理递交资料核对清单",
        kicker="SSU DELIVERABLE · SSU SPECIALIST / CRC",
        subtitle="伦理材料逐件核对 · 上会排期 · 意见回复追踪",
        notes=[
            "本清单由 SSU 专员或 CRC 填写，用于伦理递交前的资料核对与递交后的意见追踪。",
            "伦理批件未取得前不得开展试验相关活动；批件编号与有效期须如实登记。",
        ],
        theme="business-modern / clinical-ssu", genre="ssu-deliverable",
    ),
    dict(
        slug="ssu-04-contract-tracker", folder="02-SSU-交付物/ssu-04-contract-tracker",
        title="合同谈判与签署进度表",
        kicker="SSU DELIVERABLE · PM / LEGAL",
        subtitle="主合同 · CRC 协议 · 费用 · 法务审核 · 签署节点",
        notes=[
            "本表由 PM 或法务填写，跟踪主合同与 CRC 协议的谈判要点、费用确认与签署进度。",
            "合同未签署不得启动中心；每一轮修订须记录版本号、提出方与关闭日期。",
        ],
        theme="business-modern / clinical-ssu", genre="ssu-deliverable",
    ),
    dict(
        slug="ssu-05-genetic-resource", folder="02-SSU-交付物/ssu-05-genetic-resource",
        title="人类遗传资源申报材料清单",
        kicker="SSU DELIVERABLE · SSU SPECIALIST",
        subtitle="申报路径判定 · 承诺书 · 审批 · 备案留痕",
        notes=[
            "本清单由 SSU 专员填写，逐件核对人类遗传资源申报或备案材料。",
            "申报路径（审批／备案／不适用）须由申办方合规确认，本表不代为判定法规适用性。",
        ],
        theme="business-modern / clinical-ssu", genre="ssu-deliverable",
    ),
    dict(
        slug="ssu-06-prestart-checklist", folder="02-SSU-交付物/ssu-06-prestart-checklist",
        title="中心启动前准备核查表",
        kicker="SSU DELIVERABLE · CRA",
        subtitle="物资 · 药品 · 资质 · 系统账号 · 首款 · 检查减免",
        notes=[
            "本表由 CRA 在 SIV 前填写，核查启动前各项准备是否到位。",
            "任一项未完成须标注责任人与计划完成日；本表不替代 SIV 现场核查记录。",
        ],
        theme="business-modern / clinical-ssu", genre="ssu-deliverable",
    ),
    dict(
        slug="ssu-07-siv-checklist", folder="02-SSU-交付物/ssu-07-siv-checklist",
        title="启动访视(SIV)执行核查表",
        kicker="SSU DELIVERABLE · CRA",
        subtitle="启动会 · 设施 · 药品 · 授权 · 培训 · 遗留项",
        notes=[
            "本表由 CRA 在 SIV 当天填写，记录启动会执行、设施核查、人员授权与培训完成情况。",
            "遗留项须逐条登记责任人与关闭时限；本表与授权表、培训记录互为证据，不重复填写。",
        ],
        theme="business-modern / clinical-ssu", genre="ssu-deliverable",
    ),
    dict(
        slug="ssu-08-milestone-ledger", folder="02-SSU-交付物/ssu-08-milestone-ledger",
        title="SSU关键里程碑与文档交付台账",
        kicker="SSU DELIVERABLE · DOCUMENT CONTROLLER",
        subtitle="里程碑 · 交付物 · 版本 · 签署 · TMF 归档",
        notes=[
            "本台账由文档管理员维护，逐条登记 SSU 各里程碑交付物的编号、版本、签署与归档状态。",
            "交付物须与 SOP 第 4 节角色—交付物映射一一对应；未签署件不得判为已归档。",
        ],
        theme="business-modern / clinical-ssu", genre="ssu-deliverable",
    ),

    # ============ 入组 SOP ============
    dict(
        slug="enroll-sop", folder="03-Enrollment-SOP",
        title="受试者入组标准操作规程",
        kicker="CLINICAL OPERATIONS · ENROLLMENT SOP",
        subtitle="预筛 → 知情同意 → 筛选检查 → 入排判定 → 入组确认 → 随机化 → 基线",
        notes=[
            "本文件为受试者入组（Enrollment）阶段的标准操作规程，规定从预筛到入组确认全流程的角色、动作、交付物与质量门槛。",
            "每步交付物均有唯一名称与独立模板；知情同意须在任何试验相关操作前完成并签署。",
            "入排标准由 PI 最终判定；本 SOP 不构成医学判断或法规申报承诺。",
        ],
        theme="business-modern / clinical-enrollment-sop", genre="enrollment-sop",
    ),
    dict(
        slug="enroll-01-prescreen", folder="04-Enrollment-交付物/enroll-01-prescreen",
        title="受试者预筛登记表",
        kicker="ENROLLMENT DELIVERABLE · CRC / RECRUITER",
        subtitle="初筛 · 联系方式 · 初步符合性 · 预约",
        notes=[
            "本表由 CRC 或招募专员在预筛阶段填写，记录潜在受试者的基本信息与初步符合性。",
            "预筛信息不作为入排判定依据；最小必要原则收集个人信息，未签署 ICF 前不得采集试验数据。",
        ],
        theme="business-modern / clinical-enrollment", genre="enrollment-deliverable",
    ),
    dict(
        slug="enroll-02-icf", folder="04-Enrollment-交付物/enroll-02-icf",
        title="知情同意过程记录表",
        kicker="ENROLLMENT DELIVERABLE · PI / SUB-I",
        subtitle="版本 · 过程 · 答疑 · 签署 · 留存",
        notes=[
            "本表由 PI 或 Sub-I 填写，记录知情同意告知过程、受试者提问与签署情况。",
            "签署日期须早于任何试验相关操作；使用非当前版本 ICF 或补签须登记偏差并上报。",
        ],
        theme="business-modern / clinical-enrollment", genre="enrollment-deliverable",
    ),
    dict(
        slug="enroll-03-screening-check", folder="04-Enrollment-交付物/enroll-03-screening-check",
        title="筛选期检查执行核对表",
        kicker="ENROLLMENT DELIVERABLE · CRC",
        subtitle="检查项目 · 执行时点 · 窗口 · 结果回写",
        notes=[
            "本表由 CRC 填写，逐项核对筛选期检查是否按方案执行、结果是否回写。",
            "超窗口检查须标注并与 PI 确认是否可用；缺失结果不按「正常」处理。",
        ],
        theme="business-modern / clinical-enrollment", genre="enrollment-deliverable",
    ),
    dict(
        slug="enroll-04-eligibility", folder="04-Enrollment-交付物/enroll-04-eligibility",
        title="入排标准判定表",
        kicker="ENROLLMENT DELIVERABLE · PI",
        subtitle="入选标准 · 排除标准 · 逐条判定 · 最终结论",
        notes=[
            "本表由 PI 逐条判定入选与排除标准，并签署最终入组结论。",
            "每条标准须引用对应检查结果或源文件；判定「否」须写明具体依据，不得笼统写「不符合」。",
        ],
        theme="business-modern / clinical-enrollment", genre="enrollment-deliverable",
    ),
    dict(
        slug="enroll-08-monitor-check", folder="04-Enrollment-交付物/enroll-08-monitor-check",
        title="入组资格监查核查表",
        kicker="ENROLLMENT DELIVERABLE · CRA",
        subtitle="源文件核查 · ICF 时序 · 入排复核 · 偏离",
        notes=[
            "本表由 CRA 在入组后 SDV 时填写，核查知情同意时序、入排标准与源文件一致性。",
            "发现入排不符或 ICF 时序倒置须当日升级并登记方案偏离；本表不替代监查报告。",
        ],
        theme="business-modern / clinical-enrollment", genre="enrollment-deliverable",
    ),
    dict(
        slug="enroll-06-randomization", folder="04-Enrollment-交付物/enroll-06-randomization",
        title="随机化申请与确认表",
        kicker="ENROLLMENT DELIVERABLE · SPONSOR / STATISTICIAN",
        subtitle="分层因素 · 申请 · 系统回执 · 盲态保持",
        notes=[
            "本表由申办方或统计师填写，记录随机化申请、分层因素与系统回执。",
            "随机化须在入排判定通过后执行；盲态项目须记录非盲角色隔离，计划外揭盲须评估并上报。",
        ],
        theme="business-modern / clinical-enrollment", genre="enrollment-deliverable",
    ),
    dict(
        slug="enroll-07-baseline-data", folder="04-Enrollment-交付物/enroll-07-baseline-data",
        title="入组关键数据核查表",
        kicker="ENROLLMENT DELIVERABLE · DM",
        subtitle="关键变量 · 时序逻辑 · 缺失 · 质疑",
        notes=[
            "本表由 DM 在入组数据录入后填写，核查关键变量的完整性与时序逻辑。",
            "关键数据（入排、ICF 时间、随机化、基线终点）错误即判红并升级；缺失不按「无」处理。",
        ],
        theme="business-modern / clinical-enrollment", genre="enrollment-deliverable",
    ),
    dict(
        slug="enroll-09-enrollment-ledger", folder="04-Enrollment-交付物/enroll-09-enrollment-ledger",
        title="入组进度与筛选失败台账",
        kicker="ENROLLMENT DELIVERABLE · CRA",
        subtitle="入组进度 · 筛选失败 · 脱落 · 中心分层",
        notes=[
            "本台账由 CRA 维护，逐条登记受试者入组进度、筛选失败原因与脱落情况。",
            "筛选失败须记录具体原因代码；受试者维度使用筛选号，不登记可识别个人信息。",
        ],
        theme="business-modern / clinical-enrollment", genre="enrollment-deliverable",
    ),
]
