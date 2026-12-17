/* ============ 视图：随访管理（五触点计划 + 依从性 + 复发转移预警） ============ */
Views.followup = (function(){
  var TABS = ['全部','待处理','逾期','已完成'];
  var state = {tab:'全部'};

  /* KPI 卡 */
  function kpiCard(label, value, unit, ic, sub, subColor){
    return '<div class="card kpi"><div class="kpi-top"><span>'+label+'</span>'
      + '<span class="kpi-ic" style="background:var(--primary-soft);color:var(--primary-dk)">'+icon(ic,15)+'</span></div>'
      + '<div class="kpi-value num">'+esc(value)+'<span class="kpi-unit">'+unit+'</span></div>'
      + '<div class="kpi-delta '+(subColor||'flat')+'">'+sub+'</div></div>';
  }

  /* 填写随访 / 查看记录弹窗 */
  function fillModal(fu, readonly){
    var typeOpts = ['医护门诊','App 自报','量表评定','可穿戴回顾'];
    var body = (readonly
        ? '<div class="soft-note" style="margin-bottom:14px">'+icon('check-circle',15)
          + '<span>该计划已于计划日期完成，以下为归档记录（只读）。</span></div>'
        : '<div class="soft-note warn" style="margin-bottom:14px">'+icon('clipboard-list',15)
          + '<span>计划号 '+esc(fu.id)+'，提交后结构化字段将回写患者中西医整合诊疗线。</span></div>')
      + '<div class="field"><label>随访类型</label><select class="select" id="fu-type" '+(readonly?'disabled':'')+'>'
      + typeOpts.map(function(t){return '<option '+(fu.type===t?'selected':'')+'>'+t+'</option>';}).join('')
      + '</select></div>'
      + '<div class="grid g-2">'
      + '<div class="field"><label>证候积分（分）</label><input class="input" id="fu-syn" type="number" placeholder="如 18" '+(readonly?'disabled':'')+'></div>'
      + '<div class="field"><label>QLQ-C30 总体健康</label><input class="input" id="fu-qlc" type="number" placeholder="0-100" '+(readonly?'disabled':'')+'></div>'
      + '</div>'
      + '<div class="field"><label>PRO 症状（疼痛/乏力/食欲 NRS）</label><input class="input" id="fu-pro" placeholder="如 疼痛 3 分、乏力 2 分" '+(readonly?'disabled':'')+'></div>'
      + '<div class="grid g-2">'
      + '<div class="field"><label>体温（℃）</label><input class="input" id="fu-temp" type="number" step="0.1" placeholder="36.5" '+(readonly?'disabled':'')+'></div>'
      + '<div class="field"><label>血压（mmHg）</label><input class="input" id="fu-bp" placeholder="如 120/76" '+(readonly?'disabled':'')+'></div>'
      + '</div>'
      + '<div class="field"><label>AE 登记（不良事件 / 分级 / 与制剂关系）</label>'
      + '<input class="input" id="fu-ae" placeholder="无 AE 可留空；如 恶心 1 级，可能相关" '+(readonly?'disabled':'')+'></div>';

    openModal({title:(readonly?'随访记录':'填写随访')+' · '+fu.patient+' · '+fu.id,
      body:body, large:true,
      footer: readonly
        ? '<button class="btn btn-secondary" data-close>关闭</button>'
        : '<button class="btn btn-secondary" data-close>取消</button><button class="btn btn-primary" id="fu-ok">'+icon('send',14)+'提交并回写</button>',
      onMount:function(m,close){
        if(readonly) return;
        $('#fu-ok',m).addEventListener('click',function(){
          close();
          toast('已保存并回写诊疗线','success');
        });
      }});
  }

  /* 预警处置 */
  function handleWarning(w){
    confirmDialog('处置预警 '+w.id,
      '确认对患者 '+w.patient+' 的预警「'+w.signal+'」进行处置？处置意见将记入预警工单并同步主管医生。',
      function(){
        toast('预警 '+w.id+' 已处置，工单已闭环','success');
      });
  }

  /* 提醒规则设置弹窗 */
  function rulesModal(){
    var rules = [
      {t:'逾期自动升级：计划逾期 48 小时未填写，自动升级至主管医生并计入预警',on:true},
      {t:'标志物趋势预警：CEA/AFP 连续 2-3 次升高自动生成预警工单',on:true},
      {t:'PRO 高分提醒：疼痛 NRS ≥ 5 或症状自报加重，推送医护复核',on:false}
    ];
    var body = '<div class="soft-note" style="margin-bottom:14px">'+icon('settings',15)
      + '<span>规则在五触点随访引擎中统一执行，调整后对全部在管患者即时生效。</span></div>'
      + rules.map(function(r,i){
          return '<div class="row-toggle" style="padding:11px 0;border-bottom:1px solid var(--line-2)">'
          + '<div class="toggle'+(r.on?' on':'')+'" data-i="'+i+'"></div>'
          + '<span style="flex:1">'+r.t+'</span></div>';
        }).join('');
    openModal({title:'随访提醒规则',body:body,
      footer:'<button class="btn btn-primary" data-close>完成</button>',
      onMount:function(m){
        $$('.toggle',m).forEach(function(t){
          t.addEventListener('click',function(){
            t.classList.toggle('on');
            var i=Number(t.getAttribute('data-i'));
            toast('规则「'+rules[i].t.split('：')[0]+'」已'+(t.classList.contains('on')?'开启':'关闭'),'success');
          });
        });
      }});
  }

  /* 渲染随访计划表 */
  function planCard(list){
    return tableCard({
      rows:list, size:10, emptyText:'当前状态下暂无随访计划',
      columns:[
        {title:'计划号',render:function(f){return '<div class="cell-main">'+esc(f.id)+'</div>';}},
        {title:'患者',render:function(f){return '<a class="op-link" data-pid="'+esc(f.pid)+'">'+esc(f.patient)+'</a><div class="cell-sub">'+esc(f.pid)+'</div>';}},
        {title:'类型',render:function(f){return tag(f.type,'blue');}},
        {title:'计划日期',render:function(f){return esc(f.planDate);}},
        {title:'随访项目',render:function(f){return f.items.map(function(i){return tag(i,'gray');}).join(' ');}},
        {title:'负责医生',render:function(f){return esc(f.doc);}},
        {title:'状态',render:function(f){return statusPill(f.status);}},
        {title:'操作',render:function(f){
          if(f.status==='已完成') return '<div class="ops"><button class="op-link" data-view="'+esc(f.id)+'">查看记录</button></div>';
          return '<div class="ops"><button class="op-link" data-fill="'+esc(f.id)+'">填写随访</button></div>';
        }}
      ],
      onMount:function(card){
        $$('[data-pid]',card).forEach(function(a){
          a.addEventListener('click',function(e){
            e.stopPropagation();
            Views.patients.openPatient(a.getAttribute('data-pid'));
          });
        });
        $$('[data-fill]',card).forEach(function(b){
          b.addEventListener('click',function(e){
            e.stopPropagation();
            fillCardOp(b,'data-fill',false);
          });
        });
        $$('[data-view]',card).forEach(function(b){
          b.addEventListener('click',function(e){
            e.stopPropagation();
            fillCardOp(b,'data-view',true);
          });
        });
        function fillCardOp(b,attr,ro){
          var id=b.getAttribute(attr);
          var fu=null;
          for(var i=0;i<list.length;i++){ if(list[i].id===id){fu=list[i];break;} }
          if(fu) fillModal(fu,ro);
        }
      }
    });
  }

  /* 渲染预警表 */
  function warningCard(list){
    return tableCard({
      rows:list, size:10, emptyText:'暂无复发转移预警',
      columns:[
        {title:'预警号',render:function(w){return '<div class="cell-main">'+esc(w.id)+'</div>';}},
        {title:'患者',render:function(w){return '<a class="op-link" data-pid="'+esc(w.pid)+'">'+esc(w.patient)+'</a><div class="cell-sub">'+esc(w.pid)+'</div>';}},
        {title:'级别',render:function(w){return levelTag(w.level);}},
        {title:'信号',render:function(w){return esc(w.signal);}},
        {title:'触发时间',render:function(w){return esc(w.time);}},
        {title:'状态',render:function(w){
          var cm={'待处置':'red','观察中':'amber','已处置':'green'};
          return tag(w.status,cm[w.status]||'gray',true);
        }},
        {title:'操作',render:function(w){
          if(w.status==='已处置') return '<span class="muted" style="font-size:12.5px">已闭环</span>';
          return '<button class="op-link" data-handle="'+esc(w.id)+'">处置</button>';
        }}
      ],
      onMount:function(card){
        $$('[data-pid]',card).forEach(function(a){
          a.addEventListener('click',function(e){
            e.stopPropagation();
            Views.patients.openPatient(a.getAttribute('data-pid'));
          });
        });
        $$('[data-handle]',card).forEach(function(b){
          b.addEventListener('click',function(e){
            e.stopPropagation();
            var w=null;
            for(var i=0;i<list.length;i++){ if(list[i].id===b.getAttribute('data-handle')){w=list[i];break;} }
            if(w) handleWarning(w);
          });
        });
      }
    });
  }

  function paint(root){
    Promise.all([
      API.listFollowups('全部'),
      API.listFollowups(state.tab),
      API.listWarnings(),
      API.getFuAdherence()
    ]).then(function(res){
      var allFu=res[0], tabFu=res[1], warns=res[2], adh=res[3];

      function cnt(s){ return allFu.filter(function(f){return f.status===s;}).length; }
      var overdueN=cnt('逾期'), pendingN=cnt('待处理');

      var tabsHtml = '<div class="tabs">'+TABS.map(function(t){
        var c = t==='待处理'?pendingN:t==='逾期'?overdueN:t==='已完成'?cnt('已完成'):allFu.length;
        return '<div class="tab'+(state.tab===t?' on':'')+'" data-tab="'+t+'">'+t+'<span class="cnt">'+c+'</span></div>';
      }).join('')+'</div>';

      var overdueNote = overdueN
        ? '<div class="soft-note alert" id="fu-overdue-note" style="margin-bottom:14px;cursor:pointer">'
          + icon('alert-triangle',15)
          + '<span><b>'+overdueN+' 项随访计划已逾期</b>，含既往骨转移等高风险患者；点击立即查看逾期清单并安排补访。</span></div>'
        : '';

      var warnPendingN = warns.filter(function(w){return w.status==='待处置';}).length;

      var html = pageHead('随访管理','五类随访触点 · 计划引擎驱动 · 复发转移预警闭环',
          '<button class="btn btn-secondary btn-sm" id="fu-rules">'+icon('settings',14)+'提醒规则</button>'
          + '<button class="btn btn-primary btn-sm" id="fu-new">'+icon('plus',14)+'新增随访计划</button>')
        + '<div class="grid g-3">'
        + kpiCard('随访依从率',adh.rate,'%','heart-pulse','近 6 月 +2.4 pp','up')
        + kpiCard('App 活跃率',adh.appActive,'%','activity','PRO 自报主渠道','flat')
        + kpiCard('按期完成率',adh.onTime,'%','check-circle','逾期计划 '+overdueN+' 项',overdueN?'down':'up')
        + '</div>'

        + '<div class="grid g-21 mt16">'
        + '<div class="card"><div class="card-head"><span class="card-title">五触点随访构成</span>'
        + '<span class="card-sub">本期已完成触点占比（%）</span></div>'
        + '<div class="card-body">'+Chart.hbar({data:adh.channels,fmt:function(d){return d.value+'%';}})+'</div></div>'
        + '<div class="card card-pad"><div class="card-title">触点说明</div>'
        + '<ul class="checklist mt8">'
        + '<li>'+icon('stethoscope',14)+'<span>医护门诊：证候复评、影像与检验复核</span></li>'
        + '<li>'+icon('clipboard-list',14)+'<span>App 自报：PRO 症状、疼痛 NRS、用药依从</span></li>'
        + '<li>'+icon('file-text',14)+'<span>量表评定：证候积分、QLQ-C30 结构化量表</span></li>'
        + '<li>'+icon('activity',14)+'<span>穿戴/检验：心率、血氧、步数自动采集</span></li>'
        + '<li>'+icon('alert-triangle',14)+'<span>预警触发：标志物趋势与复发信号驱动</span></li>'
        + '</ul></div>'
        + '</div>'

        + '<div class="section-t mt24">随访计划</div>'
        + tabsHtml
        + overdueNote
        + '<div id="fu-plan-mount"></div>'

        + '<div class="section-t mt24">复发转移预警<span style="margin-left:auto" class="card-extra">'+(warnPendingN?tag(warnPendingN+' 项待处置','red'):tag('全部已处置','green'))+'</span></div>'
        + '<div id="fu-warn-mount"></div>';

      root.innerHTML = html;

      var planM = $('#fu-plan-mount',root);
      planM.appendChild(planCard(tabFu));
      var warnM = $('#fu-warn-mount',root);
      warnM.appendChild(warningCard(warns));

      /* tabs */
      $$('.tab[data-tab]',root).forEach(function(t){
        t.addEventListener('click',function(){
          state.tab=t.getAttribute('data-tab');
          paint(root);
        });
      });
      if(overdueN){
        $('#fu-overdue-note',root).addEventListener('click',function(){
          state.tab='逾期'; paint(root);
        });
      }
      $('#fu-rules',root).addEventListener('click',rulesModal);
      $('#fu-new',root).addEventListener('click',function(){
        toast('请先在患者全景选择患者，或在计划列表中补录','');
        go('patients');
      });
    });
  }

  function mount(root){ paint(root); }

  return {mount:mount};
})();
