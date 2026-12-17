/* ============ 视图：中医知识引擎（诊→证→治则→治法） ============ */
Views.knowledge = (function(){

  /* 节点类型 → [浅底, 主色] */
  var NODE_FILL = {
    symptom:['#EAF0EC','#6B9080'],
    lab:['#EDF1F4','#5F8299'],
    syndrome:['#F6EFE3','#C2A36B'],
    disease:['#F5EAE7','#BC7F6E'],
    formula:['#F3EEE1','#8a703b'],
    herb:['#EAF0EC','#5E8C6A'],
    west:['#EDF1F4','#8A97A5']
  };
  var TYPE_NAME = {symptom:'症状',lab:'理化指标',syndrome:'证候',disease:'疾病',formula:'方剂',herb:'中药',west:'西药'};

  /* 依据文字长度估算节点尺寸 */
  function nodeSize(label){
    return {w:Math.max(60, label.length*15+22), h:32};
  }

  /* 将从矩形中心出发的线段裁剪到矩形边缘 */
  function clipPoint(c, sz, dx, dy){
    var L = Math.sqrt(dx*dx+dy*dy) || 1;
    var ux = dx/L, uy = dy/L;
    var hw = sz.w/2, hh = sz.h/2;
    var sx = ux===0 ? Infinity : hw/Math.abs(ux);
    var sy = uy===0 ? Infinity : hh/Math.abs(uy);
    var d = Math.min(sx, sy);
    return {x:c.x+ux*d, y:c.y+uy*d};
  }

  /* ---------- 知识关系网络 SVG ---------- */
  function graphSvg(g){
    var nmap = {};
    g.nodes.forEach(function(n){ nmap[n.id]=n; n._sz=nodeSize(n.label); });
    var cmap = {};
    g.relLegend.forEach(function(l){ cmap[l.rel]=l.color; });

    var defs = g.relLegend.map(function(l){
      return '<marker id="kn-ar-'+l.rel+'" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        + '<path d="M0 0 L10 5 L0 10 z" fill="'+l.color+'"/></marker>';
    }).join('');

    var zones = g.zones.map(function(z){
      return '<rect class="kn-zone" x="'+z.x+'" y="'+z.y+'" width="'+z.w+'" height="'+z.h+'" rx="14"/>'
        + '<text class="kn-zone-t" x="'+(z.x+16)+'" y="'+(z.y+24)+'">'+esc(z.name)+'</text>';
    }).join('');

    var edges = g.edges.map(function(e, i){
      var a = nmap[e.s], b = nmap[e.t];
      var p1 = clipPoint(a, a._sz, b.x-a.x, b.y-a.y);
      var p2 = clipPoint(b, b._sz, a.x-b.x, a.y-b.y);
      var color = cmap[e.rel] || '#9aa49e';
      var dx = p2.x-p1.x, dy = p2.y-p1.y;
      var L = Math.sqrt(dx*dx+dy*dy) || 1;
      var px = -dy/L, py = dx/L;
      var bend = (e.rel==='dialectic' ? 10 : 16) * (i%2===0 ? 1 : -1);
      var mx = (p1.x+p2.x)/2 + px*bend;
      var my = (p1.y+p2.y)/2 + py*bend;
      var sw = e.rel==='dialectic' ? 2.4 : 1.5;
      var dash = e.rel==='compose' ? ' stroke-dasharray="5 4"' : '';
      var op = e.rel==='dialectic' ? 0.95 : 0.65;
      return '<path class="kn-edge" d="M'+p1.x+' '+p1.y+' Q'+mx+' '+my+' '+p2.x+' '+p2.y+'"'
        + ' fill="none" stroke="'+color+'" stroke-width="'+sw+'" opacity="'+op+'"'+dash
        + ' marker-end="url(#kn-ar-'+e.rel+')"/>';
    }).join('');

    var nodes = g.nodes.map(function(n, i){
      var pal = NODE_FILL[n.type] || NODE_FILL.symptom;
      var sz = n._sz;
      return '<g class="kn-node" data-ni="'+i+'" transform="translate('+(n.x-sz.w/2)+','+(n.y-sz.h/2)+')">'
        + '<rect width="'+sz.w+'" height="'+sz.h+'" rx="16" fill="'+pal[0]+'" stroke="'+pal[1]+'" stroke-width="1.4"/>'
        + '<text x="'+sz.w/2+'" y="'+sz.h/2+'" class="kn-node-t" style="fill:'+pal[1]+'">'+esc(n.label)+'</text>'
        + '</g>';
    }).join('');

    return '<div class="kn-svg-wrap"><svg viewBox="0 0 '+g.w+' '+g.h+'" class="kn-svg" role="img" aria-label="中医知识关系网络">'
      + '<defs>'+defs+'</defs>'
      + zones + edges + nodes
      + '<text x="'+(g.w-28)+'" y="28" class="kn-top-t">治疗效果</text>'
      + '</svg></div>';
  }

  /* 节点详情弹窗 */
  function openNode(n, g){
    var rels = [];
    g.edges.forEach(function(e){
      if(e.s===n.id || e.t===n.id){
        var other = e.s===n.id ? e.t : e.s;
        var on = g.nodes.filter(function(k){return k.id===other;})[0];
        var leg = g.relLegend.filter(function(l){return l.rel===e.rel;})[0];
        rels.push({
          dir: e.s===n.id ? '→' : '←',
          other: on ? on.label : other,
          rel: leg ? leg.name : e.rel
        });
      }
    });
    var rows = rels.length
      ? '<div class="kn-rel-list">'+rels.map(function(r){
          return '<div class="kn-rel-row"><span class="kn-rel-dir">'+r.dir+'</span>'
            + '<b>'+esc(r.other)+'</b><span class="muted">'+esc(r.rel)+'</span></div>';
        }).join('')+'</div>'
      : '<div class="muted" style="font-size:13px">暂未建立关联关系</div>';

    openModal({
      title:n.label+' · '+TYPE_NAME[n.type],
      body:'<div class="soft-note" style="margin-bottom:14px">'+icon('network',15)
        + '<span>知识网络中的「'+esc(n.label)+'」节点，点击其它节点可继续浏览辨证与用药关系。</span></div>'
        + '<div class="card-title" style="font-size:14px">关联关系（'+rels.length+'）</div>'
        + '<div class="mt8">'+rows+'</div>'
    });
  }

  /* ---------- 8 段逻辑路径 ---------- */
  function pathFlow(steps){
    return '<div class="kn-flow">'+steps.map(function(s, i){
      var arrow = i<steps.length-1 ? '<div class="kn-flow-arrow">'+icon('chevron-right',18)+'</div>' : '';
      return '<div class="kn-flow-item">'
        + '<div class="kn-flow-card" data-step="'+i+'">'
        + '<span class="kn-flow-ic">'+icon(s.ic,17)+'</span>'
        + '<div class="kn-flow-name">'+esc(s.key)+'</div>'
        + '<div class="kn-flow-fields">'+esc(s.fields)+'</div>'
        + '<div class="kn-flow-demo">'+esc(s.demo)+'</div>'
        + '</div>'+arrow+'</div>';
    }).join('')+'</div>';
  }

  /* ---------- 七类数据要素 ---------- */
  function elementCards(list){
    return '<div class="grid g-4 kn-elem-grid">'+list.map(function(e){
      return '<div class="card card-pad kn-elem'+(e.core?' core':'')+'">'
        + '<div class="kn-elem-top"><span class="kn-elem-no">'+esc(e.no)+'</span>'
        + '<div style="font-size:14.5px;font-weight:650">'+esc(e.name)+'</div>'
        + (e.core?'<span class="kn-core-badge">核心</span>':'')+'</div>'
        + '<div class="muted kn-elem-fields">'+esc(e.fields)+'</div>'
        + '<div class="kn-elem-demo"><span class="kn-elem-demo-lb">示例</span>'+esc(e.demo)+'</div>'
        + '</div>';
    }).join('')+'</div>';
  }

  /* ---------- 表型复杂网络 SVG（边 + 气泡） ---------- */
  function moduleRadius(m){ return 15 + Math.sqrt(m.n)/4.4; }
  function pctFixed(v){ return (Math.round(v*10)/10).toFixed(1)+'%'; }

  function networkSvg(modules, edges, method){
    var cmap = {}, pos = {};
    method.levels.forEach(function(l){ cmap[l.key]=l.color; });
    modules.forEach(function(m){ pos[m.id]=m; });

    var edgeSvg = edges.map(function(e, i){
      var a = pos[e.s], b = pos[e.t];
      if(!a || !b) return '';
      var dx=b.x-a.x, dy=b.y-a.y, L=Math.sqrt(dx*dx+dy*dy)||1, ux=dx/L, uy=dy/L;
      var ra=moduleRadius(a)+3, rb=moduleRadius(b)+7;
      var x1=a.x+ux*Math.min(ra, L/2-2), y1=a.y+uy*Math.min(ra, L/2-2);
      var x2=b.x-ux*Math.min(rb, L/2-2), y2=b.y-uy*Math.min(rb, L/2-2);
      var cls = e.type==='flow' ? 'kn-edge kn-edge--flow' : 'kn-edge kn-edge--co';
      var sw = 1 + e.w/3.4;
      var line = e.type==='flow'
        ? '<line class="'+cls+'" data-ei="'+i+'" x1="'+r1(x1)+'" y1="'+r1(y1)+'" x2="'+r1(x2)+'" y2="'+r1(y2)+'" stroke-width="'+r1(sw)+'" marker-end="url(#knArrow)"/>'
        : '<line class="'+cls+'" data-ei="'+i+'" x1="'+r1(x1)+'" y1="'+r1(y1)+'" x2="'+r1(x2)+'" y2="'+r1(y2)+'" stroke-width="'+r1(sw)+'"/>';
      var mx=(a.x+b.x)/2, my=(a.y+b.y)/2;
      var tip = '<g class="kn-edge-tip" data-ei="'+i+'" transform="translate('+r1(mx)+','+r1(my)+')">'
        + '<rect x="-52" y="-9" width="104" height="18" rx="9" fill="#fff" stroke="var(--line-2)"/>'
        + '<text text-anchor="middle" y="3.5">'+esc(e.label)+' · 强度 '+e.w+'</text></g>';
      return line + tip;
    }).join('');

    var bubbles = modules.map(function(m, i){
      var r = moduleRadius(m);
      var color = cmap[m.level] || '#6B9080';
      return '<g class="kn-bub" data-bi="'+i+'" data-mid="'+esc(m.id)+'" transform="translate('+m.x+','+m.y+')">'
        + '<circle class="kn-bub-halo" r="'+(r+6)+'" fill="'+color+'" opacity="0.07"/>'
        + '<circle class="kn-bub-core" r="'+r+'" fill="'+color+'" fill-opacity="0.14" stroke="'+color+'" stroke-width="1.8"/>'
        + '<text y="-2" class="kn-bub-t1" style="fill:'+color+'">'+esc(m.id)+' · '+pctFixed(m.pct)+'</text>'
        + '<text y="'+Math.max(13,r-6)+'" class="kn-bub-t2">'+esc(m.name)+'</text>'
        + '</g>';
    }).join('');

    return '<div class="kn-svg-wrap"><svg id="knNetSvg" viewBox="0 0 1000 420" class="kn-svg" role="img" aria-label="症状表型九类人群复杂网络">'
      + '<defs><marker id="knArrow" markerWidth="9" markerHeight="9" refX="7" refY="3" orient="auto" markerUnits="userSpaceOnUse">'
      + '<path d="M0,0 L7,3 L0,6 Z" fill="#9aa69d"/></marker></defs>'
      + '<rect x="6" y="6" width="988" height="408" rx="12" fill="transparent" class="kn-net-bg"/>'
      + '<g id="knEdges">'+edgeSvg+'</g><g id="knNodes">'+bubbles+'</g></svg></div>';
  }
  function r1(v){ return Math.round(v*10)/10; }

  /* 列表视图 */
  function moduleListView(modules, edges, method){
    var cmap = {}, nbr = {};
    method.levels.forEach(function(l){ cmap[l.key]=l.color; });
    edges.forEach(function(e){
      (nbr[e.s]=nbr[e.s]||[]).push(e.t);
      (nbr[e.t]=nbr[e.t]||[]).push(e.s);
    });
    var rows = modules.slice().sort(function(a,b){return b.n-a.n;}).map(function(m){
      var color = cmap[m.level]||'#6B9080';
      var links = (nbr[m.id]||[]).slice(0,4).map(function(x){
        var om = modules.filter(function(q){return q.id===x;})[0];
        return '<span class="kn-mini-link" data-jump="'+x+'">'+esc(om?om.name:x)+'</span>';
      }).join('');
      return '<tr class="kn-list-row" data-mid="'+esc(m.id)+'">'
        + '<td><b>'+esc(m.id)+'</b></td>'
        + '<td style="font-weight:600">'+esc(m.name)+'</td>'
        + '<td><span class="kn-lev-chip" style="--lc:'+color+'">'+esc(m.level)+'</span></td>'
        + '<td><b style="color:var(--primary-dk)">'+pctFixed(m.pct)+'</b> <span class="muted" style="font-size:12px">'+fmt(m.n)+' 例</span></td>'
        + '<td style="font-size:12.5px">'+esc(m.feats)+'</td>'
        + '<td style="font-size:12.5px">'+esc(m.mol)+'</td>'
        + '<td style="min-width:150px">'+(links||'<span class="muted">-</span>')+'</td>'
        + '</tr>';
    }).join('');
    return '<div class="table-wrap"><table class="tbl kn-mod-tbl"><thead><tr>'
      + '<th>编号</th><th>人群名称</th><th>层级</th><th>占比 / 例数</th><th>核心症状</th><th>分子特征</th><th>关联人群</th>'
      + '</tr></thead><tbody>'+rows+'</tbody></table></div>';
  }

  /* 气泡（人群模块）详情抽屉；context 提供 edges/modules 以便关联跳转 */
  function openModule(m, method, context){
    var cmap = {};
    method.levels.forEach(function(l){ cmap[l.key]=l.color; });
    var relRows = '';
    if(context && context.edges){
      var rels = context.edges.filter(function(e){return e.s===m.id||e.t===m.id;});
      relRows = rels.length
        ? '<div class="kn-rel-list">'+rels.map(function(e){
            var otherId = e.s===m.id?e.t:e.s;
            var om = context.modules.filter(function(q){return q.id===otherId;})[0];
            var dir = e.s===m.id?'→':'←';
            var kind = e.type==='flow'?'层级演进':'同层共现';
            return '<div class="kn-rel-row kn-rel-jump" data-jump="'+otherId+'"><span class="kn-rel-dir">'+dir+'</span>'
              + '<b>'+esc(om?om.name:otherId)+'</b><span class="muted">'+kind+' · 强度 '+e.w+'</span></div>';
          }).join('')+'</div>'
        : '<div class="muted" style="font-size:13px">暂未建立关联关系</div>';
    }
    var body = '<div class="card card-pad">'
      + descList([
        ['模块编号', esc(m.id)+' '+tag(m.name,'blue')],
        ['分层层级', '<span class="kn-lev-chip" style="--lc:'+(cmap[m.level]||'#6B9080')+'">'+esc(m.level)+' 层</span>'],
        ['人群占比', '<b style="font-size:16px;color:var(--primary-dk)">'+pctFixed(m.pct)+'</b> · '+fmt(m.n)+' 例'],
        ['核心症状', esc(m.feats)],
        ['分子特征', esc(m.mol)],
        ['临床-分子一致性', '<b>'+m.consist+'%</b><div class="kn-consist"><div style="width:'+m.consist+'%"></div></div>']
      ],120)+'</div>';
    if(relRows){
      body += '<div class="card card-pad mt16"><div class="card-title" style="font-size:14px;margin-bottom:10px">'
        + '关联人群（点击可跳转）</div>'+relRows+'</div>';
    }
    body += '<div class="card card-pad mt16"><div class="card-title" style="font-size:14px">研究结论</div>'
      + '<div class="soft-note mt12">'+icon('check-circle',15)+'<span>'+esc(method.conclusion)+'</span></div>'
      + '<div class="muted mt12" style="font-size:12.5px">发表于 '+esc(method.pub)+'</div></div>';
    var footer = '<button class="btn btn-secondary" data-jump-cohort>'+icon('users',14)+'创建该人群队列</button>'
      + '<button class="btn btn-primary" data-export-profile>'+icon('download',14)+'导出人群画像</button>';
    var dr = openDrawer({title:m.id+' · '+m.name, sub:'症状表型精准分层 · '+m.level+'层 · n='+fmt(m.n), body:body, footer:footer});
    if(context){
      $$('.kn-rel-jump', dr.el).forEach(function(row){
        row.addEventListener('click', function(){
          var jid = row.getAttribute('data-jump');
          var jm = context.modules.filter(function(q){return q.id===jid;})[0];
          dr.close();
          if(context.onJump) context.onJump(jm);
        });
      });
    }
    $('[data-jump-cohort]', dr.el).addEventListener('click', function(){
      dr.close(); go('/cohorts');
    });
    $('[data-export-profile]', dr.el).addEventListener('click', function(){
      toast(m.name+' 人群画像导出任务已创建（症状/证型/分子特征 CSV）','success');
    });
    return dr;
  }

  /* ---------- 标准化四件套 ---------- */
  function standardCards(list){
    return '<div class="grid g-2">'+list.map(function(b){
      return '<div class="card card-pad kn-base">'
        + '<div style="display:flex;align-items:center;gap:9px;margin-bottom:8px">'
        + '<span class="kn-base-ic">'+icon('book-open',16)+'</span>'
        + '<div style="font-size:14.5px;font-weight:650">'+esc(b.name)+'</div></div>'
        + '<div class="muted" style="font-size:12.5px;line-height:1.7">'+esc(b.desc)+'</div>'
        + '<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px">'
        + b.tags.map(function(t){return tag(t,'gold');}).join('')+'</div>'
        + '</div>';
    }).join('')+'</div>';
  }

  /* 病名映射表 */
  function nameMapTable(rows){
    return '<table class="tbl kn-map-tbl"><thead><tr><th>西医病名</th><th>中医病名</th><th>标准依据</th></tr></thead><tbody>'
      + rows.map(function(r){
        return '<tr><td><b>'+esc(r.wm)+'</b></td><td style="color:var(--primary-dk);font-weight:600">'+esc(r.tcm)+'</td>'
          + '<td><span class="muted" style="font-size:12.5px">'+esc(r.code)+'</span></td></tr>';
      }).join('')+'</tbody></table>';
  }

  /* 胃癌结构化示范卡 */
  function gastricCard(c){
    return '<div class="card card-pad kn-gas">'
      + '<div style="display:flex;align-items:center;gap:9px;flex-wrap:wrap">'
      + '<span class="kn-gas-ic">'+icon('clipboard-list',16)+'</span>'
      + '<div style="font-size:15px;font-weight:650">结构化录入示范 · '+esc(c.tcmName)+'</div>'
      + tag(c.syndrome,'red')+'</div>'
      + '<div class="divider"></div>'
      + descList([
        ['证候与依据', esc(c.scoreBasis)],
        ['证候积分', '<b style="color:var(--red)">'+esc(c.score)+'</b>'],
        ['治则', tag(c.principle,'gold')],
        ['治法', esc(c.method)],
        ['中西医结合', esc(c.combo)],
        ['疗效', tag('PFS '+c.pfs,'green')+' <span class="muted" style="font-size:12.5px">证候积分 '+esc(c.scoreAfter)+'</span>']
      ],92)+'</div>';
  }

  function mount(root){
    Promise.all([
      API.getTcmPathSteps(),
      API.getTcmDataElements7(),
      API.getKnowledgeGraph(),
      API.getPhenotypeMethod(),
      API.getPhenotypeModules(),
      API.getStandardBases(),
      API.getDiseaseNameMap(),
      API.getGastricCase(),
      API.getPhenotypeEdges(),
      API.getPhenotypeSim()
    ]).then(function(res){
      var steps=res[0], elems=res[1], graph=res[2], method=res[3], modules=res[4],
          bases=res[5], nameMap=res[6], gas=res[7], edges=res[8], sim=res[9];

      var totalN = modules.reduce(function(a,m){return a+m.n;},0);

      var html = pageHead('中医知识引擎','「诊→证→治则→治法」辨证论治逻辑 · 症-证-病-方-药关系网络 · 症状表型精准分层',
          '<button class="btn btn-secondary btn-sm" id="kn-exp">'+icon('book-open',14)+'名老中医传承</button>'
          + '<button class="btn btn-primary btn-sm" id="kn-export">'+icon('download',14)+'导出知识图谱</button>')

        + '<div class="soft-note kn-intro">'+icon('brain',16)
        + '<span>以辨证论治为内核，将<b>患者基本信息 → 中西医诊断 → 证候辨识 → 治则制定 → 治法选择 → 治疗过程 → 疗效观察 → 数据分析与反馈</b>全流程结构化，沉淀可计算的中医知识网络。</span></div>'

        + '<div class="grid g-4 mt16">'
        + '<div class="card kpi"><div class="kpi-top">结构化数据要素'+icon('clipboard-list',14)+'</div>'
        + '<div class="kpi-value">'+elems.length+'<span class="kpi-unit">类</span></div>'
        + '<div class="kpi-delta flat">证候信息为核心要素</div></div>'
        + '<div class="card kpi"><div class="kpi-top">知识网络节点'+icon('network',14)+'</div>'
        + '<div class="kpi-value">'+graph.nodes.length+'<span class="kpi-unit">个</span></div>'
        + '<div class="kpi-delta up">'+icon('git-branch',13)+graph.edges.length+' 条关系边</div></div>'
        + '<div class="card kpi"><div class="kpi-top">表型人群模块'+icon('users',14)+'</div>'
        + '<div class="kpi-value">'+modules.length+'<span class="kpi-unit">类</span></div>'
        + '<div class="kpi-delta flat">覆盖 '+wan(totalN)+' 例四诊样本</div></div>'
        + '<div class="card kpi"><div class="kpi-top">标准化基础库'+icon('book-open',14)+'</div>'
        + '<div class="kpi-value">'+bases.length+'<span class="kpi-unit">套</span></div>'
        + '<div class="kpi-delta up">证候库/字典/路径/映射</div></div>'
        + '</div>'

        + '<div class="section-t mt24">一、诊→证→治则→治法 · 辨证论治逻辑路径</div>'
        + '<div class="card card-pad mt12"><div class="card-sub">每段路径均固化「结构化字段 + 路径示例」，支撑治疗路线图分析与证-治-效关联挖掘</div>'
        + '<div class="mt16">'+pathFlow(steps)+'</div></div>'

        + '<div class="section-t mt24">二、七类中西医结合数据要素</div>'
        + '<div class="mt12">'+elementCards(elems)+'</div>'

        + '<div class="section-t mt24">三、中医知识关系网络（症-证-病-方-药）</div>'
        + '<div class="card card-pad mt12">'
        + '<div id="kn-graph">'+graphSvg(graph)+'</div>'
        + '<div class="kn-legend">'+graph.relLegend.map(function(l){
            return '<span class="kn-lg-item"><i style="background:'+l.color+'"></i>'+esc(l.name)+'</span>';
          }).join('')+'</div></div>'

        + '<div class="section-t mt24">四、症状表型精准分层 · 复杂网络九类人群</div>'
        + '<div class="grid g-3 mt12">'+method.points.map(function(p, i){
            return '<div class="card card-pad kn-method"><span class="kn-method-no">0'+(i+1)+'</span>'
              + '<div style="font-size:13.5px;font-weight:600;line-height:1.6">'+esc(p)+'</div></div>';
          }).join('')+'</div>'
        + '<div class="card card-pad mt16">'
        /* 工具条：层级筛选 + 网络/列表切换 */
        + '<div class="kn-toolbar">'
        + '<div class="kn-filters"><span class="kn-toolbar-lb">'+icon('filter',13)+'层级筛选</span>'
        + '<button class="kn-chip is-on" data-filter="全部">全部</button>'
        + method.levels.map(function(l){
            return '<button class="kn-chip" data-filter="'+esc(l.key)+'" style="--fc:'+l.color+'">'+esc(l.key)+'</button>';
          }).join('')+'</div>'
        + '<div class="seg kn-seg">'
        + '<button class="seg-btn is-on" data-view="network">'+icon('network',13)+'网络图</button>'
        + '<button class="seg-btn" data-view="list">'+icon('list',13)+'列表</button>'
        + '</div></div>'
        /* 选中信息条（默认隐藏） */
        + '<div class="kn-selinfo" id="knSelInfo" style="display:none"></div>'
        /* 网络舞台 */
        + '<div id="knNetStage">'+networkSvg(modules, edges, method)+'</div>'
        /* 图例与结论 */
        + '<div class="kn-legend">'+method.levels.map(function(l){
            return '<span class="kn-lg-item"><i style="background:'+l.color+'"></i>'+esc(l.key)+'层人群</span>';
          }).join('')
          + '<span class="kn-lg-item"><i class="kn-lg-line"></i>层级演进</span>'
          + '<span class="kn-lg-item"><i class="kn-lg-line kn-lg-line--dash"></i>同层共现</span>'
          + '<span class="kn-lg-item"><i style="background:#b8c0ba"></i>气泡大小 ∝ 人群例数 · 点击气泡查看画像</span></div>'
        + '<div class="soft-note kn-conclude mt12">'+icon('check-circle',15)
        + '<span><b>研究结论：</b>'+esc(method.conclusion)+'</span></div>'
        + '<div class="muted mt12" style="font-size:12.5px">'+icon('microscope',13)
        + ' '+esc(method.pub)+'</div></div>'

        /* 症状分层测算模拟器 */
        + '<div class="card card-pad mt16 kn-sim">'
        + '<div class="kn-sim-head"><div>'
        + '<div style="font-size:15px;font-weight:650;display:flex;align-items:center;gap:8px">'
        + '<span class="kn-sim-ic">'+icon('brain',15)+'</span>'+esc(sim.title)+'</div>'
        + '<div class="muted mt8" style="font-size:12.5px;line-height:1.7">'+esc(sim.desc)+'</div>'
        + '</div><button class="btn btn-secondary btn-sm" id="knSimClear">'+icon('refresh-cw',13)+'清空</button></div>'
        + '<div class="kn-sim-grid">'+sim.symptoms.map(function(s, i){
            return '<label class="kn-sym-chip"><input type="checkbox" data-si="'+i+'" data-mid="'+esc(s.m)+'">'
              + '<span>'+esc(s.sym)+'</span></label>';
          }).join('')+'</div>'
        + '<div class="kn-sim-result" id="knSimResult">'
        + '<div class="kn-sim-empty muted">请勾选上方症状，系统将实时测算九类人群归属概率…</div></div>'
        + '</div>'

        + '<div class="section-t mt24">五、数据标准化基础</div>'
        + '<div class="mt12">'+standardCards(bases)+'</div>'
        + '<div class="grid g-21 mt16">'
        + '<div class="card"><div class="card-head"><span class="card-title">中西医病名映射表</span>'
          + '<span class="card-extra">GB/T 38336 · TCMLS</span></div>'
          + '<div class="table-wrap">'+nameMapTable(nameMap)+'</div></div>'
        + gastricCard(gas)
        + '</div>';

      root.innerHTML = html;

      /* 路径卡片点击 */
      $$('[data-step]',root).forEach(function(c){
        c.addEventListener('click',function(){
          var s = steps[Number(c.getAttribute('data-step'))];
          toast(s.key+'：'+s.demo,'');
        });
      });

      /* 知识网络节点点击 */
      $$('.kn-node',root).forEach(function(el){
        el.addEventListener('click',function(){
          openNode(graph.nodes[Number(el.getAttribute('data-ni'))], graph);
        });
      });

      /* ===== 第四节：复杂网络交互状态 ===== */
      var state = { view:'network', filter:'全部', nodeSel:null, edgeSel:null };
      var cmapLevel = {};
      method.levels.forEach(function(l){ cmapLevel[l.key]=l.color; });
      var stage = $('#knNetStage', root);
      var selInfo = $('#knSelInfo', root);

      function moduleById(id){
        return modules.filter(function(m){return m.id===id;})[0];
      }
      function neighborSet(id){
        var set = {};
        edges.forEach(function(e){
          if(e.s===id) set[e.t]=1;
          if(e.t===id) set[e.s]=1;
        });
        return set;
      }
      function edgeOf(id){
        return edges.filter(function(e){return e.s===id||e.t===id;});
      }

      /* 清除所有高亮/淡化 */
      function clearHighlight(){
        $$('.kn-bub',stage).forEach(function(el){ el.classList.remove('is-active','is-dim'); });
        $$('.kn-edge',stage).forEach(function(el){ el.classList.remove('is-active','is-dim'); });
        $$('.kn-edge-tip',stage).forEach(function(el){ el.classList.remove('is-active'); });
      }

      /* 节点高亮：自身 + 邻接节点/边高亮，其余淡化 */
      function highlightNode(id){
        var nbr = neighborSet(id);
        clearHighlight();
        $$('.kn-bub',stage).forEach(function(el){
          var mid = el.getAttribute('data-mid');
          if(mid===id) el.classList.add('is-active');
          else if(!nbr[mid]) el.classList.add('is-dim');
        });
        $$('.kn-edge',stage).forEach(function(el){
          var ei = Number(el.getAttribute('data-ei'));
          var e = edges[ei];
          if(e.s===id||e.t===id) el.classList.add('is-active');
          else el.classList.add('is-dim');
        });
        $$('.kn-edge-tip',stage).forEach(function(el){
          var ei = Number(el.getAttribute('data-ei'));
          var e = edges[ei];
          if(e.s===id||e.t===id) el.classList.add('is-active');
        });
      }

      /* 信息条：选中节点 */
      function showNodeInfo(m){
        var nbr = neighborSet(m.id);
        var color = cmapLevel[m.level]||'#6B9080';
        selInfo.style.display='flex';
        selInfo.innerHTML = '<span class="kn-seldot" style="background:'+color+'"></span>'
          + '<b>'+esc(m.id)+' · '+esc(m.name)+'</b>'
          + '<span class="kn-lev-chip" style="--lc:'+color+'">'+esc(m.level)+'层</span>'
          + '<span class="muted">占比 '+pctFixed(m.pct)+' · '+fmt(m.n)+' 例 · 关联 '+Object.keys(nbr).length+' 个人群</span>'
          + '<button class="btn btn-primary btn-sm" data-open-drawer>'+icon('book-open',13)+'查看人群画像</button>'
          + '<button class="btn btn-ghost btn-sm" data-clear-sel>取消选中</button>';
        $('[data-open-drawer]',selInfo).addEventListener('click',function(){
          openModule(m, method, {edges:edges, modules:modules, onJump:jumpTo});
        });
        $('[data-clear-sel]',selInfo).addEventListener('click',clearSelection);
      }

      /* 信息条：选中边 */
      function showEdgeInfo(e){
        var a=moduleById(e.s), b=moduleById(e.t);
        var kind = e.type==='flow' ? '层级演进' : '同层共现';
        selInfo.style.display='flex';
        selInfo.innerHTML = '<span class="kn-seldot kn-seldot--edge"></span>'
          + '<b>'+esc(e.label)+'</b>'
          + '<span class="muted">'+esc(a.name)+' '+ (e.type==='flow'?'→':'—') +' '+esc(b.name)
          + ' · '+kind+' · 关联强度 '+e.w+'/9</span>'
          + '<button class="btn btn-ghost btn-sm" data-clear-sel>取消选中</button>';
        $('[data-clear-sel]',selInfo).addEventListener('click',clearSelection);
      }

      /* 取消选中 */
      function clearSelection(){
        state.nodeSel=null; state.edgeSel=null;
        selInfo.style.display='none';
        selInfo.innerHTML='';
        clearHighlight();
      }

      /* 选中某人群（网络点击 / 模拟器 / 列表跳转 共用） */
      function selectNode(m, openDrawer){
        if(state.view!=='network') switchView('network');
        state.edgeSel=null;
        state.nodeSel=m.id;
        highlightNode(m.id);
        showNodeInfo(m);
        if(openDrawer){
          setTimeout(function(){
            openModule(m, method, {edges:edges, modules:modules, onJump:jumpTo});
          },60);
        }
      }

      /* 抽屉内关联跳转 */
      function jumpTo(jm){
        if(jm) selectNode(jm, true);
      }

      /* 层级筛选显隐 */
      function applyFilter(){
        var f = state.filter;
        $$('.kn-bub',stage).forEach(function(el){
          var m = moduleById(el.getAttribute('data-mid'));
          var show = f==='全部' || m.level===f;
          el.style.display = show ? '' : 'none';
        });
        $$('.kn-edge',stage).forEach(function(el){
          var e = edges[Number(el.getAttribute('data-ei'))];
          var a=moduleById(e.s), b=moduleById(e.t);
          var show = f==='全部' || (a.level===f && b.level===f);
          el.style.display = show ? '' : 'none';
        });
        $$('.kn-edge-tip',stage).forEach(function(el){
          var e = edges[Number(el.getAttribute('data-ei'))];
          var a=moduleById(e.s), b=moduleById(e.t);
          var show = f==='全部' || (a.level===f && b.level===f);
          el.style.display = show ? '' : 'none';
        });
      }

      /* 网络 / 列表视图切换（重渲染舞台并重新接线） */
      function switchView(v){
        state.view=v;
        $$('.kn-seg [data-view]',root).forEach(function(b){
          b.classList.toggle('is-on', b.getAttribute('data-view')===v);
        });
        stage.innerHTML = v==='network'
          ? networkSvg(modules, edges, method)
          : moduleListView(modules, edges, method);
        bindStage();
        applyFilter();
        if(v==='network' && state.nodeSel){
          highlightNode(state.nodeSel);
        } else {
          clearHighlight();
        }
      }

      /* 舞台内事件绑定（每次重渲染后调用） */
      function bindStage(){
        $$('.kn-bub',stage).forEach(function(el){
          el.addEventListener('click',function(ev){
            ev.stopPropagation();
            var m = moduleById(el.getAttribute('data-mid'));
            selectNode(m, false);
          });
          el.addEventListener('dblclick',function(){
            var m = moduleById(el.getAttribute('data-mid'));
            openModule(m, method, {edges:edges, modules:modules, onJump:jumpTo});
          });
        });
        $$('.kn-edge',stage).forEach(function(el){
          el.style.pointerEvents='stroke';  /* 细边也可点 */
          el.addEventListener('click',function(ev){
            ev.stopPropagation();
            var e = edges[Number(el.getAttribute('data-ei'))];
            state.nodeSel=null; state.edgeSel=e;
            clearHighlight();
            el.classList.add('is-active');
            showEdgeInfo(e);
          });
        });
        /* 列表视图：行点击、关联跳转 */
        $$('.kn-list-row',stage).forEach(function(tr){
          tr.addEventListener('click',function(){
            var m = moduleById(tr.getAttribute('data-mid'));
            selectNode(m, true);
          });
        });
        $$('.kn-mini-link',stage).forEach(function(sp){
          sp.addEventListener('click',function(ev){
            ev.stopPropagation();
            var m = moduleById(sp.getAttribute('data-jump'));
            if(state.view==='list') selectNode(m, true);
            else selectNode(m, false);
          });
        });
      }
      bindStage();

      /* 网络空白处取消选中：stage 级事件委托，舞台重渲染也不丢失 */
      stage.addEventListener('click',function(ev){
        if(state.view!=='network') return;
        if(ev.target.closest('.kn-bub') || ev.target.closest('.kn-edge')) return;
        if(ev.target.id==='knNetSvg' || ev.target.classList.contains('kn-net-bg')){
          clearSelection();
        }
      });

      /* 筛选按钮 */
      $$('.kn-filters [data-filter]',root).forEach(function(btn){
        btn.addEventListener('click',function(){
          state.filter = btn.getAttribute('data-filter');
          $$('.kn-filters [data-filter]',root).forEach(function(b){
            b.classList.toggle('is-on', b===btn);
          });
          clearSelection();
          applyFilter();
        });
      });

      /* 视图切换按钮 */
      $$('.kn-seg [data-view]',root).forEach(function(btn){
        btn.addEventListener('click',function(){
          var v = btn.getAttribute('data-view');
          if(v!==state.view) switchView(v);
        });
      });

      /* ===== 症状分层测算模拟器 ===== */
      var simResult = $('#knSimResult', root);
      function renderSim(){
        var checked = $$('.kn-sim-grid input:checked', root);
        if(!checked.length){
          simResult.innerHTML = '<div class="kn-sim-empty muted">请勾选上方症状，系统将实时测算九类人群归属概率…</div>';
          return;
        }
        var total = checked.length;
        var score = {};
        checked.forEach(function(cb){
          var mid = cb.getAttribute('data-mid');
          score[mid] = (score[mid]||0)+1;
        });
        var ranked = modules.map(function(m){
          var s = score[m.id]||0;
          /* 命中模块症状占比为主，人群基础占比作小权重平滑 */
          var v = s/total*100 + (s>0 ? m.pct*0.15 : 0);
          return {m:m, s:s, v:v};
        }).sort(function(a,b){return b.v-a.v;});
        var top = ranked.slice(0,3).filter(function(r){return r.s>0;});
        var maxV = Math.max.apply(null, top.map(function(r){return r.v;})) || 1;
        simResult.innerHTML = '<div class="kn-sim-summary">已选 <b>'+total+'</b> 项症状 · 最匹配 <b>'
          + esc(top[0].m.name)+'</b></div>'
          + '<div class="kn-match-list">'+top.map(function(r, i){
              var wPct = Math.round(r.v/maxV*100);
              var color = cmapLevel[r.m.level]||'#6B9080';
              return '<div class="kn-match-row" data-open-mid="'+esc(r.m.id)+'">'
                + '<span class="kn-match-rank rank-'+(i+1)+'">TOP '+(i+1)+'</span>'
                + '<div class="kn-match-main"><div class="kn-match-top"><b>'+esc(r.m.id)+' · '+esc(r.m.name)+'</b>'
                + '<span class="muted">命中 '+r.s+' 项相关症状 · 归属概率 '+Math.round(r.v)+'%</span></div>'
                + '<div class="kn-match-bar"><div style="width:'+wPct+'%;background:'+color+'"></div></div>'
                + '</div><span class="kn-match-go">'+icon('chevron-right',15)+'</span></div>';
            }).join('')+'</div>';
        $$('.kn-match-row', simResult).forEach(function(row){
          row.addEventListener('click',function(){
            var m = moduleById(row.getAttribute('data-open-mid'));
            selectNode(m, true);
          });
        });
      }
      $$('.kn-sim-grid input', root).forEach(function(cb){
        cb.addEventListener('change', renderSim);
      });
      $('#knSimClear', root).addEventListener('click',function(){
        $$('.kn-sim-grid input', root).forEach(function(cb){ cb.checked=false; });
        renderSim();
      });

      $('#kn-exp',root).addEventListener('click',function(){
        go('/rwe');
      });
      $('#kn-export',root).addEventListener('click',function(){
        toast('知识图谱导出任务已创建（证候库 + 关系边 CSV/RDF）','success');
      });
    });
  }

  return {mount:mount};
})();
