/* ============ 视图：管理驾驶舱 ============ */
Views.dashboard = (function(){
  var IC_SOFT = {green:'var(--green-soft)',blue:'var(--blue-soft)',gold:'var(--gold-soft)',red:'var(--red-soft)'};
  var IC_COL  = {green:'var(--green)',blue:'var(--blue)',gold:'var(--gold)',red:'var(--red)'};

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

  function todoRow(t){
    return '<div class="todo-item" data-go="'+esc(t.go)+'">'
      + '<span class="todo-ic" style="color:'+t.color+'">'+icon(t.ic,15)+'</span>'
      + '<span class="todo-t">'+esc(t.t)+'</span>'+icon('chevron-right',15)+'</div>';
  }

  function nodeCard(n){
    var st = n.status==='正常'?'<span class="tag tag-green tag-dot">正常</span>'
      : '<span class="tag tag-amber tag-dot">'+esc(n.status)+'</span>';
    return '<div class="node-mini"><div class="nm-top"><span class="nm-name">'+esc(n.name)+'</span>'+st+'</div>'
      + '<div class="nm-meta"><span>'+icon('users',12)+esc(fmt(n.patients)+' 人')+'</span>'
      + '<span>'+icon('database',12)+esc(n.dataVol)+'</span>'
      + '<span>'+icon('activity',12)+esc(n.latency)+'</span></div></div>';
  }

  function mount(root){
    Promise.all([API.getDashboard(),API.getNodes()]).then(function(res){
      var d=res[0], nodes=res[1];
      var html = pageHead('管理驾驶舱','专病库整体运营、质量与资产流通总览 · 数据截至 2026-09-21',
        '<button class="btn btn-secondary btn-sm" id="dashRange">'+icon('clock',14)+'近 12 个月</button>'
        +'<button class="btn btn-primary btn-sm" id="dashExport">'+icon('download',14)+'导出运营报告</button>')
        + '<div class="grid g-4">'+d.kpi.map(kpiCard).join('')+'</div>'

        + '<div class="grid g-21 mt16">'
        + '<div class="card"><div class="card-head"><span class="card-title">入组趋势</span>'
        + '<span class="card-sub">本年度各月新增在管患者（百人）</span>'
        + '<span class="card-extra"><span class="tag tag-green">全年 +10.85 万</span></span></div>'
        + '<div class="card-body">'+Chart.line({
            labels:d.enrollTrend.labels, height:252,
            series:[{name:'新增入组',color:'#6B9080',data:d.enrollTrend.data,area:true}],
            yfmt:function(v){return v;}, legend:false
          })+'</div></div>'

        + '<div class="card"><div class="card-head"><span class="card-title">癌种构成</span>'
        + '<span class="card-sub">在管 20.4 万</span></div>'
        + '<div class="card-body">'+Chart.donut({
            data:d.cancerMix, centerLabel:'在管患者',
            centerFmt:function(t){return (t/10000).toFixed(1)+' 万';}
          })+'</div></div>'
        + '</div>'

        + '<div class="grid g-21 mt16">'
        + '<div class="card"><div class="card-head"><span class="card-title">科室数据质量矩阵</span>'
        + '<span class="card-sub">四维度合格率（%）· 口径与治理中心一致</span>'
        + '<span class="card-extra"><button class="op-link" id="goGov">'+icon('arrow-up-right',13)+'治理详情</button></span></div>'
        + '<div class="card-body" style="overflow-x:auto">'+Chart.heatmap({
            rows:d.qualityRows, cols:d.qualityCols, cells:d.qualityCells
          })+'</div></div>'

        + '<div class="card"><div class="card-head"><span class="card-title">待办事项</span>'
        + '<span class="card-extra"><span class="tag tag-red">'+d.todos.length+' 项</span></span></div>'
        + '<div class="card-body" style="padding:6px 8px">'+d.todos.map(todoRow).join('')+'</div></div>'
        + '</div>'

        + '<div class="card mt16"><div class="card-head"><span class="card-title">联邦节点状态</span>'
        + '<span class="card-sub">原始数据不出院 · MPC / TEE 隐私计算</span>'
        + '<span class="card-extra"><button class="btn btn-secondary btn-sm" id="dashRefresh">'+icon('refresh-cw',13)+'刷新</button></span></div>'
        + '<div class="card-body"><div class="grid g-4">'+nodes.map(nodeCard).join('')+'</div></div></div>';

      root.innerHTML = html;

      /* 事件绑定 */
      $$('.todo-item',root).forEach(function(el){
        el.addEventListener('click',function(){ go(el.getAttribute('data-go').replace(/^#\//,'')); });
      });
      $('#goGov',root).addEventListener('click',function(){ go('governance'); });
      $('#dashExport',root).addEventListener('click',function(){ toast('运营报告已生成，开始下载（演示）','success'); });
      $('#dashRefresh',root).addEventListener('click',function(){
        var b=$('#dashRefresh',root); b.disabled=true;
        setTimeout(function(){ b.disabled=false; toast('联邦节点状态已刷新','success'); },700);
      });
      $('#dashRange',root).addEventListener('click',function(){ toast('时间范围切换（演示）：近 12 个月',''); });
    });
  }

  return {mount:mount};
})();
