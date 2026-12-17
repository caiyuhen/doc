/* ============================================================
   Mock 数据（续）· 随访/队列/制剂/元数据/资产/工厂/交易/治理/合规
   由 index.html 在 mock.js 之后加载，挂载到同一 MOCK
   ============================================================ */

/* ---------- 随访管理 ----------
   52 条计划：待处理 16 / 逾期 16（对齐驾驶舱待办）/ 已完成 20
   全部 pid 均指向 MOCK.patients 真实患者，患者姓名与患者表一致 */
MOCK.followups = [
  /* —— 待处理（16） —— */
  {id:'FU-20260921-01',patient:'张伯安',pid:'P-LH-0000137',type:'医护门诊',planDate:'2026-09-21',status:'待处理',items:['证候积分','QLQ-C30','体格检查'],doc:'王琳'},
  {id:'FU-20260921-02',patient:'王秀兰',pid:'P-LH-0000208',type:'App 自报',planDate:'2026-09-21',status:'待处理',items:['PRO 症状','疼痛 NRS','用药依从'],doc:'系统推送'},
  {id:'FU-20260922-01',patient:'陈**',pid:'P-LH-0000405',type:'医护门诊',planDate:'2026-09-22',status:'待处理',items:['证候积分','影像复核','体格检查'],doc:'陈智伟'},
  {id:'FU-20260922-02',patient:'孙**',pid:'P-LH-0000431',type:'量表评定',planDate:'2026-09-22',status:'待处理',items:['证候积分','QLQ-C30'],doc:'周芸'},
  {id:'FU-20260923-01',patient:'黄**',pid:'P-LH-0000407',type:'医护门诊',planDate:'2026-09-23',status:'待处理',items:['证候积分','CT 复查'],doc:'李和根'},
  {id:'FU-20260924-01',patient:'徐**',pid:'P-LH-0000410',type:'App 自报',planDate:'2026-09-24',status:'待处理',items:['PRO 症状','咳嗽症状评估'],doc:'系统推送'},
  {id:'FU-20260925-01',patient:'马**',pid:'P-LH-0000438',type:'量表评定',planDate:'2026-09-25',status:'待处理',items:['QLQ-C30','证候积分'],doc:'周芸'},
  {id:'FU-20260928-01',patient:'徐**',pid:'P-LH-0000430',type:'App 自报',planDate:'2026-09-28',status:'待处理',items:['PRO 症状','用药依从'],doc:'系统推送'},
  {id:'FU-20260926-01',patient:'何**',pid:'P-LH-0000436',type:'医护门诊',planDate:'2026-09-26',status:'待处理',items:['证候积分','胸部 CT 复查'],doc:'王琳'},
  {id:'FU-20260927-01',patient:'朱**',pid:'P-LH-0000413',type:'App 自报',planDate:'2026-09-27',status:'待处理',items:['PRO 症状','用药依从'],doc:'系统推送'},
  {id:'FU-20260929-01',patient:'黄**',pid:'P-LH-0000447',type:'医护门诊',planDate:'2026-09-29',status:'待处理',items:['证候积分','肝脏超声','CA15-3 复查'],doc:'陈智伟'},
  {id:'FU-20260930-01',patient:'刘**',pid:'P-LH-0000444',type:'量表评定',planDate:'2026-09-30',status:'待处理',items:['证候积分','QLQ-C30'],doc:'周芸'},
  {id:'FU-20261008-01',patient:'朱**',pid:'P-LH-0000433',type:'App 自报',planDate:'2026-10-08',status:'待处理',items:['PRO 症状','用药依从'],doc:'系统推送'},
  {id:'FU-20261009-01',patient:'林**',pid:'P-LH-0000415',type:'医护门诊',planDate:'2026-10-09',status:'待处理',items:['证候积分','CEA / CA19-9 复查','胸腹盆 CT'],doc:'王琳'},
  {id:'FU-20261012-01',patient:'李**',pid:'P-LH-0000442',type:'医护门诊',planDate:'2026-10-12',status:'待处理',items:['CA15-3 复查','双侧乳腺超声','证候积分'],doc:'陈智伟'},
  {id:'FU-20261014-01',patient:'郭**',pid:'P-LH-0000417',type:'医护门诊',planDate:'2026-10-14',status:'待处理',items:['AFP 复查','腹部超声','证候积分'],doc:'李和根'},
  /* —— 逾期（16） —— */
  {id:'FU-20260911-01',patient:'孙**',pid:'P-LH-0000411',type:'医护门诊',planDate:'2026-09-11',status:'逾期',items:['证候积分','CEA 复查'],doc:'王琳'},
  {id:'FU-20260908-01',patient:'张**',pid:'P-LH-0000420',type:'App 自报',planDate:'2026-09-08',status:'逾期',items:['PRO 症状'],doc:'系统推送'},
  {id:'FU-20260914-01',patient:'罗**',pid:'P-LH-0000419',type:'医护门诊',planDate:'2026-09-14',status:'逾期',items:['证候积分','CT 复查','骨扫描'],doc:'李和根'},
  {id:'FU-20260913-01',patient:'赵**',pid:'P-LH-0000423',type:'量表评定',planDate:'2026-09-13',status:'逾期',items:['QLQ-C30','证候积分'],doc:'周芸'},
  {id:'FU-20260909-01',patient:'周**',pid:'P-LH-0000428',type:'App 自报',planDate:'2026-09-09',status:'逾期',items:['PRO 症状','疼痛 NRS'],doc:'系统推送'},
  {id:'FU-20260916-01',patient:'林**',pid:'P-LH-0000435',type:'医护门诊',planDate:'2026-09-16',status:'逾期',items:['证候积分','体格检查'],doc:'王琳'},
  {id:'FU-20260905-01',patient:'郭**',pid:'P-LH-0000437',type:'可穿戴回顾',planDate:'2026-09-05',status:'逾期',items:['心率','血氧','日均步数'],doc:'自动采集'},
  {id:'FU-20260917-01',patient:'赵**',pid:'P-LH-0000443',type:'量表评定',planDate:'2026-09-17',status:'逾期',items:['证候积分','QLQ-C30'],doc:'周芸'},
  {id:'FU-20260906-01',patient:'李**',pid:'P-LH-0000422',type:'医护门诊',planDate:'2026-09-06',status:'逾期',items:['证候积分','CT 复查'],doc:'李和根'},
  {id:'FU-20260910-06',patient:'黄**',pid:'P-LH-0000427',type:'App 自报',planDate:'2026-09-10',status:'逾期',items:['PRO 症状','气促评估'],doc:'系统推送'},
  {id:'FU-20260912-01',patient:'杨**',pid:'P-LH-0000446',type:'医护门诊',planDate:'2026-09-12',status:'逾期',items:['证候积分','AFP 复查','腹部超声'],doc:'李和根'},
  {id:'FU-20260904-02',patient:'吴**',pid:'P-LH-0000429',type:'可穿戴回顾',planDate:'2026-09-04',status:'逾期',items:['心率','血氧','日均步数'],doc:'自动采集'},
  {id:'FU-20260901-02',patient:'张**',pid:'P-LH-0000440',type:'量表评定',planDate:'2026-09-01',status:'逾期',items:['证候积分','QLQ-C30','NRS 2002 复评'],doc:'周芸'},
  {id:'FU-20260901-03',patient:'赵**',pid:'P-LH-0000423',type:'医护门诊',planDate:'2026-09-01',status:'逾期',items:['AFP 复查','腹部超声','证候积分'],doc:'李和根'},
  {id:'FU-20260902-02',patient:'刘**',pid:'P-LH-0000424',type:'App 自报',planDate:'2026-09-02',status:'逾期',items:['PRO 症状','用药依从'],doc:'系统推送'},
  {id:'FU-20260903-02',patient:'杨**',pid:'P-LH-0000426',type:'医护门诊',planDate:'2026-09-03',status:'逾期',items:['证候积分','胸腹部 CT','营养评估'],doc:'王琳'},
  /* —— 已完成（20） —— */
  {id:'FU-20260920-05',patient:'李建国',pid:'P-LH-0000315',type:'量表评定',planDate:'2026-09-20',status:'已完成',items:['证候积分','QLQ-C30'],doc:'周芸'},
  {id:'FU-20260919-08',patient:'刘**',pid:'P-LH-0000404',type:'医护门诊',planDate:'2026-09-19',status:'已完成',items:['证候积分','影像复核'],doc:'李和根'},
  {id:'FU-20260915-11',patient:'周**',pid:'P-LH-0000408',type:'可穿戴回顾',planDate:'2026-09-15',status:'已完成',items:['心率','血氧','日均步数'],doc:'自动采集'},
  {id:'FU-20260918-03',patient:'杨**',pid:'P-LH-0000406',type:'医护门诊',planDate:'2026-09-18',status:'已完成',items:['证候积分','体格检查'],doc:'王琳'},
  {id:'FU-20260910-04',patient:'吴**',pid:'P-LH-0000409',type:'App 自报',planDate:'2026-09-10',status:'已完成',items:['PRO 症状','用药依从'],doc:'系统推送'},
  {id:'FU-20260907-02',patient:'高**',pid:'P-LH-0000414',type:'量表评定',planDate:'2026-09-07',status:'已完成',items:['证候积分','QLQ-C30'],doc:'周芸'},
  {id:'FU-20260903-06',patient:'何**',pid:'P-LH-0000416',type:'医护门诊',planDate:'2026-09-03',status:'已完成',items:['证候积分','胃镜复查','CEA 复查'],doc:'李和根'},
  {id:'FU-20260901-09',patient:'马**',pid:'P-LH-0000418',type:'App 自报',planDate:'2026-09-01',status:'已完成',items:['PRO 症状','疼痛 NRS'],doc:'系统推送'},
  {id:'FU-20260828-02',patient:'王**',pid:'P-LH-0000421',type:'可穿戴回顾',planDate:'2026-08-28',status:'已完成',items:['心率','血氧','日均步数'],doc:'自动采集'},
  {id:'FU-20260825-07',patient:'陈**',pid:'P-LH-0000425',type:'医护门诊',planDate:'2026-08-25',status:'已完成',items:['证候积分','乳腺超声','钼靶复查'],doc:'陈智伟'},
  {id:'FU-20260820-03',patient:'胡**',pid:'P-LH-0000432',type:'量表评定',planDate:'2026-08-20',status:'已完成',items:['证候积分','QLQ-C30'],doc:'周芸'},
  {id:'FU-20260815-05',patient:'孙**',pid:'P-LH-0000431',type:'App 自报',planDate:'2026-08-15',status:'已完成',items:['PRO 症状','用药依从'],doc:'系统推送'},
  {id:'FU-20260806-02',patient:'周**',pid:'P-LH-0000448',type:'量表评定',planDate:'2026-08-06',status:'已完成',items:['证候积分','QLQ-C30'],doc:'周芸'},
  {id:'FU-20260810-03',patient:'陈**',pid:'P-LH-0000445',type:'App 自报',planDate:'2026-08-10',status:'已完成',items:['PRO 症状','用药依从'],doc:'系统推送'},
  {id:'FU-20260818-07',patient:'罗**',pid:'P-LH-0000439',type:'医护门诊',planDate:'2026-08-18',status:'已完成',items:['证候积分','体格检查'],doc:'王琳'},
  {id:'FU-20260822-04',patient:'王**',pid:'P-LH-0000441',type:'可穿戴回顾',planDate:'2026-08-22',status:'已完成',items:['心率','血氧','日均步数'],doc:'自动采集'},
  {id:'FU-20260828-03',patient:'杨**',pid:'P-LH-0000446',type:'App 自报',planDate:'2026-08-28',status:'已完成',items:['PRO 症状','用药依从'],doc:'系统推送'},
  {id:'FU-20260830-02',patient:'黄**',pid:'P-LH-0000407',type:'App 自报',planDate:'2026-08-30',status:'已完成',items:['PRO 症状','用药依从'],doc:'系统推送'},
  {id:'FU-20260902-03',patient:'何**',pid:'P-LH-0000436',type:'医护门诊',planDate:'2026-09-02',status:'已完成',items:['证候积分','CEA 复查','胸腹盆 CT'],doc:'王琳'},
  {id:'FU-20260904-03',patient:'孙**',pid:'P-LH-0000411',type:'医护门诊',planDate:'2026-09-04',status:'已完成',items:['证候积分','CEA 复查','体格检查'],doc:'王琳'}
];
MOCK.fuWarnings = [
  /* 待处置（6，对齐驾驶舱“6 例复发/转移预警”） */
  {id:'W-1043',pid:'P-LH-0000407',patient:'黄**',level:'高',signal:'肺癌Ⅳ期：胸部 CT 新发多发结节，考虑骨转移进展',time:'2026-09-20',status:'待处置'},
  {id:'W-1041',pid:'P-LH-0000411',patient:'孙**',level:'高',signal:'随访逾期 10 天 + CEA 升至 32.6，既往肝转移',time:'2026-09-21',status:'待处置'},
  {id:'W-1044',pid:'P-LH-0000422',patient:'李**',level:'高',signal:'肺癌ⅢA：连续 2 次随访未到院，电话与社区协查均失联，失访风险',time:'2026-09-19',status:'待处置'},
  {id:'W-1045',pid:'P-LH-0000446',patient:'杨**',level:'高',signal:'肝癌ⅢB：AFP 升至 412，腹部超声提示新发占位，随访逾期 9 天',time:'2026-09-20',status:'待处置'},
  {id:'W-1050',pid:'P-LH-0000426',patient:'杨**',level:'高',signal:'胃癌Ⅳ：CA19-9 升至 386，CT 示腹膜后淋巴结增大、腹水增多，营养评估 BMI 17.2',time:'2026-05-03',status:'待处置'},
  {id:'W-1051',pid:'P-LH-0000419',patient:'罗**',level:'高',signal:'乳腺癌Ⅳ：骨扫描新发 L3/L4 浓聚，碱性磷酸酶 286，考虑骨转移进展',time:'2026-09-19',status:'待处置'},
  /* 观察中（8） */
  {id:'W-1040',pid:'P-LH-0000423',patient:'赵**',level:'中',signal:'AFP 连续 2 次升高（42→68），影像待排',time:'2026-09-18',status:'观察中'},
  {id:'W-1038',pid:'P-LH-0000442',patient:'李**',level:'中',signal:'乳腺癌：CA15-3 升至 95，对侧乳腺结节待排',time:'2026-09-14',status:'观察中'},
  {id:'W-1036',pid:'P-LH-0000415',patient:'林**',level:'中',signal:'可穿戴静息心率连续 5 天 > 105 次/分',time:'2026-09-12',status:'观察中'},
  {id:'W-1035',pid:'P-LH-0000440',patient:'张**',level:'低',signal:'体重 30 天下降 3.2 kg，NRS 2002 筛查阳性',time:'2026-09-09',status:'观察中'},
  {id:'W-1046',pid:'P-LH-0000427',patient:'黄**',level:'中',signal:'肺癌ⅢB：PRO 气促评分 2→5 分，可穿戴静息血氧最低 89%',time:'2026-09-17',status:'观察中'},
  {id:'W-1047',pid:'P-LH-0000447',patient:'黄**',level:'中',signal:'乳腺癌Ⅳ：CA15-3 波动（78→92），肝转移灶影像稳定，继续观察',time:'2026-09-16',status:'观察中'},
  {id:'W-1052',pid:'P-LH-0000415',patient:'林**',level:'中',signal:'结直肠癌ⅢA：CA19-9 轻度升高（28→46），CEA 正常，下次影像复评',time:'2026-09-15',status:'观察中'},
  {id:'W-1053',pid:'P-LH-0000408',patient:'周**',level:'低',signal:'App 自报术侧上肢酸胀，臂围较对侧 +1.5cm，淋巴水肿筛查阳性，指导功能锻炼',time:'2026-09-13',status:'观察中'},
  /* 已处置（10） */
  {id:'W-1042',pid:'P-LH-0000208',patient:'王秀兰',level:'高',signal:'CEA 连续 3 次升高（3.1→5.8→8.9）',time:'2026-08-20',status:'已处置'},
  {id:'W-1039',pid:'P-LH-0000428',patient:'周**',level:'中',signal:'PRO 报告疼痛 NRS 6 分',time:'2026-09-16',status:'已处置'},
  {id:'W-1037',pid:'P-LH-0000424',patient:'刘**',level:'低',signal:'App 自报睡眠质量下降，PSQI 8 分',time:'2026-09-08',status:'已处置'},
  {id:'W-1034',pid:'P-LH-0000417',patient:'郭**',level:'中',signal:'肝癌：AFP 较前升高，腹部超声提示肝硬化结节增大',time:'2026-09-05',status:'已处置'},
  {id:'W-1033',pid:'P-LH-0000426',patient:'杨**',level:'低',signal:'PRO 乏力 NRS 4 分，中医辨证调整后随访',time:'2026-08-28',status:'已处置'},
  {id:'W-1032',pid:'P-LH-0000433',patient:'朱**',level:'低',signal:'化疗后白细胞 3.1×10⁹/L，方药随证加减',time:'2026-08-22',status:'已处置'},
  {id:'W-1048',pid:'P-LH-0000413',patient:'朱**',level:'低',signal:'App 自报潮热盗汗加重、睡眠差，养阴清热方调整 2 周后缓解',time:'2026-09-02',status:'已处置'},
  {id:'W-1049',pid:'P-LH-0000429',patient:'吴**',level:'中',signal:'PRO 腹胀纳差加重，证候积分 9→13，健脾化湿方加减后回落',time:'2026-08-30',status:'已处置'},
  {id:'W-1054',pid:'P-LH-0000433',patient:'朱**',level:'低',signal:'App 自报反酸烧心明显，左金丸随证加减 2 周后缓解',time:'2026-09-06',status:'已处置'},
  {id:'W-1055',pid:'P-LH-0000406',patient:'杨**',level:'低',signal:'化疗后血红蛋白 92 g/L，益气养血方联合铁剂 4 周后升至 118',time:'2026-08-25',status:'已处置'}
];
MOCK.fuAdherence = {rate:87.2, appActive:72, onTime:80, channels:[
  {label:'医护门诊',value:33,color:'#6B9080'},{label:'App 自报',value:31,color:'#C2A36B'},
  {label:'量表评定',value:18,color:'#5F8299'},{label:'穿戴/检验',value:12,color:'#8AA39B'},{label:'预警触发',value:6,color:'#BC7F6E'}
]};

