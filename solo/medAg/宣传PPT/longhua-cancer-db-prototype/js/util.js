/* ============ 工具函数 ============ */
/* 视图命名空间需先于所有视图文件创建：视图脚本在 app.js 之前加载，直接挂载 Views.xxx */
var Views = window.Views || (window.Views = {});
var $ = function(sel, root){ return (root||document).querySelector(sel); };
var $$ = function(sel, root){ return Array.prototype.slice.call((root||document).querySelectorAll(sel)); };

function h(html){ return html; }
function esc(s){ return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];}); }
function fmt(n){ return n==null?'-':Number(n).toLocaleString('zh-CN'); }
function pct(n,d){ return (d==null?1:d)===0?'-':((n/d)*100).toFixed(1)+'%'; }
function wan(n){ return (n/10000).toFixed(1).replace(/\.0$/,'')+' 万'; }
function moneyWan(n){ return n.toFixed(1)+' 万'; }

function toast(msg, type){
  var el = document.createElement('div');
  el.className = 'toast '+(type||'');
  el.innerHTML = icon(type==='error'?'alert-triangle':(type==='warn'?'clock':'check-circle'),15)+'<span>'+esc(msg)+'</span>';
  $('#toastRoot').appendChild(el);
  setTimeout(function(){ el.style.opacity='0'; el.style.transition='.25s'; setTimeout(function(){el.remove();},260); }, 2400);
}

/* 弹层 */
function openModal(opt){
  var mask = document.createElement('div');
  mask.className = 'modal-mask';
  mask.innerHTML = '<div class="modal '+(opt.large?'lg':'')+'">'
    + '<div class="modal-head"><span class="modal-title">'+esc(opt.title||'')+'</span>'
    + '<button class="modal-close" data-close>'+icon('x',17)+'</button></div>'
    + '<div class="modal-body">'+(opt.body||'')+'</div>'
    + (opt.footer!==null?'<div class="modal-foot">'+(opt.footer||'<button class="btn btn-secondary" data-close>关闭</button>')+'</div>':'')+'</div>';
  $('#modalRoot').appendChild(mask);
  function close(){ mask.remove(); document.removeEventListener('keydown',onKey); }
  function onKey(e){ if(e.key==='Escape') close(); }
  mask.addEventListener('click', function(e){ if(e.target===mask) close(); });
  $$('[data-close]',mask).forEach(function(b){ b.addEventListener('click',close); });
  document.addEventListener('keydown',onKey);
  if(opt.onMount) opt.onMount(mask, close);
  return { close:close, el:mask };
}

function openDrawer(opt){
  var mask = document.createElement('div');
  mask.className = 'drawer-mask';
  var dr = document.createElement('div');
  dr.className = 'drawer';
  dr.innerHTML = '<div class="drawer-head"><div class="avatar">'+esc((opt.title||'').slice(0,1))+'</div>'
    + '<div><div style="font-weight:600;font-size:15px">'+esc(opt.title||'')+'</div>'
    + (opt.sub?'<div class="muted" style="font-size:12px">'+opt.sub+'</div>':'')+'</div>'
    + '<button class="modal-close" style="margin-left:auto" data-close>'+icon('x',17)+'</button></div>'
    + '<div class="drawer-body">'+(opt.body||'')+'</div>'
    + (opt.footer?'<div class="drawer-foot">'+opt.footer+'</div>':'');
  $('#drawerRoot').appendChild(mask); $('#drawerRoot').appendChild(dr);
  function close(){ mask.remove(); dr.remove(); document.removeEventListener('keydown',onKey); }
  function onKey(e){ if(e.key==='Escape') close(); }
  mask.addEventListener('click',close);
  $$('[data-close]',dr).forEach(function(b){ b.addEventListener('click',close); });
  document.addEventListener('keydown',onKey);
  if(opt.onMount) opt.onMount(dr, close);
  return { close:close, el:dr };
}

/* 确认框 */
function confirmDialog(title, msg, onOk){
  openModal({
    title:title,
    body:'<p style="font-size:13.5px;color:var(--ink-2)">'+esc(msg)+'</p>',
    footer:'<button class="btn btn-secondary" data-close>取消</button><button class="btn btn-primary" id="cfOk">确认</button>',
    onMount:function(m,close){
      $('#cfOk',m).addEventListener('click',function(){ close(); onOk&&onOk(); });
    }
  });
}

