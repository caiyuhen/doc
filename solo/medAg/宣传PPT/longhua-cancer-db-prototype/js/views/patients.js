/* ============ 视图：患者全景（EMPI 列表 + 中西医整合诊疗线抽屉） ============ */
Views.patients = (function(){
  var state = {kw:'',cancer:'全部',status:'全部',syn:'全部',page:1};

  function kvCard(kv){
    return '<div class="tl-card"><div class="tl-kv">'+kv.map(function(p){
      return '<span><b>'+esc(p[0])+'</b><span class="v">'+esc(p[1])+'</span></span>';
    }).join('')+'</div></div>';
  }

  /* 时间轴节点 */
  function tlItem(n){
    var typeCls = n.type==='tcm'?' tcm':n.type==='fu'?' fu':n.type==='alert'?' alert':'';
    var badge = n.type==='tcm'?'<span class="tag tag-gold">中医</span>'
      : n.type==='fu'?'<span class="tag tag-blue">随访</span>'
      : n.type==='alert'?'<span class="tag tag-red">预警</span>'
      : '<span class="tag tag-gray">西医</span>';
    return '<div class="tl-item"><div class="tl-node'+typeCls+'"><span class="ic" style="color:'
      +(n.type==='tcm'?'var(--gold)':n.type==='fu'?'var(--blue)':n.type==='alert'?'var(--red)':'var(--primary)')+'"></span></div>'
      + '<div class="tl-date">'+esc(n.date)+'</div>'
      + '<div class="tl-title">'+esc(n.title)+badge+'</div>'
      + kvCard(n.kv)
      + (n.sub?'<div class="rx-detail">'+icon('leaf',12)+'<span>'+esc(n.sub)+'</span></div>':'')
      + '</div>';
  }

  /* 纵向指标卡 */
  function measureBlock(m){
    var blocks = [
      {key:'syndrome',name:'证候积分（越低越好）',color:'#C2A36B',suffix:' 分'},
      {key:'qlc',name:'QLQ-C30 总体健康（越高越好）',color:'#6B9080',suffix:''},
      {key:'cea',name:'CEA 肿瘤标志物',color:'#BC7F6E',suffix:' ng/mL'},
      {key:'recist',name:'RECIST 靶病灶变化',color:'#5F8299',suffix:'%'},
      {key:'weight',name:'体重变化',color:'#8AA39B',suffix:' kg'}
    ];
    return blocks.filter(function(b){return m[b.key];}).map(function(b){
      var seq=m[b.key];
      return '<div class="card card-pad measure-pad"><div class="m-title">'+b.name+'</div>'
        + Chart.line({labels:seq.map(function(s){return s[0];}),height:150,
          series:[{name:b.name,color:b.color,data:seq.map(function(s){return s[1];}),area:b.key==='qlc'}],
          yfmt:function(v){return v;},legend:false})
        + '<div class="m-end">'+seq[seq.length-1][0]+'：<b>'+seq[seq.length-1][1]+b.suffix+'</b></div></div>';
    }).join('');
  }

  /* ============ 单患者 360 全景聚合 ============ */
  function riskSituation(p,warns,fus){
    var openW = warns.filter(function(w){return w.status==='待处置';});
    var watchW = warns.filter(function(w){return w.status==='观察中';});
    var overdue = fus.filter(function(f){return f.status==='逾期';});
    var todo = fus.filter(function(f){return f.status==='待处理';});
    var level, tone, title, lines;
    if(openW.length){
      level='high'; tone='red';
      title='高风险 · 需立即处置';
      lines = openW.map(function(w){return w.signal;});
      if(overdue.length) lines.push('随访计划已逾期 '+overdue.length+' 项');
    } else if(overdue.length || watchW.length){
      level='mid'; tone='amber';
      title='中风险 · 需关注跟进';
      lines = overdue.map(function(f){return f.type+'（'+f.planDate+'）已逾期';});
      watchW.forEach(function(w){lines.push(w.signal);});
    } else if(p.status==='结案'){
      level='closed'; tone='gray';
      title='已结案';
      lines = ['患者已结案，保留历史档案与随访回顾'];
    } else {
      level='low'; tone='green';
      title='平稳 · 按计划在管';
      lines = [todo.length?('下一次'+todo[0].type+'：'+todo[0].planDate):'随访计划均已完成，暂无待办'];
    }
    return {level:level,tone:tone,title:title,lines:lines,
      stat:{open:openW.length,watch:watchW.length,overdue:overdue.length,todo:todo.length}};
  }

  function sparkCard(name,seq,color,suffix){
    return '<div class="card card-pad p360-spark"><div class="spk-name">'+esc(name)+'</div>'
      + '<div class="spk-svg">'+Chart.spark(seq.map(function(s){return s[1];}),color,150,34)+'</div>'
      + '<div class="spk-end"><b>'+seq[seq.length-1][1]+'</b>'+esc(suffix||'')+'<span class="muted"> · '+esc(seq[seq.length-1][0])+'</span></div></div>';
  }

  function fuLine(f){
    return '<div class="p360-row"><div class="p360-row-main"><span class="p360-id">'+esc(f.id)+'</span>'
      + '<b>'+esc(f.type)+'</b><span class="muted">'+esc(f.planDate)+' · '+esc(f.doc)+'</span>'
      + '<div class="p360-sub">'+f.items.map(function(i){return esc(i);}).join('、')+'</div></div>'
      + statusPill(f.status)+'</div>';
  }

  function warnLine(w){
    var lvCls = w.level==='高'?'tag-red':w.level==='中'?'tag-amber':'tag-blue';
    return '<div class="p360-row"><div class="p360-row-main"><span class="p360-id">'+esc(w.id)+'</span>'
      + '<span class="tag '+lvCls+'">'+esc(w.level)+'</span><span class="muted">'+esc(w.time)+'</span>'
      + '<div class="p360-sub">'+esc(w.signal)+'</div></div>'
      + statusPill(w.status)+'</div>';
  }

  function cohortLine(c){
    return '<div class="p360-row p360-cohort"><div class="p360-row-main">'
      + '<span class="p360-id">'+esc(c.cohort)+'</span><b>'+esc(c.cohortName)+'</b>'
      + '<div class="p360-sub">'+icon('calendar-heart',11)+' 入组 '+esc(c.joined)+'　负责人 '+esc(c.owner)
      + '　k='+esc(c.k)+'　队列导出 '+c.exports+' 次</div>'
      + (c.note?'<div class="p360-note">'+icon('git-branch',11)+' '+esc(c.note)+'</div>':'')
      + '</div>'+statusPill(c.status)+'</div>';
  }

  function section(ic,t,tone,extra){
    return '<div class="p360-sec-t'+(tone?' '+tone:'')+'">'+icon(ic,14)+'<span>'+t+'</span>'+(extra||'')+'</div>';
  }

  /* 在诊疗线 kv 中按正则查找最近一次匹配 */
  function tlFind(tl,re){
    for(var i=tl.length-1;i>=0;i--){
      var kv=tl[i].kv||[];
      for(var j=0;j<kv.length;j++){
        if(re.test(kv[j][0])) return {date:tl[i].date,k:kv[j][0],v:kv[j][1]};
      }
    }
    return null;
  }

  /* 诊疗阶段轨迹 */
  var PHASE_RULES=[
    {t:'确诊',re:/确诊|首诊/},
    {t:'手术',re:/切除|根治术/},
    {t:'一线治疗',re:/一线|辅助化疗|化疗 第|治疗启动|靶向治疗启动|系统治疗启动/},
    {t:'疗效评估',re:/疗效评价|疗效评估/},
    {t:'维持治疗',re:/维持/},
    {t:'进展/复发',re:/进展|复发预警/}
  ];
  function phaseRail(tl,p){
    var phases=[];
    if(tl.length){
      tl.forEach(function(n){
        PHASE_RULES.forEach(function(r){
          if(phases.some(function(x){return x.t===r.t;})) return;
          if(r.re.test(n.title)) phases.push({t:r.t,d:n.date});
        });
      });
      var order=PHASE_RULES.map(function(r){return r.t;});
      phases.sort(function(a,b){return order.indexOf(a.t)-order.indexOf(b.t);});
      if(phases.length) phases[phases.length-1].cur=true;
    }else{
      phases.push({t:'确诊',d:p.dxDate});
      if(p.status==='结案') phases.push({t:'已结案',d:p.lastVisit,cur:true});
      else if(p.status==='失访') phases.push({t:'失访',d:p.lastVisit,cur:true});
      else phases.push({t:p.warn?'需关注复评':'在管治疗',d:p.lastVisit,cur:true});
    }
    return '<div class="p360-phases">'+phases.map(function(x,i){
      return '<div class="p360-phase'+(x.cur?' cur':'')+'"><span class="p360-ph-dot"></span>'
        +'<span class="p360-ph-t">'+esc(x.t)+'</span><span class="p360-ph-d">'+esc(x.d)+'</span></div>'
        +(i<phases.length-1?'<span class="p360-ph-line"></span>':'');
    }).join('')+'</div>';
  }

  /* 分子标志物 · 基因检测 */
  function molCls(k,v){
    if(/PD-?L1|Ki-?67|TPS/.test(k)) return 'tag-blue';
    if(/野生|阴性|MSS|pMMR/.test(v)) return 'tag-green';
    if(/（\+）|阳性|突变|del|扩增/.test(v)) return 'tag-amber';
    return 'tag-blue';
  }
  function molSection(tl,prof,p){
    var seen={}, rows=[];
    function add(k,v,date){
      var nk=k.replace(/\s/g,'');
      if(seen[nk]) return;
      seen[nk]=1;
      String(v).split(/，|；|,/).forEach(function(part){
        part=part.trim();
        if(part) rows.push({k:k,v:part,date:date,cls:molCls(k,part)});
      });
    }
    tl.forEach(function(n){
      (n.kv||[]).forEach(function(kv){
        if(/基因|HER-?2|KRAS|NRAS|BRAF|EGFR|ALK|ROS1|PD-?L1|MMR|MSI|EBV|EBER|Ki-?67|^ER|^PR/.test(kv[0]))
          add(kv[0],kv[1],n.date);
      });
    });
    if(!rows.length && prof){
      prof.molecular.forEach(function(mv){ add(mv[0],mv[1],p.dxDate+' 前后'); });
    }
    if(!rows.length) return '<div class="p360-mini-empty">分子检测结果未归集，建议完善基因面板后回填</div>';
    return '<div class="p360-mols">'+rows.map(function(r){
      return '<div class="p360-mol"><span class="p360-mol-k">'+esc(r.k)+'</span>'
        +'<span class="tag '+r.cls+'">'+esc(r.v)+'</span>'
        +'<span class="muted p360-mol-d">'+esc(r.date)+'</span></div>';
    }).join('')+'</div>';
  }

  /* 治疗用药 · 中西医整合时序 */
  function medSections(tl,p){
    var wm=[], tcm=[], aes=[];
    function push(arr,date,label,extra){
      var sig=label+(extra?' · '+extra:'');
      if(arr.some(function(x){return x.sig===sig;})) return;
      arr.push({date:date,sig:sig});
    }
    tl.forEach(function(n){
      if(n.type==='tcm'){
        (n.kv||[]).forEach(function(kv){
          if(/处方|治法/.test(kv[0])) push(tcm,n.date,kv[1]);
        });
        if(n.sub) push(tcm,n.date,'辨证方药（君臣佐使）',n.sub.slice(0,24)+'…');
      }
      (n.kv||[]).forEach(function(kv){
        if(/^方案$|靶向|止吐|^换药$|^支持$|骨改良|^基础$/.test(kv[0])) push(wm,n.date,kv[1]);
        if(/院内制剂|中医外治|中药外洗|针灸|^中医$/.test(kv[0])) push(tcm,n.date,kv[1]);
        if(/^AE$|不良反应|神经毒性/.test(kv[0])){
          if(!aes.some(function(x){return x.v===kv[1];})) aes.push({date:n.date,v:kv[1]});
        }
      });
    });
    function col(ic,title,arr,tone){
      var body;
      if(!arr.length){
        body='<div class="p360-mini-empty">历史用药时序随诊疗记录归集后展示<br>当前方案：'+esc(p.plan)+'</div>';
      }else{
        body=arr.map(function(x){
          return '<div class="p360-med"><span class="muted">'+esc(x.date)+'</span><span>'+esc(x.sig)+'</span></div>';
        }).join('');
      }
      return '<div class="p360-meds '+tone+'"><div class="p360-meds-h">'+icon(ic,13)+esc(title)
        +(arr.length?' <span class="muted">('+arr.length+')</span>':'')+'</div>'+body+'</div>';
    }
    var h='<div class="p360-medwrap">'+col('syringe','西药 · 化疗/靶向/支持',wm,'wm')
      +col('leaf','中医 · 方药/院内制剂/外治',tcm,'tcm')+'</div>';
    if(aes.length){
      h+='<div class="p360-aes"><span class="p360-aes-k">不良事件</span>'
        +aes.slice(-3).map(function(a){return '<span class="p360-ae">'+esc(a.date)+' '+esc(a.v)+'</span>';}).join('')+'</div>';
    }
    return h;
  }

  /* 疗效评估快照 */
  function effSnapshot(tl,m){
    var recist=tlFind(tl,/RECIST/);
    var pfs=tlFind(tl,/^PFS/);
    var cea=m&&m.cea?m.cea[m.cea.length-1]:null;
    var syn=m&&m.syndrome?m.syndrome[m.syndrome.length-1]:null;
    if(!recist&&!pfs&&!cea&&!syn) return null;
    var tone=function(v){
      return /PR|CR/.test(v)?'good':/PD/.test(v)?'bad':'';
    };
    var stats=[
      {k:'RECIST 最近评效',v:recist?recist.v:'—',c:recist?tone(recist.v):''},
      {k:'PFS 无进展',v:pfs?pfs.v:'—',c:''},
      {k:'CEA 末次',v:cea?cea[1]+' ng/mL':'—',c:''},
      {k:'证候积分 末次',v:syn?syn[1]+' 分':'—',c:'good'}
    ];
    return '<div class="p360-eff">'+stats.map(function(s){
      return '<div class="p360-eff-c"><span class="p360-eff-k">'+esc(s.k)+'</span><b class="'+s.c+'">'+esc(s.v)+'</b></div>';
    }).join('')+'</div>';
  }

  /* 检查 · 影像 · 内镜 */
  function imagingSection(tl){
    var rows=[];
    tl.forEach(function(n){
      (n.kv||[]).forEach(function(kv){
        if(/影像|肠镜|骨扫描|超声|MRI|CT/.test(kv[0])) rows.push({date:n.date,k:kv[0],v:kv[1]});
      });
    });
    rows=rows.slice(-6);
    if(!rows.length) return '<div class="p360-mini-empty">影像、内镜与超声报告随诊疗记录归集后在此展示</div>';
    return '<div class="p360-rows">'+rows.map(function(r){
      return '<div class="p360-row"><div class="p360-row-main"><span class="muted">'+esc(r.date)+'</span>'
        +'<b>'+esc(r.k)+'</b><div class="p360-sub">'+esc(r.v)+'</div></div></div>';
    }).join('')+'</div>';
  }

  /* 背景画像 · 社会人口与生命体征 */
  function bgSection(pr){
    var left=[
      ['血型',pr.bloodType],
      ['身高 / 体重',pr.height+' cm / '+pr.weight+' kg（BMI '+pr.bmi+'）'],
      ['血压 / 体温',pr.sbp+'/'+pr.dbp+' mmHg · '+pr.temp+' ℃'],
      ['KPS / ECOG',pr.kps+' 分 / '+pr.ecog+' 分'],
      ['过敏史',pr.allergies]
    ];
    var right=[
      ['吸烟 / 饮酒',pr.smoke+'；'+pr.drink],
      ['合并基础疾病',pr.comorbid.join('；')],
      ['家族肿瘤史',pr.family],
      ['职业 / 暴露',pr.occupation],
      ['紧急联系人',pr.contact+'　'+pr.contactPhone]
    ];
    function col(rows){
      return '<div class="p360-bg-c">'+rows.map(function(r){
        return '<div><span class="p360-k">'+esc(r[0])+'</span><span>'+esc(r[1])+'</span></div>';
      }).join('')+'</div>';
    }
    return '<div class="grid g-2 p360-diag">'+col(left)+col(right)+'</div>';
  }

  /* AI 医护简报 */
  function aiBrief(p,d,sit){
    var txt='患者'+p.name+'，'+p.gender+p.age+' 岁，'+p.dxDate+' 确诊'+p.cancer
      +'（'+p.tnm+' '+p.stage+' 期）；中医辨证'+p.syn+'（'+p.constitution+'），'
      +'目前接受「'+p.plan+'」。整体态势：'+sit.title+'。';
    var rec=[];
    if(sit.stat.open) rec.push('48 小时内完成待处置预警闭环，必要时提前复查');
    if(sit.stat.overdue) rec.push('优先补做逾期随访并核实未到院原因');
    if(sit.stat.watch) rec.push('持续跟踪观察中指标，按计划复评');
    var todoFu=d.fus.filter(function(f){return f.status==='待处理';})[0];
    if(todoFu) rec.push('按计划于 '+todoFu.planDate+' 完成'+todoFu.type);
    rec.push('坚持中西医整合维持治疗，定期推送 PRO 随访问卷');
    return '<div class="p360-ai"><div class="p360-ai-txt">'+icon('brain',14)+'<span>'+esc(txt)+'</span></div>'
      +'<div class="p360-ai-rec"><span class="p360-ai-k">下一步建议</span>'
      +rec.map(function(r){return '<span class="p360-chip">'+esc(r)+'</span>';}).join('')+'</div>'
      +'<div class="p360-ai-note">'+icon('check-circle',12)+'<span>以上摘要由专病库智能体基于结构化数据自动生成，仅供临床与科研参考，具体诊疗以主治医师判断为准。</span></div></div>';
  }

  function build360(p,d){
    /* d: {tl,m,fus,warns,pcs,consent,profile} */
    var sit = riskSituation(p,d.warns,d.fus);
    var h = '';
    /* 1. 态势条 */
    h += '<div class="p360-banner p360-'+sit.tone+'"><div class="p360-b-l">'
      + '<div class="p360-b-title">'+icon('activity',15)+'<span>'+esc(sit.title)+'</span></div>'
      + '<ul class="p360-b-lines">'+sit.lines.map(function(l){return '<li>'+esc(l)+'</li>';}).join('')+'</ul></div>'
      + '<div class="p360-b-r">'
      + '<div class="p360-stat"><b>'+sit.stat.open+'</b><span>待处置预警</span></div>'
      + '<div class="p360-stat"><b>'+sit.stat.watch+'</b><span>观察中</span></div>'
      + '<div class="p360-stat"><b>'+sit.stat.overdue+'</b><span>逾期随访</span></div>'
      + '<div class="p360-stat"><b>'+sit.stat.todo+'</b><span>待处理</span></div>'
      + '</div></div>';

    /* 2. 诊疗阶段轨迹 */
    h += '<div class="card card-pad">'+section('workflow','诊疗阶段轨迹 · 关键节点')
      + phaseRail(d.tl,p)+'</div>';

    /* 3. 中西医诊断画像 */
    var patho = tlFind(d.tl,/病理/) || (d.profile?{v:d.profile.pathology.t+'（'+d.profile.pathology.gr+'）'}:null);
    var funcSt = d.profile?'KPS '+d.profile.kps+' / ECOG '+d.profile.ecog:null;
    h += '<div class="card card-pad">'+section('stethoscope','诊断画像 · 中西医整合','gold')
      + '<div class="grid g-2 p360-diag">'
      + '<div class="p360-diag-c"><div class="p360-diag-h">西医</div>'
      + '<div><span class="p360-k">癌种分期</span>'+tag(p.cancer,'blue')+' '+esc(p.tnm)+' '+p.stage+' 期</div>'
      + (patho?'<div><span class="p360-k">病理类型</span>'+esc(patho.v)+'</div>':'')
      + (funcSt?'<div><span class="p360-k">功能状态</span>'+esc(funcSt)+'</div>':'')
      + '<div><span class="p360-k">确诊日期</span>'+esc(p.dxDate)+'</div>'
      + '<div><span class="p360-k">当前方案</span>'+esc(p.plan)+'</div></div>'
      + '<div class="p360-diag-c tcm"><div class="p360-diag-h">中医</div>'
      + '<div><span class="p360-k">证型</span>'+tag(p.syn,'gold')+'</div>'
      + '<div><span class="p360-k">体质</span>'+esc(p.constitution)+'</div>'
      + '<div><span class="p360-k">主治</span>'+esc(p.doc)+'</div></div>'
      + '</div></div>';

    /* 4. 治疗用药 · 中西医整合 */
    h += '<div class="card card-pad">'+section('pill','治疗用药 · 中西医整合时序','blue')
      + medSections(d.tl,p)+'</div>';

    /* 5. 分子标志物 */
    h += '<div class="card card-pad">'+section('microscope','分子标志物 · 基因检测','gold')
      + molSection(d.tl,d.profile,p)+'</div>';

    /* 6. 疗效评估快照 */
    var eff = effSnapshot(d.tl,d.m);
    h += '<div class="card card-pad">'+section('clipboard-list','疗效评估快照','green')
      + (eff||'<div class="p360-mini-empty">评效数据随诊疗记录归集后展示（RECIST / PFS / CEA / 证候积分）</div>')
      + '</div>';

    /* 7. 纵向指标迷你趋势 */
    h += section('activity','关键指标 · 纵向迷你趋势','blue',
      '<span class="muted p360-sec-extra">完整图表见「纵向指标」页签</span>');
    if(d.m){
      var sp = [
        {key:'syndrome',name:'证候积分',color:'#C2A36B',suffix:' 分'},
        {key:'qlc',name:'QLQ-C30',color:'#6B9080',suffix:''},
        {key:'cea',name:'CEA',color:'#BC7F6E',suffix:' ng/mL'},
        {key:'recist',name:'RECIST',color:'#5F8299',suffix:'%'},
        {key:'weight',name:'体重',color:'#8AA39B',suffix:' kg'}
      ].filter(function(b){return d.m[b.key];});
      h += '<div class="grid g-3">'+sp.map(function(b){
        return sparkCard(b.name,d.m[b.key],b.color,b.suffix);
      }).join('')+'</div>';
    } else {
      h += '<div class="empty p360-empty"><div class="e-t">暂无结构化纵向指标</div><div class="e-s">该患者仅登记基本信息，指标采集后在此汇总</div></div>';
    }

    /* 8. 检查影像 */
    h += '<div class="card card-pad">'+section('image','检查 · 影像 · 内镜','blue')
      + imagingSection(d.tl)+'</div>';

    /* 9. 随访计划 */
    h += '<div class="card card-pad">'+section('calendar-heart','随访计划与依从 ('+d.fus.length+')','blue')
      + (d.fus.length?'<div class="p360-rows">'+d.fus.map(fuLine).join('')+'</div>'
        : '<div class="p360-mini-empty">暂无随访计划，可通过底部「安排随访」创建</div>')+'</div>';

    /* 10. 预警事件 */
    h += '<div class="card card-pad">'+section('bell','预警事件 ('+d.warns.length+')',
        d.warns.some(function(w){return w.status==='待处置';})?'red':'blue')
      + (d.warns.length?'<div class="p360-rows">'+d.warns.map(warnLine).join('')+'</div>'
        : '<div class="p360-mini-empty">无预警记录，风险监测运行中</div>')+'</div>';

    /* 11. 科研队列 */
    h += '<div class="card card-pad">'+section('flask-conical','所属科研队列 ('+d.pcs.length+')','gold')
      + (d.pcs.length?'<div class="p360-rows">'+d.pcs.map(cohortLine).join('')+'</div>'
        : '<div class="p360-mini-empty">尚未入组科研队列，可通过底部「加入科研队列」发起</div>')+'</div>';

    /* 12. 背景画像 */
    if(d.profile){
      h += '<div class="card card-pad">'+section('users','背景画像 · 社会人口 / 生命体征','green')
        + bgSection(d.profile)+'</div>';
    }

    /* 13. 知情同意 / 伦理 / 匿名度 */
    h += '<div class="card card-pad">'+section('shield-check','知情同意 · 伦理 · 匿名度','green');
    if(d.consent){
      h += '<div class="p360-consent"><div class="p360-consent-top"><span class="p360-id">'+esc(d.consent.id)+'</span>'
        + tag(d.consent.withdraw?'已撤回':'有效', d.consent.withdraw?'red':'green')
        + '<span class="muted">签署 '+esc(d.consent.date)+' · 伦理批件 '+esc(d.consent.ethics)+'</span></div>'
        + '<div class="p360-scope"><span class="p360-k">授权范围</span>'+esc(d.consent.scope)+'</div></div>';
    } else {
      h += '<div class="p360-consent"><div class="p360-consent-top"><span class="p360-id">'+esc(p.consent)+'</span>'
        + tag('已签署','green')+'</div>'
        + '<div class="p360-scope muted">同意书明细归档中，患者表登记匿名度 k='+p.k+'，授权范围以纸质/电子原件为准。</div></div>';
    }
    h += '<div class="p360-kbar"><span class="p360-kbar-l">匿名化等级 k='+p.k+'</span>'
      + '<div class="progress"><div class="progress-bar" style="width:'+(Math.min(100,p.k/9*100))+'%"></div></div>'
      + '<span class="muted p360-kbar-r">k 越高，再识别风险越低（上限 k=9）</span></div>';
    h += '</div>';

    /* 14. AI 医护简报 */
    h += aiBrief(p,d,sit);
    return h;
  }

  /* 患者详情抽屉 */
  function openPatient(id){
    Promise.all([
      API.getPatient(id),API.getTimeline(id),API.getMeasures(id),
      API.getPatientFollowups(id),API.getPatientWarnings(id),API.getPatientCohorts(id)
    ]).then(function(res){
      var p=res[0], tl=res[1], m=res[2], fus=res[3], warns=res[4], pcs=res[5];
      if(!p){ toast('未找到该患者','error'); return; }
      var sortByDate = function(a,b,fa,fb,desc){
        var da=a[fa]||a[fb], db=b[fb]||b[fa];
        return desc?(da<db?1:-1):(da>db?1:-1);
      };
      fus.sort(function(a,b){return sortByDate(a,b,'planDate','planDate',false);});
      warns.sort(function(a,b){return sortByDate(a,b,'time','time',true);});
      Promise.all([API.getPatientConsent(id,p.consent),API.getPatientProfile(p)]).then(function(r2){
        renderDrawer(p,tl,m,fus,warns,pcs,r2[0],r2[1]);
      });
    });
  }

  function renderDrawer(p,tl,m,fus,warns,pcs,consent,profile){
      var head = '<div class="card card-pad">'
        + '<div style="display:flex;align-items:flex-start;gap:13px">'
        + '<div class="avatar" style="width:46px;height:46px;font-size:17px">'+esc(p.name.slice(0,1))+'</div>'
        + '<div style="flex:1;min-width:0"><div style="font-size:17px;font-weight:650;display:flex;align-items:center;gap:9px">'
        + esc(p.name)+'<span class="tag tag-gray">'+esc(p.gender)+' · '+p.age+' 岁</span></div>'
        + '<div class="muted" style="font-size:12px;margin-top:3px">'+esc(p.id)+' · EMPI 主索引</div></div>'
        + statusPill(p.status)+'</div>'
        + '<div class="divider"></div>'
        + descList([
          ['癌种 / 分期',tag(p.cancer,'blue')+' '+esc(p.tnm)+' <span class="muted">'+p.stage+' 期</span>'],
          ['中医证型',tag(p.syn,'gold')+' 体质：'+esc(p.constitution)],
          ['确诊日期',esc(p.dxDate)+'　主治：'+esc(p.doc)],
          ['当前方案',esc(p.plan)],
          ['知情同意',tag('已签署','green')+' '+esc(p.consent)+'　匿名度 k='+p.k],
          ['最近就诊',esc(p.lastVisit)+(p.warn?'　'+tag(p.warn,'red'):'')]
        ],92)
        + '</div>';

      var pane360 = build360(p,{tl:tl,m:m,fus:fus,warns:warns,pcs:pcs,consent:consent,profile:profile});
      var body = head
        + '<div class="d-tabs"><div class="d-tab on" data-t="p360">360 全景</div>'
        + '<div class="d-tab" data-t="line">诊疗线时间轴</div>'
        + '<div class="d-tab" data-t="measure">纵向指标</div></div>'
        + '<div id="dPane360" class="d-pane on">'+pane360+'</div>'
        + '<div id="dPaneLine" class="d-pane"><div class="soft-note" style="margin-bottom:14px">'
        + icon('timeline-icon',15)+'<span>以诊疗点串联为诊疗线：西医诊疗、中医辨证处方、随访复评与复发预警纵向贯通。</span></div>'
        + (tl.length?'<div class="timeline">'+tl.map(tlItem).join('')+'</div>'
          : '<div class="empty"><div class="e-t">该患者暂无纵向诊疗线</div><div class="e-s">完整数据样例请查看 P-LH-0000137 等 3 例患者</div></div>')
        + '</div>'
        + '<div id="dPaneMeasure" class="d-pane">'
        + (m?'<div class="grid g-2">'+measureBlock(m)+'</div>'
          : '<div class="empty"><div class="e-t">暂无结构化纵向指标</div><div class="e-s">该患者仅登记基本信息</div></div>')
        + '</div>';

      var footer = '<button class="btn btn-secondary" data-fu="'+esc(p.id)+'">'+icon('calendar-heart',14)+'安排随访</button>'
        + '<button class="btn btn-primary" data-cohort>'+icon('flask-conical',14)+'加入科研队列</button>';

      var dr = openDrawer({title:p.name,sub:p.id+' · '+p.cancer+' '+p.stage+'期 · '+p.syn,body:body,footer:footer});
      $$('.d-tab',dr.el).forEach(function(t){
        t.addEventListener('click',function(){
          $$('.d-tab',dr.el).forEach(function(x){x.classList.remove('on');});
          t.classList.add('on');
          var k=t.getAttribute('data-t');
          $('#dPane360',dr.el).classList.toggle('on',k==='p360');
          $('#dPaneLine',dr.el).classList.toggle('on',k==='line');
          $('#dPaneMeasure',dr.el).classList.toggle('on',k==='measure');
        });
      });
      $('[data-fu]',dr.el).addEventListener('click',function(){
        dr.close(); go('followup'); toast('已跳转随访管理，可为 '+p.name+' 安排计划','success');
      });
      $('[data-cohort]',dr.el).addEventListener('click',function(){
        dr.close(); go('cohorts'); toast('已跳转科研队列','');
      });
  }

  function paint(root){
    API.listPatients(state).then(function(list){
      var synOpts = ['全部'].concat(Array.prototype.slice.call(MOCK.patients).reduce(function(a,p){
        if(a.indexOf(p.syn)<0)a.push(p.syn);return a;
      },[]));
      var card = tableCard({
        rows:list, size:10, page:state.page, clickRow:true,
        emptyText:'没有符合筛选条件的患者',
        columns:[
          {title:'患者',render:function(p){return '<div class="cell-main">'+esc(p.name)+'</div><div class="cell-sub">'+esc(p.id)+'</div>';}},
          {title:'基本信息',render:function(p){return esc(p.gender)+' · '+p.age+' 岁<div class="cell-sub">确诊 '+esc(p.dxDate)+'</div>';}},
          {title:'癌种 / 分期',render:function(p){return tag(p.cancer,'blue')+'<div class="cell-sub">'+esc(p.tnm)+' '+p.stage+'期</div>';}},
          {title:'中医证型',render:function(p){return tag(p.syn,'gold')+'<div class="cell-sub">'+esc(p.constitution)+'</div>';}},
          {title:'当前方案',render:function(p){return esc(p.plan);}},
          {title:'风险',render:function(p){return p.warn?tag(p.warn,'red'):'<span class="tag tag-green tag-dot">平稳</span>';}},
          {title:'状态',render:function(p){return statusPill(p.status);}},
          {title:'操作',render:function(p){return '<div class="ops"><button class="op-link" data-open="'+esc(p.id)+'">诊疗线</button><button class="op-link" data-fu="'+esc(p.id)+'">随访</button></div>';}}
        ],
        onRowClick:function(id){ openPatient(id); }
      });

      var filterHtml = pageHead('患者全景','以 EMPI 贯穿的患者列表与中西医整合诊疗线（共 48 例明细，统计口径 20.4 万）',
        '<button class="btn btn-secondary btn-sm" id="pAdd">'+icon('plus',14)+'手工录入</button>'
        +'<button class="btn btn-primary btn-sm" id="pExport">'+icon('download',14)+'导出列表</button>')
        + '<div class="card card-pad filter-bar" style="margin-bottom:16px">'
        + '<div class="search-mini"><div class="icon">'+icon('search',14)+'</div>'
        + '<input class="input" id="fKw" placeholder="搜索姓名 / 患者 ID" style="width:200px" value="'+esc(state.kw)+'"></div>'
        + '<select class="select" id="fCancer" style="width:130px"><option>全部</option>'
        + MOCK.cohortOptions.cancer.map(function(c){return '<option '+(state.cancer===c?'selected':'')+'>'+c+'</option>';}).join('')+'</select>'
        + '<select class="select" id="fStatus" style="width:120px"><option>全部</option>'
        + ['在管','结案','失访'].map(function(c){return '<option '+(state.status===c?'selected':'')+'>'+c+'</option>';}).join('')+'</select>'
        + '<select class="select" id="fSyn" style="width:150px">'+synOpts.map(function(c){return '<option '+(state.syn===c?'selected':'')+'>'+c+'</option>';}).join('')+'</select>'
        + '<button class="btn btn-ghost btn-sm" id="fReset">重置</button>'
        + '<span class="muted" style="margin-left:auto;font-size:12.5px">命中 '+list.length+' 例</span>'
        + '</div>';

      root.innerHTML = filterHtml;
      root.appendChild(card);

      function reload(){ state.page=1; paint(root); }
      var t;
      $('#fKw',root).addEventListener('input',function(e){
        state.kw=e.target.value; clearTimeout(t); t=setTimeout(reload,260);
      });
      $('#fCancer',root).addEventListener('change',function(e){state.cancer=e.target.value;reload();});
      $('#fStatus',root).addEventListener('change',function(e){state.status=e.target.value;reload();});
      $('#fSyn',root).addEventListener('change',function(e){state.syn=e.target.value;reload();});
      $('#fReset',root).addEventListener('click',function(){
        state={kw:'',cancer:'全部',status:'全部',syn:'全部',page:1};paint(root);
      });
      $('#pAdd',root).addEventListener('click',function(){
        openModal({title:'手工录入患者',body:'<div class="field"><label>姓名</label><input class="input" placeholder="请输入姓名"></div>'
          +'<div class="field"><label>癌种</label><select class="select">'+MOCK.cohortOptions.cancer.map(function(c){return '<option>'+c+'</option>';}).join('')+'</select></div>'
          +'<div class="soft-note">'+icon('check-circle',15)+'<span>录入后将进入 ODS 贴源层，经去重、标准化后写入 OMOP CDM。</span></div>',
          footer:'<button class="btn btn-secondary" data-close>取消</button><button class="btn btn-primary" id="paOk">保存</button>',
          onMount:function(m,close){ $('#paOk',m).addEventListener('click',function(){close();toast('患者已录入并进入清洗流程','success');}); }});
      });
      $('#pExport',root).addEventListener('click',function(){ toast('患者列表 CSV 已导出（演示）','success'); });

      $$('[data-open]',root).forEach(function(b){
        b.addEventListener('click',function(e){e.stopPropagation();openPatient(b.getAttribute('data-open'));});
      });
      $$('[data-fu]',root).forEach(function(b){
        b.addEventListener('click',function(e){
          e.stopPropagation(); go('followup');
        });
      });
    });
  }

  function mount(root){ paint(root); }

  return {mount:mount, openPatient:openPatient};
})();