/* ---------- 科研队列 ----------
   22 个队列：2026 年新建 16 个（C-010/C-015~C-029）
   fuM/fuLoss/points 为队列概况的随访口径，缺省回落 14.2 月 / 6.8% / 3·6·12·18 月 */
MOCK.cohorts = [
  {id:'C-029',name:'五癌种 舌脉象 AI 识别 中西医随访 RWS 队列',n:3200,cancer:'多癌种',owner:'周芸',status:'登记中',created:'2026-09-15',exports:0,k:6,qualified:false,fuM:2.2,fuLoss:4.1,points:'3 / 6 / 12 月'},
  {id:'C-028',name:'乳腺癌围手术期 睡眠障碍 安神方干预队列',n:480,cancer:'乳腺癌',owner:'王琳',status:'进行中',created:'2026-08-28',exports:0,k:6,qualified:false,fuM:4.4,fuLoss:4.9,points:'3 / 6 月'},
  {id:'C-027',name:'晚期结直肠癌 化疗维持 益气扶正队列',n:760,cancer:'结直肠癌',owner:'赵敏',status:'进行中',created:'2026-07-25',exports:2,k:7,qualified:true,fuM:7.6,fuLoss:8.8,points:'3 / 6 / 12 月'},
  {id:'C-026',name:'肝癌术后复发 健脾解毒方 抗复发队列',n:620,cancer:'肝癌',owner:'李和根',status:'进行中',created:'2026-05-30',exports:1,k:7,qualified:true,fuM:10.4,fuLoss:7.6,points:'3 / 6 / 12 / 24 月'},
  {id:'C-025',name:'五癌种 癌因性疲乏 八段锦运动干预队列',n:840,cancer:'多癌种',owner:'王琳',status:'审查中',created:'2026-09-10',exports:0,k:5,qualified:false,fuM:3.8,fuLoss:5.8,points:'3 / 6 月'},
  {id:'C-024',name:'乳腺癌化疗后 气血亏虚 益气养血膏队列',n:720,cancer:'乳腺癌',owner:'赵敏',status:'进行中',created:'2026-07-18',exports:1,k:6,qualified:true,fuM:8.2,fuLoss:4.6},
  {id:'C-023',name:'结直肠癌肝转移 局部治疗 中西医整合队列',n:960,cancer:'结直肠癌',owner:'王琳',status:'进行中',created:'2026-08-22',exports:1,k:7,qualified:true,fuM:6.8,fuLoss:7.2,points:'3 / 6 / 12 月'},
  {id:'C-022',name:'肺癌化疗 周围神经病变 中药足浴干预队列',n:360,cancer:'肺癌',owner:'周芸',status:'登记中',created:'2026-09-08',exports:0,k:5,qualified:false,fuM:2.4,fuLoss:3.2,points:'3 / 6 月'},
  {id:'C-021',name:'结直肠癌 围化疗期 证候积分 PRO 队列',n:520,cancer:'结直肠癌',owner:'周芸',status:'登记中',created:'2026-09-02',exports:0,k:6,qualified:false,fuM:3.6,fuLoss:4.2,points:'3 / 6 / 12 月'},
  {id:'C-020',name:'胃癌术后 中医早期干预 康复队列',n:410,cancer:'胃癌',owner:'王琳',status:'审查中',created:'2026-08-18',exports:0,k:7,qualified:false,fuM:8.4,fuLoss:5.6},
  {id:'C-019',name:'肺癌化疗后 骨髓抑制 膏方干预队列',n:640,cancer:'肺癌',owner:'赵敏',status:'进行中',created:'2026-07-06',exports:1,k:7,qualified:true,fuM:9.1,fuLoss:6.1},
  {id:'C-018',name:'五癌种 名老中医扶正治癌经验队列',n:2280,cancer:'多癌种',owner:'李和根',status:'进行中',created:'2026-05-26',exports:2,k:8,qualified:true,fuM:22.6,fuLoss:7.4,points:'6 / 12 / 24 / 36 月'},
  {id:'C-017',name:'肝癌靶向 中医维持 全程管理队列',n:590,cancer:'肝癌',owner:'王琳',status:'进行中',created:'2026-03-15',exports:1,k:6,qualified:true,fuM:11.8,fuLoss:8.2},
  {id:'C-016',name:'乳腺癌术后 气阴两虚 康复随访队列',n:880,cancer:'乳腺癌',owner:'赵敏',status:'进行中',created:'2026-02-09',exports:4,k:8,qualified:true,fuM:15.2,fuLoss:4.8},
  {id:'C-015',name:'三癌种 跨院联邦 中西医整合队列',n:5860,cancer:'多癌种',owner:'赵敏',status:'进行中',created:'2026-06-01',exports:4,k:'联邦',qualified:true,fuM:12.6,fuLoss:5.2},
  {id:'C-014',name:'肺癌ⅢA期 气阴两虚 化疗+肺岩宁队列',n:1260,cancer:'肺癌',owner:'赵敏',status:'正常',created:'2025-09-12',exports:4,k:8,qualified:true},
  {id:'C-013',name:'结直肠癌术后 脾虚痰湿 辅助化疗队列',n:2140,cancer:'结直肠癌',owner:'赵敏',status:'正常',created:'2025-07-30',exports:4,k:7,qualified:true,fuM:18.4,fuLoss:6.2,points:'6 / 12 / 24 / 36 月'},
  {id:'C-012',name:'晚期胃癌 气血亏虚 二线治疗队列',n:680,cancer:'胃癌',owner:'王琳',status:'正常',created:'2025-11-05',exports:1,k:6,qualified:true,fuM:10.2,fuLoss:9.4},
  {id:'C-011',name:'肺癌 阴虚内热 EGFR-TKI 队列',n:1520,cancer:'肺癌',owner:'赵敏',status:'正常',created:'2025-06-18',exports:3,k:9,qualified:true,fuM:16.8,fuLoss:5.8,points:'3 / 6 / 12 / 24 月'},
  {id:'C-010',name:'肝癌 痰瘀互结 介入+中医队列',n:430,cancer:'肝癌',owner:'李和根',status:'审查中',created:'2026-04-22',exports:0,k:5,qualified:false,fuM:7.8,fuLoss:11.2},
  {id:'C-009',name:'乳腺癌 脾肾两虚 内分泌治疗队列',n:1980,cancer:'乳腺癌',owner:'赵敏',status:'正常',created:'2025-03-14',exports:3,k:8,qualified:true,fuM:26.4,fuLoss:4.6,points:'12 / 24 / 36 月'},
  {id:'C-008',name:'肺癌 老年(≥65) 扶正治癌队列',n:760,cancer:'肺癌',owner:'王琳',status:'正常',created:'2025-01-20',exports:1,k:7,qualified:true,fuM:20.2,fuLoss:8.6}
];
MOCK.cohortOptions = {
  cancer:['肺癌','结直肠癌','胃癌','乳腺癌','肝癌','多癌种'],
  stage:['Ⅰ','Ⅱ','ⅢA','ⅢB','Ⅳ'],
  syndrome:['气阴两虚证','脾虚痰湿证','阴虚内热证','脾肾两虚证','痰瘀互结证','气血亏虚证'],
  therapy:['AP 化疗','mFOLFOX6','SOX','EGFR-TKI','介入治疗','内分泌治疗','射频消融','肺岩宁','健脾方','益气养血方','养阴清肺方','健脾补肾方','中药足浴','八段锦运动','名老中医经验方'],
  marker:['CEA','AFP','CA15-3','CA19-9','EGFR','KRAS','HER2','BRCA','VEGF'],
  followup:['在管 ≥ 6 月','在管 ≥ 12 月','在管 ≥ 24 月','含 PRO','含 QLQ-C30','含证候积分','含影像时点','含可穿戴体征','含复发/转移事件','含中医方药时点']
};
MOCK.exports = [
  {id:'EX-2026-044',cohort:'C-027',format:'OMOP CSV',n:758,applicant:'扶正维持治疗 RWE 协作组',date:'2026-09-20',status:'合规审查中',k:7},
  {id:'EX-2026-043',cohort:'C-026',format:'JSON',n:618,applicant:'肝癌抗复发中药研究项目',date:'2026-09-12',status:'已交付',k:7},
  {id:'EX-2026-042',cohort:'C-018',format:'JSON',n:2280,applicant:'中医药传承重点研发项目',date:'2026-09-05',status:'已交付',k:8},
  {id:'EX-2026-041',cohort:'C-015',format:'联邦统计（不出域）',n:5860,applicant:'多中心联邦分析项目',date:'2026-08-22',status:'已交付',k:'联邦'},
  {id:'EX-2026-040',cohort:'C-013',format:'SDTM',n:2136,applicant:'结直肠癌国际学术合作组',date:'2026-07-18',status:'已交付',k:7},
  {id:'EX-2026-039',cohort:'C-027',format:'OMOP CSV',n:742,applicant:'结直肠癌维持治疗课题组',date:'2026-06-28',status:'已交付',k:7},
  {id:'EX-2026-038',cohort:'C-016',format:'OMOP CSV',n:868,applicant:'乳腺癌康复随访课题组',date:'2026-09-19',status:'已交付',k:8},
  {id:'EX-2026-037',cohort:'C-023',format:'JSON',n:952,applicant:'肝转移多学科诊疗项目',date:'2026-09-14',status:'已交付',k:7},
  {id:'EX-2026-036',cohort:'C-024',format:'OMOP CSV',n:716,applicant:'益气养血膏人用经验项目',date:'2026-09-10',status:'已交付',k:6},
  {id:'EX-2026-035',cohort:'C-009',format:'SDTM',n:1976,applicant:'乳腺癌内分泌 RWE 协作组',date:'2026-09-03',status:'已交付',k:8},
  {id:'EX-2026-032',cohort:'C-014',format:'OMOP CSV',n:1260,applicant:'恒瑞医药·研发数据部',date:'2026-09-08',status:'已交付',k:8},
  {id:'EX-2026-031',cohort:'C-011',format:'SDTM',n:1520,applicant:'赵敏（院内）',date:'2026-09-02',status:'已交付',k:9},
  {id:'EX-2026-033',cohort:'C-013',format:'JSON',n:2140,applicant:'药企 RWE 项目组',date:'2026-09-15',status:'合规审查中',k:7},
  {id:'EX-2026-028',cohort:'C-015',format:'联邦统计（不出域）',n:5860,applicant:'多中心研究组',date:'2026-08-28',status:'已交付',k:'联邦'},
  {id:'EX-2026-030',cohort:'C-014',format:'OMOP CSV',n:1246,applicant:'外资药企（境内实体）',date:'2026-08-12',status:'已交付',k:8},
  {id:'EX-2026-029',cohort:'C-013',format:'OMOP CSV',n:2120,applicant:'CRO 真实世界研究组',date:'2026-08-05',status:'已交付',k:7},
  {id:'EX-2026-027',cohort:'C-009',format:'SDTM',n:1980,applicant:'乳腺癌协作课题组',date:'2026-07-22',status:'已交付',k:8},
  {id:'EX-2026-026',cohort:'C-011',format:'OMOP CSV',n:1508,applicant:'靶向药物 RWE 项目',date:'2026-07-10',status:'已交付',k:9},
  {id:'EX-2026-025',cohort:'C-015',format:'联邦统计（不出域）',n:5860,applicant:'跨院真实世界研究组',date:'2026-06-18',status:'已交付',k:'联邦'},
  {id:'EX-2026-024',cohort:'C-018',format:'JSON',n:2280,applicant:'名老中医传承工作室',date:'2026-06-06',status:'已交付',k:8},
  {id:'EX-2026-023',cohort:'C-016',format:'OMOP CSV',n:872,applicant:'康复医学课题（院内）',date:'2026-05-16',status:'已交付',k:8},
  {id:'EX-2026-022',cohort:'C-012',format:'OMOP CSV',n:668,applicant:'消化肿瘤课题组',date:'2026-04-09',status:'已交付',k:6},
  {id:'EX-2026-021',cohort:'C-017',format:'JSON',n:586,applicant:'肝癌全程管理项目',date:'2026-03-26',status:'已交付',k:6},
  {id:'EX-2026-020',cohort:'C-008',format:'OMOP CSV',n:758,applicant:'老年肿瘤研究组',date:'2026-02-20',status:'已交付',k:7},
  {id:'EX-2026-034',cohort:'C-019',format:'OMOP CSV',n:640,applicant:'益气养血膏 RWE 项目组',date:'2026-09-18',status:'合规审查中',k:7},
  {id:'EX-2026-019',cohort:'C-010',format:'JSON',n:430,applicant:'院内探索性分析',date:'2026-05-08',status:'驳回',k:5,note:'知情同意未覆盖数据产品用途，补授权后可重申'}
];

