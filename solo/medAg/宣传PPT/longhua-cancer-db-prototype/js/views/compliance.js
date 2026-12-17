/* ============ 视图：合规中心（资质认证 · 法规矩阵 · 六阶段合规 · 人遗备案 · 风险与复审） ============ */
Views.compliance = (function(){

  function certTag(s){
    if(s.indexOf('已通过')>=0||s.indexOf('已备案')>=0||s==='持续有效') return tag(s,'green',true);
    if(s.indexOf('基本符合')>=0) return tag(s,'amber',true);
    if(s==='已开通') return tag(s,'blue',true);
    return tag(s,'gray',true);
  }

  function certCard(c){
    return '<div class="card card-pad">'
      + '<div style="display:flex;align-items:flex-start;gap:8px"><div class="card-title" style="flex:1">'+esc(c.name)+'</div>'
      + certTag(c.status)+'</div>'
      + '<div class="muted mt8" style="font-size:12.5px">'+icon('file-text',13)+' '+esc(c.std)+'</div>'
      + '<div class="divider"></div>'
      + '<div class="muted" style="font-size:12.5px;display:flex;align-items:center;gap:6px">'+icon('clock',13)
      + '<span>下次节点：'+esc(c.next)+'</span></div>'
      + '</div>';
  }

  /* 六阶段合规：全部 done */
  function stageSteps(stages){
    return '<div class="card card-pad"><div class="step-flow">'
      + stages.map(function(st,i){
        return '<div class="step done"><span class="s-dot">'+icon('check',13)+'</span><span>'+esc(st.stage)+'</span></div>';
      }).join('')
      + '</div></div>';
  }

  function stageControlCard(st){
    return '<div class="card card-pad">'
      + '<div class="section-t">'+esc(st.stage)+tag(st.status,'green',true)+'</div>'
      + '<ul class="checklist"><li>'+icon('check-circle',14)+'<span>'+esc(st.control)+'</span></li></ul>'
      + '</div>';
  }

  function lawStatusTag(s){
    return s==='已落实'?tag(s,'green',true):tag(s,'amber',true);
  }

  function riskStatusTag(s){
    return s==='管控中'?tag(s,'blue',true):tag(s,'gray',true);
  }

  function reviewStatusTag(s){
    return s==='待启动'?tag(s,'amber',true):tag(s,'blue',true);
  }

  function mount(root){
    Promise.all([API.listCerts(),API.listLaw(),API.listStages(),API.listRisks(),API.listReviews()])
      .then(function(res){
        var certs=res[0], law=res[1], stages=res[2], risks=res[3], reviews=res[4];
        law.forEach(function(r,i){ r.id='cp-l'+i; });

        var html = pageHead('合规中心','等保/密评、四级法规矩阵、六阶段合规控制、人遗备案、风险登记与年度复审',
          '<button class="btn btn-primary btn-sm" id="cp-export">'+icon('download',14)+'导出合规报告</button>')
          + '<div class="section-t">'+icon('shield-check',14)+'资质认证</div>'
          + '<div class="grid g-3">'+certs.map(certCard).join('')+'</div>'

          + '<div class="soft-note warn mt16">'+icon('file-check',15)
          + '<span>人类遗传资源采集/备案专门管理：备案号 GHRC-SH-2024-106（科技部令第 21 号），年度报告提交节点 2027-01；基因类数据独立存储域存储，出境通道默认关闭，开放前须完成安全评估与人遗审批。</span></div>'

          + '<div class="section-t mt24">'+icon('check-circle',14)+'六阶段合规控制（设计 · 采集 · 处理 · 开放 · 使用 · 交易）</div>'
          + stageSteps(stages)
          + '<div class="grid g-3 mt12">'+stages.map(stageControlCard).join('')+'</div>'

          + '<div class="mt16" id="cp-law-slot"></div>'
          + '<div class="mt16" id="cp-risk-slot"></div>'
          + '<div class="mt16" id="cp-review-slot"></div>';

        root.innerHTML = html;

        /* 四级法规矩阵 */
        var lawCard = tableCard({
          title:'四级法规矩阵', size:10,
          extra:'<span class="tag tag-green">全部已落实</span>',
          rows:law,
          emptyText:'暂无法规条目',
          columns:[
            {title:'层级',render:function(r){return '<div class="cell-main">'+esc(r.layer)+'</div>';}},
            {title:'法规条目',render:function(r){return esc(r.items);}},
            {title:'落实状态',render:function(r){return lawStatusTag(r.status);}}
          ]
        });
        $('#cp-law-slot',root).appendChild(lawCard);

        /* 风险登记 */
        var riskCard = tableCard({
          title:'风险登记册', size:10,
          extra:'<span class="tag tag-red">高风险 '+risks.filter(function(r){return r.level==='高';}).length+' 项</span>',
          rows:risks,
          emptyText:'暂无风险条目',
          columns:[
            {title:'编号',render:function(r){return '<div class="cell-main">'+esc(r.id)+'</div>';}},
            {title:'风险',render:function(r){return esc(r.risk);}},
            {title:'场景',render:function(r){return esc(r.scene);}},
            {title:'级别',render:function(r){return levelTag(r.level);}},
            {title:'缓解措施',render:function(r){return esc(r.mit);}},
            {title:'状态',render:function(r){return riskStatusTag(r.status);}}
          ]
        });
        $('#cp-risk-slot',root).appendChild(riskCard);

        /* 年度复审日历 */
        var reviewCard = tableCard({
          title:'年度复审日历', size:10,
          extra:'<span class="tag tag-amber">待启动 '+reviews.filter(function(r){return r.status==='待启动';}).length+' 项</span>',
          rows:reviews.map(function(r,i){return {id:'cp-rv'+i,item:r.item,date:r.date,status:r.status};}),
          emptyText:'暂无复审安排',
          columns:[
            {title:'事项',render:function(r){return '<div class="cell-main">'+esc(r.item)+'</div>';}},
            {title:'日期',render:function(r){return '<span class="num">'+esc(r.date)+'</span>';}},
            {title:'状态',render:function(r){return reviewStatusTag(r.status);}}
          ]
        });
        $('#cp-review-slot',root).appendChild(reviewCard);

        /* 页头：导出合规报告 */
        $('#cp-export',root).addEventListener('click',function(){
          toast('合规报告已生成并导出（PDF，演示）','success');
        });
      });
  }

  return {mount:mount};
})();
