/* ============ App Shell + Hash 路由 ============ */
var NAV = [
  {group:'总览',items:[
    {id:'clinician',name:'临床医生驾驶舱',ic:'stethoscope'},
    {id:'dashboard',name:'管理驾驶舱',ic:'layout-dashboard'}
  ]},
  {group:'临床诊疗',items:[
    {id:'patients',name:'患者全景',ic:'users'},
    {id:'followup',name:'随访管理',ic:'calendar-heart',badge:8}
  ]},
  {group:'科研转化',items:[
    {id:'cohorts',name:'科研队列',ic:'flask-conical'},
    {id:'rwe',name:'院内制剂 RWE',ic:'pill'},
    {id:'knowledge',name:'中医知识引擎',ic:'brain'}
  ]},
  {group:'数据工程',items:[
    {id:'metadata',name:'元数据底座',ic:'database'},
    {id:'assets',name:'数据资产',ic:'network'},
    {id:'pipeline',name:'数据工厂',ic:'factory'}
  ]},
  {group:'资产流通',items:[{id:'trading',name:'数据交易',ic:'store'}]},
  {group:'安全合规',items:[
    {id:'governance',name:'数据治理',ic:'shield-check'},
    {id:'compliance',name:'合规中心',ic:'scale'}
  ]}
];
var PAGE_TITLES = {
  clinician:['临床医生驾驶舱','面向临床医生的临床诊疗、随访预警与科研数据汇总'],
  dashboard:['管理驾驶舱','专病库整体运营、质量与资产流通总览'],
  patients:['患者全景','以 EMPI 贯穿的患者列表与中西医整合诊疗线'],
  followup:['随访管理','五类随访触点 · 计划引擎 · 复发转移预警'],
  cohorts:['科研队列（Atlas）','自助定义队列、纵向分析与合规导出'],
  rwe:['院内制剂 RWE','证-治-效纵向证据与名老中医经验转化'],
  knowledge:['中医知识引擎','诊→证→治则→治法逻辑路径 · 知识关系网络 · 症状表型精准分层'],
  metadata:['元数据底座','数据元 / OMOP 中医扩展域 / 词表映射 / MDR'],
  assets:['数据资产','三类可交易数据产品的登记、分级与血缘'],
  pipeline:['数据工厂','提取 · 分类 · 清洗任务编排与 496 条质量规则'],
  trading:['数据交易','上海数交所挂牌、交易六步与收益分成'],
  governance:['数据治理','质量 · 去标识 · 授权 · 审计 WORM'],
  compliance:['合规中心','等保/密评 · 法规矩阵 · 风险与年度复审']
};

function renderShell(){
  /* 侧栏 */
  var navHtml = NAV.map(function(g){
    return '<div class="nav-group"><div class="nav-group-title">'+g.group+'</div>'
      + g.items.map(function(it){
        return '<a class="nav-item" href="#/'+it.id+'" data-route="'+it.id+'">'
          + icon(it.ic,16)+'<span>'+it.name+'</span>'
          + (it.badge?'<span class="nav-badge">'+it.badge+'</span>':'')+'</a>';
      }).join('')+'</div>';
  }).join('');
  var u = MOCK.currentUser;
  $('#sidebar').innerHTML =
    '<div class="brand"><div class="brand-mark">'+icon('leaf',18)+'</div>'
    + '<div><div class="brand-name">中西医综合癌症专病库</div>'
    + '<div class="brand-sub">龙华医院<span class="brand-ver">旗舰版 v5.0</span></div></div></div>'
    + '<nav class="nav">'+navHtml+'</nav>'
    + '<div class="side-user"><div class="avatar">'+u.init+'</div>'
    + '<div style="min-width:0"><div class="u-name">'+u.name+'</div><div class="u-role">'+u.role+'</div></div>'
    + '<button class="icon-btn" style="margin-left:auto" title="设置">'+icon('settings',15)+'</button></div>';

  /* 顶栏 */
  $('#topbar').innerHTML =
    '<div class="crumb" id="crumb"></div>'
    + '<div class="top-search">'+icon('search',15)
    + '<input id="globalSearch" placeholder="搜索患者 / 队列 / 数据资产…" autocomplete="off">'
    + '<div class="search-pop" id="searchPop"></div></div>'
    + '<div class="topbar-pop-wrap"><button class="icon-btn" id="notifBtn" title="通知">'+icon('bell',17)+'<span class="dot-red"></span></button>'
    + '<div class="notif-pop" id="notifPop"><div class="notif-head">通知<span id="readAll">全部已读</span></div>'
    + MOCK.notifications.map(function(n){
      return '<div class="notif-item"><div class="ni-ic" style="color:'+n.color+'">'+icon(n.ic,15)+'</div><div>'+n.t+'<div class="ni-time">'+n.time+'</div></div></div>';
    }).join('')+'</div></div>'
    + '<button class="icon-btn" title="帮助">'+icon('help',17)+'</button>';

  bindTopbar();
}