/* ---------- 患者 - 科研队列入组关系 ----------
   仅为有完整纵向数据的 12 名患者建立确定性入组映射；
   joined 不早于确诊日；队列癌种/分期/证型与患者事实自洽。
   status: 在组 / 已出组；note 记录入组匹配口径或特殊状态 */
MOCK.patientCohorts = {
  'P-LH-0000137':[
    {cohort:'C-014',joined:'2025-01-12',status:'在组',note:'ⅢA 期气阴两虚，方案精确匹配（AP+肺岩宁）'}
  ],
  'P-LH-0000208':[
    {cohort:'C-013',joined:'2024-12-05',status:'在组',note:'术后脾虚痰湿，辅助化疗队列精确匹配'}
  ],
  'P-LH-0000315':[
    {cohort:'C-012',joined:'2025-05-22',status:'在组',note:'晚期胃癌气血亏虚，按证型入组随访'}
  ],
  'P-LH-0000407':[
    {cohort:'C-011',joined:'2024-04-22',status:'在组',note:'阴虚内热 EGFR-TKI，精确匹配'}
  ],
  'P-LH-0000411':[
    {cohort:'C-027',joined:'2024-09-08',status:'在组',note:'晚期结直肠癌化疗维持，益气扶正'},
    {cohort:'C-023',joined:'2025-05-25',status:'在组',note:'肝转移灶评估局部治疗，中西医整合'}
  ],
  'P-LH-0000422':[
    {cohort:'C-014',joined:'2024-08-15',status:'在组',note:'ⅢA 期气阴两虚 AP 辅助；随访失联，协寻中'}
  ],
  'P-LH-0000423':[
    {cohort:'C-017',joined:'2024-08-20',status:'在组',note:'肝癌靶向+中医维持全程管理'}
  ],
  'P-LH-0000426':[
    {cohort:'C-012',joined:'2024-12-05',status:'在组',note:'晚期胃癌，按癌种/分期入组'},
    {cohort:'C-018',joined:'2025-06-10',status:'在组',note:'名老中医扶正治癌经验随访'}
  ],
  'P-LH-0000436':[
    {cohort:'C-027',joined:'2024-10-25',status:'在组',note:'晚期结直肠癌益气扶正维持'}
  ],
  'P-LH-0000440':[
    {cohort:'C-013',joined:'2024-02-05',status:'在组',note:'术后脾虚痰湿，长期随访'}
  ],
  'P-LH-0000446':[
    {cohort:'C-017',joined:'2024-08-10',status:'在组',note:'肝癌系统治疗+中医维持全程管理'}
  ],
  'P-LH-0000447':[
    {cohort:'C-016',joined:'2024-09-15',status:'在组',note:'气阴两虚康复随访队列'}
  ]
};

/* KM 曲线数据（默认样例：C-014） */
MOCK.kmData = {
  maxT:18,
  series:[
    {name:'AP + 肺岩宁（n=620）',color:'#6B9080',
      steps:[{t:0,surv:1},{t:3,surv:.96},{t:6,surv:.91},{t:9,surv:.86},{t:12,surv:.80},{t:15,surv:.74},{t:18,surv:.69}],
      at:function(t){var s=this.steps;for(var i=0;i<s.length;i++){if(s[i].t>=t)return s[i].surv;}return .69;},censors:[4,8,13]},
    {name:'AP 单纯化疗（n=640）',color:'#BC7F6E',
      steps:[{t:0,surv:1},{t:3,surv:.92},{t:6,surv:.83},{t:9,surv:.73},{t:12,surv:.61},{t:15,surv:.51},{t:18,surv:.43}],
      at:function(t){var s=this.steps;for(var i=0;i<s.length;i++){if(s[i].t>=t)return s[i].surv;}return .43;},censors:[5,10,16]}
  ]
};

/* 队列专属 KM：未配置的队列回落默认 kmData（C-014 方法学样例） */
MOCK.kmByCohort = {
  /* C-013 结直肠癌：健脾化痰方联合辅助化疗 DFS */
  'C-013':{maxT:24, series:[
    {name:'mFOLFOX6 + 健脾化痰方（n=1060）',color:'#6B9080',
      steps:[{t:0,surv:1},{t:6,surv:.94},{t:12,surv:.89},{t:18,surv:.85},{t:24,surv:.82}],censors:[5,11,19]},
    {name:'mFOLFOX6 单纯化疗（n=1080）',color:'#BC7F6E',
      steps:[{t:0,surv:1},{t:6,surv:.89},{t:12,surv:.81},{t:18,surv:.75},{t:24,surv:.70}],censors:[7,14,22]}
  ]},
  /* C-011 肺癌靶向：EGFR-TKI + 养阴生津 */
  'C-011':{maxT:24, series:[
    {name:'EGFR-TKI + 养阴生津（n=760）',color:'#6B9080',
      steps:[{t:0,surv:1},{t:6,surv:.95},{t:12,surv:.87},{t:18,surv:.76},{t:24,surv:.64}],censors:[4,10,17]},
    {name:'EGFR-TKI 单药（n=760）',color:'#BC7F6E',
      steps:[{t:0,surv:1},{t:6,surv:.90},{t:12,surv:.76},{t:18,surv:.59},{t:24,surv:.45}],censors:[6,13,20]}
  ]},
  /* C-009 乳腺癌内分泌：脾肾双补联合 */
  'C-009':{maxT:36, series:[
    {name:'内分泌治疗 + 脾肾双补方（n=990）',color:'#6B9080',
      steps:[{t:0,surv:1},{t:12,surv:.96},{t:24,surv:.91},{t:36,surv:.86}],censors:[9,20,31]},
    {name:'内分泌治疗单药（n=990）',color:'#BC7F6E',
      steps:[{t:0,surv:1},{t:12,surv:.93},{t:24,surv:.85},{t:36,surv:.77}],censors:[11,23,33]}
  ]},
  /* C-023 结直肠癌肝转移：局部治疗联合中医整合 PFS */
  'C-023':{maxT:24, series:[
    {name:'局部治疗 + 中医整合（n=480）',color:'#6B9080',
      steps:[{t:0,surv:1},{t:6,surv:.88},{t:12,surv:.76},{t:18,surv:.66},{t:24,surv:.58}],censors:[4,10,20]},
    {name:'单纯系统治疗（n=480）',color:'#BC7F6E',
      steps:[{t:0,surv:1},{t:6,surv:.78},{t:12,surv:.60},{t:18,surv:.47},{t:24,surv:.39}],censors:[5,13,21]}
  ]},
  /* C-018 五癌种：名老中医扶正治癌经验方案 OS */
  'C-018':{maxT:36, series:[
    {name:'扶正治癌方案（n=1140）',color:'#6B9080',
      steps:[{t:0,surv:1},{t:12,surv:.90},{t:24,surv:.78},{t:36,surv:.67}],censors:[8,21,33]},
    {name:'常规治疗（n=1140）',color:'#BC7F6E',
      steps:[{t:0,surv:1},{t:12,surv:.85},{t:24,surv:.69},{t:36,surv:.55}],censors:[10,22,32]}
  ]},
  /* C-016 乳腺癌术后：气阴双补康复随访 DFS */
  'C-016':{maxT:24, series:[
    {name:'康复随访 + 气阴双补方（n=440）',color:'#6B9080',
      steps:[{t:0,surv:1},{t:6,surv:.97},{t:12,surv:.93},{t:18,surv:.90},{t:24,surv:.88}],censors:[5,11,20]},
    {name:'常规随访（n=440）',color:'#BC7F6E',
      steps:[{t:0,surv:1},{t:6,surv:.94},{t:12,surv:.89},{t:18,surv:.84},{t:24,surv:.80}],censors:[7,14,21]}
  ]},
  /* C-026 肝癌术后：健脾解毒方抗复发生存（RFS） */
  'C-026':{maxT:24, series:[
    {name:'术后随访 + 健脾解毒方（n=310）',color:'#6B9080',
      steps:[{t:0,surv:1},{t:6,surv:.93},{t:12,surv:.87},{t:18,surv:.81},{t:24,surv:.76}],censors:[4,11,18]},
    {name:'单纯术后随访（n=310）',color:'#BC7F6E',
      steps:[{t:0,surv:1},{t:6,surv:.86},{t:12,surv:.74},{t:18,surv:.63},{t:24,surv:.54}],censors:[6,13,20]}
  ]},
  /* C-027 晚期结直肠癌：化疗维持联合益气扶正 PFS */
  'C-027':{maxT:18, series:[
    {name:'维持化疗 + 益气扶正方（n=380）',color:'#6B9080',
      steps:[{t:0,surv:1},{t:3,surv:.92},{t:6,surv:.82},{t:9,surv:.71},{t:12,surv:.60},{t:15,surv:.51},{t:18,surv:.44}],censors:[4,9,14]},
    {name:'维持化疗单药（n=380）',color:'#BC7F6E',
      steps:[{t:0,surv:1},{t:3,surv:.87},{t:6,surv:.71},{t:9,surv:.56},{t:12,surv:.43},{t:15,surv:.33},{t:18,surv:.27}],censors:[5,10,16]}
  ]}
};

/* ---------- 院内制剂 / RWE ---------- */
MOCK.preps = [
  {id:'PRP-01',name:'肺岩宁颗粒',indication:'肺癌气阴两虚证',n:3420,form:'颗粒剂',synDown:12.3,pfsDelta:'+3.2 月',ae:'未见制剂相关 SAE',status:'在转化'},
  {id:'PRP-02',name:'健脾化痰合剂',indication:'消化肿瘤脾虚痰湿证',n:2680,form:'合剂',synDown:10.8,pfsDelta:'+2.1 月',ae:'轻度胃肠不适 1.2%',status:'在转化'},
  {id:'PRP-03',name:'益气养血膏',indication:'化疗后气血亏虚',n:1980,form:'膏方',synDown:13.5,pfsDelta:'-',ae:'无',status:'人用经验收集中'},
  {id:'PRP-04',name:'消瘤止痛巴布剂',indication:'癌性疼痛（外用）',n:1120,form:'外用贴膏',synDown:6.2,pfsDelta:'-',ae:'局部皮肤反应 2.4%',status:'在转化'},
  {id:'PRP-05',name:'养阴生津饮',indication:'放疗/靶向药阴虚内热',n:860,form:'合剂',synDown:9.7,pfsDelta:'+1.4 月',ae:'无',status:'在转化'}
];
MOCK.experts = [
  {id:'EX-01',name:'刘嘉湘',title:'国医大师 · “扶正治癌”学术体系',cases:486,patterns:'扶正为主、祛邪为辅；重视脾肾'},
  {id:'EX-02',name:'李和根',title:'主任医师 · 肺癌专病',cases:312,patterns:'益气养阴贯穿全程，化痰祛瘀随证加减'},
  {id:'EX-03',name:'徐振晔',title:'主任医师 · 中西医结合肿瘤',cases:268,patterns:'脾肾双补、益气养精'}
];
MOCK.rwePackages = [
  {id:'RWE-PKG-03',prep:'肺岩宁颗粒',stage:'与审评机构 pre-IND 沟通',evidence:'3 队列 3420 例 · 证治效纵向数据 + 安全性',date:'2026-07-12',status:'审评沟通中'},
  {id:'RWE-PKG-02',prep:'健脾化痰合剂',stage:'人用经验证据包整理',evidence:'2 队列 2680 例',date:'2026-05-20',status:'证据整理'},
  {id:'RWE-PKG-01',prep:'消瘤止痛巴布剂',stage:'处方依据与临床定位',evidence:'1120 例疼痛 NRS 变化',date:'2026-03-08',status:'已完成内部评议'}
];

/* ---------- 元数据底座 ---------- */
MOCK.tcmDomains = [
  {table:'TCM_SYNDROME',name:'中医证型',fields:['syndrome_code','syndrome_name','person_id','date','confidence','source'],rows:486200,desc:'辨证证型事件，随访期连续记录'},
  {table:'FORMULA',name:'方剂',fields:['formula_id','formula_name','person_id','date','doctor_id'],rows:214800,desc:'方剂主记录，一人一方'},
  {table:'HERB',name:'饮片',fields:['herb_code','herb_name','dose','process','formula_id'],rows:1620000,desc:'饮片组成、剂量、炮制'},
  {table:'TCM_PREP',name:'院内制剂',fields:['prep_code','prep_name','spec','indication'],rows:38600,desc:'院内制剂使用记录'},
  {table:'ACU',name:'针灸',fields:['acu_point','method','retain_min','person_id','date'],rows:96400,desc:'穴位/刺灸法/留针'},
  {table:'EXPERT_EXP',name:'名老中医经验',fields:['expert_id','case_id','thought','principle','formula_rule'],rows:10860,desc:'辨证思路与方药规律结构化'}
];
MOCK.dataElements = [
  {code:'DE-TCM-0001',name:'中医证候代码',std:'GB/T 38336 / TCMLS',domain:'TCM_SYNDROME',type:'代码值',required:true,status:'已发布'},
  {code:'DE-TCM-0142',name:'饮片剂量',std:'WS/T 445',domain:'HERB',type:'数值（g）',required:true,status:'已发布'},
  {code:'DE-TCM-0205',name:'饮片炮制方法',std:'中国药典',domain:'HERB',type:'代码值',required:false,status:'已发布'},
  {code:'DE-TCM-0318',name:'证候积分',std:'名老中医证候量表',domain:'MEASUREMENT',type:'数值',required:true,status:'已发布'},
  {code:'DE-ONC-0076',name:'TNM 分期',std:'AJCC 8th / ICD-O-3',domain:'CONDITION',type:'代码值',required:true,status:'已发布'},
  {code:'DE-ONC-0102',name:'RECIST 疗效评价',std:'RECIST 1.1',domain:'OBSERVATION',type:'枚举',required:false,status:'已发布'},
  {code:'DE-FU-0033',name:'随访触点类型',std:'院内标准 + FHIR',domain:'VISIT_OCCURRENCE',type:'枚举',required:true,status:'已发布'},
  {code:'DE-TCM-0411',name:'名老中医辨证思路文本',std:'ISO 11179',domain:'EXPERT_EXP',type:'文本',required:false,status:'评审中'}
];
MOCK.termMappings = [
  {src:'TCMLS「气阴两虚证」',tgt:'SNOMED CT 441822006（Qi-Yin deficiency）',method:'人工确认',status:'已对齐',conf:100},
  {src:'院内「肺岩宁」',tgt:'RxNorm Extension（本地扩展）',method:'规则映射',status:'已对齐',conf:100},
  {src:'EMR 文本「脾虚湿重」',tgt:'TCM_SYNDROME 脾虚痰湿证',method:'NLP+联邦映射',status:'待审批',conf:86},
  {src:'LIS「CEA」',tgt:'LOINC 2039-6',method:'自动映射',status:'已对齐',conf:99},
  {src:'PACS「右肺上叶占位」',tgt:'SNOMED CT 39607008 + ICD-O-3',method:'NLP',status:'已对齐',conf:91}
];
MOCK.mdr = [
  {id:'MDR-2026-09',name:'OMOP 中医扩展 v2.2 元数据集',tables:42,elements:1486,updated:'2026-09-01'},
  {id:'MDR-2026-06',name:'随访与 PRO 元数据集',tables:12,elements:308,updated:'2026-06-15'},
  {id:'MDR-2026-03',name:'影像组学元数据集',tables:8,elements:176,updated:'2026-03-20'}
];

