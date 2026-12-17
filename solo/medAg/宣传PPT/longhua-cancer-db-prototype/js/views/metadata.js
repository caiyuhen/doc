/* ============ 视图：元数据底座（OMOP 中医六扩展域 / 数据元 / 术语映射 / MDR） ============ */
/* CSS-NEEDED: 无，全部复用 styles.css 现有类 */
Views.metadata = (function(){
  var state = {kw:''};

  /* 扩展域卡 */
  function domainCard(d){
    return '<div class="card card-pad">'
      + '<div class="mono" style="font-size:11.5px;color:var(--ink-3)">'+esc(d.table)+'</div>'
      + '<div style="font-size:15px;font-weight:650;margin:3px 0 10px">'+esc(d.name)+'</div>'
      + '<div class="tags-line">'+d.fields.map(function(f){return tag(f,'gray');}).join('')+'</div>'
      + '<div class="divider"></div>'
      + '<div style="display:flex;justify-content:space-between;gap:10px;align-items:flex-end">'
      + '<span class="muted" style="font-size:12px">'+esc(d.desc)+'</span>'
      + '<span class="mono" style="font-size:12px;color:var(--ink-2);white-space:nowrap">'+fmt(d.rows)+' 行</span>'
      + '</div></div>';
  }

  /* 数据元状态 */
  function elemStatus(s){
    return s==='已发布' ? tag(s,'green',true) : tag(s,'amber',true);
  }

  /* 映射状态 */
  function mapStatus(s){
    return s==='已对齐' ? tag(s,'green',true) : tag(s,'amber',true);
  }

  /* MDR 目录小卡 */
  function mdrCard(m){
    return '<div class="card card-pad">'
      + '<div class="mono muted" style="font-size:11.5px">'+esc(m.id)+'</div>'
      + '<div style="font-weight:600;font-size:13.5px;margin:5px 0 13px">'+esc(m.name)+'</div>'
      + '<div class="grid" style="grid-template-columns:1fr 1fr;gap:10px">'
      + '<div><div class="kpi-value num" style="font-size:22px;margin:0">'+fmt(m.tables)+'</div>'
      + '<div class="muted" style="font-size:11.5px">数据表</div></div>'
      + '<div><div class="kpi-value num" style="font-size:22px;margin:0">'+fmt(m.elements)+'</div>'
      + '<div class="muted" style="font-size:11.5px">数据元</div></div>'
      + '</div>'
      + '<div class="muted mt12" style="font-size:12px">更新于 '+esc(m.updated)+'</div>'
      + '</div>';
  }

  /* 新增数据元弹层 */
  function openAddElement(domains){
    var body = '<div class="field"><label>数据元代码</label>'
      + '<input class="input" id="mdFCode" placeholder="如 DE-TCM-0500"></div>'
      + '<div class="field"><label>数据元名称</label>'
      + '<input class="input" id="mdFName" placeholder="请输入名称"></div>'
      + '<div class="field"><label>执行标准</label>'
      + '<input class="input" id="mdFStd" placeholder="如 GB/T 38336 / TCMLS"></div>'
      + '<div class="field"><label>所属域</label>'
      + '<select class="select" id="mdFDomain">'
      + domains.map(function(d){return '<option value="'+esc(d.table)+'">'+esc(d.name)+'（'+esc(d.table)+'）</option>';}).join('')
      + '</select></div>'
      + '<div class="field"><label>数据类型</label>'
      + '<select class="select" id="mdFType">'
      + ['代码值','枚举','数值','文本','日期时间'].map(function(t){return '<option>'+t+'</option>';}).join('')
      + '</select></div>'
      + '<div class="soft-note">'+icon('check-circle',15)
      + '<span>新增数据元保存后进入评审流程，通过后发布至 MDR 元数据目录。</span></div>';
    openModal({
      title:'新增数据元',
      body:body,
      footer:'<button class="btn btn-secondary" data-close>取消</button>'
        + '<button class="btn btn-primary" id="mdFOk">保存</button>',
      onMount:function(m,close){
        $('#mdFOk',m).addEventListener('click',function(){
          var name = $('#mdFName',m).value;
          if(!name){ toast('请填写数据元名称','warn'); return; }
          close();
          toast('数据元「'+name+'」已提交，等待评审','success');
        });
      }
    });
  }

  function paint(root, refocus){
    Promise.all([
      API.listDomains(),
      API.listDataElements(state.kw),
      API.listMappings(),
      API.listMdr()
    ]).then(function(res){
      var domains = res[0], elements = res[1], mappings = res[2], mdr = res[3];

      /* 数据元表 */
      var elementsCard = tableCard({
        rows:elements, size:8,
        emptyText:'未检索到匹配的数据元，请更换关键词',
        columns:[
          {title:'代码',render:function(e){return '<span class="mono" style="font-size:12px">'+esc(e.code)+'</span>';}},
          {title:'名称',render:function(e){return '<span class="cell-main">'+esc(e.name)+'</span>';}},
          {title:'执行标准',render:function(e){return esc(e.std);}},
          {title:'所属域',render:function(e){return tag(e.domain,'gray');}},
          {title:'类型',render:function(e){return tag(e.type,'blue');}},
          {title:'必填',render:function(e){
            return e.required ? tag('必填','red',true) : '<span class="muted">选填</span>';
          }},
          {title:'状态',render:function(e){return elemStatus(e.status);}}
        ]
      });

      /* 术语映射表 */
      var mappingsCard = tableCard({
        rows:mappings, size:6,
        columns:[
          {title:'源术语',render:function(m){return esc(m.src);}},
          {title:'',align:'center',render:function(){return icon('chevron-right',14);}},
          {title:'目标术语',render:function(m){return esc(m.tgt);}},
          {title:'映射方式',render:function(m){return tag(m.method,'blue');}},
          {title:'置信度',render:function(m){
            var cls = m.conf<90 ? ' progress gold' : '';
            return '<div style="display:flex;align-items:center;gap:9px;min-width:130px">'
              + '<div class="progress'+cls+'" style="flex:1"><i style="width:'+m.conf+'%"></i></div>'
              + '<span class="mono muted" style="font-size:11.5px">'+m.conf+'%</span></div>';
          }},
          {title:'状态',render:function(m){return mapStatus(m.status);}},
          {title:'操作',render:function(m){
            if(m.status==='待审批'){
              return '<div class="ops"><button class="op-link" data-approve="1" data-src="'+esc(m.src)+'">审批通过</button></div>';
            }
            return '<span class="muted">-</span>';
          }}
        ]
      });

      var html = pageHead('元数据底座',
        'OMOP CDM 中医六扩展域、数据元、术语映射与 MDR 元数据目录的统一管理',
        '<button class="btn btn-secondary btn-sm" id="mdRefresh">'+icon('refresh-cw',14)+'刷新</button>'
        + '<button class="btn btn-primary btn-sm" id="mdAdd">'+icon('plus',14)+'新增数据元</button>')

        + '<div class="section-t">OMOP CDM 中医六扩展域</div>'
        + '<div class="soft-note">'+icon('database',15)
        + '<span>在 OMOP CDM 标准之上扩展六个中医专属域，与 CONDITION / DRUG 等原生域同构，支持中西医数据联合分析。</span></div>'
        + '<div class="grid g-3 mt12">'+domains.map(domainCard).join('')+'</div>'

        + '<div class="section-t mt24">数据元目录</div>'
        + '<div class="card card-pad filter-bar" style="margin-bottom:12px">'
        + '<div class="search-mini"><div class="icon">'+icon('search',14)+'</div>'
        + '<input class="input" id="mdKw" placeholder="搜索数据元代码 / 名称" style="width:240px" value="'+esc(state.kw)+'"></div>'
        + '<span class="muted" style="font-size:12.5px">命中 '+elements.length+' 项数据元</span>'
        + '</div>'
        + '<div id="mdElements"></div>'

        + '<div class="section-t mt24">术语映射</div>'
        + '<div id="mdMappings"></div>'

        + '<div class="section-t mt24">MDR 元数据目录</div>'
        + '<div class="grid g-3">'+mdr.map(mdrCard).join('')+'</div>';

      root.innerHTML = html;
      $('#mdElements').appendChild(elementsCard);
      $('#mdMappings').appendChild(mappingsCard);

      /* 搜索防抖 260ms */
      var t;
      $('#mdKw',root).addEventListener('input',function(e){
        state.kw = e.target.value;
        clearTimeout(t);
        t = setTimeout(function(){ paint(root,true); },260);
      });

      $('#mdAdd',root).addEventListener('click',function(){ openAddElement(domains); });
      $('#mdRefresh',root).addEventListener('click',function(){
        paint(root);
        toast('元数据已刷新','success');
      });

      /* 待审批映射：审批通过 */
      $$('[data-approve]',root).forEach(function(b){
        b.addEventListener('click',function(){
          toast('术语映射「'+b.getAttribute('data-src')+'」已审批通过','success');
        });
      });

      /* 检索触发的重绘后恢复焦点与光标 */
      if(refocus){
        var inp = $('#mdKw',root);
        if(inp){ inp.focus(); inp.setSelectionRange(state.kw.length,state.kw.length); }
      }
    });
  }

  function mount(root){ paint(root,false); }

  return {mount:mount};
})();
