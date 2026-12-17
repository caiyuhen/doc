/* ============ 视图：数据交易（上海数交所挂牌 · 交易六步 · 收益分成 · 沙箱交付） ============ */
Views.trading = (function(){
  var IC_SOFT = {green:'var(--green-soft)',blue:'var(--blue-soft)',gold:'var(--gold-soft)',red:'var(--red-soft)'};
  var IC_COL  = {green:'var(--green)',blue:'var(--blue)',gold:'var(--gold)',red:'var(--red)'};
  var SHARE_COL = ['#6B9080','#C2A36B','#5F8299','#8AA39B'];

  /* 简洁 KPI 卡 */
  function kpiCard(k){
    return '<div class="card kpi">'
      + '<div class="kpi-top"><span>'+esc(k.label)+'</span>'
      + '<span class="kpi-ic" style="background:'+IC_SOFT[k.icColor]+';color:'+IC_COL[k.icColor]+'">'+icon(k.ic,15)+'</span></div>'
      + '<div class="kpi-value num">'+esc(k.value)+'<span class="kpi-unit">'+esc(k.unit)+'</span></div>'
      + '<div class="muted" style="font-size:12px">'+esc(k.note)+'</div>'
      + '</div>';
  }

  /* 交易六步流程：前 5 步 done，末步 cur */
  function tradeSteps(){
    var names = ['确权','分级','脱敏','上架','交付','审计'];
    return '<div class="card card-pad"><div class="step-flow">'
      + names.map(function(n,i){
        var cls = i<5?'done':'cur';
        var inner = i<5?icon('check',13):'6';
        return '<div class="step '+cls+'"><span class="s-dot">'+inner+'</span><span>'+n+'</span></div>';
      }).join('')
      + '</div></div>';
  }

  function listingTag(s){
    if(s==='已挂牌') return tag(s,'green',true);
    if(s==='审查中') return tag(s,'amber',true);
    if(s==='登记中') return tag(s,'amber',true);
    return tag(s,'gray',true);
  }

  function orderTag(s){
    if(s==='已交付') return tag(s,'green',true);
    if(s==='交付中') return tag(s,'blue',true);
    return tag(s,'red',true);
  }

  function sandboxModeTag(m){
    var short = m.indexOf('TEE')>=0?'TEE':'MPC';
    var col = short==='TEE'?'blue':'gold';
    return tag(short,col)+'<div class="cell-sub">'+esc(m)+'</div>';
  }

  function sandboxStatusTag(s){
    return s==='已结束'?tag(s,'gray',true):tag(s,'blue',true);
  }

  /* 挂牌详情抽屉 */
  function openListing(row){
    var body = '<div class="soft-note" style="margin-bottom:14px">'
      + icon('file-check',15)+'<span>产品经确权、分级、脱敏后方可在上海数据交易所挂牌，交付全程留痕可溯源。</span></div>'
      + descList([
        ['挂牌单号',esc(row.id)],
        ['数据产品',esc(row.product)],
        ['定价',esc(row.price)],
        ['意向买方',esc(row.buyer)],
        ['交付方式',esc(row.delivery)],
        ['挂牌日期',esc(row.listed)],
        ['当前状态',listingTag(row.status)]
      ],92);
    openDrawer({title:row.product,sub:row.id+' · 上海数据交易所',body:body,
      footer:'<button class="btn btn-secondary" data-close>关闭</button>'
        + '<button class="btn btn-primary" id="tr-drawer-go">'+icon('network',14)+'查看资产血缘</button>',
      onMount:function(dr,close){
        $('#tr-drawer-go',dr).addEventListener('click',function(){
          close(); go('assets'); toast('已跳转数据资产，可查看该产品登记与血缘','');
        });
      }});
  }

  /* 数据出境管控 */
  function openExportControl(){
    var body = '<div class="soft-note alert" style="margin-bottom:14px">'
      + icon('alert-triangle',15)+'<span>数据出境通道默认关闭。开启前须完成数据出境安全评估并通过人类遗传资源相关审批，违规出境将依法追责。</span></div>'
      + '<div class="row-toggle" id="tr-egress-row">'
      + '<span class="toggle" id="tr-egress-toggle"></span>'
      + '<span style="flex:1"><b>数据出境通道</b><span class="muted" style="display:block;font-size:12px">默认关闭 · 安全评估通过后显式开启</span></span>'
      + '<span id="tr-egress-state">'+tag('已关闭','gray',true)+'</span>'
      + '</div>'
      + '<div class="divider"></div>'
      + descList([
        ['管控要求','出境安全评估 + 人遗审批 + 用途合同绑定'],
        ['技术手段','基因数据独立存储域，沙箱内仅输出聚合结果'],
        ['日志留痕','开启/关闭操作 100% 写入 WORM 审计日志']
      ],92);
    openModal({title:'数据出境管控',body:body,
      footer:'<button class="btn btn-secondary" data-close>关闭</button>'
        + '<button class="btn btn-primary" id="tr-to-comp">'+icon('scale',14)+'去合规中心</button>',
      onMount:function(m,close){
        var on=false, tg=$('#tr-egress-toggle',m), st=$('#tr-egress-state',m);
        function render(){
          tg.className='toggle'+(on?' on':'');
          st.innerHTML = on?tag('已开启','red',true):tag('已关闭','gray',true);
        }
        $('#tr-egress-row',m).addEventListener('click',function(){
          if(!on){
            confirmDialog('开启数据出境通道','出境通道默认关闭，需安全评估。确认仅在安全评估与人遗审批通过后开启，是否继续？',
              function(){
                on=true; render(); toast('出境通道默认关闭，需安全评估','warn');
              });
          }else{
            on=false; render(); toast('出境通道已关闭','success');
          }
        });
        $('#tr-to-comp',m).addEventListener('click',function(){
          close(); go('compliance'); toast('已跳转合规中心','');
        });
      }});
  }

  function mount(root){
    Promise.all([API.getTradeStats(),API.listListings(),API.listOrders(),API.listShare(),API.listSandbox()])
      .then(function(res){
        var s=res[0], listings=res[1], orders=res[2], share=res[3], sandbox=res[4];

        var kpis = [
          {label:'年内交易额',value:s.ytd,unit:'万元',note:'上海数交所口径',ic:'coins',icColor:'gold'},
          {label:'交易订单',value:s.orders,unit:'笔',note:'含交付中 1 笔',ic:'send',icColor:'blue'},
          {label:'挂牌产品',value:s.listed,unit:'个',note:'审查中 1 个',ic:'store',icColor:'green'},
          {label:'沙箱会话',value:s.sandbox,unit:'次',note:'TEE / MPC 隐私计算',ic:'lock',icColor:'red'}
        ];

        var donutCard = '<div class="card"><div class="card-head"><span class="card-title">收益分成</span>'
          + '<span class="card-sub">年度可分配收益 186.4 万元</span></div><div class="card-body">'
          + Chart.donut({
              data:share.map(function(p,i){return {label:p.party,value:p.amount,color:SHARE_COL[i]};}),
              centerLabel:'万元',
              centerFmt:function(t){return t.toFixed(1);}
            })
          + '</div></div>';

        var html = pageHead('数据交易','上海数据交易所挂牌交易：六步合规流程、收益分成与隐私计算沙箱交付',
          '<button class="btn btn-secondary btn-sm" id="tr-egress">'+icon('globe',14)+'数据出境管控</button>'
          + '<button class="btn btn-primary btn-sm" id="tr-comp">'+icon('scale',14)+'去合规中心</button>')
          + '<div class="grid g-4">'+kpis.map(kpiCard).join('')+'</div>'
          + '<div class="mt16">'+tradeSteps()+'</div>'
          + '<div class="mt16" id="tr-listings-slot"></div>'
          + '<div class="mt16" id="tr-orders-slot"></div>'
          + '<div class="grid g-21 mt16">'
          + donutCard
          + '<div id="tr-share-slot"></div>'
          + '</div>'
          + '<div class="mt16" id="tr-sandbox-slot"></div>';

        root.innerHTML = html;

        /* 挂牌明细 */
        var listingCard = tableCard({
          title:'挂牌明细', size:10,
          extra:'<span class="tag tag-blue">'+listings.length+' 个产品</span>',
          rows:listings,
          emptyText:'暂无挂牌产品',
          columns:[
            {title:'单号',render:function(r){return '<div class="cell-main">'+esc(r.id)+'</div>';}},
            {title:'产品',render:function(r){return esc(r.product);}},
            {title:'价格',render:function(r){return esc(r.price);}},
            {title:'买方',render:function(r){return esc(r.buyer);}},
            {title:'交付方式',render:function(r){return esc(r.delivery);}},
            {title:'挂牌日期',render:function(r){return esc(r.listed);}},
            {title:'状态',render:function(r){return listingTag(r.status);}},
            {title:'操作',render:function(r){
              var ops='<div class="ops"><button class="op-link" data-tr-detail="'+esc(r.id)+'">详情</button>';
              if(r.status==='登记中') ops+='<button class="op-link" data-tr-submit="'+esc(r.id)+'">提交挂牌</button>';
              return ops+'</div>';
            }}
          ],
          onMount:function(card){
            $$('[data-tr-detail]',card).forEach(function(b){
              b.addEventListener('click',function(e){
                e.stopPropagation();
                var row=listings.filter(function(r){return r.id===b.getAttribute('data-tr-detail');})[0];
                if(row) openListing(row);
              });
            });
            $$('[data-tr-submit]',card).forEach(function(b){
              b.addEventListener('click',function(e){
                e.stopPropagation();
                toast('已提交数交所审查','success');
              });
            });
          }
        });
        $('#tr-listings-slot',root).appendChild(listingCard);

        /* 交易订单 */
        var orderCard = tableCard({
          title:'交易订单', size:10,
          extra:'<span class="tag tag-amber">金额单位：万元</span>',
          rows:orders,
          emptyText:'暂无交易订单',
          columns:[
            {title:'号',render:function(r){return '<div class="cell-main">'+esc(r.id)+'</div>';}},
            {title:'挂牌',render:function(r){return esc(r.listing);}},
            {title:'买方',render:function(r){return esc(r.buyer);}},
            {title:'金额',align:'right',render:function(r){return '<b class="num">'+r.amount.toFixed(1)+'</b>';}},
            {title:'计量',render:function(r){return esc(r.meter);}},
            {title:'日期',render:function(r){return esc(r.date);}},
            {title:'状态',render:function(r){return orderTag(r.status);}}
          ]
        });
        $('#tr-orders-slot',root).appendChild(orderCard);

        /* 分成明细 */
        var shareCard = tableCard({
          title:'分成明细', size:10,
          rows:share.map(function(p,i){return {id:'sh'+i,party:p.party,pct:p.pct,amount:p.amount};}),
          emptyText:'暂无分成记录',
          columns:[
            {title:'分配方',render:function(r){return esc(r.party);}},
            {title:'比例',render:function(r){
              return '<div class="num">'+r.pct+'%</div><div class="progress" style="width:110px;margin-top:4px"><i style="width:'+r.pct+'%"></i></div>';
            }},
            {title:'金额（万元）',align:'right',render:function(r){return '<b class="num">'+r.amount.toFixed(1)+'</b>';}}
          ]
        });
        $('#tr-share-slot',root).appendChild(shareCard);

        /* 沙箱交付 */
        var sandboxCard = tableCard({
          title:'隐私计算沙箱交付', size:10,
          extra:'<span class="tag tag-gold">原始数据不出域</span>',
          rows:sandbox,
          emptyText:'暂无沙箱会话',
          columns:[
            {title:'号',render:function(r){return '<div class="cell-main">'+esc(r.id)+'</div>';}},
            {title:'买方',render:function(r){return esc(r.buyer);}},
            {title:'资产',render:function(r){return esc(r.asset);}},
            {title:'模式',render:function(r){return sandboxModeTag(r.mode);}},
            {title:'开始时间',render:function(r){return esc(r.start);}},
            {title:'输出',render:function(r){return esc(r.output);}},
            {title:'状态',render:function(r){return sandboxStatusTag(r.status);}}
          ]
        });
        $('#tr-sandbox-slot',root).appendChild(sandboxCard);

        /* 页头操作 */
        $('#tr-egress',root).addEventListener('click',openExportControl);
        $('#tr-comp',root).addEventListener('click',function(){ go('compliance'); });
      });
  }

  return {mount:mount};
})();