/* ---------- 数据资产 ---------- */
MOCK.assets = [
  {id:'A-101',name:'肺癌患者总体时序性病案集',type:'时序病案',level:'敏感',tables:28,size:'36.4 TB',quality:93,updated:'2026-09-20',status:'已登记'},
  {id:'A-102',name:'结直肠癌时序性病案集',type:'时序病案',level:'敏感',tables:24,size:'28.1 TB',quality:91,updated:'2026-09-20',status:'已登记'},
  {id:'A-201',name:'肺癌随访时点对齐时序影像包',type:'时序影像',level:'核心',tables:9,size:'52.8 TB',quality:89,updated:'2026-09-19',status:'已登记'},
  {id:'A-202',name:'乳腺癌多期影像+标志物集',type:'时序影像',level:'核心',tables:8,size:'21.6 TB',quality:88,updated:'2026-09-18',status:'已登记'},
  {id:'A-301',name:'三癌种横断面年度队列（2026）',type:'横断面队列',level:'受限',tables:12,size:'1.8 TB',quality:95,updated:'2026-09-10',status:'已登记'},
  {id:'A-302',name:'肺癌中西医整合治疗成本队列',type:'横断面队列',level:'受限',tables:10,size:'0.9 TB',quality:92,updated:'2026-08-30',status:'已登记'},
  {id:'A-103',name:'胃癌晚期全程病案集',type:'时序病案',level:'敏感',tables:22,size:'14.2 TB',quality:86,updated:'2026-09-15',status:'登记中'},
  {id:'A-401',name:'名老中医扶正治癌经验图谱',type:'知识产品',level:'核心',tables:6,size:'0.3 TB',quality:97,updated:'2026-09-01',status:'已登记'}
];
MOCK.assetStats = {total:'184.2 TB',tables:1286,fields:18420,products:8,qualifiedRate:91.6};
MOCK.lineage = {
  nodes:['HIS/LIS/PACS/EMR','ODS 贴源层','清洗标准化','OMOP CDM + TCM 扩展','队列/数据集','数据产品','数交所交付'],
  links:[[0,1],[1,2],[2,3],[3,4],[4,5],[5,6],[3,5]]
};

/* ---------- 数据工厂（ETL/清洗/分类） ---------- */
MOCK.pipelineTasks = [
  {id:'JOB-10431',name:'HIS 门诊+住院增量抽取',source:'HIS',mode:'增量 T+1',rows:1862400,dur:'42 min',status:'成功',time:'2026-09-21 02:00'},
  {id:'JOB-10432',name:'LIS 检验结果抽取',source:'LIS',mode:'增量 T+1',rows:3428600,dur:'28 min',status:'成功',time:'2026-09-21 02:00'},
  {id:'JOB-10433',name:'PACS 影像+报告抽取',source:'PACS',mode:'增量+文件',rows:28640,dur:'1h12m',status:'成功',time:'2026-09-21 02:10'},
  {id:'JOB-10434',name:'EMR 病历实时流',source:'EMR',mode:'CDC 实时',rows:96200,dur:'持续运行',status:'运行中',time:'实时'},
  {id:'JOB-10435',name:'随访 App/PRO 回写',source:'随访APP',mode:'实时 API',rows:4280,dur:'持续运行',status:'运行中',time:'实时'},
  {id:'JOB-10436',name:'穿戴设备体征流',source:'物联网',mode:'实时流',rows:1280000,dur:'持续运行',status:'运行中',time:'实时'},
  {id:'JOB-10437',name:'跨院联邦抽取（N1 肿瘤医院）',source:'联邦 N1',mode:'联邦查询',rows:0,dur:'6 min',status:'成功（数据不出院）',time:'2026-09-21 03:00'},
  {id:'JOB-10430',name:'历史病历回填（2018-2023）',source:'EMR 归档',mode:'批量',rows:28400000,dur:'失败重试中',status:'异常',time:'2026-09-20 22:00'}
];
MOCK.ruleDims = [
  {dim:'规范性',rules:112,pass:97.8,parts:'编码规范48 / 术语32 / 格式24 / 标准符合8'},
  {dim:'完整性',rules:98,pass:98.2,parts:'字段42 / 表单28 / 随访18 / 关键变量10'},
  {dim:'合理性',rules:89,pass:96.4,parts:'数值范围35 / 时间逻辑28 / 临床合理26'},
  {dim:'关联性',rules:78,pass:95.1,parts:'跨表单36 / 时间序列22 / 多源一致20'},
  {dim:'唯一性',rules:56,pass:99.0,parts:'患者22 / 治疗14 / 诊断12 / 随访8'},
  {dim:'准确性',rules:45,pass:94.6,parts:'SDV 22 / 双人录入12 / 逻辑11'},
  {dim:'数据量',rules:18,pass:97.2,parts:'录入及时6 / 提交及时4 / 查询时效4 / 完整度量4'}
];
MOCK.nlpTasks = [
  {id:'NLP-TCM-01',target:'中医证型识别',model:'RoBERTa-wwm + 中医规则',total:48620,f1:0.88,manual:6.2,status:'运行中'},
  {id:'NLP-TCM-02',target:'方剂/饮片识别',model:'RoBERTa-wwm + 方剂词典',total:21480,f1:0.91,manual:3.8,status:'运行中'},
  {id:'NLP-ONC-01',target:'TNM 自动判定',model:'规则+模型',total:38600,f1:0.93,manual:2.1,status:'运行中'},
  {id:'NLP-MUL-01',target:'多模态分类（文本+影像+组学）',model:'多模态融合模型',total:12400,f1:0.86,manual:8.4,status:'旗舰训练调优中'}
];
MOCK.qualityTrend = [60,68,74,79,83,86,89,91,93,95];

/* ---------- 数据交易 ---------- */
MOCK.listings = [
  {id:'L-2026-007',product:'A-101 肺癌时序病案集',price:'按调用/订阅',buyer:'恒瑞医药',status:'已挂牌',listed:'2026-08-01',delivery:'沙箱+API'},
  {id:'L-2026-008',product:'A-201 肺癌时序影像包',price:'项目制 86 万',buyer:'影像 AI 企业',status:'已挂牌',listed:'2026-08-12',delivery:'隐私计算沙箱'},
  {id:'L-2026-009',product:'A-301 横断面年度队列',price:'订阅 12 万/年',buyer:'商保精算中心',status:'已挂牌',listed:'2026-09-01',delivery:'聚合 API'},
  {id:'L-2026-010',product:'A-302 治疗成本队列',price:'订阅 9.8 万/年',buyer:'医保研究院',status:'审查中',listed:'2026-09-12',delivery:'API'},
  {id:'L-2026-006',product:'A-102 结直肠癌时序病案集',price:'项目制 64 万',buyer:'药企 RWE',status:'已挂牌',listed:'2026-07-18',delivery:'沙箱'},
  {id:'L-2026-011',product:'A-103 胃癌全程病案集',price:'待定',buyer:'-',status:'登记中',listed:'-',delivery:'-'}
];
MOCK.orders = [
  {id:'ORD-2026-031',listing:'L-2026-007',buyer:'恒瑞医药',amount:28.6,meter:'API 调用 14.2 万次',date:'2026-09-15',status:'已交付'},
  {id:'ORD-2026-030',listing:'L-2026-008',buyer:'影像 AI 企业',amount:43.0,meter:'项目首付款 50%',date:'2026-09-02',status:'交付中'},
  {id:'ORD-2026-029',listing:'L-2026-009',buyer:'商保精算中心',amount:3.0,meter:'季度订阅',date:'2026-09-01',status:'已交付'},
  {id:'ORD-2026-028',listing:'L-2026-006',buyer:'药企 RWE',amount:32.0,meter:'项目第二笔',date:'2026-08-20',status:'已交付'},
  {id:'ORD-2026-027',listing:'L-2026-007',buyer:'外资药企（境内实体）',amount:18.0,meter:'队列分析',date:'2026-08-08',status:'已驳回（出境路径未通过）'},
  {id:'ORD-2026-026',listing:'L-2026-006',buyer:'CRO',amount:9.4,meter:'API 调用',date:'2026-07-25',status:'已交付'}
];
MOCK.tradeStats = {ytd:186.4,orders:31,listed:6,sandbox:14};
MOCK.revenueShare = [
  {party:'医院（数据持有方）',pct:55,amount:102.5},
  {party:'专病库团队（加工使用方）',pct:30,amount:55.9},
  {party:'平台/数交所服务',pct:10,amount:18.6},
  {party:'技术与算力成本',pct:5,amount:9.4}
];
MOCK.sandboxSessions = [
  {id:'SBX-088',buyer:'恒瑞医药',asset:'A-101',mode:'TEE 可信执行环境',start:'2026-09-15 10:02',output:'聚合模型结果（k=8）',status:'已结束'},
  {id:'SBX-089',buyer:'影像 AI 企业',asset:'A-201',mode:'MPC 多方安全计算',start:'2026-09-16 14:20',output:'影像组学特征（不含原始影像）',status:'进行中'}
];

/* ---------- 数据治理 ---------- */
MOCK.qualityKpis = {completeness:98.4,accuracy:99.1,consistency:97.2,timeliness:'< 48h',sdv:100};
MOCK.deidentBatches = [
  {id:'DEID-2026-09',source:'队列导出 EX-2026-019',direct:18,k:8,risk:'低',date:'2026-09-08',status:'通过'},
  {id:'DEID-2026-08',source:'队列导出 EX-2026-018',direct:18,k:9,risk:'低',date:'2026-09-02',status:'通过'},
  {id:'DEID-2026-07',source:'交易订单 ORD-2026-028',direct:18,k:7,risk:'低',date:'2026-08-19',status:'通过'}
];
MOCK.rbac = [
  {role:'临床医生',scope:'在管患者诊疗线',abac:'科室+项目+分级',export:'否'},
  {role:'科研人员',scope:'授权队列脱敏视图',abac:'项目+伦理批件+分级',export:'审批后'},
  {role:'数据管理员',scope:'质量/任务/血缘',abac:'岗位+操作类型',export:'否'},
  {role:'数据需求方',scope:'沙箱内数据产品',abac:'合同+数据分级+用途绑定',export:'仅聚合结果'}
];
MOCK.auditLogs = [
  {time:'2026-09-21 09:42:18',user:'王琳',action:'查看患者诊疗线',target:'P-LH-0000137',result:'允许',worm:true},
  {time:'2026-09-21 09:30:05',user:'赵敏',action:'发起队列导出申请',target:'EX-2026-020',result:'待审',worm:true},
  {time:'2026-09-21 08:12:44',user:'系统',action:'去标识流水线执行',target:'DEID-2026-09',result:'通过',worm:true},
  {time:'2026-09-20 17:56:30',user:'恒瑞医药·研发数据部',action:'沙箱建模查询',target:'SBX-088',result:'允许（TEE）',worm:true},
  {time:'2026-09-20 15:20:11',user:'孙磊',action:'重跑清洗任务 JOB-10430',target:'历史病历回填',result:'重试中',worm:true},
  {time:'2026-09-20 11:08:26',user:'未知主体',action:'尝试访问核心级影像',target:'A-201',result:'拒绝（ABAC 默认拒绝）',worm:true},
  {time:'2026-09-20 09:15:02',user:'李和根',action:'辨证处方录入',target:'FORMULA #88421',result:'允许',worm:true}
];
MOCK.consents = [
  {id:'IC-2025-00137',patient:'张伯安',scope:'临床+科研+数据产品（去标识）',withdraw:false,date:'2025-01-08',ethics:'LHEC-2024-088'},
  {id:'IC-2024-00208',patient:'王秀兰',scope:'临床+科研',withdraw:false,date:'2024-11-22',ethics:'LHEC-2024-088'},
  {id:'IC-2025-00315',patient:'李建国',scope:'临床+科研（不含影像产品）',withdraw:false,date:'2025-05-14',ethics:'LHEC-2025-012'}
];

/* ---------- 合规中心 ---------- */
MOCK.certifications = [
  {name:'网络安全等级保护三级（等保 2.0）',std:'GB/T 22239-2019',status:'已通过',next:'2027-03 复测'},
  {name:'商用密码应用安全性评估',std:'SM2/SM3/SM4 · 密钥分离',status:'基本符合（整改项 2）',next:'2026-12 复评'},
  {name:'人类遗传资源采集/备案',std:'科技部令第 21 号',status:'已备案（备案号 GHRC-SH-2024-106）',next:'年度报告 2027-01'},
  {name:'伦理委员会批件',std:'伦理审查办法（2023）',status:'持续有效',next:'按项目跟踪'},
  {name:'上海数交所合规医疗数据通道',std:'数交所规则',status:'已开通',next:'年度复审 2027-06'}
];
MOCK.lawMatrix = [
  {layer:'国家法律',items:'数据安全法 · 个人信息保护法 · 基本医疗卫生与健康促进法 · 网络安全法',status:'已落实'},
  {layer:'行政法规',items:'人类遗传资源管理条例及实施细则（科技部令第 21 号）',status:'已落实'},
  {layer:'部门规章',items:'医疗卫生机构网络安全管理办法 · 伦理审查办法（2023） · 互联网诊疗监管细则',status:'已落实'},
  {layer:'行业标准',items:'等保 2.0 · 电子病历 · 中医数据标准（TCMLS）',status:'已落实'}
];
MOCK.sixStages = [
  {stage:'设计',control:'伦理前置：建库/取数方案先过伦理审查',status:'已执行'},
  {stage:'采集',control:'知情同意：入组即授权，用途绑定、可撤回',status:'已执行'},
  {stage:'处理',control:'去标识：k-匿名≥5 + 重标识测评，映射表加密隔离',status:'已执行'},
  {stage:'开放',control:'ABAC 三维授权，默认拒绝',status:'已执行'},
  {stage:'使用',control:'操作/访问/导出 100% WORM 留痕',status:'已执行'},
  {stage:'交易',control:'仅合规产品上架，全流程可溯源',status:'已执行'}
];
MOCK.risks = [
  {id:'R-01',risk:'人遗违规出境',scene:'涉外药企取基因数据未报批',level:'高',mit:'基因数据独立存储域、出境通道默认关闭、审批后显式开启',status:'管控中'},
  {id:'R-02',risk:'敏感信息泄露',scene:'去标识不充分',level:'高',mit:'k≥5 + 重标识测评 + 映射表加密库最小权限',status:'管控中'},
  {id:'R-03',risk:'知情同意瑕疵',scene:'超授权范围二次利用',level:'中',mit:'用途绑定、授权可撤回、PIPIA 留档',status:'管控中'},
  {id:'R-04',risk:'中医 IP 被占用',scene:'名老中医经验无偿外流',level:'中',mit:'权属协议先行 + 水印溯源 + 分级授权',status:'管控中'},
  {id:'R-05',risk:'跨院联邦泄露',scene:'联邦中间结果反推个体',level:'高',mit:'原始数据不出院 + 加密聚合 + MPC/TEE + 各方独立伦理',status:'管控中'}
];
MOCK.annualReview = [
  {item:'等保三级年度复测',date:'2027-03-15',status:'计划中'},
  {item:'密评复评（整改项复核）',date:'2026-12-20',status:'待启动'},
  {item:'人遗年度报告',date:'2027-01-31',status:'计划中'},
  {item:'数交所资质年度复审',date:'2027-06-10',status:'计划中'},
  {item:'伦理跟踪审查（在研项目）',date:'2026-12-01',status:'待启动'}
];

