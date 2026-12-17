/* ============ 视图：临床医生驾驶舱（临床 + 科研一体化 · 面向医生个人） ============ */
Views.clinician = (function(){
  var IC_SOFT = {green:'var(--green-soft)',blue:'var(--blue-soft)',gold:'var(--gold-soft)',red:'var(--red-soft)',amber:'var(--amber-soft)'};
  var IC_COL  = {green:'var(--green)',blue:'var(--blue)',gold:'var(--gold)',red:'var(--red)',amber:'var(--amber)'};

  /* ---- 组件：KPI 卡 ---- */
  function kpiCard(k){
    return '<div class="card kpi">'
      + '<div class="kpi-top"><span>'+esc(k.label)+'</span>'
      + '<span class="kpi-ic" style="background:'+(IC_SOFT[k.icColor]||'var(--surface-2)')+';color:'+(IC_COL[k.icColor]||'var(--ink-2)')+'">'+icon(k.ic,15)+'</span></div>'
      + '<div style="display:flex;align-items:flex-end;gap:12px;margin-top:4px">'
      + '<div><div class="kpi-value num">'+esc(k.value)+'<span class="kpi-unit">'+esc(k.unit)+'</span></div>'
      + '<div class="kpi-delta '+(k.dir==='up'?'up':k.dir==='down'?'down':'flat')+'">'
      + icon(k.dir==='up'?'trending-up':k.dir==='down'?'trending-down':'minus',13)+esc(k.delta)+'</div></div>'
      + '<div style="margin-left:auto;padding-bottom:3px">'+Chart.spark(k.spark,IC_COL[k.icColor]||'var(--primary)',96,32)+'</div>'
      + '</div></div>';
  }

  /* ---- 组件：今日日程行（时间轴） ---- */
  function schRow(s){
    var col = IC_COL[s.color]||'var(--ink-3)';
    return '<div class="clin-sch-item">'
      + '<div class="clin-sch-time">'+esc(s.time)+'</div>'
      + '<div class="clin-sch-rail"><span class="clin-sch-dot" style="background:'+col+'"></span><span class="clin-sch-line"></span></div>'
      + '<div class="clin-sch-body"><div class="clin-sch-t">'+esc(s.t)+'</div>'
      + '<div class="clin-sch-n">'+icon(s.ic,11)+esc(s.n)+'</div></div></div>';
  }

  /* ---- 组件：待处置事项行（患者预警可直达患者全景） ---- */
  function actionRow(a){
    var col = IC_COL[a.color]||'var(--ink-2)';
    return '<div class="todo-item clin-action" data-go="'+esc(a.go||'')+'" data-pid="'+esc(a.pid||'')+'">'
      + '<span class="todo-ic" style="color:'+col+'">'+icon(a.ic,15)+'</span>'
      + '<span class="todo-t">'+esc(a.t)+'</span>'+icon('chevron-right',15)+'</div>';
  }

  /* ---- 组件：患者速览行 ---- */
  function patientRow(p){
    var warn = p.warn
      ? '<span class="clin-pwarn" title="'+esc(p.warn)+'">'+icon('alert-triangle',13)+'</span>' : '';
    return '<div class="clin-prow" data-pid="'+esc(p.id)+'" title="查看患者全景">'
      + '<span class="clin-pavatar">'+esc(p.name.charAt(0))+'</span>'
      + '<span class="clin-pmain"><span class="clin-pname">'+esc(p.name)+warn+'</span>'
      + '<span class="clin-pmeta">'+esc(p.cancer+' '+p.stage)+' · '+esc(p.syn)+' · 末次就诊 '+esc(p.lastVisit)+'</span></span>'
      + icon('chevron-right',14)+'</div>';
  }

  /* ---- 组件：我的队列行 ---- */
  function cohortRow(c){
    return '<div class="clin-crow" data-id="'+esc(c.id)+'" title="查看队列详情">'
      + '<span class="clin-cmain"><span class="clin-cname">'+esc(c.name)+'</span>'
      + '<span class="clin-cmeta">'+esc(c.id)+' · '+esc(c.cancer)+'</span></span>'
      + statusPill(c.status)
      + '<span class="clin-cstats num"><b>'+esc(fmt(c.n))+'</b> 例 · 失访 '+esc(c.fuLoss)+'% · 导出 '+esc(c.exports)+'</span>'
      + icon('chevron-right',14)+'</div>';
  }

  /* ---- 组件：院内制剂卡 ---- */
  function prepCard(p){
    return '<div class="clin-prep" data-go="rwe" title="进入院内制剂 RWE">'
      + '<div class="clin-prep-name">'+esc(p.name)+'</div>'
      + '<div class="clin-prep-ind">'+esc(p.indication)+'</div>'
      + '<div class="clin-prep-stats"><span class="clin-prep-stat"><b>'+esc(p.synDown)+'</b><span>证候积分下降</span></span>'
      + '<span class="clin-prep-stat"><b>'+esc(p.pfsDelta)+'</b><span>PFS 增益</span></span>'
      + '<span class="clin-prep-stat"><b>'+esc(fmt(p.n))+'</b><span>累计例数</span></span></div></div>';
  }

  /* ---- 跨视图联动 ---- */
  function openPatient(pid){
    go('patients');
    setTimeout(function(){ Views.patients.openPatient(pid); }, 160);
  }
  function openCohort(id){
    go('cohorts');
    setTimeout(function(){
      API.listCohorts().then(function(list){
        var obj = list.filter(function(c){return c.id===id;})[0];
        if(obj && Views.cohorts) Views.cohorts.openCohort(obj);
      });
    }, 160);
  }

  function mount(root){
    API.getClinician().then(function(c){
      var alertN = c.actions.filter(function(a){return a.color==='red';}).length;
      var html =
        /* 个性化问候条 */
        '<div class="clin-hello"><span class="clin-hello-ic">'+icon('stethoscope',18)+'</span>'
        + '<div><div class="clin-hello-t">早上好，'+esc(c.doctor)+'医生</div>'
        + '<div class="clin-hello-d">今天是 2026 年 9 月 21 日 · 您有 <b>'+alertN+'</b> 项临床预警需优先处置，今日门诊预约 12 人、肺癌 MDT 2 例</div></div>'
        + '<button class="btn btn-secondary btn-sm" id="clinRefresh" style="margin-left:auto">'+icon('refresh-cw',13)+'刷新</button></div>'

        + pageHead('临床医生驾驶舱','面向临床医生：我的患者 · 今日临床事项 · 随访预警 · 科研队列 · 中医证治效汇总',
          '<button class="btn btn-secondary btn-sm" id="clinWeek">'+icon('clock',14)+'本周</button>'
          + '<button class="btn btn-primary btn-sm" id="clinExport">'+icon('download',14)+'导出我的工作周报</button>')

        /* KPI */
        + '<div class="grid g-4">'+c.kpi.map(kpiCard).join('')+'</div>'

        + '<div class="grid g-21 mt16">'
        /* ===== 左列 ===== */
        + '<div style="min-width:0">'
        /* 临床/随访趋势 */
        + '<div class="card"><div class="card-head"><span class="card-title">我的临床工作趋势</span>'
        + '<span class="card-sub">近 6 个月新增在管与完成随访（例）</span></div>'
        + '<div class="card-body">'+Chart.line({
            labels:c.trend.labels, height:236,
            series:[
              {name:'新增在管',color:'#6B9080',data:c.trend.newIn,area:true},
              {name:'完成随访',color:'#C2A36B',data:c.trend.fuDone}
            ],
            yfmt:function(v){return v;}, legend:true
          })+'</div></div>'

        /* 中西医疗效 */
        + '<div class="clin-outcomes mt16">'
        + c.outcomes.map(function(o){
            return '<div class="card"><div class="card-head"><span class="card-title">'+esc(o.label)+'</span>'
              + '<span class="card-sub">近一次评价 · '+o.items.reduce(function(a,b){return a+b.value;},0)+' 例</span></div>'
              + '<div class="card-body">'+Chart.hbar({data:o.items})+'</div></div>';
          }).join('')
        + '</div>'

        /* 我的科研队列 */
        + '<div class="card mt16"><div class="card-head"><span class="card-title">我的科研队列</span>'
        + '<span class="card-sub">我负责或参与的队列 · 点击查看详情</span>'
        + '<span class="card-extra"><button class="op-link" id="goCohorts">'+icon('arrow-up-right',13)+'全部队列</button></span></div>'
        + '<div style="padding:4px 10px 8px">'+c.myCohorts.map(cohortRow).join('')+'</div></div>'

        /* 院内制剂 */
        + '<div class="card mt16"><div class="card-head"><span class="card-title">我关注的院内制剂疗效</span>'
        + '<span class="card-sub">证-治-效真实世界数据 · 点击进入 RWE</span>'
        + '<span class="card-extra"><button class="op-link" id="goRwe">'+icon('arrow-up-right',13)+'RWE 详情</button></span></div>'
        + '<div class="card-body"><div class="clin-preps">'+c.myPreps.map(prepCard).join('')+'</div></div></div>'
        + '</div>'

        /* ===== 右列 ===== */
        + '<div style="min-width:0">'
        /* 今日日程 */
        + '<div class="card"><div class="card-head"><span class="card-title">今日日程</span>'
        + '<span class="card-extra"><span class="tag tag-blue">'+c.schedule.length+' 项</span></span></div>'
        + '<div class="card-body"><div class="clin-sch">'+c.schedule.map(schRow).join('')+'</div></div></div>'

        /* 待处置事项 */
        + '<div class="card mt16"><div class="card-head"><span class="card-title">待处置事项</span>'
        + '<span class="card-extra"><span class="tag tag-red">'+alertN+' 项预警</span></span></div>'
        + '<div class="card-body" style="padding:6px 8px">'+c.actions.map(actionRow).join('')+'</div></div>'

        /* 患者速览 */
        + '<div class="card mt16"><div class="card-head"><span class="card-title">我的患者速览</span>'
        + '<span class="card-sub">'+esc(c.patientList.length)+' / '+c.kpi[0].value+' 人</span>'
        + '<span class="card-extra"><button class="op-link" id="goPatients">'+icon('arrow-up-right',13)+'全部患者</button></span></div>'
        + '<div style="padding:4px 8px 8px">'+c.patientList.map(patientRow).join('')+'</div></div>'
        + '</div>'
        + '</div>';

      root.innerHTML = html;

      /* ---- 事件绑定 ---- */
      $$('.clin-action',root).forEach(function(el){
        el.addEventListener('click',function(){
          var pid=el.getAttribute('data-pid');
          if(pid){ openPatient(pid); }
          else { go(el.getAttribute('data-go')); }
        });
      });
      $$('.clin-prow',root).forEach(function(el){
        el.addEventListener('click',function(){ openPatient(el.getAttribute('data-pid')); });
      });
      $$('.clin-crow',root).forEach(function(el){
        el.addEventListener('click',function(){ openCohort(el.getAttribute('data-id')); });
      });
      $$('.clin-prep',root).forEach(function(el){
        el.addEventListener('click',function(){ go(el.getAttribute('data-go')); });
      });
      $('#goCohorts',root).addEventListener('click',function(){ go('cohorts'); });
      $('#goRwe',root).addEventListener('click',function(){ go('rwe'); });
      $('#goPatients',root).addEventListener('click',function(){ go('patients'); });
      $('#clinExport',root).addEventListener('click',function(){ toast('我的工作周报已生成，开始下载（演示）','success'); });
      $('#clinWeek',root).addEventListener('click',function(){ toast('时间范围切换（演示）：本周',''); });
      $('#clinRefresh',root).addEventListener('click',function(){
        var b=$('#clinRefresh',root); b.disabled=true;
        setTimeout(function(){ b.disabled=false; toast('驾驶舱数据已刷新','success'); },700);
      });
    });
  }

  return {mount:mount};
})();
