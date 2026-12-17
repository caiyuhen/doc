/* ============ 视图：院内制剂 RWE（证-治-效证据 + 名老中医经验 + 转化证据包） ============ */
Views.rwe = (function(){

  /* 解析 PFS 获益文本中的月数，无法解析返回 null */
  function parsePfs(s){
    if(s==null) return null;
    var m = String(s).match(/-?\d+(\.\d+)?/);
    return m ? Number(m[0]) : null;
  }

  /* 制剂卡片 */
  function prepCard(p){
    var pfsHtml = p.pfsDelta==='-'
      ? '<span class="muted">PFS 数据收集中</span>'
      : '<b style="color:var(--primary-dk)">PFS '+esc(p.pfsDelta)+'</b>';
    return '<div class="card card-pad" data-prep="'+esc(p.id)+'" style="cursor:pointer">'
      + '<div style="display:flex;align-items:flex-start;gap:10px">'
      + '<span class="kpi-ic" style="margin:0;background:var(--gold-soft);color:#8a703b;width:38px;height:38px;border-radius:9px">'+icon('pill',18)+'</span>'
      + '<div style="flex:1;min-width:0"><div style="font-size:15px;font-weight:650">'+esc(p.name)+'</div>'
      + '<div class="muted" style="font-size:12px;margin-top:2px">'+esc(p.form)+' · '+esc(p.id)+'</div></div>'
      + statusPill(p.status==='在转化'?'进行中':'待处理')
      + '</div>'
      + '<div class="divider"></div>'
      + '<div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px">'+tag(p.indication,'gold')+tag(fmt(p.n)+' 例','blue')+'</div>'
      + '<div class="grid g-2">'
      + '<div><div class="muted" style="font-size:11.5px">证候积分下降</div>'
      + '<div style="font-size:17px;font-weight:650;color:var(--primary-dk);margin-top:2px">'+p.synDown+'%</div></div>'
      + '<div><div class="muted" style="font-size:11.5px">PFS 获益</div>'
      + '<div style="font-size:15px;font-weight:600;margin-top:4px">'+pfsHtml+'</div></div>'
      + '</div>'
      + '<div class="muted mt12" style="font-size:12px;display:flex;align-items:center;gap:5px">'
      + icon('book-open',13)+'点击查看证-治-效证据与联用分析</div>'
      + '</div>';
  }

  /* 制剂详情抽屉 */
  function openPrep(p){
    var pfsM = parsePfs(p.pfsDelta);
    var chartData = [{label:'证候积分下降',value:p.synDown,color:'#6B9080'}];
    if(pfsM!=null) chartData.push({label:'PFS 获益（月）',value:pfsM,color:'#C2A36B'});

    var aeCls = p.ae==='无'||p.ae.indexOf('未见')===0 ? '' : 'warn';

    var comboTags = ['AP 化疗','EGFR-TKI','放疗同步','针灸联合','扶正培本'].map(function(t){return tag(t,'gray');}).join(' ');

    var body = '<div class="card card-pad"><div class="card-title">基本信息</div>'
      + descList([
        ['制剂名称',esc(p.name)+' '+tag(p.form,'gold')],
        ['制剂编号',esc(p.id)],
        ['适应证',tag(p.indication,'gold')],
        ['用药队列',fmt(p.n)+' 例'],
        ['转化状态',statusPill(p.status==='在转化'?'进行中':'待处理')]
      ],92)+'</div>'

      + '<div class="card card-pad mt16"><div class="card-title">疗效证据</div>'
      + '<div class="card-sub mt8">证候积分下降幅度与 PFS 获益（多队列纵向对比基线）</div>'
      + '<div class="mt12">'+Chart.bar({data:chartData,showVal:true,
          tipfmt:function(v){return v;}})+'</div>'
      + '<div class="legend"><i style="background:#6B9080"></i>证候积分下降（%）'
      + (pfsM!=null?'<i style="background:#C2A36B;margin-left:10px"></i>PFS 获益（月）':'')
      + '</div></div>'

      + '<div class="card card-pad mt16"><div class="card-title">AE 安全性</div>'
      + '<div class="soft-note '+aeCls+' mt12">'+icon('shield-check',15)
      + '<span>'+esc(p.ae)+'（基于 '+fmt(p.n)+' 例用药队列的人用经验随访）</span></div></div>'

      + '<div class="card card-pad mt16"><div class="card-title">联用分析</div>'
      + '<div class="card-sub mt8">与西医治疗及中医非药物疗法的联合使用模式</div>'
      + '<div style="display:flex;flex-wrap:wrap;gap:7px;margin-top:10px">'+comboTags+'</div></div>';

    var footer = '<button class="btn btn-secondary" data-cohorts>'+icon('users',14)+'查看用药队列</button>'
      + '<button class="btn btn-primary" data-trading>'+icon('store',14)+'挂牌转化</button>';

    var dr = openDrawer({title:p.name,sub:p.id+' · '+p.indication+' · n='+fmt(p.n),body:body,footer:footer});
    $('[data-cohorts]',dr.el).addEventListener('click',function(){
      dr.close(); go('cohorts');
      toast('已跳转科研队列，可查看 '+p.name+' 用药队列','');
    });
    $('[data-trading]',dr.el).addEventListener('click',function(){
      dr.close(); go('trading');
      toast('已跳转数据交易，可发起 '+p.name+' 证据产品挂牌','success');
    });
  }

  /* 专家卡 */
  function expertCard(e){
    return '<div class="card card-pad" data-expert="'+esc(e.id)+'" style="cursor:pointer">'
      + '<div style="display:flex;align-items:flex-start;gap:11px">'
      + '<div class="avatar" style="width:44px;height:44px;font-size:17px">'+esc(e.name.slice(0,1))+'</div>'
      + '<div style="flex:1;min-width:0"><div style="font-size:15px;font-weight:650">'+esc(e.name)+'</div>'
      + '<div class="muted" style="font-size:12px;margin-top:3px;line-height:1.5">'+esc(e.title)+'</div></div></div>'
      + '<div class="divider"></div>'
      + '<div style="display:flex;gap:8px;align-items:center">'
      + tag('医案 '+fmt(e.cases),'blue')+tag('学术经验','gold')+'</div>'
      + '<div class="muted mt12" style="font-size:12px;line-height:1.6">'+esc(e.patterns)+'</div>'
      + '<div class="muted mt8" style="font-size:12px;display:flex;align-items:center;gap:5px">'
      + icon('book-open',13)+'点击查看代表性医案</div>'
      + '</div>';
  }

  /* 专家医案弹窗 */
  function openExpert(e){
    var cases = [
      {date:'医案 01',t:'肺癌术后气阴两虚：益气养阴、扶正抗癌',d:'证候积分 24→15，QLQ-C30 总体健康提升 12 分，随访 18 月无复发'},
      {date:'医案 02',t:'化疗后脾虚痰湿：健脾化湿、和胃降逆',d:'恶心乏力 2 级转 0 级，按期完成 4 周期化疗'},
      {date:'医案 03',t:'靶向治疗阴虚内热：养阴清热、润肺生津',d:'皮疹腹泻减轻，证候积分下降 11%，PFS 超同类基线 2.1 月'},
      {date:'医案 04',t:'晚期带瘤生存：扶正为主、祛邪为辅',d:'KPS 稳定 12 月，PRO 疼痛 NRS 5→2，生活质量维持良好'}
    ];
    var tl = '<div class="timeline">'+cases.map(function(c){
      return '<div class="tl-item"><div class="tl-node tcm"><span class="ic" style="color:var(--gold)"></span></div>'
        + '<div class="tl-date">'+esc(c.date)+' · '+esc(e.name)+' 辨证思路</div>'
        + '<div class="tl-title">'+esc(c.t)+'</div>'
        + '<div class="tl-card"><div style="font-size:12.5px;color:var(--ink-2);line-height:1.6">'+esc(c.d)+'</div></div>'
        + '</div>';
    }).join('')+'</div>';

    var body = '<div class="soft-note" style="margin-bottom:14px">'+icon('brain',15)
      + '<span>'+esc(e.title)+'。'+esc(e.patterns)+'。以下为结构化代表性医案（共 '+fmt(e.cases)+' 例，节选 4 例）。</span></div>' + tl;

    openModal({title:e.name+' · 名老中医医案',body:body,large:true,
      footer:'<button class="btn btn-secondary" data-close>关闭</button><button class="btn btn-primary" id="rwe-ex-ok">纳入经验图谱</button>',
      onMount:function(m,close){
        $('#rwe-ex-ok',m).addEventListener('click',function(){
          close();
          toast(e.name+' 医案规律已纳入名老中医经验图谱','success');
        });
      }});
  }

  /* 传承示范卡片（薛伯寿·宣透解毒饮） */
  function heritageCard(h){
    return '<div class="card card-pad kn-her-card" data-heritage style="cursor:pointer">'
      + '<div style="display:flex;align-items:flex-start;gap:11px">'
      + '<span class="kn-her-ic">'+icon('award',18)+'</span>'
      + '<div style="flex:1;min-width:0">'
      + '<div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">'
      + '<div style="font-size:15px;font-weight:650">'+esc(h.expert)+' · '+esc(h.formula)+'</div>'
      + '<span class="kn-patent">'+icon('star',12)+esc(h.patent)+'</span></div>'
      + '<div class="muted" style="font-size:12px;margin-top:3px">'+esc(h.title)+' · 基于 '+h.herbTotal+' 味药物的核心处方发现研究</div>'
      + '</div></div>'
      + '<div class="divider"></div>'
      + '<div style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px">'
      + h.herbs.map(function(x){return tag(x,'gold');}).join('')
      + '<span class="tag tag-gray">等 '+h.herbTotal+' 味</span></div>'
      + '<div class="muted" style="font-size:12px;line-height:1.6">'+esc(h.syndrome)+' · '+esc(h.disease)+'</div>'
      + '<div class="muted mt12" style="font-size:12px;display:flex;align-items:center;gap:5px">'
      + icon('book-open',13)+'点击查看处方发现路径、随症加减与医案</div>'
      + '</div>';
  }

  /* 传承示范详情弹窗 */
  function openHeritage(h){
    var path = '<div class="kn-her-path">'+h.miningPath.map(function(p, i){
      var arrow = i<h.miningPath.length-1 ? '<span class="kn-her-parrow">'+icon('chevron-right',14)+'</span>' : '';
      return '<span class="kn-her-pstep">'+esc(p)+'</span>'+arrow;
    }).join('')+'</div>';

    var adjust = '<div class="grid g-2">'+h.adjust.map(function(a){
      return '<div class="kn-her-adj"><div style="font-size:12.5px;font-weight:650;color:var(--ink)">'
        + esc(a.cond)+'</div><div class="muted" style="font-size:12px;margin-top:3px">'+esc(a.add)+'</div></div>';
    }).join('')+'</div>';

    var tl = '<div class="timeline">'+h.cases.map(function(c){
      return '<div class="tl-item"><div class="tl-node tcm"><span class="ic" style="color:var(--gold)"></span></div>'
        + '<div class="tl-date">'+esc(c.date)+'</div>'
        + '<div class="tl-title">'+esc(c.t)+'</div>'
        + '<div class="tl-card"><div style="font-size:12.5px;color:var(--ink-2);line-height:1.6">'+esc(c.d)+'</div></div>'
        + '</div>';
    }).join('')+'</div>';

    var body = '<div class="soft-note" style="margin-bottom:14px">'+icon('brain',15)
      + '<span>基于挖掘分析的名老中医经验传承示范：从结构化医案中发现核心处方「'+esc(h.formula)+'」，'+esc(h.patent)+'。</span></div>'

      + '<div class="card card-pad"><div class="card-title">处方发现路径</div>'
      + '<div class="mt12">'+path+'</div></div>'

      + '<div class="card card-pad mt16"><div class="card-title">'+esc(h.formula)+' · 处方信息</div>'
      + '<div class="card-sub mt8">'+esc(h.disease)+' · '+esc(h.syndrome)+'</div>'
      + descList([
        ['核心药物', h.herbs.map(function(x){return tag(x,'gold');}).join(' ') + ' <span class="tag tag-gray">共 '+h.herbTotal+' 味</span>'],
        ['适应症候', esc(h.symptoms)]
      ],88)+'</div>'

      + '<div class="card card-pad mt16"><div class="card-title">随症加减</div>'
      + '<div class="mt12">'+adjust+'</div></div>'

      + '<div class="card card-pad mt16"><div class="card-title">代表性医案（节选 '+h.cases.length+' 例）</div>'
      + '<div class="mt12">'+tl+'</div></div>';

    openModal({title:h.expert+' · '+h.formula+' · 处方发现研究',body:body,large:true,
      footer:'<button class="btn btn-secondary" data-close>关闭</button><button class="btn btn-primary" id="rwe-her-ok">纳入经验图谱</button>',
      onMount:function(m,close){
        $('#rwe-her-ok',m).addEventListener('click',function(){
          close();
          toast(h.formula+' 处方规律与加减体系已纳入经验图谱','success');
        });
      }});
  }

  /* 转化证据包表 */
  function packageCard(list){
    return tableCard({
      rows:list, size:10, emptyText:'暂无转化证据包',
      columns:[
        {title:'证据包',render:function(k){return '<div class="cell-main">'+esc(k.id)+'</div><div class="cell-sub">'+esc(k.prep)+'</div>';}},
        {title:'阶段',render:function(k){return statusPill(k.status==='审评沟通中'?'审查中':(k.status==='证据整理'?'进行中':'已完成'));}},
        {title:'证据内容',render:function(k){return esc(k.evidence);}},
        {title:'日期',render:function(k){return esc(k.date);}},
        {title:'状态',render:function(k){return tag(k.status,k.status==='审评沟通中'?'amber':(k.status==='证据整理'?'blue':'green'));}}
      ]
    });
  }

  function mount(root){
    Promise.all([API.listPreps(),API.listExperts(),API.listRwePackages(),API.getExpertHeritage()]).then(function(res){
      var preps=res[0], experts=res[1], packages=res[2], heritage=res[3];

      var totalN=preps.reduce(function(a,p){return a+p.n;},0);

      var html = pageHead('院内制剂 RWE','证-治-效纵向证据沉淀 · 名老中医经验转化 · 证据包对接审评与挂牌',
          '<button class="btn btn-secondary btn-sm" id="rwe-syn">'+icon('refresh-cw',14)+'同步诊疗数据</button>'
          + '<button class="btn btn-primary btn-sm" id="rwe-new">'+icon('plus',14)+'新增证据包</button>')
        + '<div class="grid g-4">'
        + '<div class="card kpi"><div class="kpi-top">在转化制剂'+icon('pill',14)+'</div>'
        + '<div class="kpi-value">'+preps.length+'<span class="kpi-unit">个</span></div>'
        + '<div class="kpi-delta up">'+icon('check-circle',13)+'覆盖 '+fmt(totalN)+' 例用药经验</div></div>'
        + '<div class="card kpi"><div class="kpi-top">平均证候积分下降'+icon('leaf',14)+'</div>'
        + '<div class="kpi-value">'+(preps.reduce(function(a,p){return a+p.synDown;},0)/preps.length).toFixed(1)+'<span class="kpi-unit">%</span></div>'
        + '<div class="kpi-delta up">证-治-效纵向可追溯</div></div>'
        + '<div class="card kpi"><div class="kpi-top">名老中医'+icon('brain',14)+'</div>'
        + '<div class="kpi-value">'+experts.length+'<span class="kpi-unit">位</span></div>'
        + '<div class="kpi-delta flat">结构化医案 '+fmt(experts.reduce(function(a,e){return a+e.cases;},0))+' 例</div></div>'
        + '<div class="card kpi"><div class="kpi-top">转化证据包'+icon('file-text',14)+'</div>'
        + '<div class="kpi-value">'+packages.length+'<span class="kpi-unit">个</span></div>'
        + '<div class="kpi-delta" style="color:var(--amber)">'+icon('clock',13)+'1 个审评沟通中</div></div>'
        + '</div>'

        + '<div class="section-t mt24">院内制剂证据</div>'
        + '<div class="grid g-3">'+preps.map(prepCard).join('')+'</div>'

        + '<div class="section-t mt24">名老中医经验库</div>'
        + '<div class="grid g-3">'+experts.map(expertCard).join('')+'</div>'

        + '<div class="section-t mt24">名老中医经验传承示范</div>'
        + '<div class="grid g-2">'+heritageCard(heritage)+'</div>'

        + '<div class="section-t mt24">转化证据包</div>'
        + '<div id="rwe-pkg-mount"></div>';

      root.innerHTML = html;

      var pkgM=$('#rwe-pkg-mount',root);
      pkgM.appendChild(packageCard(packages));

      $$('[data-prep]',root).forEach(function(c){
        c.addEventListener('click',function(){
          var id=c.getAttribute('data-prep');
          for(var i=0;i<preps.length;i++){ if(preps[i].id===id){openPrep(preps[i]);break;} }
        });
      });
      $$('[data-expert]',root).forEach(function(c){
        c.addEventListener('click',function(){
          var id=c.getAttribute('data-expert');
          for(var i=0;i<experts.length;i++){ if(experts[i].id===id){openExpert(experts[i]);break;} }
        });
      });
      $$('[data-heritage]',root).forEach(function(c){
        c.addEventListener('click',function(){ openHeritage(heritage); });
      });
      $('#rwe-syn',root).addEventListener('click',function(){
        var b=$('#rwe-syn',root); b.disabled=true;
        setTimeout(function(){ b.disabled=false; toast('已从诊疗线同步最新证-治-效数据','success'); },700);
      });
      $('#rwe-new',root).addEventListener('click',function(){
        toast('请先在制剂卡中查看证据完整度，再发起证据包','');
        document.getElementById('rwe-pkg-mount').scrollIntoView({behavior:'smooth',block:'start'});
      });
    });
  }

  return {mount:mount};
})();