/* ---------- 驾驶舱汇总 ---------- */
MOCK.dashboard = {
  kpi:[
    {label:'在管患者总数',value:'20.4',unit:'万',delta:'+1.2 万 / 半年',dir:'up',ic:'users',icColor:'green',spark:[18.1,18.6,19.0,19.4,19.9,20.4]},
    {label:'数据治理合格率',value:'95.2',unit:'%',delta:'+2.1 pp',dir:'up',ic:'shield-check',icColor:'blue',spark:[88,89,91,92,94,95.2]},
    {label:'可对外服务队列',value:'52',unit:'个',delta:'北极星目标 50+ 已达成',dir:'up',ic:'flask-conical',icColor:'gold',spark:[30,36,40,44,48,52]},
    {label:'年度数据交易额',value:'186.4',unit:'万元',delta:'11 笔 / 年（目标 10+）',dir:'up',ic:'coins',icColor:'gold',spark:[40,70,96,128,156,186.4]}
  ],
  enrollTrend:{labels:['M1','M2','M3','M4','M5','M6','M7','M8','M9','M10','M11','M12'],
    data:[3.2,6.8,11.4,16.9,23.6,31.2,40.8,51.4,63.2,76.8,91.6,108.4]},
  cancerMix:[
    {label:'肺癌',value:86200,color:'#6B9080'},{label:'结直肠癌',value:52400,color:'#C2A36B'},
    {label:'胃癌',value:34600,color:'#5F8299'},{label:'乳腺癌',value:18400,color:'#8AA39B'},{label:'肝癌',value:12718,color:'#BC7F6E'}
  ],
  todos:[
    {ic:'alert-triangle',color:'red',t:'6 例复发/转移预警待处置',go:'#/followup'},
    {ic:'clock',color:'amber',t:'16 条随访计划逾期',go:'#/followup'},
    {ic:'clipboard-list',color:'blue',t:'3 份队列导出合规审查中',go:'#/cohorts'},
    {ic:'refresh-cw',color:'amber',t:'历史病历回填任务失败，待重跑',go:'#/pipeline'},
    {ic:'store',color:'gold',t:'1 个数据产品数交所审查中',go:'#/trading'}
  ],
  qualityCells:[
    [.98,.95,.91,.93],[.97,.99,.94,.89],[.96,.92,.98,.95],[.99,.94,.96,.97]
  ],
  qualityRows:['肿瘤科','中西医结合科','胸外科','跨院联邦'],
  qualityCols:['完整性','准确性','一致性','及时性']
};

/* ---------- 临床医生驾驶舱（按当前登录医生王琳汇总，科研+临床一体化） ---------- */
MOCK.clinician = (function(){
  var me = MOCK.currentUser.name; /* 王琳 */
  /* 我的在管患者：主管医生为我，或完整样例中由我主管 */
  var mine = MOCK.patients.filter(function(p){ return p.doc===me && p.status!=='结案'; });
  var myCohorts = MOCK.cohorts.filter(function(c){ return c.owner===me; });
  var cohortN = myCohorts.reduce(function(a,c){return a+c.n;},0);
  var activeAlerts = mine.filter(function(p){return !!p.warn;});
  /* 今日日程（门诊/随访/MDT） */
  var schedule = [
    {time:'08:30',t:'专家门诊 · 肿瘤中西医结合',n:'预约 12 人',ic:'stethoscope',color:'green'},
    {time:'10:00',t:'王秀兰（结直肠癌ⅢB）CEA 预警复诊',n:'需安排胸腹 CT',ic:'alert-triangle',color:'red'},
    {time:'13:30',t:'肺癌 MDT：2 例疑难病例讨论',n:'胸外科·影像科·病理科',ic:'users',color:'blue'},
    {time:'15:00',t:'随访电话：3 例化疗后证候复评',n:'App 量表待回收 5 份',ic:'smartphone',color:'gold'},
    {time:'16:30',t:'C-023 肝转移队列月度数据核查',n:'新入组 18 例待确认',ic:'clipboard-list',color:'gold'}
  ];
  /* 待处置临床事项：优先取我患者的真实预警，再补随访事项 */
  var actions = activeAlerts.map(function(p){
    return {ic:'alert-triangle',color:'red',t:p.name+'（'+p.cancer+p.stage+'）'+p.warn,go:'patients',pid:p.id};
  }).concat([
    {ic:'clock',color:'amber',t:'我的患者中 4 例随访计划本周到期',go:'followup'},
    {ic:'file-text',color:'blue',t:'C-023 队列 1 份导出申请待我确认',go:'cohorts'},
    {ic:'pill',color:'gold',t:'肺岩宁颗粒用药随访：2 例新发轻度恶心待评估',go:'rwe'}
  ]);
  return {
    doctor: me,
    kpi:[
      {label:'我的在管患者',value:String(mine.length),unit:'例',delta:'本月新增 3 例',dir:'up',ic:'users',icColor:'green',spark:[14,15,15,16,17,mine.length]},
      {label:'今日待处置',value:String(actions.length),unit:'项',delta:'预警 '+activeAlerts.length+' 项',dir:activeAlerts.length?'down':'flat',ic:'alert-triangle',icColor:activeAlerts.length?'red':'gold',spark:[3,4,5,4,6,actions.length]},
      {label:'我参与的队列',value:String(myCohorts.length),unit:'个',delta:'累计 '+fmt(cohortN)+' 例样本',dir:'up',ic:'flask-conical',icColor:'gold',spark:[3,4,4,5,5,myCohorts.length]},
      {label:'随访依从率',value:'87.2',unit:'%',delta:'App 活跃 72%',dir:'up',ic:'calendar-heart',icColor:'blue',spark:[80,82,83,85,86,87.2]}
    ],
    /* 近 6 月：新增在管 / 完成随访（例） */
    trend:{labels:['4月','5月','6月','7月','8月','9月'],
      newIn:[2,3,2,4,3,3], fuDone:[11,13,12,15,16,18]},
    /* 我的患者证型分布 */
    syndromeMix:(function(){
      var map={};
      mine.forEach(function(p){ map[p.syn]=(map[p.syn]||0)+1; });
      var colors={'气阴两虚证':'#6B9080','脾虚痰湿证':'#C2A36B','阴虚内热证':'#5F8299','脾肾两虚证':'#8AA39B','痰瘀互结证':'#BC7F6E','气血亏虚证':'#C99A4B'};
      return Object.keys(map).map(function(k){return {label:k,value:map[k],color:colors[k]||'#8AA39B'};});
    })(),
    /* 近期疗效与中医证候改善（我主管的化疗/靶向患者，近一次评价） */
    outcomes:[
      {label:'RECIST 疗效',items:[
        {label:'PR 部分缓解',value:6,color:'#5E8C6A'},
        {label:'SD 稳定',value:8,color:'#5F8299'},
        {label:'PD 进展',value:2,color:'#BC7F6E'}]},
      {label:'证候积分变化',items:[
        {label:'积分下降（改善）',value:11,color:'#6B9080'},
        {label:'持平',value:4,color:'#C2A36B'},
        {label:'上升（加重）',value:1,color:'#BC7F6E'}]}
    ],
    myCohorts: myCohorts.slice(0,5).map(function(c){
      return {id:c.id,name:c.name,n:c.n,cancer:c.cancer,status:c.status,fuLoss:c.fuLoss,exports:c.exports};
    }),
    myPreps: MOCK.preps.slice(0,3).map(function(p){
      return {id:p.id,name:p.name,indication:p.indication,n:p.n,synDown:p.synDown,pfsDelta:p.pfsDelta,status:p.status};
    }),
    schedule: schedule,
    actions: actions,
    /* 我的患者速览（用于右侧名单） */
    patientList: mine.slice(0,7).map(function(p){
      return {id:p.id,name:p.name,cancer:p.cancer,stage:p.stage,syn:p.syn,lastVisit:p.lastVisit,warn:p.warn};
    })
  };
})();

/* ---------- 通知 ---------- */
MOCK.notifications = [
  {ic:'alert-triangle',color:'var(--red)',t:'患者杨**（肝癌ⅢB）AFP 升至 412、新发占位，预警 W-1045 待处置',time:'35 分钟前'},
  {ic:'alert-triangle',color:'var(--red)',t:'患者李**（肺癌术后）连续 2 次随访失联，失访预警 W-1044',time:'2 小时前'},
  {ic:'alert-triangle',color:'var(--red)',t:'患者杨**（胃癌Ⅳ）随访再次逾期，进展预警 W-1050 待医护上门',time:'3 小时前'},
  {ic:'alert-triangle',color:'var(--red)',t:'患者孙**（肝转移史）随访已逾期 10 天',time:'10 分钟前'},
  {ic:'alert-triangle',color:'var(--red)',t:'患者罗**（乳腺癌Ⅳ）骨扫描新发 L3/L4 浓聚，骨转移预警 W-1051',time:'2 天前'},
  {ic:'trending-up',color:'var(--amber)',t:'王秀兰 CEA 连续 3 次升高，已触发预警',time:'2 小时前'},
  {ic:'heart-pulse',color:'var(--amber)',t:'黄** 可穿戴静息血氧最低 89%，已转观察中',time:'昨天'},
  {ic:'store',color:'var(--gold)',t:'治疗成本队列已通过数交所初审',time:'昨天'},
  {ic:'check-circle',color:'var(--green)',t:'队列 C-014 导出包已完成去标识（k=8）',time:'昨天'},
  {ic:'refresh-cw',color:'var(--amber)',t:'JOB-10430 失败，建议重跑',time:'2 天前'}
];

/* ---------- 随访高频患者纵向数据扩展 ----------
   为随访计划/预警中高频出现的 9 名患者补充诊疗线与指标，
   其基本信息（确诊日/证型/方案）与 MOCK.patients seed 完全一致 */