/* 表格分页器 */
function renderPager(total, page, size, onChange){
  var pages = Math.max(1, Math.ceil(total/size));
  var btns = '';
  for(var i=1;i<=pages;i++){ if(i===1||i===pages||Math.abs(i-page)<=1){ btns += '<button data-p="'+i+'" class="'+(i===page?'on':'')+'">'+i+'</button>'; }
    else if(Math.abs(i-page)===2){ btns += '<span style="padding:0 2px">…</span>'; }
  }
  var el = document.createElement('div');
  el.className='pager';
  el.innerHTML = '共 '+total+' 条<div class="pg"><button data-p="'+(page-1)+'" '+(page===1?'disabled':'')+'>'+icon('chevron-left',13)+'</button>'+btns+'<button data-p="'+(page+1)+'" '+(page===pages?'disabled':'')+'>'+icon('chevron-right',13)+'</button></div>';
  $$('button[data-p]',el).forEach(function(b){ b.addEventListener('click',function(){ onChange(Number(b.getAttribute('data-p'))); }); });
  return el;
}

/* 表格卡片（自动分页/空态） */
function tableCard(opt){
  var card = document.createElement('div');
  card.className='card';
  var head = opt.title ? '<div class="card-head"><span class="card-title">'+esc(opt.title)+'</span>'
    + (opt.extra?'<span class="card-extra">'+opt.extra+'</span>':'')+'</div>' : '';
  function paint(page){
    var rows = opt.rows; var size = opt.size||10;
    var view = rows.slice((page-1)*size, page*size);
    var body = rows.length===0
      ? '<div class="empty">'+iconEmpty()+'<div class="e-t">暂无数据</div><div class="e-s">'+(opt.emptyText||'调整筛选条件后重试')+'</div></div>'
      : '<div class="table-wrap"><table class="tbl"><thead><tr>'+opt.columns.map(function(c){return '<th style="'+(c.align?'text-align:'+c.align:'')+'">'+c.title+'</th>';}).join('')+'</tr></thead><tbody>'
        + view.map(function(r){ return '<tr class="'+(opt.clickRow?'clickable':'')+'" data-id="'+esc(r.id||'')+'">'+opt.columns.map(function(c){
            var v = typeof c.render==='function'?c.render(r):r[c.key];
            return '<td style="'+(c.align?'text-align:'+c.align:'')+'">'+(v==null?'<span class="muted">-</span>':v)+'</td>';
          }).join('')+'</tr>';
        }).join('')+'</tbody></table></div>';
    card.innerHTML = head + body;
    var foot = document.createElement('div');
    if(rows.length>size){
      card.appendChild(renderPager(rows.length,page,size,paint));
    }
    if(opt.onRowClick){
      $$('tbody tr',card).forEach(function(tr){ tr.addEventListener('click',function(){ opt.onRowClick(tr.getAttribute('data-id')); }); });
    }
    if(opt.onMount) opt.onMount(card);
  }
  paint(opt.page||1);
  return card;
}

function iconEmpty(){
  return '<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="#b8c0ba" stroke-width="1.5"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M8 4v5"/></svg>';
}

/* Tag 快捷 */
function tag(text, color, dot){
  return '<span class="tag tag-'+(color||'gray')+' '+(dot?'tag-dot':'')+'">'+esc(text)+'</span>';
}
function levelTag(lv){
  var map = {'高':'red','中':'amber','低':'green','公开':'green','受限':'blue','敏感':'amber','核心':'red'};
  return tag(lv, map[lv]||'gray',true);
}

/* 跳转 */
function go(hash){ location.hash = hash; }

/* 视图页头（含右侧操作区） */
function pageHead(title, desc, actions){
  return '<div class="page-head"><div><h1>'+esc(title)+'</h1><p>'+esc(desc)+'</p></div>'
    + (actions?'<div class="page-actions">'+actions+'</div>':'')+'</div>';
}

/* 描述列表：items:[[label,value(html)]] */
function descList(items, colW){
  return '<dl class="desc-list" style="grid-template-columns:'+(colW||110)+'px 1fr">'
    + items.map(function(it){
      return '<dt>'+esc(it[0])+'</dt><dd>'+(it[1]==null||it[1]===''?'<span class="muted">-</span>':it[1])+'</dd>';
    }).join('')+'</dl>';
}

/* 简单状态点 */
function statusPill(s){
  var map = {'正常':'green','在管':'green','在组':'green','观察中':'amber','已完成':'green','已挂牌':'green','已交付':'green','通过':'green','PR':'green','进行中':'blue','审查中':'amber','合规审查中':'amber','待处理':'amber','登记中':'amber','逾期':'red','预警':'red','PD':'red','已下架':'gray','已撤回':'gray','驳回':'red','SD':'blue','异常':'red'};
  return tag(s, map[s]||'gray',true);
}
