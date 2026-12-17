/* ============ 视图：数据资产（分级资产目录 / 血缘 DAG / 资产登记） ============ */
/* CSS-NEEDED: 无，全部复用 styles.css 现有类（血缘图为内联 SVG） */
Views.assets = (function(){
  var state = {type:'全部'};

  var IC_SOFT = {green:'var(--green-soft)',blue:'var(--blue-soft)',gold:'var(--gold-soft)',red:'var(--red-soft)'};
  var IC_COL  = {green:'var(--green)',blue:'var(--blue)',gold:'var(--gold)',red:'var(--red)'};
  var TYPES = ['全部','时序病案','时序影像','横断面队列','知识产品'];

  /* 下游标签（按资产类型） */
  var DOWNSTREAM = {
    '时序病案':['科研队列','RWE 分析','数据产品'],
    '时序影像':['影像 AI','影像组学','隐私沙箱'],
    '横断面队列':['商保精算','医保研究','成本分析'],
    '知识产品':['数交所交付','药企合作']
  };

  function kpiCard(k){
    return '<div class="card kpi">'
      + '<div class="kpi-top"><span>'+esc(k.label)+'</span>'
      + '<span class="kpi-ic" style="background:'+IC_SOFT[k.color]+';color:'+IC_COL[k.color]+'">'+icon(k.ic,15)+'</span></div>'
      + '<div class="kpi-value num">'+esc(k.value)+'<span class="kpi-unit">'+esc(k.unit)+'</span></div>'
      + '<div class="kpi-delta muted">'+esc(k.desc)+'</div>'
      + '</div>';
  }

  /* 资产状态 */
  function assetStatus(s){
    return s==='已登记' ? tag(s,'green',true) : tag(s,'amber',true);
  }

  /* 血缘 DAG：7 节点等距横向排布 */
  function lineageSvg(g){
    var W=980,H=240,COL=140,NW=120,NH=46,NY=92;
    /* 长标签拆两行 */
    var labels = [
      ['HIS/LIS','PACS/EMR'],
      ['ODS 贴源层'],
      ['清洗标准化'],
      ['OMOP CDM +','TCM 扩展'],
      ['队列 / 数据集'],
      ['数据产品'],
      ['数交所交付']
    ];
    function cx(i){ return i*COL+70; }
    var s = '<svg viewBox="0 0 '+W+' '+H+'" width="100%" height="'+H+'" preserveAspectRatio="xMidYMid meet" font-family="\'PingFang SC\',\'Microsoft YaHei\',sans-serif">'
      + '<defs>'
      + '<marker id="astArrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
      + '<path d="M0,0 L8,4 L0,8 Z" fill="#6B9080"></path></marker>'
      + '<marker id="astArrowC" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
      + '<path d="M0,0 L8,4 L0,8 Z" fill="#3a594d"></path></marker>'
      + '</defs>';

    /* links：相邻层折线 */
    for(var k=0;k<g.links.length;k++){
      var a=g.links[k][0], b=g.links[k][1];
      if(b===a+1){
        var x1=cx(a)+NW/2, x2=cx(b)-NW/2, y=NY+NH/2;
        s += '<polyline points="'+x1+','+y+' '+(x1+7)+','+(y-5)+' '+(x2-7)+','+(y-5)+' '+x2+','+y
          + '" fill="none" stroke="#6B9080" stroke-width="1.6" marker-end="url(#astArrow)"></polyline>';
      } else {
        /* 跨层直连 [3,5]：上方曲线区分 */
        var sx=cx(a), tx=cx(b), ty=NY;
        s += '<path d="M'+sx+','+ty+' C'+sx+',34 '+tx+',34 '+tx+','+ty+'" fill="none" stroke="#3a594d" stroke-width="1.8" stroke-dasharray="5,4" marker-end="url(#astArrowC)"></path>'
          + '<rect x="'+((sx+tx)/2-34)+'" y="22" width="68" height="17" rx="8.5" fill="#3a594d"></rect>'
          + '<text x="'+((sx+tx)/2)+'" y="34" text-anchor="middle" font-size="10" fill="#fff">跨层直连</text>';
      }
    }

    /* nodes */
    for(var i=0;i<g.nodes.length;i++){
      var x=cx(i)-NW/2;
      s += '<rect x="'+x+'" y="'+NY+'" width="'+NW+'" height="'+NH+'" rx="8" fill="#F2F7F3" stroke="#6B9080" stroke-width="1.4"></rect>';
      var ls=labels[i];
      if(ls.length===1){
        s += '<text x="'+cx(i)+'" y="'+(NY+29)+'" text-anchor="middle" font-size="10" fill="#33473E">'+ls[0]+'</text>';
      } else {
        s += '<text x="'+cx(i)+'" y="'+(NY+20)+'" text-anchor="middle" font-size="10" fill="#33473E">'+ls[0]+'</text>'
          + '<text x="'+cx(i)+'" y="'+(NY+34)+'" text-anchor="middle" font-size="10" fill="#33473E">'+ls[1]+'</text>';
      }
      s += '<text x="'+cx(i)+'" y="'+(NY+NH+18)+'" text-anchor="middle" font-size="10" fill="#8A978F">L'+(i+1)+'</text>';
    }
    s += '</svg>';
    return s;
  }

  /* 资产详情抽屉 */
  function openDetail(a){
    var qCls = a.quality>=90 ? '' : ' progress gold';
    var downs = DOWNSTREAM[a.type]||['数据产品','数交所交付'];
    var body = '<div class="section-t">基础信息</div>'
      + descList([
        ['资产 ID','<span class="mono" style="font-size:12px">'+esc(a.id)+'</span>'],
        ['资产名称',esc(a.name)],
        ['资产类型',tag(a.type,'blue')],
        ['数据分级',levelTag(a.level)],
        ['数据表',fmt(a.tables)+' 张'],
        ['数据体量',esc(a.size)],
        ['更新时间',esc(a.updated)],
        ['登记状态',assetStatus(a.status)]
      ],88)
      + '<div class="divider"></div>'
      + '<div class="section-t">数据质量</div>'
      + '<div style="display:flex;align-items:center;gap:11px">'
      + '<div class="progress'+qCls+'" style="flex:1"><i style="width:'+a.quality+'%"></i></div>'
      + '<b class="mono" style="font-size:13px">'+a.quality+'%</b></div>'
      + '<div class="soft-note mt12">'+icon('check-circle',15)
      + '<span>质量口径覆盖规范性、完整性、合理性等七个维度，与数据工厂质检一致。</span></div>'
      + '<div class="divider"></div>'
      + '<div class="section-t">下游去向</div>'
      + '<div class="tags-line">'+downs.map(function(d){return tag(d,'green');}).join('')+'</div>';

    var footer = '<button class="btn btn-secondary" data-close>关闭</button>'
      + '<button class="btn btn-primary" data-list>去挂牌</button>';

    var dr = openDrawer({title:a.name,sub:a.id+' · '+a.type+' · '+a.level+'级',body:body,footer:footer});
    $('[data-list]',dr.el).addEventListener('click',function(){
      dr.close();
      go('trading');
      toast('已跳转数据交易，可为 '+a.id+' 发起挂牌','success');
    });
  }

  /* 资产登记弹层 */
  function openRegister(){
    var body = '<div class="field"><label>资产名称</label>'
      + '<input class="input" id="astFName" placeholder="请输入资产名称"></div>'
      + '<div class="field"><label>资产类型</label>'
      + '<select class="select" id="astFType">'
      + TYPES.slice(1).map(function(t){return '<option>'+t+'</option>';}).join('')
      + '</select></div>'
      + '<div class="field"><label>数据分级</label>'
      + '<select class="select" id="astFLevel">'
      + ['公开','受限','敏感','核心'].map(function(l){return '<option>'+l+'</option>';}).join('')
      + '</select></div>'
      + '<div class="field"><label>数据表数量</label>'
      + '<input class="input" id="astFTables" placeholder="如 24"></div>'
      + '<div class="soft-note">'+icon('shield-check',15)
      + '<span>登记后按分级执行 ABAC 授权；敏感 / 核心资产对外仅可经隐私沙箱使用。</span></div>';
    openModal({
      title:'资产登记',
      body:body,
      footer:'<button class="btn btn-secondary" data-close>取消</button>'
        + '<button class="btn btn-primary" id="astFOk">保存</button>',
      onMount:function(m,close){
        $('#astFOk',m).addEventListener('click',function(){
          var name = $('#astFName',m).value;
          if(!name){ toast('请填写资产名称','warn'); return; }
          close();
          toast('资产「'+name+'」登记申请已提交，等待审核','success');
        });
      }
    });
  }

  function paint(root){
    Promise.all([
      API.listAssets('全部'),
      API.getAssetStats(),
      API.getLineage()
    ]).then(function(res){
      var allAssets = res[0], stats = res[1], lineage = res[2];
      var list = state.type==='全部' ? allAssets :
        allAssets.filter(function(a){return a.type===state.type;});

      var kpis = [
        {label:'资产总规模',value:stats.total.split(' ')[0],unit:stats.total.split(' ')[1],desc:'纳入目录的全部数据资产',ic:'database',color:'gold'},
        {label:'数据表',value:fmt(stats.tables),unit:'张',desc:'覆盖 OMOP 六扩展域',ic:'file-text',color:'blue'},
        {label:'数据字段',value:fmt(stats.fields),unit:'个',desc:'均挂接标准数据元',ic:'activity',color:'green'},
        {label:'质量合格率',value:stats.qualifiedRate,unit:'%',desc:'七维度规则综合口径',ic:'shield-check',color:'green'}
      ];

      var tabsHtml = '<div class="tabs">'
        + TYPES.map(function(t){
          var cnt = t==='全部' ? allAssets.length
            : allAssets.filter(function(a){return a.type===t;}).length;
          return '<div class="tab'+(state.type===t?' on':'')+'" data-tab="'+esc(t)+'">'+esc(t)
            + '<span class="cnt">'+cnt+'</span></div>';
        }).join('') + '</div>';

      var assetsCard = tableCard({
        rows:list, size:8,
        emptyText:'该类型下暂无资产',
        columns:[
          {title:'ID',render:function(a){return '<span class="mono" style="font-size:12px">'+esc(a.id)+'</span>';}},
          {title:'资产名称',render:function(a){return '<div class="cell-main">'+esc(a.name)+'</div><div class="cell-sub">'+esc(a.type)+'</div>';}},
          {title:'分级',render:function(a){return levelTag(a.level);}},
          {title:'表数',align:'right',render:function(a){return fmt(a.tables);}},
          {title:'体量',render:function(a){return esc(a.size);}},
          {title:'质量',render:function(a){
            var cls = a.quality>=90 ? '' : ' progress gold';
            return '<div style="display:flex;align-items:center;gap:9px;min-width:120px">'
              + '<div class="progress'+cls+'" style="flex:1"><i style="width:'+a.quality+'%"></i></div>'
              + '<span class="mono muted" style="font-size:11.5px">'+a.quality+'%</span></div>';
          }},
          {title:'更新时间',render:function(a){return esc(a.updated);}},
          {title:'状态',render:function(a){return assetStatus(a.status);}},
          {title:'操作',render:function(a){
            return '<div class="ops"><button class="op-link" data-detail="'+esc(a.id)+'">详情</button>'
              + '<button class="op-link" data-list="'+esc(a.id)+'">去挂牌</button></div>';
          }}
        ]
      });

      var html = pageHead('数据资产',
        '按分级管理的数据资产目录与端到端血缘，支撑院内科研与数交所挂牌流通',
        '<button class="btn btn-secondary btn-sm" id="astRefresh">'+icon('refresh-cw',14)+'刷新</button>'
        + '<button class="btn btn-primary btn-sm" id="astAdd">'+icon('plus',14)+'资产登记</button>')
        + '<div class="grid g-4">'+kpis.map(kpiCard).join('')+'</div>'
        + '<div class="mt16">'+tabsHtml+'</div>'
        + '<div id="astTable"></div>'
        + '<div class="card mt16"><div class="card-head"><span class="card-title">数据血缘</span>'
        + '<span class="card-sub">从源系统到数交所交付的端到端链路 · 跨层直连以曲线标示</span>'
        + '<span class="card-extra"><span class="tag tag-blue">'+lineage.nodes.length+' 节点 / '+lineage.links.length+' 链路</span></span></div>'
        + '<div class="card-body" style="overflow-x:auto">'+lineageSvg(lineage)+'</div></div>';

      root.innerHTML = html;
      $('#astTable').appendChild(assetsCard);

      /* tab 切换 */
      $$('[data-tab]',root).forEach(function(t){
        t.addEventListener('click',function(){
          state.type = t.getAttribute('data-tab');
          paint(root);
        });
      });

      $('#astAdd',root).addEventListener('click',openRegister);
      $('#astRefresh',root).addEventListener('click',function(){
        paint(root);
        toast('资产目录已刷新','success');
      });

      /* 操作：详情 / 去挂牌 */
      $$('[data-detail]',root).forEach(function(b){
        b.addEventListener('click',function(e){
          e.stopPropagation();
          var a = null, bid=b.getAttribute('data-detail');
          for(var i=0;i<allAssets.length;i++){ if(allAssets[i].id===bid){ a=allAssets[i]; } }
          if(a){ openDetail(a); }
        });
      });
      $$('[data-list]',root).forEach(function(b){
        b.addEventListener('click',function(e){
          e.stopPropagation();
          go('trading');
          toast('已跳转数据交易，可为 '+b.getAttribute('data-list')+' 发起挂牌','success');
        });
      });
    });
  }

  function mount(root){ paint(root); }

  return {mount:mount};
})();