Object.assign(MOCK.timelines, {
/* P-LH-0000411 孙** 结直肠癌Ⅳ · 脾肾两虚 · 肝转移 */
'P-LH-0000411':[
  {date:'2024-08-22',type:'wm',title:'首诊确诊 · 乙状结肠腺癌Ⅳ期',cat:'',
   kv:[['病理','乙状结肠中分化腺癌'],['TNM','cT3N2M1 Ⅳ 期'],['转移','肝 S6/S8 两枚转移灶'],['基因','KRAS/NRAS/BRAF 野生型'],['PS 评分','1 分']]},
  {date:'2024-08-26',type:'tcm',title:'中医初诊 · 脾肾两虚证',cat:'tcm',
   kv:[['四诊','腹痛便溏、畏寒乏力、腰膝酸软；舌淡胖有齿痕，脉沉细'],['证型','脾肾两虚证'],['治法','健脾温肾、益气固元'],['处方','健脾补肾方加减']],
   sub:'党参15g 炒白术12g 茯苓15g 炙黄芪30g 补骨脂12g 菟丝子15g 枸杞子15g 山萸肉12g 莪术9g 炙甘草6g（7剂）'},
  {date:'2024-09-03',type:'wm',title:'一线治疗启动',cat:'',
   kv:[['方案','mFOLFOX6 + 西妥昔单抗'],['中医','健脾补肾方全程联合'],['骨改良','无需'],['支持','中药足浴预防周围神经毒性']]},
  {date:'2025-02-18',type:'wm',title:'疗效评价（6 月）',cat:'',
   kv:[['RECIST','PR（靶病灶 -45%）'],['肝转移灶','S6 灶明显缩小，S8 灶坏死'],['CEA','86.4 → 5.8 ng/mL'],['证候积分','17 → 7']]},
  {date:'2025-05-20',type:'fu',title:'门诊随访 · 维持治疗',cat:'fu',
   kv:[['方案','卡培他滨 + 西妥昔单抗维持'],['证候','脾肾两虚证稳定'],['PRO','纳可，二便调，手足综合征Ⅰ级']]},
  {date:'2026-03-12',type:'wm',title:'复查提示 CEA 回升',cat:'',
   kv:[['CEA','5.8 → 18.2 ng/mL'],['影像','肝 S8 灶较前增大'],['判定','考虑疾病进展'],['方案','换 FOLFIRI + 贝伐珠单抗']]},
  {date:'2026-09-11',type:'fu',title:'季度随访（计划日，未到院）',cat:'fu',
   kv:[['状态','患者未按期到院，电话未接通'],['最近 CEA','32.6 ng/mL（外院 2026-09-05）'],['处置','升级为高优先级预警，社区协寻']]},
  {date:'2026-09-21',type:'alert',title:'高优先级预警 · 复发进展+失联风险',cat:'alert',
   kv:[['信号','随访逾期 10 天 + CEA 升至 32.6，既往肝转移'],['处置','随访护士 48h 内上门面访'],['备择','评估肝转移灶局部治疗（射频消融）']]}
],
/* P-LH-0000423 赵** 肝癌Ⅳ · 气血亏虚 · 腹水加重 */
'P-LH-0000423':[
  {date:'2024-08-04',type:'wm',title:'首诊确诊 · 原发性肝癌Ⅳ期',cat:'',
   kv:[['影像','肝右叶巨块型 HCC（11.6 cm）'],['血管','门静脉右支癌栓'],['肺','双肺微小结节待排'],['乙肝','HBsAg（+），HBV-DNA 1.2×10⁵'],['PS','1 分']]},
  {date:'2024-08-08',type:'tcm',title:'中医初诊 · 气血亏虚证',cat:'tcm',
   kv:[['四诊','面色少华、倦怠腹胀、下肢微肿；舌淡苔薄白，脉细弦'],['证型','气血亏虚证，兼水湿内停'],['治法','益气养血、健脾利水'],['处方','八珍汤合五苓散加减']],
   sub:'生黄芪30g 当归12g 炒白术15g 茯苓皮30g 猪苓15g 泽泻15g 大腹皮12g 莪术9g 半边莲15g 炙甘草6g（7剂）'},
  {date:'2024-08-15',type:'wm',title:'一线系统治疗启动',cat:'',
   kv:[['方案','信迪利单抗 + 贝伐珠单抗类似药（双达方案）'],['基础','恩替卡韦抗病毒'],['中医','益气养血利水方全程'],['支持','白蛋白支持 + 限盐']]},
  {date:'2025-02-11',type:'wm',title:'疗效评价（6 月）',cat:'',
   kv:[['RECIST','PR（主灶 -32%，按 mRECIST）'],['门脉癌栓','较前缩小'],['AFP','386 → 12 ng/mL'],['腹水','超声未见明显腹水']]},
  {date:'2025-10-22',type:'fu',title:'随访复查 · 免疫维持',cat:'fu',
   kv:[['方案','信迪利单抗单药维持'],['肝功能','Child-Pugh A5'],['证候','气血亏虚证稳定'],['PRO','轻度乏力，腹胀缓解']]},
  {date:'2026-02-15',type:'wm',title:'复查 · 腹水加重',cat:'',
   kv:[['影像','肝内病灶稳定，腹水中量'],['AFP','12 → 42 ng/mL'],['肝功能','Child-Pugh B7，白蛋白 31 g/L'],['处置','利尿（螺内酯+呋塞米），加量健脾利水方']]},
  {date:'2026-09-18',type:'alert',title:'预警 · AFP 连续升高',cat:'alert',
   kv:[['信号','AFP 连续 2 次升高（42→68），影像待排'],['腹围','30 天增加 4.5 cm'],['处置','预约增强 MRI，评估腹水细胞脱落检查']]}
],
/* P-LH-0000407 黄** 肺癌Ⅳ · 阴虚内热 · 骨转移 */
'P-LH-0000407':[
  {date:'2024-04-10',type:'wm',title:'首诊确诊 · 肺腺癌Ⅳ期',cat:'',
   kv:[['影像','左肺下叶周围型病灶 3.8 cm'],['转移','L2/L4 骨转移，纵隔淋巴结肿大'],['TNM','cT3N2M1 Ⅳ 期'],['基因','EGFR L858R（+）'],['PS','1 分']]},
  {date:'2024-04-13',type:'tcm',title:'中医初诊 · 阴虚内热证',cat:'tcm',
   kv:[['四诊','干咳少痰、口干烦热、夜寐盗汗；舌红少苔，脉细数'],['证型','阴虚内热证'],['治法','养阴清热、润肺解毒'],['处方','养阴清肺方加减']],
   sub:'南沙参15g 北沙参15g 麦冬12g 百合15g 地骨皮12g 知母9g 白花蛇舌草30g 石上柏30g 续断15g 炙甘草6g（7剂）'},
  {date:'2024-04-18',type:'wm',title:'靶向治疗启动',cat:'',
   kv:[['靶向','奥希替尼 80 mg qd'],['骨改良','唑来膦酸 4 mg / 4 周'],['中医','养阴清热方全程'],['支持','钙剂 + 维生素 D']]},
  {date:'2024-10-15',type:'wm',title:'疗效评价（6 月）',cat:'',
   kv:[['RECIST','PR（靶病灶 -52%）'],['骨转移','L2/L4 成骨修复，骨痛消失'],['CEA','45.2 → 5.1 ng/mL'],['证候积分','15 → 6']]},
  {date:'2025-09-30',type:'fu',title:'年度随访 · 持续 PR',cat:'fu',
   kv:[['影像','肺部病灶稳定，骨转移稳定'],['不良反应','轻度皮疹、口干'],['方药调整','加天花粉、芦根生津'],['PRO','生活自理，每周八段锦 3 次']]},
  {date:'2026-08-12',type:'wm',title:'复查 · 靶向治疗 28 月',cat:'',
   kv:[['CEA','5.1 → 16.2 ng/mL'],['主诉','腰骶部隐痛复发，NRS 3 分'],['骨扫描','L2 灶代谢较前活跃'],['处置','复查基因（T790M/C797S），评估骨放疗']]},
  {date:'2026-09-20',type:'alert',title:'高优先级预警 · 骨转移进展',cat:'alert',
   kv:[['胸部 CT','新发多发结节，考虑骨转移进展'],['CEA','升至 28.9 ng/mL'],['处置','多学科会诊：局部放疗 + 抗血管方案'],['对症','中药外敷止痛，NRS 控制目标 ≤ 3 分']]}
],
/* P-LH-0000422 李** 肺癌ⅢA · 气阴两虚 · 术后失访 */
'P-LH-0000422':[
  {date:'2024-07-01',type:'wm',title:'首诊确诊 · 右肺上叶腺癌ⅢA期',cat:'',
   kv:[['影像','右肺上叶尖段占位 4.6 cm，纵隔淋巴结肿大'],['穿刺病理','浸润性腺癌，中分化'],['PS','1 分']]},
  {date:'2024-07-05',type:'tcm',title:'中医初诊 · 气阴两虚证',cat:'tcm',
   kv:[['四诊','咳嗽痰少、气短乏力、口干自汗；舌红少苔，脉细弱'],['证型','气阴两虚证'],['治法','益气养阴、扶正抗癌'],['处方','益气养阴方加减']],
   sub:'炙黄芪30g 太子参15g 白术12g 茯苓15g 麦冬12g 北沙参15g 石见穿30g 山慈菇15g 炙甘草6g（7剂）'},
  {date:'2024-07-12',type:'wm',title:'胸腔镜右上肺叶切除+系统淋巴结清扫',cat:'',
   kv:[['术后病理','浸润性腺癌 pT3N0M0 ⅢA 期'],['切缘','阴性'],['淋巴结','0/17 转移']]},
  {date:'2024-08-10',type:'wm',title:'术后辅助化疗启动',cat:'',
   kv:[['方案','培美曲塞 + 卡铂（AP）4 周期'],['中医','益气养阴方全程联合'],['肺岩宁','颗粒 1 袋 tid']]},
  {date:'2025-01-15',type:'fu',title:'辅助治疗完成 · 门诊随访',cat:'fu',
   kv:[['影像','胸部 CT 未见复发征象'],['证候积分','14 → 7'],['医嘱','每 3 月随访 1 次']]},
  {date:'2025-07-18',type:'fu',title:'半年随访 · 病情稳定',cat:'fu',
   kv:[['CEA','3.8 ng/mL'],['QLQ-C30','总体健康 72'],['PRO','可从事日常家务']]},
  {date:'2026-01-10',type:'fu',title:'末次到院随访',cat:'fu',
   kv:[['影像','胸部 CT 稳定'],['证候','气阴两虚证稳定'],['App','随访 App 提醒已开启']]},
  {date:'2026-09-06',type:'fu',title:'季度随访（计划日，未到院）',cat:'fu',
   kv:[['状态','患者未到院；多次电话未接通'],['社区协查','户籍地居委会反馈近期未见本人'],['处置','上报失访风险，继续协寻']]},
  {date:'2026-09-19',type:'alert',title:'高优先级预警 · 失访',cat:'alert',
   kv:[['信号','连续 2 次随访未到院，电话与社区协查均失联'],['处置','随访护士联合社区 48h 内上门核实'],['状态','失访登记预备']]}
],
/* P-LH-0000436 何** 结直肠癌Ⅳ · 气血亏虚 · 肺转移 */
'P-LH-0000436':[
  {date:'2024-09-16',type:'wm',title:'首诊确诊 · 升结肠腺癌Ⅳ期',cat:'',
   kv:[['影像','升结肠占位伴梗阻表现，双肺多发转移结节'],['病理','升结肠中分化腺癌'],['TNM','cT3N2M1 Ⅳ 期'],['PS','1 分']]},
  {date:'2024-09-20',type:'tcm',title:'中医初诊 · 气血亏虚证',cat:'tcm',
   kv:[['四诊','面色萎黄、头晕乏力、纳少消瘦；舌淡苔薄，脉细弱'],['证型','气血亏虚证'],['治法','益气养血、健脾扶正'],['处方','八珍汤加减']],
   sub:'炙黄芪30g 党参15g 炒白术12g 茯苓15g 当归12g 熟地黄12g 白芍12g 莪术9g 薏苡仁30g 炙甘草6g（7剂）'},
  {date:'2024-09-26',type:'wm',title:'腹腔镜右半结肠癌根治术（原发灶切除）',cat:'',
   kv:[['术后病理','中分化腺癌 pT3N2M1'],['肺转移','双肺多发类结节，最大 1.8 cm'],['术后','恢复顺利']]},
  {date:'2024-10-18',type:'wm',title:'一线化疗启动',cat:'',
   kv:[['方案','mFOLFOX6 + 贝伐珠单抗'],['中医','益气养血方全程'],['支持','针灸改善化疗纳差']]},
  {date:'2025-04-15',type:'wm',title:'疗效评价（6 月）',cat:'',
   kv:[['RECIST','PR（肺转移灶 -36%）'],['CEA','72.6 → 12.4 ng/mL'],['证候积分','16 → 10']]},
  {date:'2025-10-20',type:'fu',title:'维持治疗随访',cat:'fu',
   kv:[['方案','卡培他滨单药维持'],['影像','肺转移灶继续缩小'],['PRO','轻度乏力，生活自理']]},
  {date:'2026-03-18',type:'wm',title:'复查 · 肺转移灶进展',cat:'',
   kv:[['影像','双肺转移灶增多增大，最大 2.9 cm'],['CEA','8.6 → 24.8 ng/mL'],['判定','PD'],['换药','FOLFIRI + 贝伐珠单抗']]},
  {date:'2026-06-26',type:'fu',title:'末次到院随访',cat:'fu',
   kv:[['耐受性','化疗耐受可，Ⅱ度白细胞减少'],['证候','气血亏虚证，加强益气养血'],['计划','2 周期后复查胸部 CT']]},
  {date:'2026-09-15',type:'fu',title:'随访提醒 · 影像复查预约',cat:'fu',
   kv:[['预约','2026-09-26 医护门诊 + 胸部 CT'],['状态','等待患者到院'],['依据','随访计划 FU-20260926-01']]}
],
/* P-LH-0000446 杨** 肝癌ⅢB · 阴虚内热 · AFP 上升 */
'P-LH-0000446':[
  {date:'2024-07-19',type:'wm',title:'首诊确诊 · 原发性肝癌ⅢB期',cat:'',
   kv:[['影像','肝右叶多发病灶，最大 6.8 cm，邻近膈肌受侵'],['TNM','cT4N0M0 ⅢB 期'],['乙肝','HBsAg（+），HBV-DNA 8.6×10⁴'],['PS','1 分']]},
  {date:'2024-07-23',type:'tcm',title:'中医初诊 · 阴虚内热证',cat:'tcm',
   kv:[['四诊','胁痛隐隐、低热口干、心烦不寐；舌红少津，脉弦细数'],['证型','阴虚内热证'],['治法','养阴清热、柔肝散结'],['处方','养阴清热方加减']],
   sub:'北沙参15g 麦冬12g 生地黄15g 枸杞子15g 川楝子9g 青蒿12g 鳖甲15g 白花蛇舌草30g 莪术9g 炙甘草6g（7剂）'},
  {date:'2024-08-05',type:'wm',title:'TACE 联合系统治疗',cat:'',
   kv:[['局部','肝动脉化疗栓塞（TACE）'],['系统','仑伐替尼 + 信迪利单抗'],['基础','恩替卡韦抗病毒'],['中医','养阴清热方全程']]},
  {date:'2025-02-14',type:'wm',title:'疗效评价（6 月）',cat:'',
   kv:[['RECIST','SD（病灶部分坏死）'],['AFP','326 → 48 ng/mL'],['肝功能','Child-Pugh A5'],['证候积分','15 → 9']]},
  {date:'2025-08-20',type:'fu',title:'随访复查 · 病情稳定',cat:'fu',
   kv:[['影像','病灶稳定，碘油沉积良好'],['AFP','36 ng/mL'],['PRO','口干减轻，纳可']]},
  {date:'2026-03-16',type:'wm',title:'复查 · AFP 回升',cat:'',
   kv:[['AFP','36 → 96 ng/mL'],['影像','肝右叶病灶略增大'],['处置','系统方案调整，加量养阴清热方']]},
  {date:'2026-07-22',type:'fu',title:'末次到院随访',cat:'fu',
   kv:[['AFP','168 ng/mL'],['影像','未见明确新发病灶'],['肝功能','Child-Pugh A6'],['计划','2 月后复查 AFP + 腹部超声']]},
  {date:'2026-09-12',type:'fu',title:'随访计划日（未到院）',cat:'fu',
   kv:[['状态','患者未到院，自述无明显不适'],['随访','已电话提醒，约定 9 月下旬复诊'],['依据','随访计划 FU-20260912-01']]},
  {date:'2026-09-20',type:'alert',title:'高优先级预警 · AFP 显著升高',cat:'alert',
   kv:[['信号','区域检验互认推送 AFP 412，外院腹部超声提示新发占位'],['随访','已逾期 9 天'],['处置','48h 内安排增强 MRI，多学科评估介入']]}
],
/* P-LH-0000447 黄** 乳腺癌Ⅳ · 气阴两虚 · 肝转移 */
'P-LH-0000447':[
  {date:'2024-08-22',type:'wm',title:'首诊确诊 · 右乳浸润性导管癌Ⅳ期',cat:'',
   kv:[['影像','右乳外上象限肿块 3.6 cm，腋窝淋巴结肿大'],['转移','肝内多发转移结节（最大 2.4 cm）'],['TNM','cT3N2M1 Ⅳ 期'],['免疫组化','ER-/PR-，HER2 3+'],['PS','1 分']]},
  {date:'2024-08-26',type:'tcm',title:'中医初诊 · 气阴两虚证',cat:'tcm',
   kv:[['四诊','神疲气短、口干多汗、心烦少寐；舌红少苔，脉细弱'],['证型','气阴两虚证'],['治法','益气养阴、扶正散结'],['处方','益气养阴方加减']],
   sub:'太子参15g 黄芪30g 白术12g 茯苓15g 麦冬12g 北沙参15g 女贞子15g 莪术9g 白花蛇舌草30g 炙甘草6g（7剂）'},
  {date:'2024-09-05',type:'wm',title:'一线靶向+化疗启动',cat:'',
   kv:[['方案','紫杉醇 + 曲妥珠单抗 + 帕妥珠单抗'],['中医','益气养阴方全程'],['支持','穴位贴敷减呕']]},
  {date:'2025-03-12',type:'wm',title:'疗效评价（6 月）',cat:'',
   kv:[['RECIST','PR（肝转移灶 -42%）'],['CA15-3','186 → 32 U/mL'],['证候积分','14 → 8']]},
  {date:'2025-09-18',type:'fu',title:'维持治疗随访',cat:'fu',
   kv:[['方案','曲妥珠单抗单靶维持'],['影像','肝转移灶继续缩小'],['PRO','重返工作岗位']]},
  {date:'2026-03-20',type:'fu',title:'年度随访 · 持续 PR',cat:'fu',
   kv:[['CA15-3','28 U/mL'],['心超','LVEF 64%，心功能正常'],['证候','气阴两虚证稳定']]},
  {date:'2026-08-27',type:'fu',title:'末次到院随访',cat:'fu',
   kv:[['CA15-3','78 → 92 U/mL（波动）'],['影像','肝转移灶大小稳定，未见新发病灶'],['处置','维持原方案，密切观察标志物'],['计划','9 月底肝脏超声 + CA15-3 复查']]},
  {date:'2026-09-16',type:'alert',title:'预警 · CA15-3 波动（观察中）',cat:'alert',
   kv:[['信号','CA15-3 波动（78→92），肝转移灶影像稳定'],['级别','中，观察中'],['处置','按计划 2026-09-29 复查肝脏超声与 CA15-3']]}
],
/* P-LH-0000440 张** 结直肠癌Ⅰ · 脾虚痰湿 · 术后随访体重下降 */
'P-LH-0000440':[
  {date:'2024-01-01',type:'wm',title:'首诊确诊 · 乙状结肠癌Ⅰ期',cat:'',
   kv:[['主诉','体检肠镜发现乙状结肠肿物'],['病理','乙状结肠中分化腺癌'],['TNM','cT2N0M0 Ⅰ 期'],['影像','胸腹盆 CT 未见远处转移'],['PS','0 分']]},
  {date:'2024-01-05',type:'tcm',title:'中医初诊 · 脾虚痰湿证',cat:'tcm',
   kv:[['四诊','纳呆腹胀、大便黏滞、身重困倦；舌淡胖苔白腻，脉濡滑'],['证型','脾虚痰湿证'],['治法','健脾益气、化湿和中'],['处方','参苓白术散加减']],
   sub:'党参15g 炒白术12g 茯苓15g 山药15g 炒薏苡仁30g 砂仁6g 陈皮9g 半夏9g 莪术9g 炙甘草6g（7剂）'},
  {date:'2024-01-18',type:'wm',title:'腹腔镜乙状结肠癌根治术',cat:'',
   kv:[['术后病理','中分化腺癌 pT2N0M0'],['切缘','阴性'],['淋巴结','0/13 转移'],['辅助治疗','Ⅰ期，按指南无需辅助化疗']]},
  {date:'2024-07-10',type:'fu',title:'术后半年随访',cat:'fu',
   kv:[['影像','胸腹盆 CT 未见复发'],['CEA','2.6 ng/mL'],['证候积分','12 → 6'],['中医','健脾化湿方间断调理']]},
  {date:'2025-07-15',type:'fu',title:'年度随访 · 无病生存',cat:'fu',
   kv:[['肠镜','吻合口光滑，未见新生物'],['CEA','2.9 ng/mL'],['PRO','纳可，体重稳定，每周快走 3 次']]},
  {date:'2026-01-19',type:'fu',title:'末次到院随访',cat:'fu',
   kv:[['影像','胸腹盆 CT 稳定，未见复发'],['CEA','3.1 ng/mL'],['证候','脾虚痰湿证稳定，大便成形'],['医嘱','下半年复查']]},
  {date:'2026-09-01',type:'fu',title:'量表评定随访（计划日，未完成）',cat:'fu',
   kv:[['状态','患者未提交量表，电话自述近期胃口一般'],['项目','证候积分 / QLQ-C30 / NRS 2002 复评'],['依据','随访计划 FU-20260901-02'],['处置','标记逾期并二次提醒']]},
  {date:'2026-09-09',type:'alert',title:'预警 · 体重下降（观察中）',cat:'alert',
   kv:[['信号','App 体重记录 30 天下降 3.2 kg'],['筛查','NRS 2002 阳性（3 分）'],['级别','低，观察中'],['处置','营养师介入，健脾开胃方随证调整，2 周复评']]},
  {date:'2026-09-18',type:'fu',title:'电话随访 · 干预复评',cat:'fu',
   kv:[['症状','纳差较前改善，大便调'],['体重','较最低值回升 0.8 kg'],['计划','2026-10 上旬门诊完成量表与营养复评']]}
],
/* P-LH-0000426 杨** 胃癌Ⅳ · 阴虚内热 · 腹膜后淋巴结进展+营养风险 */
'P-LH-0000426':[
  {date:'2024-11-13',type:'wm',title:'首诊确诊 · 胃腺癌Ⅳ期',cat:'',
   kv:[['胃镜','胃窦小弯侧溃疡型肿物，环绕腔道 2/3'],['病理','低分化腺癌，HER2（-）'],['TNM','cT3N2M1 Ⅳ 期'],['转移','左锁骨上、腹膜后多发淋巴结'],['PS','1 分']]},
  {date:'2024-11-17',type:'tcm',title:'中医初诊 · 阴虚内热证',cat:'tcm',
   kv:[['四诊','胃脘灼痛、口干饥不欲食、五心烦热；舌红少苔少津，脉细数'],['证型','阴虚内热证'],['治法','养阴清热、和胃散结'],['处方','益胃汤加减']],
   sub:'北沙参15g 麦冬12g 生地黄15g 玉竹12g 石斛12g 蒲公英30g 藤梨根30g 莪术9g 炙甘草6g（7剂）'},
  {date:'2024-11-25',type:'wm',title:'一线化疗启动',cat:'',
   kv:[['方案','SOX（奥沙利铂+替吉奥）+ 信迪利单抗'],['中医','益胃汤加减全程联合'],['支持','甲氧氯普胺、PPI 对症'],['随访','每 3 周 1 周期']]},
  {date:'2025-05-20',type:'wm',title:'疗效评价（6 月）',cat:'',
   kv:[['RECIST','PR（靶病灶 -38%）'],['CA19-9','214 → 36 U/mL'],['CEA','18.6 → 4.2 ng/mL'],['证候积分','16 → 8']]},
  {date:'2025-11-24',type:'fu',title:'维持治疗随访',cat:'fu',
   kv:[['方案','替吉奥 + 信迪利单抗维持'],['影像','淋巴结继续缩小'],['营养','BMI 20.1，纳可'],['中医','阴虚内热证稳定']]},
  {date:'2026-05-03',type:'wm',title:'复查 · 疾病进展',cat:'',
   kv:[['CA19-9','68 → 386 U/mL'],['CT','腹膜后淋巴结融合增大（3.8 cm），腹水中量'],['营养','BMI 17.2，白蛋白 29 g/L'],['判定','PD，二线化疗耐受性评估差']]},
  {date:'2026-05-03',type:'alert',title:'高优先级预警 W-1050 · 进展+营养风险',cat:'alert',
   kv:[['信号','CA19-9 386、淋巴结增大、腹水增多，BMI 17.2'],['处置','MDT：最佳支持治疗为主，暂缓化疗'],['支持','肠内营养 + 养阴利水方'],['状态','患者返家调养，预警挂起待处置']]},
  {date:'2026-08-28',type:'fu',title:'App 自报 · 乏力管理',cat:'fu',
   kv:[['信号','PRO 乏力 NRS 4 分（W-1033）'],['辨证','气阴两伤，加重太子参、黄精'],['转归','2 周后乏力 NRS 2 分，W-1033 已处置']]},
  {date:'2026-09-03',type:'fu',title:'医护门诊随访（计划日，未到院）',cat:'fu',
   kv:[['状态','患者未到院，家属代诉腹胀加重、进食减少'],['项目','证候积分 / 胸腹部 CT / 营养评估'],['依据','随访计划 FU-20260903-02'],['处置','随访逾期，升级医护上门评估']]}
]
});