function bindTopbar(){
  /* 通知 */
  var nBtn=$('#notifBtn'), nPop=$('#notifPop');
  nBtn.addEventListener('click',function(e){ e.stopPropagation(); nPop.classList.toggle('open'); $('#searchPop').classList.remove('open'); });
  $('#readAll').addEventListener('click',function(e){ e.stopPropagation(); $('.dot-red',nBtn).style.display='none'; toast('已全部标记为已读','success'); });
  document.addEventListener('click',function(){ nPop.classList.remove('open'); $('#searchPop').classList.remove('open'); });

  /* 全局搜索 */
  var inp=$('#globalSearch'), pop=$('#searchPop');
  inp.addEventListener('input',function(){
    var k=inp.value.trim();
    if(!k){ pop.classList.remove('open'); return; }
    var ps = MOCK.patients.filter(function(p){return p.name.indexOf(k)>=0||p.id.toLowerCase().indexOf(k.toLowerCase())>=0;}).slice(0,4)
      .map(function(p){return '<div class="search-item" data-go="patient" data-id="'+p.id+'">'+icon('user',14)+esc(p.name)+'<span class="cell-sub">'+p.id+'</span><span class="st">'+tag(p.cancer,'blue')+'</span></div>';});
    var cs = MOCK.cohorts.filter(function(c){return c.name.indexOf(k)>=0;}).slice(0,3)
      .map(function(c){return '<div class="search-item" data-go="cohort" data-id="'+c.id+'">'+icon('flask-conical',14)+esc(c.name)+'<span class="st">'+tag(c.n+' 例','gold')+'</span></div>';});
    var as = MOCK.assets.filter(function(a){return a.name.indexOf(k)>=0;}).slice(0,3)
      .map(function(a){return '<div class="search-item" data-go="asset" data-id="'+a.id+'">'+icon('database',14)+esc(a.name)+'<span class="st">'+tag(a.type,'gray')+'</span></div>';});
    var all=ps.concat(cs).concat(as);
    pop.innerHTML = all.length?all.join(''):'<div class="search-item muted">未找到匹配结果</div>';
    pop.classList.add('open');
    $$('.search-item[data-go]',pop).forEach(function(it){
      it.addEventListener('click',function(){
        pop.classList.remove('open'); inp.value='';
        var kind=it.getAttribute('data-go'), id=it.getAttribute('data-id');
        if(kind==='patient'){ go('patients'); setTimeout(function(){ Views.patients.openPatient(id); },160); }
        if(kind==='cohort'){ go('cohorts'); setTimeout(function(){ Views.cohorts.openCohort(MOCK.cohorts.filter(function(c){return c.id===id;})[0]); },160); }
        if(kind==='asset'){ go('assets'); }
      });
    });
  });
}

/* 路由（Views 命名空间已在 util.js 中先于视图文件创建） */
function router(){
  var r = (location.hash||'#/dashboard').replace(/^#\//,'').split('?')[0] || 'dashboard';
  if(!PAGE_TITLES[r]){ location.hash='#/dashboard'; return; }
  /* active 态 */
  $$('.nav-item').forEach(function(a){ a.classList.toggle('active', a.getAttribute('data-route')===r); });
  var t = PAGE_TITLES[r];
  $('#crumb').innerHTML = '专病库 '+icon('chevron-right',13)+' <b>'+t[0].split('（')[0]+'</b>';
  var root=$('#viewRoot');
  root.innerHTML = '<div class="page-head"><div><h1>'+t[0]+'</h1><p>'+t[1]+'</p></div></div>'
    + '<div class="card card-pad"><div class="sk-line skeleton" style="width:40%"></div><div class="sk-line skeleton"></div><div class="sk-line skeleton" style="width:70%"></div></div>';
  window.scrollTo(0,0);
  setTimeout(function(){
    if(Views[r] && Views[r].mount){
      Views[r].mount(root);
    }
  }, 60);
}
window.addEventListener('hashchange',router);

renderShell();
router();
