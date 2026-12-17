/* ============ 视图：数据工厂（ETL 任务 / 质检规则七维 / 质量趋势 / NLP 分类） ============ */
/* CSS-NEEDED: 无，全部复用 styles.css 现有类 */
Views.pipeline = (function(){
  var IC_SOFT = {green:'var(--green-soft)',blue:'var(--blue-soft)',gold:'var(--gold-soft)',red:'var(--red-soft)'};
  var IC_COL  = {green:'var(--green)',blue:'var(--blue)',gold:'var(--gold)',red:'var(--red)'};

  function kpiCard(k){
    return '<div class="card kpi">'
      + '<div class="kpi-top"><span>'+esc(k.label)+'</span>'
      + '<span class="kpi-ic" style="background:'+IC_SOFT[k.color]+';color:'+IC_COL[k.color]+'">'+icon(k.ic,15)+'</span></div>'
      + '<div class="kpi-value num">'+esc(k.value)+'<span class="kpi-unit">'+esc(k.unit)+'</span></div>'
      + '<div class="kpi-delta muted">'+esc(k.desc)+'</div>'
      + '</div>';
  }

  /* 任务状态：statusPill 不含「成功 / 运行中 / 数据不出院」，文件内自绘 */
  function jobStatus(s){
    if(s==='成功'){ return tag('成功','green',true); }
    if(s==='运行中'){ return tag('运行中','blue',true); }
    if(s==='异常'){ return tag('异常','red',true); }
    if(s==='成功（数据不出院）'){
      return icon('shield-check',13)+'<span class="tag tag-blue tag-dot">成功 · 不出院</span>';
    }
    return tag(s,'gray',true);
  }

  /* NLP 状态 */
  function nlpStatus(s){
    return s==='运行中' ? tag(s,'blue',true) : tag(s,'amber',true);
  }

  /* 质检规则维度卡 */
  function dimCard(d){
    var cls = d.pass<95 ? ' red' : d.pass<97 ? ' gold' : '';
    return '<div class="card card-pad">'
      + '<div style="display:flex;justify-content:space-between;align-items:center">'
      + '<b style="font-size:13.5px">'+esc(d.dim)+'</b>'
      + '<span class="tag tag-gray">'+d.rules+' 条规则</span></div>'
      + '<div style="display:flex;align-items:center;gap:10px;margin:12px 0 9px">'
      + '<div class="progress'+cls+'" style="flex:1"><i style="width:'+d.pass+'%"></i></div>'
      + '<b class="mono" style="font-size:13px">'+d.pass+'%</b></div>'
      + '<div class="muted" style="font-size:11.5px;line-height:1.6">'+esc(d.parts)+'</div>'
      + '</div>';
  }

  /* 新建任务弹层 */
  function openNewJob(){
    var sources = ['HIS','LIS','PACS','EMR','物联网','联邦 N1'];
    var modes = ['增量 T+1','CDC 实时','批量','联邦查询'];
    var body = '<div class="field"><label>任务名称</label>'
      + '<input class="input" id="plFName" placeholder="如 HIS 门诊增量抽取"></div>'
      + '<div class="field"><label>数据来源</label>'
      + '<select class="select" id="plFSource">'
      + sources.map(function(s){return '<option>'+s+'</option>';}).join('')
      + '</select></div>'
      + '<div class="field"><label>运行模式</label>'
      + '<select class="select" id="plFMode">'
      + modes.map(function(m){return '<option>'+m+'</option>';}).join('')
      + '</select></div>'
      + '<div class="soft-note">'+icon('workflow',15)
      + '<span>联邦查询模式下原始数据不出院，仅返回加密聚合结果。</span></div>';
    openModal({
      title:'新建任务',
      body:body,
      footer:'<button class="btn btn-secondary" data-close>取消</button>'
        + '<button class="btn btn-primary" id="plFOk">保存</button>',
      onMount:function(m,close){
        $('#plFOk',m).addEventListener('click',function(){
          var name = $('#plFName',m).value;
          if(!name){ toast('请填写任务名称','warn'); return; }
          close();
          toast('任务「'+name+'」已创建并进入调度队列','success');
        });
      }
    });
  }

  function paint(root){
    Promise.all([
      API.listJobs(),
      API.listRuleDims(),
      API.listNlp(),
      API.getQualityTrend()
    ]).then(function(res){
      var jobs = res[0], dims = res[1], nlp = res[2], trend = res[3];

      var totalRules = dims.reduce(function(a,d){return a+d.rules;},0);
      var running = jobs.filter(function(j){return j.status==='运行中';}).length;
      var errors = jobs.filter(function(j){return j.status==='异常';}).length;

      var kpis = [
        {label:'任务总数',value:jobs.length,unit:'个',desc:'当日调度任务（含实时流）',ic:'workflow',color:'blue'},
        {label:'运行中',value:running,unit:'个',desc:'CDC / 实时流 / 回写任务',ic:'activity',color:'green'},
        {label:'异常任务',value:errors,unit:'个',desc:'失败重试中，可手动重跑',ic:'alert-triangle',color:'red'}
      ];

      /* 任务表 */
      var jobsCard = tableCard({
        rows:jobs, size:10,
        columns:[
          {title:'任务号',render:function(j){return '<span class="mono" style="font-size:12px">'+esc(j.id)+'</span>';}},
          {title:'任务名称',render:function(j){return '<div class="cell-main">'+esc(j.name)+'</div>';}},
          {title:'来源',render:function(j){return tag(j.source,'blue');}},
          {title:'模式',render:function(j){return esc(j.mode);}},
          {title:'处理行数',align:'right',render:function(j){
            return j.rows===0 ? '<span class="muted">0（不出院）</span>' : '<span class="num">'+fmt(j.rows)+'</span>';
          }},
          {title:'耗时',render:function(j){return esc(j.dur);}},
          {title:'执行时间',render:function(j){return esc(j.time);}},
          {title:'状态',render:function(j){return jobStatus(j.status);}},
          {title:'操作',render:function(j){
            var html = '<div class="ops"><button class="op-link" data-log="'+esc(j.id)+'">日志</button>';
            if(j.status==='异常'){
              html += '<button class="op-link danger" data-rerun="'+esc(j.id)+'">重跑</button>';
            }
            return html + '</div>';
          }}
        ]
      });

      /* NLP 分类表 */
      var nlpCard = tableCard({
        rows:nlp, size:6,
        columns:[
          {title:'任务 ID',render:function(n){return '<span class="mono" style="font-size:12px">'+esc(n.id)+'</span>';}},
          {title:'分类目标',render:function(n){
            return '<div class="cell-main">'+esc(n.target)+'</div>'
              + (n.status.indexOf('调优中')>=0 ? '<div class="cell-sub">'+tag('调优中','amber')+'</div>' : '');
          }},
          {title:'模型',render:function(n){return esc(n.model);}},
          {title:'标注总量',align:'right',render:function(n){return fmt(n.total);}},
          {title:'F1 值',render:function(n){
            var cls = n.f1<0.85 ? ' gold' : '';
            return '<div style="display:flex;align-items:center;gap:9px;min-width:130px">'
              + '<div class="progress'+cls+'" style="flex:1"><i style="width:'+Math.round(n.f1*100)+'%"></i></div>'
              + '<span class="mono muted" style="font-size:11.5px">'+n.f1.toFixed(2)+'</span></div>';
          }},
          {title:'人工复核率',render:function(n){
            return '<span class="num muted">'+n.manual.toFixed(1)+'%</span>';
          }},
          {title:'状态',render:function(n){return nlpStatus(n.status);}}
        ]
      });

      var labels = [];
      for(var i=1;i<=trend.length;i++){ labels.push('M'+i); }

      var html = pageHead('数据工厂',
        '抽取 / 清洗 / 质检 / NLP 分类一体化流水线，联邦任务原始数据不出院',
        '<button class="btn btn-secondary btn-sm" id="plRefresh">'+icon('refresh-cw',14)+'刷新</button>'
        + '<button class="btn btn-primary btn-sm" id="plAdd">'+icon('plus',14)+'新建任务</button>')
        + '<div class="grid g-3">'+kpis.map(kpiCard).join('')+'</div>'

        + '<div class="section-t mt24">ETL 任务</div>'
        + '<div id="plJobs"></div>'

        + '<div class="section-t mt24">数据质量趋势</div>'
        + '<div class="card"><div class="card-head"><span class="card-title">近 10 个月质量合格率</span>'
        + '<span class="card-sub">七维度 '+totalRules+' 条规则综合口径（%）</span>'
        + '<span class="card-extra"><span class="tag tag-green">M10：'+trend[trend.length-1]+'%</span></span></div>'
        + '<div class="card-body">'+Chart.line({
            labels:labels, height:232,
            series:[{name:'质量合格率',color:'#6B9080',data:trend,area:true}],
            yfmt:function(v){return Math.round(v);}, legend:false
          })+'</div></div>'

        + '<div class="section-t mt24">质检规则七维（共 '+totalRules+' 条）</div>'
        + '<div class="grid g-4">'+dims.map(dimCard).join('')+'</div>'

        + '<div class="section-t mt24">NLP 智能分类</div>'
        + '<div id="plNlp"></div>';

      root.innerHTML = html;
      $('#plJobs').appendChild(jobsCard);
      $('#plNlp').appendChild(nlpCard);

      $('#plAdd',root).addEventListener('click',openNewJob);
      $('#plRefresh',root).addEventListener('click',function(){
        paint(root);
        toast('任务状态已刷新','success');
      });

      /* 日志 */
      $$('[data-log]',root).forEach(function(b){
        b.addEventListener('click',function(e){
          e.stopPropagation();
          toast(b.getAttribute('data-log')+' 运行日志查看（演示）','');
        });
      });

      /* 异常任务重跑：confirmDialog 为回调风格 */
      $$('[data-rerun]',root).forEach(function(b){
        b.addEventListener('click',function(e){
          e.stopPropagation();
          var jid = b.getAttribute('data-rerun');
          confirmDialog('重跑任务','确认重跑 '+jid+'（历史病历回填 2018-2023）？将重新提交至调度队列。',function(){
            toast('任务已重新提交','success');
          });
        });
      });
    });
  }

  function mount(root){ paint(root); }

  return {mount:mount};
})();