Object.assign(MOCK.measures, {
'P-LH-0000411':{
  syndrome:[['基线',17],['6月',7],['12月',7],['18月',10],['24月',13]],
  cea:[['基线',86.4],['6月',5.8],['12月',6.2],['18月',18.2],['24月',32.6]],
  recist:[['基线',0],['6月',-45],['12月',-46],['18月',-28],['24月',12]]
},
'P-LH-0000423':{
  syndrome:[['基线',16],['6月',9],['12月',8],['18月',11],['24月',14]],
  qlc:[['基线',55],['6月',68],['12月',70],['18月',62],['24月',52]],
  weight:[['基线',61],['6月',60],['12月',58],['18月',60],['24月',64.5]]
},
'P-LH-0000407':{
  syndrome:[['基线',15],['6月',6],['12月',6],['18月',7],['24月',9],['29月',12]],
  cea:[['基线',45.2],['6月',5.1],['12月',4.8],['18月',7.8],['24月',16.2],['29月',28.9]],
  recist:[['基线',0],['6月',-52],['12月',-56],['18月',-50],['24月',-30],['29月',-8]]
},
'P-LH-0000422':{
  syndrome:[['确诊',14],['辅助化疗末',7],['术后12月',7],['末次到院',9]],
  qlc:[['确诊',58],['辅助化疗末',70],['术后12月',72],['末次到院',69]],
  cea:[['基线',12.6],['辅助化疗末',3.2],['术后12月',3.8],['末次到院',4.1]]
},
'P-LH-0000436':{
  syndrome:[['基线',18],['6月',11],['12月',9],['18月',10],['末次到院',14]],
  cea:[['基线',72.6],['6月',12.4],['12月',14.8],['18月',38.6],['末次到院',52.3]],
  recist:[['基线',0],['6月',-36],['12月',-32],['18月',15],['末次到院',22]]
},
'P-LH-0000446':{
  syndrome:[['基线',16],['6月',8],['12月',7],['20月',11],['末次到院',13]],
  qlc:[['基线',54],['6月',68],['12月',71],['20月',63],['末次到院',58]],
  weight:[['基线',67],['6月',65],['12月',64],['20月',63.5],['末次到院',62]]
},
'P-LH-0000447':{
  syndrome:[['基线',15],['6月',8],['12月',7],['18月',7],['24月',9]],
  qlc:[['基线',56],['6月',69],['12月',74],['18月',75],['24月',71]],
  recist:[['基线',0],['6月',-42],['12月',-45],['18月',-44],['24月',-41]],
  weight:[['基线',58],['6月',57],['12月',59],['18月',60],['24月',59.5]]
},
'P-LH-0000440':{
  syndrome:[['术前',12],['术后6月',6],['术后18月',5],['末次到院',6],['2026-09',9]],
  qlc:[['术后6月',76],['术后18月',78],['末次到院',77],['2026-09',68]],
  cea:[['术前',2.6],['术后6月',2.6],['术后18月',2.9],['末次到院',3.1]],
  weight:[['2026-06',70.5],['2026-07',69.6],['2026-08',67.3],['2026-09-09',64.1],['2026-09-18',64.9]]
},
'P-LH-0000426':{
  syndrome:[['基线',16],['6月',8],['12月',9],['进展时',15],['2026-09',18]],
  qlc:[['基线',52],['6月',66],['12月',64],['进展时',48],['2026-09',41]],
  cea:[['基线',18.6],['6月',4.2],['12月',5.1],['进展时',12.8],['2026-08',22.6]],
  recist:[['基线',0],['6月',-38],['12月',-35],['进展时',26],['2026-08',42]],
  weight:[['基线',58],['6月',57],['12月',56],['进展时',49.5],['2026-08',47]]
}
});

/* ---------- 单患者 360：背景画像确定性生成器 ----------
   为患者基础信息之外的 360 分区提供逻辑自洽的虚拟背景数据：
   同 id 多次取值结果恒定（缓存）；数值与癌种/性别/年龄/证型事实一致。 */
MOCK._patientProfileCache = {};
MOCK.getPatientProfile = function(p){
  if(!p) return null;
  if(MOCK._patientProfileCache[p.id]) return MOCK._patientProfileCache[p.id];
  var num = parseInt(String(p.id).replace(/\D/g,''),10) || 0;
  function pick(arr,seed){ return arr[seed%arr.length]; }
  var h = num % 41;
  var height = p.gender==='男' ? 168+h : 157+h;
  var weightNow = p.gender==='男' ? 64+(num%19) : 55+(num%17);
  var bmi = Math.round(weightNow/((height/100)*(height/100))*10)/10;
  var sbp = 118+(num%31), dbp = 72+(num%17);
  var kps = p.status==='结案' ? pick([60,70],num) : pick([80,90,90,100],num+1);
  var eco = kps>=90?0:kps>=80?1:2;
  var allergies = pick(['否认药物及食物过敏史','青霉素皮试（+）','否认药物及食物过敏史','磺胺类过敏'],num);
  var smoke;
  if(p.gender==='男') smoke = pick(['吸烟 30 年，20 支/日，确诊后已戒','否认吸烟史','吸烟 20 年，确诊后已戒','否认吸烟史'],num);
  else smoke = pick(['否认吸烟史','否认吸烟史','既往被动吸烟较多','否认吸烟史'],num);
  var drink = pick(['否认饮酒史','偶有饮酒，确诊后已停','否认饮酒史','既往每日黄酒 2 两，已戒'],num+2);
  /* 合并基础疾病 */
  var comor = [];
  if(p.age>=60 && num%2===0) comor.push('原发性高血压（'+(sbp)+'/'+dbp+' mmHg，规律服药）');
  if(p.age>=65 && num%3===0) comor.push('2 型糖尿病（口服二甲双胍，HbA1c 6.8%）');
  if(num%5===2) comor.push(pick(['冠心病 PCI 术后（2021）','慢性浅表性胃炎','骨质疏松症','高脂血症'],num));
  if(!comor.length) comor.push('否认其他慢性基础疾病');
  /* 家族肿瘤史 */
  var fam = pick(['否认直系亲属肿瘤家族史','父亲因肺癌去世（2018）','母亲乳腺癌术后健在','兄长胃癌（2020 确诊）','否认直系亲属肿瘤家族史'],num+1);
  var contactRel = pick(['配偶','子女','配偶','子女','兄妹'],num);
  var contact = pick(['王**','李**','张**','陈**'],num+3)+'（'+contactRel+'）';
  var contactPhone = '138****'+String(1000+(num%9000));
  var occupation = pick(['退休工人','退休教师','个体经营者','务农','企业退休职工','家庭主妇'],num);
  var pathologyMap = {
    '肺癌':{t:'浸润性腺癌',site:'肺',gr:'中分化'},
    '结直肠癌':{t:'中分化腺癌',site:'结直肠',gr:'中分化'},
    '胃癌':{t:'胃腺癌',site:'胃',gr:'低-中分化'},
    '乳腺癌':{t:'浸润性导管癌',site:'乳腺',gr:'Ⅱ级'},
    '肝癌':{t:'肝细胞癌（HCC）',site:'肝',gr:'Edmondson Ⅱ级'}
  };
  var pm = pathologyMap[p.cancer] || {t:'恶性上皮源性肿瘤',site:'原发灶',gr:'中分化'};
  /* 分子检测组合：未采集纵向诊疗线的患者按癌种给出已检测面板（结果以阴性/野生为主，与表型自洽） */
  var panelMap = {
    '肺癌':[['EGFR 基因突变','19del / L858R 等未见突变'],['ALK 融合','阴性（Ventana IHC）'],['ROS1 / KRAS','阴性'],['PD-L1 TPS','10%（22C3）']],
    '结直肠癌':[['KRAS / NRAS','野生型'],['BRAF V600E','阴性'],['MMR','pMMR（MLH1/MSH2/MSH6/PMS2 均表达）']],
    '胃癌':[['HER-2','2+ → FISH 阴性'],['EBV','EBER 阴性'],['MSI','MSS']],
    '乳腺癌':[['ER / PR','ER 80%（+），PR 60%（+）'],['HER-2','2+ → FISH 阴性'],['Ki-67','30%（+）']],
    '肝癌':[['HBsAg','阳性，HBV-DNA 低载量'],['AFP','见纵向指标'],['Child-Pugh','A5']]
  };
  var prof = {
    bloodType: pick(['A','B','O','AB'],num)+' 型 · Rh（+）',
    height: height, weight: weightNow, bmi: bmi,
    sbp: sbp, dbp: dbp, temp: (36.4+(num%6)/10).toFixed(1),
    kps: kps, ecog: eco,
    allergies: allergies, smoke: smoke, drink: drink,
    comorbid: comor, family: fam,
    occupation: occupation,
    contact: contact, contactPhone: contactPhone,
    pathology: pm,
    molecular: panelMap[p.cancer] || [['通用分子面板','未见明显异常']]
  };
  MOCK._patientProfileCache[p.id] = prof;
  return prof;
};

/* ============================================================
   中医「诊→证→治则→治法」知识引擎（依据附件方法论文档与研究截图融合）
   ============================================================ */

/* ---------- 1. 诊-证-治-法 逻辑路径（8 段，对齐设计流程图） ---------- */
MOCK.tcmPathSteps = [
  {key:'患者基本信息', ic:'user', fields:'姓名/性别/年龄 · 病史/家族史 · 生活习惯 · 体质', demo:'男 · 62 岁 · 吸烟史 30 年 · 气虚体质'},
  {key:'中西医诊断', ic:'clipboard-list', fields:'西医诊断（病名/分期/病理） · 中医病名', demo:'肺积（西医：右肺腺癌 ⅢA 期）'},
  {key:'证候辨识', ic:'brain', fields:'证候名称 · 四诊构成 · 证候积分 · 判断依据', demo:'气阴两虚证 · 积分 24 · 舌红少苔脉细弱'},
  {key:'治则制定', ic:'git-branch', fields:'补虚/泻实 · 治则名称 · 治则来源 · 证-则对应', demo:'益气养阴、扶正抗癌（《中医内科学》）'},
  {key:'治法选择', ic:'leaf', fields:'汤剂/中成药/针灸/推拿/拔罐/艾灸 · 剂量选穴 · 疗程', demo:'益气养阴方加减 + 足三里/三阴交针刺'},
  {key:'治疗过程', ic:'activity', fields:'方药随症加减 · 联合方式 · 执行与依从', demo:'化疗同步中药 + 艾灸；每周 2 次，连续 8 周'},
  {key:'疗效观察', ic:'heart-pulse', fields:'证候积分/症状/舌脉 · RECIST/标志物 · QoL · AE', demo:'证候积分 24→15 · RECIST PR · QLQ +12'},
  {key:'数据分析与反馈', ic:'network', fields:'路径分析 · 证-治-效关联 · 反哺临床与科研', demo:'气阴两虚路径 PFS +3.2 月，纳入经验图谱'}
];

/* ---------- 2. 七类数据要素与结构化字段 ---------- */
MOCK.tcmDataElements7 = [
  {no:'01', name:'患者基本信息', core:false, fields:'人口学 · 既往史/家族史 · 生活习惯 · 中医体质 · 过敏史', demo:'老年男性、吸烟史、气虚体质'},
  {no:'02', name:'中医证候信息', core:true, fields:'证候名称 · 主症/舌象/脉象/体质/心理 · 证候积分 · 证候演变 · 判断依据', demo:'气阴两虚证；积分 24→15；术后向气血调和演变'},
  {no:'03', name:'中医治则信息', core:false, fields:'补虚/泻实分类 · 治则名称 · 治则来源（经典/指南/传承） · 证-则对应', demo:'气阴两虚证 → 益气养阴'},
  {no:'04', name:'中医治法信息', core:false, fields:'汤剂/中成药/针灸/推拿/拔罐/艾灸 · 用药剂量 · 选穴 · 频率疗程 · 联合方式', demo:'益气养阴方 + 足三里针刺，每周 2 次×8 周'},
  {no:'05', name:'西医治疗信息', core:false, fields:'诊断分期 · 化疗/靶向/免疫 · 手术/放疗/介入 · OS/PFS/DFS · 不良反应', demo:'AP 方案 4 周期 + EGFR-TKI 维持'},
  {no:'06', name:'中西医结合方案', core:false, fields:'联合策略 · 治则与西医方案匹配互补 · 联合有效性/安全性', demo:'中药辅助化疗减毒增效；针灸促术后康复'},
  {no:'07', name:'整合疗效评估', core:false, fields:'证候积分/症状/舌脉 · 瘤体/标志物/影像 · QoL · 随访复发转移与生存', demo:'PFS +3.2 月、证候积分下降 37.5%、QLQ +12'}
];

/* ---------- 3. 中医知识关系网络（症-证-病-方-药） ----------
   type：symptom 症状 / lab 理化指标 / syndrome 证候 / disease 疾病
         formula 方剂 / herb 中药 / west 西药；坐标为 SVG viewBox 内绝对坐标 */
MOCK.knowledgeGraph = {
  w:960, h:560,
  zones:[
    {name:'临床表现', x:28, y:52, w:300, h:360},
    {name:'诊断', x:388, y:52, w:380, h:360},
    {name:'临床疗法', x:28, y:432, w:904, h:104}
  ],
  nodes:[
    {id:'s1', label:'咳嗽', type:'symptom', x:108, y:130},
    {id:'s2', label:'神疲乏力', type:'symptom', x:108, y:212},
    {id:'s3', label:'口干少津', type:'symptom', x:108, y:294},
    {id:'s4', label:'纳呆便溏', type:'symptom', x:108, y:376},
    {id:'l1', label:'CEA', type:'lab', x:272, y:130},
    {id:'l2', label:'CD4/CD8', type:'lab', x:272, y:212},
    {id:'l3', label:'IL-6', type:'lab', x:272, y:294},
    {id:'z1', label:'气阴两虚证', type:'syndrome', x:486, y:150},
    {id:'z2', label:'脾虚痰湿证', type:'syndrome', x:486, y:252},
    {id:'z3', label:'阴虚内热证', type:'syndrome', x:486, y:354},
    {id:'d1', label:'肺癌', type:'disease', x:688, y:252},
    {id:'f1', label:'益气养阴方', type:'formula', x:196, y:486},
    {id:'h1', label:'黄芪', type:'herb', x:414, y:486},
    {id:'h2', label:'北沙参', type:'herb', x:556, y:486},
    {id:'w1', label:'EGFR-TKI', type:'west', x:786, y:486}
  ],
  /* rel：dialectic 辨证 / epi 证候流行病学 / symlab 症-指标 /
     herbsym 药症 / herbsyn 药证 / formsyn 方证 / compose 药物组成 /
     herbwest 中西药 / herbdis 药病 */
  edges:[
    {s:'s1', t:'z1', rel:'dialectic'},
    {s:'s2', t:'z1', rel:'dialectic'},
    {s:'s3', t:'z1', rel:'dialectic'},
    {s:'s4', t:'z2', rel:'dialectic'},
    {s:'z1', t:'d1', rel:'epi'},
    {s:'z2', t:'d1', rel:'epi'},
    {s:'z3', t:'d1', rel:'epi'},
    {s:'s1', t:'l3', rel:'symlab'},
    {s:'s2', t:'l2', rel:'symlab'},
    {s:'s3', t:'l2', rel:'symlab'},
    {s:'h1', t:'s2', rel:'herbsym'},
    {s:'h2', t:'s3', rel:'herbsym'},
    {s:'h1', t:'z1', rel:'herbsyn'},
    {s:'h2', t:'z1', rel:'herbsyn'},
    {s:'f1', t:'z1', rel:'formsyn'},
    {s:'f1', t:'h1', rel:'compose'},
    {s:'f1', t:'h2', rel:'compose'},
    {s:'h2', t:'w1', rel:'herbwest'},
    {s:'w1', t:'d1', rel:'herbdis'}
  ],
  relLegend:[
    {rel:'dialectic', name:'辨证（症→证）', color:'#BC5B4B'},
    {rel:'epi', name:'证候流行病学（证↔病）', color:'#BC5B4B'},
    {rel:'symlab', name:'症 ↔ 理化指标', color:'#8A97A5'},
    {rel:'herbsym', name:'药症关系', color:'#C99A4B'},
    {rel:'herbsyn', name:'药证关系', color:'#C99A4B'},
    {rel:'formsyn', name:'方证关系', color:'#6B9080'},
    {rel:'compose', name:'方剂药物组成', color:'#8a703b'},
    {rel:'herbdis', name:'药病关系', color:'#5F8299'},
    {rel:'herbwest', name:'中药 ↔ 西药', color:'#8A97A5'}
  ]
};

/* ---------- 4. 症状表型精准分层（复杂网络 · 9 类人群） ---------- */
MOCK.phenotypeMethod = {
  points:['以中医症状作为分型标准','以复杂网络为计算框架','结合临床表型及分子特征'],
  levels:[
    {key:'症状', color:'#6B9080'},
    {key:'证型', color:'#C2A36B'},
    {key:'疾病', color:'#5F8299'},
    {key:'通路', color:'#BC7F6E'}
  ],
  conclusion:'临床和分子特征的一致性表明，基于中医症状表型的划分是精确疾病分类的有效方法。',
  pub:'CMPB 2019（Computer Methods and Programs in Biomedicine，SCI，IF=3.424）'
};
MOCK.phenotypeModules = [
  {id:'M1',  name:'气虚乏力群', level:'症状', pct:23.8, n:1864, x:150, y:150, feats:'神疲乏力 · 气短自汗', mol:'CD4 ↓、慢性炎症通路活化', consist:86},
  {id:'M2',  name:'阴虚津亏群', level:'症状', pct:18.1, n:1417, x:360, y:96,  feats:'口干烦热 · 舌红少苔', mol:'自噬/mTOR 信号相关', consist:82},
  {id:'M3',  name:'痰湿困脾群', level:'症状', pct:16.7, n:1308, x:560, y:150, feats:'纳呆痰多 · 苔腻便溏', mol:'脂代谢与糖代谢紊乱', consist:79},
  {id:'M6',  name:'气阴两虚群', level:'证型', pct:12.5, n:979,  x:740, y:92,  feats:'典型气阴两虚证', mol:'免疫低下 + 氧化应激', consist:88},
  {id:'M7',  name:'脾虚痰湿群', level:'证型', pct:9.7,  n:760,  x:250, y:300, feats:'脾虚痰湿证 · 化疗后多见', mol:'胃肠黏膜修复相关', consist:81},
  {id:'M10', name:'阴虚内热群', level:'证型', pct:6.9,  n:540,  x:450, y:268, feats:'放化疗/靶向后阴虚内热', mol:'炎症小体与凋亡通路', consist:84},
  {id:'M14B',name:'肺癌富集群', level:'疾病', pct:5.4,  n:423,  x:640, y:300, feats:'模块向肺癌显著富集', mol:'EGFR/PI3K 通路重叠', consist:90},
  {id:'M25', name:'消化道肿瘤群', level:'疾病', pct:4.0,  n:313,  x:838, y:236, feats:'胃/结直肠癌疾病富集', mol:'Wnt/JAK-STAT 重叠', consist:87},
  {id:'M36', name:'通路驱动群', level:'通路', pct:2.9,  n:227,  x:916, y:352, feats:'抗原呈递/JAK-STAT 驱动', mol:'免疫抗原加工通路', consist:92}
];
/* 复杂网络边：type=co 同层共现（虚线）/ flow 层级演进（实线箭头）；w=关联强度 1~9 */
MOCK.phenotypeEdges = [
  {s:'M1',  t:'M2',  type:'co',   w:6, label:'乏力与口干共现'},
  {s:'M1',  t:'M3',  type:'co',   w:4, label:'气虚生痰倾向'},
  {s:'M2',  t:'M3',  type:'co',   w:3, label:'阴虚痰湿互见'},
  {s:'M6',  t:'M10', type:'co',   w:5, label:'气阴两虚兼内热'},
  {s:'M7',  t:'M10', type:'co',   w:4, label:'脾虚兼阴虚'},
  {s:'M1',  t:'M6',  type:'flow', w:8, label:'症状群聚为证型'},
  {s:'M2',  t:'M6',  type:'flow', w:9, label:'症状群聚为证型'},
  {s:'M2',  t:'M10', type:'flow', w:7, label:'症状群聚为证型'},
  {s:'M3',  t:'M7',  type:'flow', w:9, label:'症状群聚为证型'},
  {s:'M6',  t:'M14B',type:'flow', w:7, label:'证型向疾病富集'},
  {s:'M7',  t:'M14B',type:'flow', w:5, label:'证型向疾病富集'},
  {s:'M10', t:'M14B',type:'flow', w:6, label:'证型向疾病富集'},
  {s:'M14B',t:'M25', type:'co',   w:4, label:'跨癌种共病'},
  {s:'M14B',t:'M36', type:'flow', w:8, label:'疾病模块下沉至通路'},
  {s:'M25', t:'M36', type:'flow', w:6, label:'疾病模块下沉至通路'}
];
/* 症状分层测算模拟器：sym=症状名，m=对应模块；命中模块症状数越多，匹配越高 */
MOCK.phenotypeSim = {
  title:'症状分层测算',
  desc:'勾选患者当前症状，系统按复杂网络模块特征实时测算九类人群的归属概率，辅助临床快速定位表型分层。',
  symptoms:[
    {sym:'神疲乏力', m:'M1'},
    {sym:'少气懒言', m:'M1'},
    {sym:'气短自汗', m:'M1'},
    {sym:'口干咽燥', m:'M2'},
    {sym:'五心烦热', m:'M2'},
    {sym:'潮热盗汗', m:'M2'},
    {sym:'纳呆食少', m:'M3'},
    {sym:'痰多苔腻', m:'M3'},
    {sym:'大便溏薄', m:'M3'},
    {sym:'倦怠兼口干', m:'M6'},
    {sym:'自汗与盗汗并见', m:'M6'},
    {sym:'化疗后乏力纳差', m:'M7'},
    {sym:'形体偏胖、苔白腻', m:'M7'},
    {sym:'放化疗后低热', m:'M10'},
    {sym:'心烦失眠、舌红', m:'M10'},
    {sym:'久咳胸痛', m:'M14B'},
    {sym:'咯血或痰中带血', m:'M14B'},
    {sym:'胃脘/腹痛不适', m:'M25'},
    {sym:'便血或排便异常', m:'M25'},
    {sym:'反复感染、免疫低下', m:'M36'}
  ]
};

/* ---------- 5. 数据标准化四件套 ---------- */
MOCK.standardBases = [
  {name:'中医证候标准化系统', desc:'统一证候分类、定义与积分标准的中医证候库；接入常见病证候评分量表；NLP 语义识别将辨证语言自动归类为证候。', tags:['证候库','证候量表','NLP 归类']},
  {name:'治则与治法字典', desc:'明确常用治则（补气/活血/解表/清热等）及治则-治法对应关系（如针灸行气活血），并为 AI 模型提供训练语料。', tags:['治则字典','治法字典','AI 语料']},
  {name:'诊→证→治→法逻辑路径', desc:'以「路径」字段记录就诊辨证路径与治疗效果、随访结果，支撑治疗路线图分析与临床路径优化。', tags:['路径字段','路线图分析']},
  {name:'中西医病名映射表', desc:'西医病名、中医病名、证候与治疗方式对齐关联，保障中西医数据融合分析。', tags:['病名映射','数据融合']}
];
MOCK.diseaseNameMap = [
  {wm:'肺癌', tcm:'肺积 · 息贲', code:'GB/T 38336 / TCMLS'},
  {wm:'胃癌', tcm:'胃脘痛 · 噎膈 · 反胃', code:'GB/T 38336 / TCMLS'},
  {wm:'结直肠癌', tcm:'肠蕈 · 脏毒 · 锁肛痔', code:'GB/T 38336 / TCMLS'},
  {wm:'乳腺癌', tcm:'乳岩 · 乳石痈', code:'GB/T 38336 / TCMLS'},
  {wm:'肝癌', tcm:'肝积 · 肥气 · 鼓胀', code:'GB/T 38336 / TCMLS'}
];

/* ---------- 6. 结构化录入示范：胃癌（痰湿阻络） ---------- */
MOCK.gastricCase = {
  tcmName:'胃脘痛', syndrome:'痰湿阻络证',
  scoreBasis:'痰多 · 食欲不振 · 舌苔厚腻 · 脉弦滑', score:'12 分',
  principle:'化痰通络、健脾化湿',
  method:'中药汤剂：二陈汤加减；针灸：足三里 · 中脘 · 内关',
  combo:'化疗 + 艾灸 + 香砂六君子汤辅助',
  pfs:'+3 月', scoreAfter:'12 → 6 分'
};

/* ---------- 7. 名老中医经验传承示范：薛伯寿 · 宣透解毒饮 ---------- */
MOCK.expertHeritage = {
  expert:'薛伯寿', title:'名老中医 · 外感热病',
  formula:'宣透解毒饮',
  herbs:['连翘','蝉蜕','黄芩','甘草','北柴胡'], herbTotal:12,
  symptoms:'发热而烦 · 咽痛 · 纳差 · 大便干 · 小便色黄 · 舌质红或尖红 · 苔薄白黄 · 脉浮数或滑数',
  disease:'急性上呼吸道感染',
  syndrome:'外感温热，邪在卫气，表里俱热',
  adjust:[
    {cond:'咳嗽', add:'蜜麻黄 · 炒苦杏仁'},
    {cond:'痰热', add:'麸炒冬瓜子 · 芦根'},
    {cond:'恶心、口苦', add:'法半夏 · 生姜'},
    {cond:'胃寒不舒', add:'醋香附 · 陈皮 · 紫苏叶'}
  ],
  patent:'该成果已获新药专利',
  miningPath:['医案结构化采集','症-证-法-方关联挖掘','核心处方「宣透解毒饮」发现','新药专利转化'],
  cases:[
    {date:'医案 01', t:'外感温热、卫气同病：宣透解毒饮', d:'发热 39.2℃，24 小时热退，咽痛 NRS 3→0，纳差改善'},
    {date:'医案 02', t:'咳嗽明显：宣透解毒饮加减', d:'加蜜麻黄、炒苦杏仁，咳嗽 5 日，3 剂而愈，大便通调'},
    {date:'医案 03', t:'痰热偏重：清热化痰', d:'加麸炒冬瓜子、芦根，黄痰消退，小便转清，脉转缓和'},
    {date:'医案 04', t:'湿热夹胃寒不舒：和胃透邪', d:'加法半夏、生姜、醋香附、陈皮，热退胃和，表里俱解'}
  ]
};
